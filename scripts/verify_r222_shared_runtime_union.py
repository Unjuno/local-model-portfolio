#!/usr/bin/env python3
"""R223 Python-only source-bound, read-only verification of the R222 runtime union.

No Node, network, package installation, extraction, model import, movement or deletion.
Only explicitly supplied stable trusted archive directories are inspected.
A matching file is not approval, an installed environment, or offline restore.
"""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
import shared_runtime_pool as legacy

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "manifests/drafts/r222-2026-12-07-shared-runtime-union.candidate.json"
MANIFEST_SHA256 = "dbc92d67cd416d7d032e2a6738ff66bfd982e139a90f2d920214962a7e7548e3"

def must(ok, message):
    if not ok:
        raise ValueError(message)

def read(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def git_blob(data):
    return hashlib.sha1(("blob %d\0" % len(data)).encode("ascii")+data).hexdigest()

def frozen_sources(m):
    out = {}
    for key, source in m["sources"].items():
        legacy.parts(source["path"])
        data=(ROOT/source["path"]).read_bytes()
        must(git_blob(data)==source["git_blob_sha1"],"changed frozen source "+key)
        out[key]=json.loads(data)
        if key!="cat":
            must(out[key]["download_approved"] is False and out[key]["download_enabled"] is False,
                 "source authorizes acquisition")
    return out

def identity_union(m,d):
    """Independently reconstruct all file and profile identities, including native scope."""
    base=d["base"]
    old={x["sha256"]:x for x in base["objects"]}
    must(len(old)==len(base["objects"]),"duplicate base object")
    profiles={}
    objects={}
    filenames={}
    refs=[]
    def insert(row,pid,kind):
        name=row.get("filename",row.get("path"))
        digest=row["sha256"]; size=row["bytes"]
        must(len(legacy.parts(name))==1 and legacy.re.fullmatch(r"[a-f0-9]{64}",digest) is not None,
             "invalid flat filename or digest")
        must(type(size) is int and size>0,"invalid byte count")
        ident=(name,digest,size,kind); key=name.casefold()
        must(key not in filenames or filenames[key]==ident,"filename collision")
        filenames[key]=ident
        if digest not in objects:
            objects[digest]={"path":name,"bytes":size,"sha256":digest,"kind":kind,"profiles":[]}
        x=objects[digest]
        must((x["path"],x["bytes"],x["kind"])==(name,size,kind),"hash alias or size/type conflict")
        must(pid not in x["profiles"],"duplicate object in profile")
        x["profiles"].append(pid)
        return digest
    def add(pid,repo,python,platform,wheels,native,source):
        must(pid not in profiles,"duplicate profile")
        if isinstance(wheels,dict):
            wheels=[dict(w,name=k) for k,w in wheels.items()]
        packages={}
        wh=[]; nh=[]
        for row in wheels:
            n=legacy.norm(row["name"])
            must(n not in packages and row["filename"].endswith(".whl") and legacy.norm(row["filename"].split("-")[0])==n,
                 "duplicate/invalid project")
            h=insert(row,pid,"wheel")
            wh.append(h)
            packages[n]={"version":row["version"],"sha256":h,"filename":row["filename"]}
            if source!="base" and h not in old:
                refs.append(row["bytes"])
        for row in native:
            nh.append(insert(row,pid,row["kind"]))
        must(wh or nh,"empty profile")
        profiles[pid]={"repo_id":repo,"python":python,"platform":platform,
                       "source_manifest":m["sources"][source]["path"],
                       "source_manifest_git_blob_sha1":m["sources"][source]["git_blob_sha1"],
                       "wheel_sha256":sorted(wh),"native_sha256":sorted(nh),
                       "wheel_count":len(wh),"wheel_bytes":sum(objects[h]["bytes"] for h in wh),
                       "packages":packages,"environment_merge_verified":False,"owner_hash_verified":False}
    for pid,p in base["profiles"].items():
        rows={n:dict(w,bytes=old[w["sha256"]]["bytes"]) for n,w in p["packages"].items()}
        add(pid,p["repo_id"],p["python"],"Windows x64",rows,[old[h] for h in p["native_sha256"]],"base")
    for pid,key in [("horizon","horizon"),("nandi450","nandi"),("dbs","dbs"),("ctsm","ctsm"),("transcoda","transcoda")]:
        a=d[key]
        repo="FrontiersMind/NandiBERT-450M" if key=="nandi" else a["repo_id"]
        if key=="nandi":
            must(repo in {x["repo_id"] for x in a["models"]},"missing Nandi450 source")
        rows=a.get("wheel_records",a.get("wheel_references",a.get("wheels")))
        add(pid,repo,"3.11.9","Windows x64",rows,[],key)
    p=d["pulse"]
    must(p["runtime"]["platform"].startswith("Linux x86_64"),"PULSE platform changed")
    add("pulse",p["repo_id"],p["runtime"]["python"],"Linux x86_64",p["runtime"]["wheel_records"],[],"pulse")
    for s in d["specialists"]["scopes"]:
        if s.get("runtime"):
            add(s["id"],s["repo_id"],s["runtime"]["reference_target"]["python_full_version"],"Windows x64",s["runtime"]["wheel_records"],[],"specialists")
        else:
            must(s["id"]=="gigaedge-enhance","unexpected native profile")
            x=s["sdk_reference"]; y=x["checksum_list"]
            add(s["id"],s["repo_id"],None,"Windows x64 native SDK",[],
                [dict(path=x["filename"],bytes=x["bytes"],sha256=x["sha256"],kind="native_sdk"),
                 dict(path=y["filename"],bytes=y["bytes"],sha256=y["sha256"],kind="checksum_list")],"specialists")
    must(set(profiles)==set(m["profiles"]),"profile set changed")
    for pid,p in profiles.items():
        actual={k:v for k,v in m["profiles"][pid].items() if k!="source_scope"}
        must(actual==p,"profile differs from source "+pid)
    actual=sorted(m["objects"],key=lambda x:x["path"].casefold())
    calculated=sorted(objects.values(),key=lambda x:x["path"].casefold())
    for o in calculated:
        o["profiles"].sort()
    must(actual==calculated,"object/reverse references differ from sources")
    must(all(h in objects and all(objects[h][k]==o[k] for k in ("path","bytes","kind")) for h,o in old.items()),"lost R214 object")
    active={x["repo_id"] for x in d["cat"]["items"] if x["portfolio_decision"] in {"select","conditional"}}
    must(all(p["repo_id"] in active for p in profiles.values()) and len({p["repo_id"] for p in profiles.values()})==len(profiles),"inactive or duplicate historical profile")
    must("FrontiersMind/NandiBERT-150M" not in active,"historical owner exclusion changed")
    pairs=[]
    for a,b in itertools.combinations(sorted(profiles),2):
        x,y=profiles[a],profiles[b]
        different=sorted(n for n in x["packages"].keys() & y["packages"].keys() if x["packages"][n]["sha256"]!=y["packages"][n]["sha256"])
        pairs.append(dict(a=a,b=b,different_platform=x["platform"]!=y["platform"],different_python=x["python"]!=y["python"],different_package_payloads=different,environment_merge_verified=False))
    must(m["pairwise_compatibility"]==pairs,"environment compatibility drift")
    wheel=[o for o in calculated if o["kind"]=="wheel"]
    native=[o for o in calculated if o["kind"]!="wheel"]
    sz=lambda a:sum(o["bytes"] for o in a)
    lw=sum(p["wheel_bytes"] for p in profiles.values())
    ln=sum(objects[h]["bytes"] for p in profiles.values() for h in p["native_sha256"])
    new=[o for o in calculated if o["sha256"] not in old]
    summary=dict(profile_count=len(profiles),wheel_profile_count=sum(bool(p["wheel_count"]) for p in profiles.values()),
        native_only_profile_count=sum(not p["wheel_count"] for p in profiles.values()),
        logical_wheel_references=sum(p["wheel_count"] for p in profiles.values()),unique_wheel_files=len(wheel),
        logical_wheel_bytes=lw,unique_wheel_bytes=sz(wheel),repeated_wheel_reference_bytes=lw-sz(wheel),
        logical_native_reference_bytes=ln,unique_native_reference_bytes=sz(native),unique_native_reference_files=len(native),
        logical_total_reference_bytes=lw+ln,total_unique_reference_bytes=sz(calculated),
        repeated_total_reference_bytes=lw+ln-sz(calculated),new_unique_objects_vs_r214=len(new),
        new_unique_reference_bytes_vs_r214=sz(new),
        additional_repeated_wheel_reference_bytes_vs_r214=lw-sz(wheel)-base["summary"]["repeated_wheel_reference_bytes"])
    must(summary==m["summary"],"summary drift")
    new_wheels=sz([o for o in new if o["kind"]=="wheel"])
    return dict(summary=summary,separate_later_unmatched_wheel_reference_bytes=sum(refs),
                unique_later_unmatched_wheel_reference_bytes=new_wheels,
                additional_cross_profile_reference_reuse_bytes=sum(refs)-new_wheels)

def current_guard(m,c,view,prep,queue,ready,status,estimate,limits,approved):
    """Check current, not only frozen R222, selection and acquisition authority."""
    key=lambda x:(x["asset_kind"],x["repo_id"])
    active={key(x) for x in view["items"] if x["portfolio_decision"] in {"select","conditional"}}
    must(c["revision_id"]==view["revision_id"] and c["expected"]["active"]==len(active),"current selection mismatch")
    must(c["latest_r222_shared_runtime_union"]["manifest"]==MANIFEST,"current pool pointer changed")
    must(c["latest_r222_shared_runtime_union"]["summary"]==m["summary"],"current pool totals changed")
    must(status["source_ledger"]==c["latest_active_readiness_audit"]["summary_path"] and
         status["catalog_revision"]==estimate["portfolio_revision"]==c["revision_id"] and
         status["active_assets"]==estimate["active_assets"]==len(active),"current readiness/capacity pointer stale")
    must(limits["minimum_free_bytes"]==m["minimum_free_bytes"] and limits["archive_target_bytes"]==m["archive_limit_bytes"],"capacity policy changed")
    must(approved["entries"]==[] and not queue["approved"] and not queue["download_enabled"] and not prep["download_enabled"],"approval state changed; separate review required")
    for doc,k in [(prep,"items"),(queue,"candidates"),(ready,"records")]:
        rows={key(x):x for x in doc[k]}
        must(len(rows)==len(doc[k]) and set(rows)==active,"canonical sidecar join changed")
        for pid,p in m["profiles"].items():
            id=("model",p["repo_id"])
            must(id in active and p["repo_id"] not in queue["user_removed_repo_ids"],"current profile no longer selected")
            x=rows[id]; ref=x["r222_shared_runtime_union"]
            must(ref["manifest"]==MANIFEST and ref["profile_id"]==pid and ref["reference_only"] is True and
                 ref["owner_local_hash_verified"] is False and ref["offline_restore_verified"] is False and
                 x["download_approved"] is False and not x.get("ready_to_acquire",False),"profile gate/reference changed")

def checked():
    data=(ROOT/MANIFEST).read_bytes()
    must(hashlib.sha256(data).hexdigest()==MANIFEST_SHA256,"R222 manifest bytes changed")
    m=json.loads(data)
    for k in ("download_enabled","download_approved","approval_ready","model_execution_authorized","physical_delete_authorized","owner_local_hash_verified","offline_restore_verified"):
        must(m[k] is False,"unexpected manifest authority")
    for k in ("complete_dependency_inclusive_bytes","actual_owner_incremental_bytes","physical_savings_bytes","peak_staging_bytes"):
        must(m[k] is None,"unsupported completed capacity")
    d=frozen_sources(m)
    must(d["base"]==legacy.checked(),"R214 independent reconstruction failed")
    audit=identity_union(m,d)
    c=read("catalog/CURRENT.json")
    current_guard(m,c,read(c["materialized_catalog_path"]),read(c["insurance_preparation_worklist_path"]),
        read(c["priority_worklist_path"]),read(c["latest_active_readiness_audit"]["summary_path"]),
        read("catalog/readiness/CURRENT.json"),read("catalog/estimates/CURRENT.json"),read("policies/limits.json"),read("queues/approved.json"))
    return m,audit

def inspect_roots(m,roots,profile=None):
    """Check each explicit directory; union exact matches, never sum volume free bytes."""
    must(bool(roots),"no explicit roots")
    results=[legacy.inspect(m,r,profile) for r in roots]
    paths=[x["path"] for x in results[0]["files"]]
    must(all([x["path"] for x in q["files"]]==paths for q in results),"inconsistent root scope")
    files=[]
    for i,path in enumerate(paths):
        rows=[q["files"][i] for q in results]
        good=[j for j,x in enumerate(rows) if x["status"]=="MATCH"]
        size=rows[0]["expected_bytes"]
        must(all(x["expected_bytes"]==size for x in rows),"inconsistent file sizes")
        state="MATCH" if good else "MISSING" if all(x["status"]=="MISSING" for x in rows) else "UNVERIFIED"
        files.append(dict(path=path,expected_bytes=size,status=state,matching_root_indices=good,
                          root_statuses=[x["status"] for x in rows]))
    by={x["path"]:x for x in files}
    profiles={}
    for pid,p in results[0]["profiles"].items():
        own=[x for x in m["objects"] if pid in x["profiles"]]
        matched=[x for x in own if by[x["path"]]["status"]=="MATCH"]
        profiles[pid]=dict(repo_id=p["repo_id"],matching_files=len(matched),required_reference_files=len(own),
                           matching_reference_bytes=sum(x["bytes"] for x in matched),all_reference_file_identities_match=len(own)==len(matched))
    def sum_state(fn):
        return sum(x["expected_bytes"] for x in files if fn(x))
    return dict(scope_id="r223-runtime-"+(profile or "all"),repo_id="R222/runtime-pool",revision=m["base_main_sha"],
        file_count=len(files),matched_file_count=sum(x["status"]=="MATCH" for x in files),scope_bytes=sum_state(lambda x:True),
        matched_bytes=sum_state(lambda x:x["status"]=="MATCH"),missing_reference_bytes=sum_state(lambda x:x["status"]=="MISSING"),
        unverified_reference_bytes=sum_state(lambda x:x["status"]!="MATCH"),file_identity_pass=all(x["status"]=="MATCH" for x in files),
        profiles=profiles,files=files,
        root_observations=[dict(root_index=i,volume_free_bytes_observed=q["volume_free_bytes_observed"],
            minimum_free_floor_met_on_this_volume_only=q["minimum_free_floor_met_on_this_volume_only"]) for i,q in enumerate(results)],
        minimum_free_bytes_policy=m["minimum_free_bytes"],manifest_source_check_pass=True,current_selection_check_pass=True,
        owner_identity_or_capacity_verified=False,installation_or_restore_tested=False,offline_restore_verified=False,
        download_approved=False,model_execution_authorized=False,physical_delete_authorized=False,actual_owner_incremental_bytes=None,
        physical_savings_bytes=None,peak_staging_bytes=None,notes="Exact references only; no search, move, install, deletion, capacity sum or approval. Root indices follow input order.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--check",action="store_true",help="Metadata/source/current-selection check only")
    g.add_argument("--root",action="append",type=Path,help="Explicit existing flat archive directory; repeat for multiple roots")
    p.add_argument("--profile")
    a=p.parse_args()
    try:
        m,audit=checked()
        if a.check:
            must(a.profile is None,"profile requires --root")
            result=dict(audit,manifest_source_check_pass=True,current_selection_check_pass=True,download_approved=False,offline_restore_verified=False)
            print(json.dumps(result,ensure_ascii=False,indent=2));return 0
        result=inspect_roots(m,a.root,a.profile)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0 if result["file_identity_pass"] else 2
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(json.dumps(dict(file_identity_pass=False,download_approved=False,error=type(e).__name__,reason=str(e))))
        return 2

if __name__=="__main__":
    sys.exit(main())
