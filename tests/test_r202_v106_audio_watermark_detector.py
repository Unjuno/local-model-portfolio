"""R202 immutable structural regression; no model load or download."""
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def ids(rows): return {(x["asset_kind"],x["repo_id"]) for x in rows}
class R202(unittest.TestCase):
 def test_frozen_research_only(self):
  old=read("catalog/effective-portfolio-2026-12-04-v105.json"); new=read("catalog/effective-portfolio-2026-12-04-v106.json")
  self.assertEqual(new["items"][:301],old["items"])
  self.assertEqual(len(ids(new["items"])),302)
  active=[x for x in new["items"] if x["portfolio_decision"] in ("select","conditional")]
  self.assertEqual(len(active),246)
  for path,field in [("queues/proposed-v106-2026-12-04.json","candidates"),("catalog/preparation/2026-12-04-insurance-bundles-v106.json","items"),("catalog/readiness/v106-2026-12-04-r202-all246-gates.json","records")]:
   rows=read(path)[field]; self.assertEqual(ids(rows),ids(active)); self.assertEqual(len(rows),246); self.assertTrue(all(not x["download_approved"] for x in rows))
  self.assertEqual(ids(read("catalog/access/2026-12-04-v106-conditional-hub-gates.json")["entries"]),ids(x for x in active if x["portfolio_decision"]=="conditional"))
  self.assertEqual(new["budget"]["new_active_reservation_cap_bytes"],old["budget"]["new_active_reservation_cap_bytes"])
  self.assertTrue(all(not x["ready_to_acquire"] for x in read("catalog/readiness/v106-2026-12-04-r202-all246-gates.json")["records"]))
  m=read("manifests/drafts/r202-2026-12-04-audioseal-detector-partial.candidate.json"); self.assertFalse(m["download_enabled"]); self.assertFalse(m["fully_pinned"]); self.assertEqual(m["source_models"][0]["publisher_core_pointer_observations"][0]["bytes"],34667641)
  self.assertIsNone(new["items"][-1]["selected_file_bytes"]); self.assertFalse(new["items"][-1]["download_approved"])
