#!/usr/bin/env python3
"""R218 read-only reference and local file identity checks. No fetch/install/execute."""
import argparse,hashlib,json,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
from verify_r207_local_source import verify_scope,validate
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='manifests/drafts/r218-2026-12-07-specialist-shared-runtime.candidate.json'
def read(p):return json.loads((ROOT/p).read_text())
def require(ok,msg):
    if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def checked():
    m=read(MANIFEST)
    for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):
        require(m[k] is False,'unexpected authorization or verification')
    for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','physical_savings_bytes','peak_staging_bytes','peak_inference_ram_bytes'):
        require(m[k] is None,'unknown quantity promoted')
    require(sha((ROOT/m['shared_pool_manifest']).read_bytes())==m['shared_pool_sha256'],'shared pool changed')
    pool=read(m['shared_pool_manifest'])
    poolids={(x['path'],x['bytes'],x['sha256']) for x in pool['objects']}
    unique=set();nr=0;total=0;files=0;hashes=0;native=0
    require(len(m['scopes'])==3 and len({s['id'] for s in m['scopes']})==3,'scope count')
    for s in m['scopes']:
        validate(s)
        require(s['download_approved'] is False and s['preservation_completion_level']=='L2','scope boundary')
        require(all(not (f.get('sha256') and f.get('git_blob_sha1')) for f in s['files']),'LFS pointer mistaken for payload')
        receipt=s['receipt']
        require(receipt['status']=='VERIFIED' and receipt['owner_live_reverified'] is False,'receipt boundary')
        require(receipt['source_bytes']==s['bytes'] and receipt['files_verified']==s['file_count'],'receipt totals')
        d={f['path']:f for f in s['files']}
        for f in receipt['explicit_sha256']:require(d[f['path']]['sha256']==f['sha256'],'receipt hash conflict')
        hashes+=len(receipt['explicit_sha256']);total+=s['bytes'];files+=s['file_count']
        outside=s['outside_receipt_scope']
        require(not set(d)&{f['path'] for f in outside},'scope overlap')
        require(len(outside)+len(d)==s['publisher_full_repo_file_count'],'publisher count')
        require(s['bytes']+sum(f['bytes'] for f in outside)==s['publisher_full_repo_bytes'],'publisher size')
        if 'runtime' in s:
            r=s['runtime'];w=r['wheel_records'];keys={(f['filename'],f['bytes'],f['sha256']) for f in w}
            require(len(keys)==r['wheel_count']==len(w),'duplicate runtime wheel')
            require(sum(f['bytes'] for f in w)==r['wheel_reference_bytes'],'runtime size')
            require(keys<=poolids,'nonshared wheel in profile')
            require(r['actual_owner_reuse_verified'] is False and r['new_unique_wheel_reference_bytes']==0,'owner reuse boundary')
            unique.update(keys);nr+=len(w)
        else:
            z=s['sdk_reference'];ls=z['checksum_list'];b=ls['text'].encode()
            require(sha(b)==ls['sha256'] and len(b)==ls['bytes'],'checksum list identity')
            require(any(x.split()==[z['sha256'],z['filename']] for x in ls['text'].splitlines()),'SDK checksum mismatch')
            require(z['artifact_payload_fetched'] is False and z['archive_contents_verified'] is False,'SDK verification boundary')
            native=z['bytes']+ls['bytes']
    calc={'model_count':3,'model_file_refs':files,'source_reference_bytes':total,'receipt_explicit_sha256_refs':hashes,'logical_wheel_refs':nr,'unique_wheel_refs':len(unique),'unique_wheel_reference_bytes':sum(b for _,b,_ in unique),'new_unique_wheel_reference_bytes':0,'native_sdk_reference_bytes':native-1522,'checksum_list_bytes':1522,'new_native_reference_bytes':native}
    require(m['summary']==calc,'summary drift')
    return m
def scope_runtime(m,s):
    if 'runtime' in s:
        files=[{'path':f['filename'],'bytes':f['bytes'],'sha256':f['sha256'],'git_blob_sha1':None} for f in s['runtime']['wheel_records']]
    else:
        z=s['sdk_reference']; ls=z['checksum_list']
        files=[{'path':f['filename'],'bytes':f['bytes'],'sha256':f['sha256'],'git_blob_sha1':None} for f in (z,ls)]
    return {'id':s['id']+'-runtime','repo_id':s['repo_id'],'revision':m['base_main_sha'],'files':files,'file_count':len(files),'bytes':sum(x['bytes'] for x in files)}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',choices=['terrafm','nemotron-3-diarization','gigaedge-enhance'])
    p.add_argument('--kind',choices=['model','runtime'])
    p.add_argument('--root',type=Path)
    p.add_argument('--check',action='store_true')
    a=p.parse_args()
    try:
        m=checked()
        if a.check:
            require(a.root is None and a.scope is None and a.kind is None,'check cannot take a local root')
            print(json.dumps(m['summary'],indent=2));return 0
        require(a.root is not None and a.scope is not None and a.kind is not None,'explicit scope, kind and root required')
        s=next(x for x in m['scopes'] if x['id']==a.scope)
        result=verify_scope(s if a.kind=='model' else scope_runtime(m,s),a.root,m['minimum_free_bytes'])
        result.update({'scope_kind':a.kind,'physical_savings_bytes':None,'actual_owner_incremental_bytes':None,'installation_or_restore_tested':False,'owner_identity_verified':False,'offline_restore_verified':False})
        print(json.dumps(result,indent=2));return 0 if result['file_identity_pass'] else 2
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({'error':str(e),'download_approved':False,'offline_restore_verified':False}));return 2
if __name__=='__main__':sys.exit(main())
