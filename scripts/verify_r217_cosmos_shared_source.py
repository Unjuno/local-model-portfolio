#!/usr/bin/env python3
"""Read-only check of R217 exact source scopes and cross-repository SHA256 reuse.
Never downloads, restores, copies, deletes, loads weights, or changes approvals.
Only explicitly supplied stable local roots are inspected.
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path
sys.dont_write_bytecode=True
from verify_r207_local_source import verify_scope, validate
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='manifests/drafts/r217-2026-12-06-cosmos-shared-source.candidate.json'

def require(x,msg):
    if not x:raise ValueError(msg)

def census(scopes):
    groups=collections.defaultdict(list)
    ids=set();repos=set(); logical=0;count=0;non_lfs=0;non_lfs_bytes=0
    for s in scopes:
        validate(s)
        require(s['id'] not in ids and s['repo_id'] not in repos,'duplicate scope')
        ids.add(s['id']);repos.add(s['repo_id'])
        for f in s['files']:
            count+=1;logical+=f['bytes']
            if f.get('sha256'):
                require(not f.get('git_blob_sha1'),'LFS pointer hash not payload')
                groups[f['sha256']].append({'repo_id':s['repo_id'],'path':f['path'],'bytes':f['bytes']})
            else:
                require(f.get('git_blob_sha1') is not None,'unidentified file')
                non_lfs+=1;non_lfs_bytes+=f['bytes']
    for h,v in groups.items():
        require(len({x['bytes'] for x in v})==1,'digest size conflict')
    shared=[dict(sha256=h,bytes=v[0]['bytes'],references=v,repeated_reference_bytes=(len(v)-1)*v[0]['bytes']) for h,v in sorted(groups.items()) if len(v)>1]
    repeat=sum(x['repeated_reference_bytes'] for x in shared)
    summary=dict(model_count=len(scopes),logical_file_refs=count,lfs_payload_refs=count-non_lfs,unique_lfs_payloads=len(groups),non_lfs_file_refs=non_lfs,logical_source_bytes=logical,lfs_only_dedup_reference_bytes=repeat,conservative_unique_source_bytes=logical-repeat,non_lfs_bytes_not_deduplicated=non_lfs_bytes)
    return summary,shared

def checked():
    m=json.loads((ROOT/MANIFEST).read_text())
    for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):
        require(m[k] is False,'unexpected authorization or owner assertion')
    for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','physical_savings_bytes','peak_staging_bytes','peak_inference_ram_bytes'):
        require(m[k] is None,'unknown quantity promoted')
    summary,shared=census(m['scopes'])
    require(all(m['summary'][k]==v for k,v in summary.items()),'summary drift')
    require(shared==m['shared_sha256_groups'],'shared group drift')
    require(m['summary']['vae_duplicate_reference_bytes']==sum(g['repeated_reference_bytes'] for g in shared if any(r['path']=='vae/diffusion_pytorch_model.safetensors' for r in g['references'])),'VAE summary drift')
    require(m['summary']['explicit_receipt_sha256_refs']==sum(s['receipt']['explicit_sha256_count'] for s in m['scopes']),'receipt count drift')
    require(m['summary']['transfer_outside_receipt_scope_bytes']==next(s['publisher_outside_receipt_scope_bytes'] for s in m['scopes'] if s['repo_id'].endswith('Sim-Transfer')),'outside scope drift')
    shards=[]
    for s in m['scopes']:
        d={x['path']:x for x in s['files']}
        r=s['receipt'];require(r['status']=='VERIFIED' and r['owner_live_reverified'] is False,'receipt boundary')
        require(s['fixed_source_scope_complete'] is True and s['preservation_completion_level']=='L2' and s['download_approved'] is False,'stage boundary')
        require(r['source_bytes']==s['bytes'] and r['files_verified']==s['file_count'],'receipt totals')
        for f in r['explicit_sha256']:require(d[f['path']]['sha256']==f['sha256'],'receipt digest mismatch')
        ix=s['transformer_index']
        require(len(ix['shard_paths'])==6,'incomplete shard list')
        require(ix['shard_lfs_sha256']==[d[p]['sha256'] for p in ix['shard_paths']],'shard mapping drift')
        shards.extend(ix['shard_lfs_sha256'])
    require(len(shards)==18 and len(set(shards))==18,'transformer learned-state identity conflict')
    return m

def inspect(m,roots):
    """All provided paths are explicit; no searching. No inferred owner identity."""
    scopes={s['id']:s for s in m['scopes']}
    require(bool(roots) and set(roots)<=set(scopes),'unknown/empty scope mapping')
    results={}
    matches=set()
    for key,path in roots.items():
        s=scopes[key]; result=verify_scope(s,Path(path),m['minimum_free_bytes'])
        results[key]=result
        status={f['path']:f['status'] for f in result['files']}
        for f in s['files']:
            if f.get('sha256') and status[f['path']]=='MATCH':matches.add(f['sha256'])
    # A source SHA256 match elsewhere is a possible reuse input, never a completed path.
    covered={}
    for key,s in scopes.items():
        status={f['path']:f['status'] for f in results[key]['files']} if key in results else {}
        reusable=[f for f in s['files'] if f.get('sha256') in matches and status.get(f['path'])!='MATCH']
        covered[key]={'inspected':key in results,'all_reference_files_match_at_this_root':results[key]['file_identity_pass'] if key in results else None,'other_verified_content_reference_count':len(reusable),'other_verified_content_reference_bytes':sum(f['bytes'] for f in reusable),'other_verified_content_is_not_restored_path':True}
    return {'scope_results':results,'profile_reference_coverage':covered,'matching_lfs_payload_identities':len(matches),'all_three_explicit_roots_pass':len(results)==len(scopes) and all(r['file_identity_pass'] for r in results.values()),'download_approved':False,'model_execution_authorized':False,'offline_restore_verified':False,'actual_owner_incremental_bytes':None,'physical_savings_bytes':None,'owner_identity_verified':False,'note':'Only explicitly supplied stable roots checked. A missing reference is not a purchase/download instruction. No physical allocation, native ABI, rights or restore claim.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--check',action='store_true');g.add_argument('--roots-json',type=Path,help='JSON object mapping scope IDs to explicit existing model directories')
    a=p.parse_args()
    try:
        m=checked()
        if a.check:print(json.dumps(m['summary'],indent=2));return 0
        roots=json.loads(a.roots_json.read_text());require(isinstance(roots,dict) and all(isinstance(k,str) and isinstance(v,str) and v for k,v in roots.items()),'invalid roots mapping')
        out=inspect(m,roots);print(json.dumps(out,indent=2));return 0 if out['all_three_explicit_roots_pass'] else 2
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({'error':str(e),'download_approved':False,'offline_restore_verified':False}));return 2
if __name__=='__main__':sys.exit(main())
