"""R199 immutable research addition: static checks only; no model execution."""
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def key(x): return x["asset_kind"],x["repo_id"]
class R199SignLanguage(unittest.TestCase):
    def test_addition(self):
        old=load("catalog/effective-portfolio-2026-11-28-v102.json"); new=load("catalog/effective-portfolio-2026-12-04-v103.json"); o=load("catalog/revisions/v103-2026-12-04.json")
        self.assertEqual(old["items"],new["items"][:-1])
        self.assertEqual(new["items"][-1:],o["additions"])
        self.assertEqual(len({key(x) for x in new["items"]}),298)
        self.assertEqual(new["items"][-1]["repo_id"],"CrocoSign/pjm-models")
        self.assertEqual(new["items"][-1]["parameter_gate"]["status"],"UNVERIFIED_BLOCK_FINAL_LOCK")
        self.assertIsNone(new["items"][-1]["selected_file_bytes"])
        self.assertFalse(new["items"][-1]["download_approved"])
    def test_joins_and_stops(self):
        v=load("catalog/effective-portfolio-2026-12-04-v103.json"); active={key(x) for x in v["items"] if x["portfolio_decision"] in ("select","conditional")}
        self.assertEqual(len(active),242)
        for path,field in [("queues/proposed-v103-2026-12-04.json","candidates"),("catalog/preparation/2026-12-04-insurance-bundles-v103.json","items"),("catalog/readiness/v103-2026-12-04-r199-all242-gates.json","records")]:
            rows=load(path)[field]; self.assertEqual({key(x) for x in rows},active); self.assertTrue(all(not x["download_approved"] for x in rows))
        access=load("catalog/access/2026-12-04-v103-conditional-hub-gates.json")["entries"]; self.assertEqual(len(access),186); self.assertTrue(all(not x["download_authorized"] for x in access))
        self.assertTrue(all(not x["ready_to_acquire"] for x in load("catalog/readiness/v103-2026-12-04-r199-all242-gates.json")["records"]))
    def test_source_and_capacity(self):
        m=load("manifests/drafts/r199-2026-12-04-crocosign-unisign-original-partial.candidate.json"); self.assertEqual(m["publisher_selected_source_bytes"],1175634096); self.assertEqual(sum(x["bytes"] for x in m["alternative_runtime_exports_not_selected"]),2351697153)
        self.assertIsNone(m["source_revision_sha"]); self.assertIsNone(m["selected_file_bytes"]); self.assertIsNone(m["complete_dependency_inclusive_bytes"]); self.assertFalse(m["download_enabled"])
        b=load("catalog/effective-portfolio-2026-12-04-v103.json")["budget"]; self.assertEqual(b["archive_limit_bytes"],4000000000000); self.assertEqual(b["minimum_free_bytes"],200000000000); self.assertIsNone(b["final_selected_total_bytes"])
if __name__=="__main__": unittest.main()
