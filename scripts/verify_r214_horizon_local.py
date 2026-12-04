#!/usr/bin/env python3
"""Read-only R214 identity check: explicit roots only; no network, installation or model execution."""
import argparse,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
from verify_r207_local_source import verify_scope
MANIFEST=Path(__file__).resolve().parents[1]/'manifests/drafts/r214-2026-12-05-horizon-reranker-runtime-reference.candidate.json'
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',required=True,choices=['original','full-receipt','optional-exports','new-evidence','wheelhouse'])
    p.add_argument('--root',required=True,type=Path)
    a=p.parse_args()
    try:
        m=json.loads(MANIFEST.read_text())
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized'):
            if m[k] is not False:raise ValueError('unexpected authorization')
        rev=m['model_revision']
        if a.scope=='original':fs=m['archive_original_files']
        elif a.scope=='full-receipt':fs=m['model_files']
        elif a.scope=='optional-exports':fs=m['optional_same_state_existing_exports']
        elif a.scope=='new-evidence':
            fs=m['latest_metadata_only_changes'];rev=m['latest_metadata_revision']
        else:
            fs=[dict(path=x['filename'],bytes=x['bytes'],sha256=x['sha256']) for x in m['wheel_records'].values()];rev=m['base_main_sha']
        scope=dict(id='r214-horizon-'+a.scope,repo_id=m['repo_id'],revision=rev,files=fs,file_count=len(fs),bytes=sum(x['bytes'] for x in fs))
        out=verify_scope(scope,a.root,m['minimum_free_bytes'])
        out.pop('wheel_metadata_complete',None)
        out['scope_revision_meaning']='catalog provenance' if a.scope=='wheelhouse' else 'publisher Git revision'
        out['installation_or_restore_tested']=False
        print(json.dumps(out,indent=2))
        return 0 if out['file_identity_pass'] else 2
    except (KeyError,ValueError,OSError,TypeError) as e:
        print(json.dumps(dict(file_identity_pass=False,error=type(e).__name__,download_approved=False)))
        return 2
if __name__=='__main__':sys.exit(main())
