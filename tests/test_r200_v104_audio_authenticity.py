"""R200 immutable metadata regression; no model execution."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))
def key(row):
    return row["asset_kind"], row["repo_id"]
class R200AudioAuthenticity(unittest.TestCase):
    def test_append_only(self):
        old=load("catalog/effective-portfolio-2026-12-04-v103.json")
        new=load("catalog/effective-portfolio-2026-12-04-v104.json")
        self.assertEqual(new["items"][:-1], old["items"])
        self.assertEqual(new["items"][-1:],load("catalog/revisions/v104-2026-12-04.json")["additions"])
        self.assertEqual(len({key(x) for x in new["items"]}),299)
        self.assertEqual(new["items"][-1]["repo_id"],"AustinXiao/VeriSpoof-Plus")
        self.assertEqual(new["items"][-2]["repo_id"],"CrocoSign/pjm-models")
    def test_joins_and_no_approval(self):
        items=load("catalog/effective-portfolio-2026-12-04-v104.json")["items"]
        active={key(x) for x in items if x["portfolio_decision"] in ("select","conditional")}
        self.assertEqual(len(active),243)
        for path,field in [("queues/proposed-v104-2026-12-04.json","candidates"),("catalog/preparation/2026-12-04-insurance-bundles-v104.json","items"),("catalog/readiness/v104-2026-12-04-r200-all243-gates.json","records")]:
            rows=load(path)[field]
            self.assertEqual({key(x) for x in rows},active)
            self.assertTrue(all(not x["download_approved"] for x in rows))
        rows=load("catalog/access/2026-12-04-v104-conditional-hub-gates.json")["entries"]
        self.assertEqual({key(x) for x in rows},{key(x) for x in items if x["portfolio_decision"]=="conditional"})
        self.assertTrue(all(not x["download_authorized"] for x in rows))
        self.assertTrue(all(not x["ready_to_acquire"] for x in load("catalog/readiness/v104-2026-12-04-r200-all243-gates.json")["records"]))
    def test_partial_scope_and_budget(self):
        manifest=load("manifests/drafts/r200-2026-12-04-verispoof-partial-source.candidate.json")
        self.assertFalse(manifest["complete_recursive_tree_verified"])
        self.assertFalse(manifest["download_enabled"])
        self.assertIsNone(manifest["selected_bytes"])
        self.assertIsNone(manifest["actual_owner_incremental_bytes"])
        self.assertEqual(len(manifest["files"]),2)
        budget=load("catalog/effective-portfolio-2026-12-04-v104.json")["budget"]
        self.assertEqual(budget["archive_limit_bytes"],4000000000000)
        self.assertEqual(budget["minimum_free_bytes"],200000000000)
        self.assertIsNone(budget["final_selected_total_bytes"])
if __name__ == "__main__":
    unittest.main()
