import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8'))

def test_nandibert_reference():
    m = load('manifests/drafts/r215-2026-12-05-nandibert-receipt-runtime.candidate.json')
    pool = load(m['shared_pool_manifest'])
    rows = m['models']
    assert len(rows) == 2
    for row in rows:
        assert len(row['files']) == 10
        assert sum(f['size'] for f in row['files']) == row['receipt']['source_bytes'] == row['source_bytes']
        assert row['receipt']['status'] == 'VERIFIED'
        assert row['unchanged_from_prior_revision_files'] == 9
    union = {(f['lfs']['oid'] if f.get('lfs') else f['oid']): f['size'] for row in rows for f in row['files']}
    assert sum(union.values()) == 1553775374
    wheels = m['wheel_records']
    assert len(wheels) == 40 and len(m['dependency_edges']) == 52
    assert all(a in wheels and b in wheels for a,b,_ in m['dependency_edges'])
    shared = {(x['sha256'],x['bytes'],x['path']) for x in pool['objects']}
    reused = [x for x in wheels.values() if (x['sha256'],x['bytes'],x['filename']) in shared]
    assert len(reused) == 39 and sum(x['bytes'] for x in reused) == 165592410
    assert sum(x['bytes'] for x in wheels.values()) == 178437331
    assert not m['download_approved'] and not m['model_execution_authorized'] and not m['approval_ready']
    assert m['actual_owner_incremental_bytes'] is None
    r = load('catalog/readiness/v109-2026-12-05-r215-nandibert-all247-gates.json')
    assert len(r['records']) == 247 and all(not x['download_approved'] and not x['ready_to_acquire'] for x in r['records'])
    assert r['summary'] == load('catalog/readiness/v109-2026-12-05-r214-horizon-all247-gates.json')['summary']

if __name__ == '__main__':
    test_nandibert_reference()
    print('R215 static invariants PASS')
