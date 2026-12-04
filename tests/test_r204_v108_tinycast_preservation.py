import json
from pathlib import Path
def check(read):
    c=read("catalog/CURRENT.json")
    assert c["revision_id"]=="v108-20261204"
    p=read(c["materialized_catalog_path"])
    old=read("catalog/effective-portfolio-2026-12-04-v107.json")
    a={x["repo_id"]:x for x in p["items"]}; b={x["repo_id"]:x for x in old["items"]}
    assert a.keys()==b.keys() and len(p["items"])==303
    assert all(a[k]==b[k] for k in a if k!="raws-labs/tinycast")
    x=a["raws-labs/tinycast"]
    assert x["portfolio_decision"]==b["raws-labs/tinycast"]["portfolio_decision"]=="conditional"
    assert x["historical_acquisition_reported_verified"] and not x["owner_live_hash_reverified"] and x["no_retransfer_until_owner_hash_check"]
    assert x["selected_file_bytes"] is None and not x["download_approved"]
    m=read("manifests/drafts/r204-2026-12-04-tinycast-restore-reference.candidate.json")
    y=next(z for z in read("catalog/execution/2026-11-19-acquisition-ledger.json")["models"] if z["repo_id"]=="raws-labs/tinycast")
    assert y["revision_sha"]==m["source_model"]["revision"] and y["status"]=="VERIFIED"
    assert y["files_verified"]==len(m["source_model"]["source_files"])==6
    assert y["source_bytes"]==sum(z["bytes"] for z in m["source_model"]["source_files"])==720964
    for h in y["weight_files_sha256"]:
        assert any(z["path"]==h["path"] and z["publisher_lfs_sha256"]==h["sha256"] for z in m["source_model"]["source_files"])
    w=m["wheel_references"]
    assert len(w)==len({z["name"] for z in w})==37
    assert all(z["bytes"]>0 and len(z["sha256"])==64 and all(h in "0123456789abcdef" for h in z["sha256"]) for z in w)
    assert sum(z["bytes"] for z in w)==173996904
    assert len(m["runtime_source"]["source_files"])==201
    assert sum(z["bytes"] for z in m["runtime_source"]["source_files"])==2795416
    assert m["total_fixed_reference_bytes"]==720964+2795416+173996904
    assert m["complete_dependency_inclusive_bytes"] is None and m["actual_owner_incremental_bytes"] is None
    assert not m["download_enabled"] and not m["download_approved"] and not m["offline_restore_verified"]
    assert p["budget"]["new_active_reservation_cap_bytes"]==old["budget"]["new_active_reservation_cap_bytes"]
    assert read("queues/approved.json")["entries"]==[]
    for path,k in [("catalog/readiness/CURRENT.json","catalog_revision"),("catalog/estimates/CURRENT.json","portfolio_revision")]:
        s=read(path)
        assert s[k]==c["revision_id"] and s["tracked_assets"]==303 and s["active_assets"]==247
    rr=read(c["latest_active_readiness_audit"]["summary_path"])
    assert len(rr["records"])==247 and all(not z["ready_to_acquire"] and not z["download_approved"] for z in rr["records"])
def test_r204():
    root=Path(__file__).resolve().parents[1]
    check(lambda p:json.loads((root/p).read_text(encoding="utf-8")))
