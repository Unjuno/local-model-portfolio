"""Mutations that keep JSON/counts valid must still preserve owner intent."""
import json
from collections import Counter
import tempfile
import unittest
from pathlib import Path

from scripts.audit_owner_selection import audit


class OwnerSelection(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.current = {
            "revision_id": "v113-20261209",
            "materialized_catalog_path": "catalog/portfolio.json",
            "owner_selection_contract_path": "catalog/owner-contract.json",
        }
        self.catalog = {"items": [
            {"asset_kind": "model", "repo_id": "publisher/required", "portfolio_decision": "conditional"},
            {"asset_kind": "model", "repo_id": "publisher/excluded", "portfolio_decision": "excluded"},
            {"asset_kind": "model", "repo_id": "publisher/parent", "portfolio_decision": "select",
             "preservation_profiles": [{"profile_id": "majorana-1", "repo_id": "publisher/Majorana-1",
                                        "independently_trained_state": False}]},
            {"asset_kind": "model", "repo_id": "publisher/dependency", "portfolio_decision": "conditional",
             "portfolio_role": "dependency_only", "standalone_selected": False,
             "required_by": ["publisher/parent"]},
        ]}
        self.contract = {
            "schema_version": 1, "revision_id": "v113-20261209",
            "required_active": [{"asset_kind": "model", "repo_id": "publisher/required",
                                 "allowed_decisions": ["conditional"], "source_decision_paths": ["decision.md"]}],
            "required_excluded": [{"asset_kind": "model", "repo_id": "publisher/excluded", "source_decision_paths": []}],
            "forbidden_active_repo_ids": ["publisher/forbidden"],
            "dependency_only": [{"asset_kind": "model", "repo_id": "publisher/dependency",
                                 "required_by": ["publisher/parent"]}],
            "required_preservation_profiles": [{"asset_kind": "model", "parent_repo_id": "publisher/parent",
                                                "profile_repo_id": "publisher/Majorana-1", "profile_id": "majorana-1"}],
            "source_decision_paths": ["decision.md"],
        }
        (self.root / "decision.md").write_text("Synthetic owner decisions for these regression fixtures.\n")

    def report(self, **kwargs):
        for filename, value in (("catalog/CURRENT.json", self.current),
                                ("catalog/portfolio.json", self.catalog),
                                ("catalog/owner-contract.json", self.contract)):
            path = self.root / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value), encoding="utf-8")
        return audit(self.root, **kwargs)

    def assert_failure(self, label):
        errors = self.report()
        self.assertTrue(any(label in error for error in errors), errors)

    def test_valid_decisions_and_inherited_contract_pass(self):
        self.assertEqual(self.report(), [])
        self.current["revision_id"] = "v114-20261210"
        self.assertEqual(self.report(), [])

    def test_missing_required_addition_fails(self):
        self.catalog["items"].pop(0)
        self.assert_failure("required active asset missing")

    def test_required_decision_cannot_be_changed_even_between_active_states(self):
        self.catalog["items"][0]["portfolio_decision"] = "select"
        self.assert_failure("required active decision reversed")

    def test_owner_exclusion_cannot_be_revived_or_downgraded_to_hold(self):
        for decision in ("conditional", "select", "hold"):
            with self.subTest(decision=decision):
                self.catalog["items"][1]["portfolio_decision"] = decision
                self.assert_failure("required exclusion missing or reversed")

    def test_dependency_only_cannot_be_a_standalone_selection(self):
        self.catalog["items"][3]["standalone_selected"] = True
        self.assert_failure("dependency-only asset revived")

    def test_dependency_role_marker_cannot_disappear(self):
        del self.catalog["items"][3]["portfolio_role"]
        self.assert_failure("dependency-only asset revived")

    def test_required_dependency_must_remain_active(self):
        self.catalog["items"][3]["portfolio_decision"] = "excluded"
        self.assert_failure("required dependency-only asset missing or inactive")

    def test_required_dependency_consumer_mapping_cannot_disappear(self):
        self.catalog["items"][3]["required_by"] = []
        self.assert_failure("dependency-only required_by mismatch")

    def test_required_active_dependency_is_a_valid_combination(self):
        self.contract["required_active"].append({
            "asset_kind": "model", "repo_id": "publisher/dependency", "allowed_decisions": ["conditional"],
        })
        self.assertEqual(self.report(), [])

    def test_dependency_consumer_must_remain_active(self):
        self.catalog["items"][2]["portfolio_decision"] = "hold"
        self.assert_failure("dependency-only consumer is not active")

    def test_missing_profile_fails(self):
        self.catalog["items"][2]["preservation_profiles"] = []
        self.assert_failure("required preservation profile missing")

    def test_wrong_profile_identity_does_not_cover_required_profile(self):
        self.catalog["items"][2]["preservation_profiles"][0]["repo_id"] = "publisher/different-export"
        self.assert_failure("required preservation profile missing")

    def test_profile_is_not_a_second_trained_model(self):
        self.catalog["items"][2]["preservation_profiles"][0]["independently_trained_state"] = True
        self.assert_failure("incorrectly counted as independently trained")

    def test_majorana_standalone_duplicate_fails(self):
        self.catalog["items"].append({"asset_kind": "model", "repo_id": "publisher/Majorana-1",
                                      "portfolio_decision": "conditional"})
        self.assert_failure("preservation profile duplicated as standalone active model")

    def test_profile_in_its_parent_repo_is_not_a_standalone_duplicate(self):
        self.contract["required_preservation_profiles"][0]["profile_repo_id"] = "publisher/parent"
        self.catalog["items"][2]["preservation_profiles"][0]["repo_id"] = "publisher/parent"
        self.assertEqual(self.report(), [])

    def test_version_replacement_in_same_active_repo_fails(self):
        for name in ("retained-v2.1.json", "excluded-v3.json"):
            (self.root / name).write_text("{}\n", encoding="utf-8")
        self.contract["version_restrictions"] = [{
            "repo_id": "publisher/required", "retained_version": "v2.1", "excluded_version": "v3",
            "expected_source_manifest_path": "retained-v2.1.json",
        }]
        self.catalog["items"][0]["source_manifest_path"] = "retained-v2.1.json"
        self.assertEqual(self.report(), [])
        self.catalog["items"][0]["source_manifest_path"] = "excluded-v3.json"
        self.assert_failure("retained version source manifest changed")

    def test_version_restriction_without_manifest_pin_fails(self):
        self.contract["version_restrictions"] = [{
            "repo_id": "publisher/required", "retained_version": "v2.1", "excluded_version": "v3",
        }]
        self.assert_failure("version restriction is missing an identity or manifest field")

    def test_forbidden_model_cannot_return_under_other_asset_kind(self):
        self.catalog["items"].append({"asset_kind": "dataset", "repo_id": "publisher/forbidden",
                                      "portfolio_decision": "select"})
        self.assert_failure("forbidden asset is active")

    def test_missing_contract_fails_except_explicit_historical_fixture(self):
        del self.current["owner_selection_contract_path"]
        self.assert_failure("missing owner_selection_contract_path")
        self.assertEqual(self.report(require_contract=False), [])

    def test_historical_option_does_not_hide_invalid_referenced_contract(self):
        del self.contract["required_active"]
        self.assertTrue(self.report(require_contract=False))

    def test_missing_decision_source_fails(self):
        (self.root / "decision.md").unlink()
        self.assert_failure("missing decision source")

    def test_conflicting_requirements_fail(self):
        self.contract["required_excluded"].append({"asset_kind": "model", "repo_id": "publisher/required"})
        self.assert_failure("conflicting owner requirements")

    def test_invalid_allowed_decision_cannot_redefine_active(self):
        self.contract["required_active"][0]["allowed_decisions"] = ["hold"]
        self.catalog["items"][0]["portfolio_decision"] = "hold"
        self.assert_failure("invalid allowed_decisions")

    def test_generic_audit_detects_omission_after_all_sidecars_are_rebuilt(self):
        from scripts.audit_portfolio_integrity import audit as audit_portfolio

        # Recreate the original failure: omit the owner-required row, then
        # regenerate every count and membership join to make them consistent.
        self.catalog["items"].pop(0)
        revision = self.current["revision_id"]
        self.catalog["revision_id"] = revision
        rows = self.catalog["items"]
        active = [row for row in rows if row["portfolio_decision"] in ("select", "conditional")]
        identity = lambda row: {key: row[key] for key in ("asset_kind", "repo_id")}
        gate = "EXPLICIT_ACQUISITION_AUTHORIZATION"
        self.current.update({
            "expected": {"tracked": len(rows), "active": len(active),
                         "by_decision": dict(Counter(row["portfolio_decision"] for row in rows))},
            "latest_active_readiness_audit": {"summary_path": "readiness.json"},
            "priority_worklist_path": "proposed.json",
            "insurance_preparation_worklist_path": "preparation.json",
            "latest_conditional_access_audit": {"path": "access.json"},
            "latest_reported_ledger_summary": {"path": "ledger.json"},
        })
        sidecars = {
            "readiness.json": {
                "catalog_revision": revision,
                "records": [{**identity(row), "decision": row["portfolio_decision"],
                             "download_approved": False, "ready_to_acquire": False,
                             "final_selected_file_bytes": None, "blocking_gates": [gate],
                             "first_blocker": gate} for row in active],
                "summary": {"blocking_gate_counts": {gate: len(active)},
                            "first_blocker_counts": {gate: len(active)}},
            },
            "proposed.json": {"source_revision": revision,
                              "candidates": [{**identity(row), "selection": row["portfolio_decision"]} for row in active]},
            "preparation.json": {"source_revision": revision, "items": [identity(row) for row in active]},
            "access.json": {"source_revision": revision,
                            "entries": [identity(row) for row in active if row["portfolio_decision"] == "conditional"]},
            "ledger.json": {"models": [], "summary": {"models_verified": 0,
                                                       "files_verified_total": 0, "bytes_verified_total": 0}},
            "queues/approved.json": {"entries": []},
        }
        for filename, value in sidecars.items():
            path = self.root / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value), encoding="utf-8")
        self.report()
        result = audit_portfolio(self.root)
        self.assertEqual(result["errors"], ["owner selection: required active asset missing: publisher/required"])


if __name__ == "__main__":
    unittest.main()
