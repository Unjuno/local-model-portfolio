"""R206 publisher-metadata regression. No network or model loading."""
import json
import unittest
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def size(rows): return sum(x["bytes"] for x in rows)
def ids(rows): return {(x["asset_kind"],x["repo_id"]) for x in rows}
class R206(unittest.TestCase):
    def setUp(self):
        self.c=read("manifests/drafts/r206-2026-12-05-crocosign-dependency-scope.candidate.json")
        self.t=read("manifests/drafts/r206-2026-12-05-transcoda-fixed-source-receipt.candidate.json")
        self.e=read("catalog/research/2026-12-05-r206-crocosign-transcoda-publisher-evidence.json")
    def test_croco_scope_and_unknowns(self):
        self.assertEqual(size(self.c["tokenizer_files"]),4310243)
        self.assertEqual(self.c["model_sdk_tokenizer_reference_bytes"],1176175415+4310243)
        self.assertEqual(size(self.c["training_reference"]["files"]),435242)
        self.assertEqual(self.c["training_reference"]["selection_status"],"REFERENCE_ONLY_RIGHTS_UNRESOLVED")
        self.assertEqual(size(self.c["pose_references"]),138889805)
        self.assertTrue(all(x["sha256"] is None for x in self.c["pose_references"]))
        self.assertEqual(size(self.c["other_family_weight_refs_not_required"]),28710521)
        self.assertFalse(self.c["alternate_onnx"]["selected"])
        self.assertFalse(self.c["mt5_constructor_candidate"]["exact_training_lineage_verified"])
    def test_transcoda_receipt_and_scope(self):
        self.assertEqual(len(self.t["model_files"]),6)
        self.assertEqual(size(self.t["model_files"]),216418664)
        self.assertEqual(self.t["model_plus_code_reference_bytes"],225875589)
        self.assertEqual(self.t["additional_reference_bytes"],47912)
        h=self.t["historical_receipt"]
        self.assertFalse(h["model_retransfer_requested"])
        self.assertTrue(h["owner_live_reverification_required"])
        self.assertEqual(h["revision_sha"],self.t["model_revision"])
        self.assertEqual(h["source_bytes"],size(self.t["model_files"]))
        self.assertEqual(h["weight_files_sha256"][0]["sha256"],next(x["publisher_lfs_sha256"] for x in self.t["model_files"] if x["path"].endswith(".ckpt")))
    def test_metadata_identity(self):
        for x in self.e["croco"]["training_source_files"]+self.e["croco"]["tokenizer_files"]+self.e["transcoda"]["files"]:
            self.assertRegex(x["git_blob_sha"],r"^[0-9a-f]{40}$")
            self.assertRegex(x.get("text_sha256") or x.get("publisher_lfs_sha256"),r"^[0-9a-f]{64}$")
    def test_stop_and_join(self):
        old=read("catalog/readiness/v108-2026-12-04-r205-all247-gates.json")["records"]
        ledger=read("catalog/readiness/v108-2026-12-05-r206-all247-gates.json")
        new=ledger["records"]
        self.assertEqual(ledger["summary"]["first_blocker_counts"],dict(Counter(x["first_blocker"] for x in new)))
        self.assertEqual(ledger["summary"]["blocking_gate_counts"],dict(Counter(g for x in new for g in x["blocking_gates"])))
        p=read("catalog/preparation/2026-12-05-insurance-bundles-v108-r206.json")["items"]
        q=read("queues/proposed-v108-2026-12-05-r206.json")["candidates"]
        self.assertEqual(len(new),247)
        self.assertEqual(ids(old),ids(new))
        self.assertEqual(ids(new),ids(p))
        self.assertEqual(ids(new),ids(q))
        for a,b in zip(old,new):
            self.assertEqual(a["blocking_gates"],b["blocking_gates"])
            if a["repo_id"] not in ("CrocoSign/pjm-models","btrkeks/transcoda-v2.1"): self.assertEqual(a,b)
        self.assertTrue(all(not x["ready_to_acquire"] and not x["download_approved"] for x in new))
        self.assertTrue(all(x["not_authorized"] and not x["download_approved"] and x.get("can_enter_approved_queue") is not True for x in q))
        for m in (self.c,self.t):
            self.assertFalse(m["download_enabled"])
            self.assertFalse(m["download_approved"])
            self.assertFalse(m["model_execution_authorized"])
            self.assertIsNone(m["actual_owner_incremental_bytes"])
            self.assertIsNone(m["complete_dependency_inclusive_bytes"])
if __name__=="__main__": unittest.main(verbosity=2)
