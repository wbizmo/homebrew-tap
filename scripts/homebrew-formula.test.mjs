import assert from 'node:assert/strict';
import test from 'node:test';
import { renderFormula } from './homebrew-formula.mjs';

const platforms = ['darwin-x64', 'darwin-arm64', 'linux-x64', 'linux-arm64'];
const assets = platforms.map((platform, i) => ({ platform, sha256: String(i + 1).repeat(64) }));

test('stable version is inferred from each immutable release URL', () => {
  const formula = renderFormula('3.2.1', assets);
  assert.doesNotMatch(formula, /^\s*version\s+"/m);
  for (const platform of platforms) {
    assert.ok(formula.includes('/releases/download/v3.2.1/toolip-3.2.1-' + platform + '.tar.gz'));
  }
});
test('formula identifies the distributed Toolip license', () => {
  assert.match(renderFormula('3.2.1', assets), /license "PolyForm-Noncommercial-1\.0\.0"/);
});
test('formula retains all four distinct platform digests and rejects invalid assets', () => {
  const formula = renderFormula('3.2.1', assets);
  for (const asset of assets) assert.ok(formula.includes('sha256 "' + asset.sha256 + '"'));
  assert.throws(() => renderFormula('3.2.1', assets.slice(1)));
  assert.throws(() => renderFormula('3.2.1', assets.map(a => ({ ...a, sha256: '1'.repeat(64) }))));
});
