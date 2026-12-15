"""Offline regressions for R239's fixed publisher references and frozen joins."""
from copy import deepcopy
import unittest

from scripts import verify_r239_nanbeige_source as verifier


class R239Source(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = verifier.read_json(verifier.ROOT, verifier.MANIFEST)
        cls.evidence = verifier.read_json(verifier.ROOT, cls.manifest["publisher_evidence_path"])
        cls.ledger = {"models": [cls.evidence["historical_receipt_snapshot"]["record"]]}

    def setUp(self):
        self.m = deepcopy(self.manifest)
        self.l = deepcopy(self.ledger)

    def reject(self):
        with self.assertRaises(ValueError):
            verifier.verify_manifest(self.m, self.l, self.evidence)

    def test_frozen_source_and_partial_receipt_match(self):
        result = verifier.verify_manifest(self.m, self.l, self.evidence)
        self.assertEqual((result["publisher_files"], result["historical_receipt_files"]), (19, 18))
        self.assertEqual(result["matching_receipt_sha256"], 7)
        self.assertFalse(result["entire_receipt_file_set_proven"])

    def test_duplicate_source_file_rejected(self):
        self.m["files"].append(deepcopy(self.m["files"][0]))
        self.m["publisher_file_count"] += 1
        self.reject()

    def test_missing_zero_byte_file_rejected_despite_equal_bytes(self):
        self.m["files"] = [r for r in self.m["files"] if r["path"] != ".conversion_complete"]
        self.assertEqual(sum(r["size"] for r in self.m["files"]), self.m["publisher_reference_bytes"])
        self.reject()

    def test_wrong_byte_aggregate_rejected(self):
        self.m["publisher_reference_bytes"] += 1
        self.reject()

    def test_weight_hash_drift_cannot_remain_unchanged(self):
        row = next(r for r in self.m["files"] if r["role"] == "weight")
        row["publisher_sha256"] = "0" * 64
        self.reject()

    def test_ordinary_git_identity_drift_must_be_in_change_set(self):
        next(r for r in self.m["files"] if r["path"] == "README.md")["publisher_git_blob_oid"] = "0" * 40
        self.reject()

    def test_metadata_read_hash_does_not_create_publisher_change(self):
        next(r for r in self.m["files"] if r["path"] == ".gitattributes")["metadata_read_sha256"] = "f" * 64
        verifier.verify_manifest(self.m, self.l, self.evidence)

    def test_reference_delta_rejected(self):
        self.m["comparison"]["reference_bytes_delta"] += 1
        self.reject()

    def test_approval_and_completion_flags_cannot_become_true(self):
        for field in ("download_approved", "approval_ready", "complete_manifest", "offline_restore_verified",
                      "owner_hdd_verified", "model_weight_payload_fetched"):
            with self.subTest(field=field):
                self.m = deepcopy(self.manifest)
                self.m[field] = True
                self.reject()

    def test_receipt_source_revision_mismatch_rejected(self):
        self.m["historical_receipt_reconciliation"]["receipt_revision"] = "0" * 40
        self.reject()

    def test_receipt_file_count_cannot_be_rewritten_as_publisher_count(self):
        self.m["historical_receipt_reconciliation"]["reported_files"] = 19
        self.reject()

    def test_file_count_gap_cannot_be_declared_fully_verified(self):
        self.m["historical_receipt_reconciliation"]["entire_receipt_file_set_proven"] = True
        self.reject()

    def test_zero_byte_explanation_cannot_resolve_unobserved_receipt_paths(self):
        self.m["historical_receipt_reconciliation"]["file_count_discrepancy"]["resolved"] = True
        self.reject()

    def test_subset_sha_match_cannot_become_owner_rehash(self):
        self.m["historical_receipt_reconciliation"]["owner_local_rehash"] = True
        self.reject()

    def test_stored_element_count_cannot_close_dependency_census(self):
        self.m["parameter_evidence"]["complete_learned_dependency_total_verified"] = True
        self.reject()

    def test_inflated_receipt_hash_coverage_rejected(self):
        self.m["historical_receipt_reconciliation"]["matching_lfs_sha256_count"] = 19
        self.reject()

    def test_manifest_must_match_frozen_publisher_tree(self):
        evidence = deepcopy(self.evidence)
        evidence["tree_current"] = [r for r in evidence["tree_current"] if r.get("path") != ".conversion_complete"]
        with self.assertRaises(ValueError):
            verifier.verify_manifest(self.m, self.l, evidence)


class R239Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = verifier.read_json(verifier.ROOT, verifier.MANIFEST)
        cls.before, cls.after = verifier.load_snapshots(verifier.ROOT, cls.manifest)

    def setUp(self):
        self.changed = deepcopy(self.after)

    def row(self, role, repo=verifier.REPO_ID):
        return next(r for r in self.changed[role][verifier.ROW_FIELDS[role]] if r["repo_id"] == repo)

    def reject(self):
        with self.assertRaises(ValueError):
            verifier.verify_integration(self.manifest, self.before, self.changed)

    def test_fixed_r239_snapshots_and_current_integrity(self):
        result = verifier.checked()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual((result["integration"]["tracked"], result["integration"]["active"]), (318, 245))
        self.assertEqual(result["integration"]["unknown_trained_total_active"], 46)

    def test_unrelated_asset_mutation_rejected(self):
        row = next(r for r in self.changed["catalog"]["items"]
                   if r["repo_id"] not in (verifier.REPO_ID, verifier.TIMESFM))
        row["reason_selected"] = "unrelated edit"
        self.reject()

    def test_owner_selection_change_rejected(self):
        self.row("catalog")["portfolio_decision"] = "select"
        self.reject()

    def test_missing_active_sidecar_row_rejected(self):
        self.changed["queue"]["candidates"].pop()
        self.reject()

    def test_budget_mutation_rejected(self):
        self.changed["catalog"]["budget"]["archive_limit_bytes"] = 9_000_000_000_000
        self.reject()

    def test_timesfm_source_change_is_not_allowed_by_metadata_review(self):
        self.row("catalog", verifier.TIMESFM)["upstream_revision_sha_observed"] = "0" * 40
        self.reject()

    def test_readiness_count_mismatch_rejected(self):
        self.changed["readiness"]["summary"]["blocking_gate_counts"]["SINGLE_IMMUTABLE_SOURCE_FILE_SET"] += 1
        self.reject()

    def test_dependency_gate_cannot_be_removed_with_source_metadata(self):
        self.row("readiness")["blocking_gates"].remove("COMPLETE_TRAINED_TOTAL_PARAMETERS")
        summary = self.changed["readiness"]["summary"]
        summary["blocking_gate_counts"]["COMPLETE_TRAINED_TOTAL_PARAMETERS"] -= 1
        self.reject()

    def test_public_listing_does_not_authorize_owner_rights(self):
        self.row("access")["owner_license_rights_verified"] = True
        self.reject()


if __name__ == "__main__":
    unittest.main()
