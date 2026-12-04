#!/usr/bin/env python3
"""Read-only identity check of explicit R212 wheel paths; no installation."""
import argparse
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from verify_r207_local_source import verify_scope
MANIFEST = Path(__file__).resolve().parents[1] / 'manifests/drafts/r212-2026-12-05-seislm-runtime-reference.candidate.json'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', required=True, type=Path, help='Existing wheelhouse; no recursive search')
    a = p.parse_args()
    try:
        m = json.loads(MANIFEST.read_text())
        for k in ('download_approved','download_enabled','model_execution_authorized','physical_delete_authorized','approval_ready'):
            if m[k] is not False:
                raise ValueError('unexpected authorization')
        files = [dict(path=w['filename'], bytes=w['bytes'], sha256=w['sha256']) for w in m['wheel_references']]
        if len({x['path'].casefold() for x in files}) != len(files):
            raise ValueError('duplicate wheel path')
        scope = dict(id='r212-seislm-wheelhouse', repo_id='PyPI/R212-reference-wheelhouse',
                     revision=m['base_main_sha'], files=files, file_count=m['wheel_count'],
                     bytes=m['wheel_reference_bytes'])
        result = verify_scope(scope, a.root, m['minimum_free_bytes'])
        result['revision_meaning'] = 'catalog provenance commit, not a PyPI revision'
        result.pop('wheel_metadata_complete', None)
        result['wheel_metadata_reparsed'] = False
        result['installation_or_restore_tested'] = False
        print(json.dumps(result, indent=2))
        return 0 if result['file_identity_pass'] else 2
    except (KeyError, ValueError, OSError, TypeError) as e:
        print(json.dumps(dict(file_identity_pass=False, error=type(e).__name__, download_approved=False)))
        return 2

if __name__ == '__main__':
    sys.exit(main())
