#!/usr/bin/env python3
"""Build/check a non-executable shared archive reference; verify exact files read-only.
No network, installs, extraction, model execution, writes, or deletion.
"""
import argparse
import collections
import hashlib
import itertools
import json
import re
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from verify_r207_local_source import verify_scope, parts

ROOT=Path(__file__).resolve().parents[1]
MANIFEST='manifests/drafts/r214-2026-12-05-shared-runtime-pool.candidate.json'
EVIDENCE='catalog/research/2026-12-05-r214-native-runtime-and-comparison.json'
BASE='51d44207c944a908f8a3c5437d8559d58e228fac'
SOURCES=[
 ('tinycast','raws-labs/tinycast','3.11.9','r204b-2026-12-04-tinycast-wheel-metadata.candidate.json'),
 ('matrixformer','Tabimpute/MatrixFormer','3.11.9','r208-2026-12-05-matrixformer-shared-runtime.candidate.json'),
 ('openthai','iapp/OpenThai2.2-OCR-Text-20261127','3.11.9','r208-2026-12-05-openthai-source-runtime-delta.candidate.json'),
 ('tatr','microsoft/table-transformer-structure-recognition-v1.1-all','3.11.9','r210-2026-12-05-tatr-runtime-reference.candidate.json'),
 ('seislm','ltlltl2006/seislm-base','3.11.9','r212-2026-12-05-seislm-runtime-reference.candidate.json'),
 ('toto4m','Datadog/Toto-2.0-4m','3.12.10','r213-2026-12-05-toto4m-runtime-reference.candidate.json'),
]
def read(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def norm(s):return re.sub(r'[-_.]+','-',s).lower()
def must(b,msg):
    if not b:raise ValueError(msg)

def aggregate(profiles,native):
    """Filename+SHA+size exact references only. Reject inconsistent metadata."""
    objects={}; by_filename={}; by_digest={}; refs={}; wheel_count=0; logical=0
    def add(row,kind,pid):
        path=row['filename']; h=row['sha256']; size=row['bytes']
        must(len(parts(path))==1,'nonflat filename')
        must(re.fullmatch(r'[a-f0-9]{64}',h) is not None,'invalid SHA256')
        must(type(size) is int and size>0,'invalid byte count')
        key=path.casefold()
        must(key not in by_filename or by_filename[key]==(path,h,size),'case/name collision')
        by_filename[key]=(path,h,size)
        # Fail closed on unexpected hash aliases; do not silently lose a filename
        # needed by a package resolver. Future aliases require explicit design.
        must(h not in by_digest or by_digest[h]==(path,size,kind),'digest alias or byte/type conflict')
        by_digest[h]=(path,size,kind)
        if h not in objects:
            objects[h]={'path':path,'bytes':size,'sha256':h,'kind':kind,'profiles':[]}
        must(pid not in objects[h]['profiles'],'duplicate profile object')
        objects[h]['profiles'].append(pid)
        return h
    for p in profiles:
        pid=p['id']; must(pid not in refs,'duplicate profile')
        deps={}; hashes=[]
        for w in p['wheels']:
            n=norm(w['name'])
            must(n not in deps,'duplicate normalized project in profile')
            must(w['filename'].endswith('.whl'),'non-wheel in wheel scope')
            must(norm(w['filename'].split('-')[0])==n,'filename/project mismatch')
            h=add(w,'wheel',pid)
            deps[n]={'version':w['version'],'sha256':h,'filename':w['filename']}
            hashes.append(h);wheel_count+=1;logical+=w['bytes']
        refs[pid]={'repo_id':p['repo_id'],'python':p['python'],'source_manifest':p['source_manifest'],'source_manifest_sha256':p['source_manifest_sha256'],'wheel_sha256':sorted(hashes),'wheel_count':len(hashes),'wheel_bytes':sum(objects[h]['bytes'] for h in hashes),'packages':deps,'native_sha256':[]}
    for ver,files in native.items():
        ps=[p for p in refs if refs[p]['python']==ver]
        must(bool(ps),'unreferenced native profile')
        for pid in ps:
            for f in files:
                refs[pid]['native_sha256'].append(add(f,f['kind'],pid))
    for v in objects.values():v['profiles'].sort()
    wheel_objects=[v for v in objects.values() if v['kind']=='wheel']
    native_objects=[v for v in objects.values() if v['kind']!='wheel']
    unique_wheel_bytes=sum(v['bytes'] for v in wheel_objects)
    conflicts=[]
    for a,b in itertools.combinations(sorted(refs),2):
        x,y=refs[a],refs[b]; common=set(x['packages'])&set(y['packages'])
        different=[n for n in sorted(common) if x['packages'][n]['sha256']!=y['packages'][n]['sha256']]
        conflicts.append({'a':a,'b':b,'different_python':x['python']!=y['python'],'different_package_payloads':different,'a_wheels_subset_b':set(x['wheel_sha256'])<=set(y['wheel_sha256']),'b_wheels_subset_a':set(y['wheel_sha256'])<=set(x['wheel_sha256']),'environment_merge_verified':False})
    return {'objects':sorted(objects.values(),key=lambda x:x['path'].casefold()),'profiles':refs,'pairwise_compatibility':conflicts,'summary':{'profile_count':len(refs),'logical_wheel_references':wheel_count,'unique_wheel_files':len(wheel_objects),'logical_wheel_bytes':logical,'unique_wheel_bytes':unique_wheel_bytes,'repeated_wheel_reference_bytes':logical-unique_wheel_bytes,'native_metadata_and_installer_files':len(native_objects),'native_metadata_and_installer_bytes':sum(v['bytes'] for v in native_objects),'total_unique_reference_bytes':sum(v['bytes'] for v in objects.values())}}

def build():
    profiles=[]
    for pid,repo,ver,name in SOURCES:
        path='manifests/drafts/'+name; d=read(path)
        must(d['repo_id']==repo,'wrong asset')
        must(d['download_approved'] is False and d['download_enabled'] is False,'unexpected authorization')
        rows=d['wheel_references'] if 'wheel_references' in d else [dict(name=k,**w) for k,w in d['wheel_records'].items()]
        profiles.append({'id':pid,'repo_id':repo,'python':ver,'source_manifest':path,'source_manifest_sha256':sha(path),'wheels':rows})
    e=read(EVIDENCE); native={}
    for row in e['python_installer_references']:
        ver=row['version']; must(ver not in native,'duplicate native version')
        native[ver]=[
          {'filename':row['publisher_url'].rsplit('/',1)[-1],'bytes':row['publisher_bytes'],'sha256':row['publisher_sha256'],'kind':'python_installer'},
          {'filename':row['sigstore_url'].rsplit('/',1)[-1],'bytes':row['sigstore_bytes'],'sha256':row['sigstore_sha256'],'kind':'sigstore_bundle'}]
    return {'schema_version':1,'kind':'RESEARCH_ONLY_SHARED_RUNTIME_REFERENCE','round':'R214','base_main_sha':BASE,'evidence':EVIDENCE,'evidence_sha256':sha(EVIDENCE),'layout':'flat explicit filenames; no automatic file movement','native_reference_note':'Python 3.11.9 is a reference patch for two earlier CPython 3.11 profiles; old maintenance binaries for archival comparison, not current security recommendations. Sigstore digest claims are not authenticated signatures. Native Windows DLL/VC runtime, package installation and owner environment are unverified.',
            'scope_note':'Wheel references only, not model weights, separately pinned code, SeisLM publisher wheel, OpenThai publisher code, optional training, complete offline build, or owner physical allocation. Do not merge installed environments.',
            **aggregate(profiles,native),'download_enabled':False,'download_approved':False,'approval_ready':False,'model_execution_authorized':False,'physical_delete_authorized':False,'owner_local_hash_verified':False,'offline_restore_verified':False,'complete_dependency_inclusive_bytes':None,'actual_owner_incremental_bytes':None,'physical_savings_bytes':None,'peak_staging_bytes':None,'minimum_free_bytes':200000000000}

def checked():
    m=read(MANIFEST);must(m==build(),'registry differs from source references')
    return m

def inspect(m,root,profile=None):
    for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized'):
        must(m[k] is False,'unexpected authorization')
    p=m['profiles']
    must(profile is None or profile in p,'unknown profile')
    selected=set(p) if profile is None else {profile}
    rows=[x for x in m['objects'] if selected.intersection(x['profiles'])]
    scope={'id':'r214-runtime-'+(profile or 'all'),'repo_id':'R214/runtime-pool','revision':m['base_main_sha'],'files':[dict(path=x['path'],bytes=x['bytes'],sha256=x['sha256']) for x in rows],'file_count':len(rows),'bytes':sum(x['bytes'] for x in rows)}
    result=verify_scope(scope,root,m['minimum_free_bytes'])
    status={x['path']:x['status'] for x in result['files']}
    out={}
    for n in sorted(selected):
        own=[x for x in rows if n in x['profiles']]
        matched=[x for x in own if status[x['path']]=='MATCH']
        out[n]={'repo_id':p[n]['repo_id'],'matching_files':len(matched),'required_reference_files':len(own),'matching_reference_bytes':sum(x['bytes'] for x in matched),'all_reference_file_identities_match':len(own)==len(matched)}
    result.update(profiles=out,missing_reference_bytes=sum(x['bytes'] for x in rows if status[x['path']]=='MISSING'),unverified_reference_bytes=sum(x['bytes'] for x in rows if status[x['path']]!='MATCH'),physical_savings_bytes=None,actual_owner_incremental_bytes=None,peak_staging_bytes=None,installation_or_restore_tested=False,owner_identity_or_capacity_verified=False,minimum_free_floor_met_on_this_volume_only=result['volume_free_bytes_observed']>=m['minimum_free_bytes'])
    result.pop('wheel_metadata_complete',None)
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--build',action='store_true',help='Print reconstructed reference JSON only')
    g.add_argument('--check',action='store_true',help='Check committed reference against source manifests')
    g.add_argument('--root',type=Path,help='Explicit existing flat file directory; read only')
    ap.add_argument('--profile',choices=[x[0] for x in SOURCES])
    a=ap.parse_args()
    try:
        if a.build:
            must(a.profile is None,'profile only valid with --root')
            print(json.dumps(build(),ensure_ascii=False,indent=2));return 0
        m=checked()
        if a.check:
            must(a.profile is None,'profile only valid with --root')
            print(json.dumps(m['summary'],indent=2));return 0
        r=inspect(m,a.root,a.profile)
        print(json.dumps(r,ensure_ascii=False,indent=2))
        return 0 if r['file_identity_pass'] else 2
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({'error':str(e),'file_identity_pass':False,'download_approved':False}));return 2
if __name__=='__main__':sys.exit(main())
