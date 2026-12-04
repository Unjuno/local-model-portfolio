"""Metadata-only checks; no network, model load, installation or download."""
import json, re, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
class TestR204b(unittest.TestCase):
    def setUp(self):
        self.old=read("manifests/drafts/r204-2026-12-04-tinycast-restore-reference.candidate.json")
        self.new=read("manifests/drafts/r204b-2026-12-04-tinycast-wheel-metadata.candidate.json")
        self.audit=self.new["wheel_specific_metadata_audit"]
    def test_wheel_identity_and_edges(self):
        rows={r["name"]:r for r in self.audit["rows"]}
        self.assertEqual(len(rows),37)
        self.assertEqual(self.audit["errors"],[])
        self.assertEqual(sum(len(r["active_requires_dist"]) for r in rows.values()),45)
        for w in self.new["wheel_references"]:
            r=rows[w["name"]]
            self.assertEqual(r["version"],w["version"])
            self.assertEqual(r["url"],w["url"]+".metadata")
            self.assertRegex(r["metadata_sha256"],r"^[a-f0-9]{64}$")
            self.assertEqual(r["errors"],[])
        self.assertEqual(sorted(r["name"] for r in rows.values() if r["requires_python"] is None),["mpmath","pytz"])
    def test_pinned_scope_preserved(self):
        for k in ("wheel_references","runtime_source","model_source_scope","historical_receipt","reference_environment"):
            self.assertEqual(self.old[k],self.new[k])
        self.assertEqual(sum(w["bytes"] for w in self.new["wheel_references"]),173996904)
        self.assertEqual(self.new["total_fixed_reference_bytes"],177513284)
        self.assertEqual(self.new["remaining_candidate_reference_bytes_before_reuse"],176792320)
        self.assertEqual(self.new["alternative_reference"]["reference_byte_difference"],88266063)
    def test_fail_closed(self):
        for k in ("download_enabled","download_approved","model_execution_authorized","owner_live_hash_verified","offline_restore_verified"):
            self.assertFalse(self.new[k])
        for k in ("complete_dependency_inclusive_bytes","actual_owner_incremental_bytes","peak_staging_bytes","peak_inference_ram_bytes"):
            self.assertIsNone(self.new[k])
        self.assertFalse(self.audit["wheel_binary_sha_verified"])
    def test_current_and_decision(self):
        c=read("catalog/CURRENT.json")
        self.assertEqual(c["latest_manifest_draft"],"manifests/drafts/r204b-2026-12-04-tinycast-wheel-metadata.candidate.json")
        self.assertEqual(c["latest_r204b_tinycast_wheel_metadata"]["stage"],2)
        self.assertEqual(c["latest_active_readiness_audit"]["ready_to_approve"],0)
        self.assertEqual(c["latest_active_readiness_audit"]["coverage_active"],247)
        d=read("catalog/decisions/2026-12-04-r204b-atto-170-retention.json")
        self.assertEqual(d["formal_selection_changes"],0)
        self.assertFalse(d["download_approved"])
if __name__=="__main__": unittest.main()
