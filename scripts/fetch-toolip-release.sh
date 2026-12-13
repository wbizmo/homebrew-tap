#!/usr/bin/env bash
set -euo pipefail
: "${TOOLIP_VERSION:?}" "${TOOLIP_SOURCE:?}" "${TOOLIP_SIGNER:?}"
[[ "$TOOLIP_VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
[[ "$TOOLIP_SOURCE" =~ ^[a-f0-9]{40}$ ]]
test "$TOOLIP_SIGNER" = wbizmo/toolip/.github/workflows/github-release.yml
mkdir -p release-assets
gh api "repos/wbizmo/toolip/releases/tags/v$TOOLIP_VERSION" > release-assets/release.json
test "$(gh api "repos/wbizmo/toolip/commits/v$TOOLIP_VERSION" --jq .sha)" = "$TOOLIP_SOURCE"
python3 - <<'PY'
import json,os
r=json.load(open('release-assets/release.json'))
assert r['immutable'] is True and not r['draft'] and not r['prerelease']
assert r['tag_name']=='v'+os.environ['TOOLIP_VERSION']
PY
for platform in "$@"; do
  case "$platform" in linux-x64|linux-arm64|darwin-x64|darwin-arm64) ext=tar.gz;; win32-x64) ext=zip;; *) exit 1;; esac
  name="toolip-$TOOLIP_VERSION-$platform.$ext"
  gh release download "v$TOOLIP_VERSION" --repo wbizmo/toolip --pattern "$name" --dir release-assets
  python3 - "$name" <<'PY'
import json,sys,hashlib,pathlib,re
name=sys.argv[1]
root=pathlib.Path('release-assets')
r=json.loads((root/'release.json').read_text())
assets=[a for a in r['assets'] if a['name']==name and a['state']=='uploaded']
assert len(assets)==1
digest=assets[0]['digest']
assert re.fullmatch(r'sha256:[a-f0-9]{64}',digest)
with (root/name).open('rb') as f:
    h=hashlib.sha256()
    for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
assert 'sha256:'+h.hexdigest()==digest
(root/(name+'.sha256')).write_text(h.hexdigest()+'\n',encoding='ascii')
PY
  gh attestation verify "release-assets/$name" --repo wbizmo/toolip --signer-workflow "$TOOLIP_SIGNER" --source-digest "$TOOLIP_SOURCE" --deny-self-hosted-runners
done
