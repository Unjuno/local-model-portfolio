"""R201 frozen structural regression; no download or model execution."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def ids(rows): return {(x["asset_kind"],x["repo_id"]) for x in rows}
def test_v105_research_only():
    old=read("catalog/effective-portfolio-2026-12-04-v104.json"); new=read("catalog/effective-portfolio-2026-12-04-v105.json")
    assert new["items"][:299]==old["items"]
    assert len(ids(new["items"]))==len(new["items"])==301
    active=[x for x in new["items"] if x["portfolio_decision"] in ("select","conditional")]
    conditional=[x for x in active if x["portfolio_decision"]=="conditional"]
    assert len(active)==245 and len(conditional)==189
    for path, field in [("queues/proposed-v105-2026-12-04.json","candidates"),("catalog/preparation/2026-12-04-insurance-bundles-v105.json","items"),("catalog/readiness/v105-2026-12-04-r201-all245-gates.json","records")]:
        rows=read(path)[field]
        assert len(rows)==245 and ids(rows)==ids(active)
        assert all(not x["download_approved"] for x in rows)
    assert ids(read("catalog/access/2026-12-04-v105-conditional-hub-gates.json")["entries"])==ids(conditional)
    assert all(not x["ready_to_acquire"] for x in read("catalog/readiness/v105-2026-12-04-r201-all245-gates.json")["records"])
    assert new["budget"]["new_active_reservation_cap_bytes"]==old["budget"]["new_active_reservation_cap_bytes"]
    assert new["budget"]["v105_new_reservation_cap_change_bytes"]==0
    assert all(x["research_only_nonexecutable"] and not x["download_approved"] and x["selected_file_bytes"] is None for x in new["items"][299:])
    assert read("manifests/drafts/r201-2026-12-04-image-detection-pii-partial.candidate.json")["download_enabled"] is False
