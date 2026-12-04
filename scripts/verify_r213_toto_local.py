#!/usr/bin/env python3
"""Read-only identity verification of explicitly supplied R213 model/code/wheel directories."""
import argparse,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
from verify_r207_local_source import verify_scope
MANIFEST=Path(__file__).resolve().parents[1]/'manifests/drafts/r213-2026-12-05-toto4m-runtime-reference.candidate.json'
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',required=True,choices=['model','code','wheelhouse'])
    p.add_argument('--root',required=True,type=Path)
    a=p.parse_args()
    try:
        m=json.loads(MANIFEST.read_text())
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized'):
            if m[k] is not False:raise ValueError('unexpected authorization')
        if a.scope=='model':
            fs=m['model_files']; rev=m['model_revision']; total=m['model_source_reference_bytes']; count=7
        elif a.scope=='code':
            fs=m['code_source']['files']; rev=m['code_source']['revision']; total=m['code_source']['bytes']; count=m['code_source']['file_count']
        else:
            fs=[dict(path=x['filename'],bytes=x['bytes'],sha256=x['sha256']) for x in m['wheel_references']]
            rev=m['base_main_sha'];total=m['wheel_reference_bytes'];count=m['wheel_count']
        scope=dict(id='r213-toto-'+a.scope,repo_id=m['repo_id'],revision=rev,files=fs,file_count=count,bytes=total)
        out=verify_scope(scope,a.root,m['minimum_free_bytes'])
        out.pop('wheel_metadata_complete',None)
        out['installation_or_restore_tested']=False
        out['scope_revision_meaning']='catalog provenance' if a.scope=='wheelhouse' else 'publisher Git revision'
        print(json.dumps(out,indent=2))
        return 0 if out['file_identity_pass'] else 2
    except (KeyError,ValueError,OSError,TypeError) as e:
        print(json.dumps(dict(file_identity_pass=False,error=type(e).__name__,download_approved=False)))
        return 2
if __name__=='__main__':sys.exit(main())
