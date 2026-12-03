"""R203 metadata-only regression; no model loading."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def ids(rows): return {(x["asset_kind"],x["repo_id"]) for x in rows}
def test_v107_provenance():
    old=read("catalog/effective-portfolio-2026-12-04-v106.json"); new=read("catalog/effective-portfolio-2026-12-04-v107.json")
    assert new["items"][:302]==old["items"]
    assert len(ids(new["items"]))==len(new["items"])==303
    active=[x for x in new["items"] if x["portfolio_decision"] in ("select","conditional")]
    cond=[x for x in active if x["portfolio_decision"]=="conditional"]
    assert len(active)==247 and len(cond)==191
    for path,field in [("queues/proposed-v107-2026-12-04.json","candidates"),("catalog/preparation/2026-12-04-insurance-bundles-v107.json","items"),("catalog/readiness/v107-2026-12-04-r203-all247-gates.json","records")]:
        rows=read(path)[field]
        assert len(rows)==247 and ids(rows)==ids(active)
        assert all(not x["download_approved"] for x in rows)
    assert ids(read("catalog/access/2026-12-04-v107-conditional-hub-gates.json")["entries"])==ids(cond)
    assert all(not x["ready_to_acquire"] for x in read("catalog/readiness/v107-2026-12-04-r203-all247-gates.json")["records"])
    assert new["budget"]["new_active_reservation_cap_bytes"]==old["budget"]["new_active_reservation_cap_bytes"]
    assert new["budget"]["v107_new_reservation_cap_change_bytes"]==0
    item=new["items"][-1]
    assert item["repo_id"]=="facebook/watermark-anything" and item["research_only_nonexecutable"] and item["selected_file_bytes"] is None
    assert not item["download_approved"] and not item["can_enter_approved_queue"]
    assert not read("manifests/drafts/r203-2026-12-04-wam-provenance-partial.candidate.json")["download_enabled"]
