#!/usr/bin/env python3
"""Read-only identity verification of explicit local PULSE model/code/wheel roots.
No network, model loading, build, install, deletion or transfer."""
import argparse,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
from verify_r207_local_source import verify_scope
MANIFEST=Path(__file__).resolve().parents[1]/'manifests/drafts/r218-2026-12-07-pulse-codec-runtime-reference.candidate.json'

def scope_for(m, which):
    for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','offline_restore_verified','physical_delete_authorized'):
        if m[k] is not False: raise ValueError('unexpected authorization')
    if which=='selected-model':
        fs=m['selected_model_files']; rev=m['revision']; total=m['model_source_bytes']
    elif which=='full-receipt':
        fs=m['source_files']; rev=m['revision']; total=m['full_receipt_source_bytes']
    elif which=='code':
        fs=m['code_source']['files'];rev=m['code_source']['revision'];total=m['code_source']['bytes']
    elif which=='wheelhouse':
        fs=[dict(path=x['filename'],bytes=x['bytes'],sha256=x['sha256']) for x in m['runtime']['wheel_records']]
        rev=m['base_main_sha'];total=m['runtime']['wheel_reference_bytes']
    else:raise ValueError('unknown scope')
    return dict(id='r218-pulse-'+which,repo_id=m['repo_id'],revision=rev,files=fs,file_count=len(fs),bytes=total)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',required=True,choices=['selected-model','full-receipt','code','wheelhouse'])
    p.add_argument('--root',required=True,type=Path)
    a=p.parse_args()
    try:
        m=json.loads(MANIFEST.read_text(encoding='utf-8'))
        result=verify_scope(scope_for(m,a.scope),a.root,200000000000)
        result.pop('wheel_metadata_complete',None)
        result['installation_or_restore_tested']=False
        result['scope_revision_meaning']='catalog provenance' if a.scope=='wheelhouse' else 'publisher Git revision'
        print(json.dumps(result,indent=2))
        return 0 if result['file_identity_pass'] else 2
    except (OSError,ValueError,TypeError,KeyError) as e:
        print(json.dumps(dict(file_identity_pass=False,error=type(e).__name__,download_approved=False)))
        return 2
if __name__=='__main__':sys.exit(main())
