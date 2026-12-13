"""Verify OCI content-addressed blobs, native configs and build attestations."""
import hashlib,json,re,sys,tarfile

archive, revision, version=sys.argv[1:]
with tarfile.open(archive,'r:') as tar:
    entries={}
    for member in tar:
        name=member.name.removeprefix('./').rstrip('/')
        if not name or name=='.': continue
        if name.startswith('/') or '..' in name.split('/') or name in entries:
            raise ValueError('Unsafe or duplicate OCI archive member')
        if not (member.isfile() or member.isdir()):
            raise ValueError('Unexpected OCI archive entry type')
        entries[name]=member
    def data(name):
        member=entries[name]
        if not member.isfile() or member.size>32*1024*1024:
            raise ValueError('Invalid metadata blob')
        with tar.extractfile(member) as f: return f.read()
    def blob(desc):
        digest=desc['digest']
        if not re.fullmatch(r'sha256:[a-f0-9]{64}',digest):
            raise ValueError('Invalid blob digest')
        name='blobs/sha256/'+digest[7:]
        member=entries[name]
        if member.size!=desc['size'] or not member.isfile():
            raise ValueError('Blob size mismatch')
        return json.loads(data(name))
    for name,member in entries.items():
        if not name.startswith('blobs/sha256/') or not member.isfile(): continue
        h=hashlib.sha256()
        with tar.extractfile(member) as f:
            for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
        if h.hexdigest()!=name.split('/')[-1]: raise ValueError('Blob digest mismatch')
    index=json.loads(data('index.json'))
    descriptors=index['manifests']
    # OCI exporters can wrap the multi-platform index in a single descriptor.
    if len(descriptors)==1 and descriptors[0]['mediaType'] in ('application/vnd.oci.image.index.v1+json','application/vnd.docker.distribution.manifest.list.v2+json'):
        top_digest=descriptors[0]['digest']
        descriptors=blob(descriptors[0])['manifests']
    else:
        top_digest='sha256:'+hashlib.sha256(data('index.json')).hexdigest()
    platforms={}
    evidence={}
    for desc in descriptors:
        p=desc.get('platform',{})
        manifest=blob(desc)
        if p.get('os')=='linux' and p.get('architecture') in ('amd64','arm64'):
            arch=p['architecture']
            if arch in platforms: raise ValueError('Duplicate native platform')
            config=blob(manifest['config'])
            if config.get('architecture')!=arch or config.get('os')!='linux': raise ValueError('Image architecture mismatch')
            cfg=config['config']
            if cfg.get('User')!='65532:65532' or cfg.get('Entrypoint')!=['/opt/toolip/toolip']:
                raise ValueError('Runtime identity mismatch')
            labels=cfg.get('Labels',{})
            if labels.get('org.opencontainers.image.revision')!=revision or labels.get('org.opencontainers.image.version')!=version:
                raise ValueError('Source label mismatch')
            if labels.get('org.opencontainers.image.licenses')!='PolyForm-Noncommercial-1.0.0':
                raise ValueError('License mismatch')
            for layer in manifest['layers']:
                assert entries['blobs/sha256/'+layer['digest'][7:]].size==layer['size']
            platforms[arch]={'manifest':desc['digest'],'config':manifest['config']['digest']}
        elif desc.get('annotations',{}).get('vnd.docker.reference.type')=='attestation-manifest':
            subject=desc['annotations']['vnd.docker.reference.digest']
            predicates=evidence.setdefault(subject,set())
            for layer in manifest['layers']:
                statement=blob(layer)
                kind=statement.get('predicateType','')
                if not any(s.get('digest',{}).get('sha256')==subject[7:] for s in statement.get('subject',[])):
                    raise ValueError('Attestation subject mismatch')
                predicates.add(kind)
        else:
            raise ValueError('Unexpected platform descriptor')
    if set(platforms)!= {'amd64','arm64'}: raise ValueError('Missing native platform')
    for platform in platforms.values():
        kinds=evidence.get(platform['manifest'],set())
        if not any(k.startswith('https://slsa.dev/provenance/') for k in kinds) or 'https://spdx.dev/Document' not in kinds:
            raise ValueError('Missing platform SBOM or provenance')
    print(json.dumps({'index':top_digest,'platforms':platforms,'attestations':{k:sorted(v) for k,v in evidence.items()}},sort_keys=True))
