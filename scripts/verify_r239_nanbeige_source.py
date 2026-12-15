"""Validate frozen R239 publisher references and repository joins without network or model loading.

This checks metadata consistency, not publisher payloads, owner files, rights, or
runtime success. Git blob OIDs and publisher payload SHA-256 values stay distinct.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "manifests/drafts/r239-2026-12-15-nanbeige-source-reconciliation.candidate.json"
REPO_ID = "Nanbeige/Nanbeige4.3-3B"
TIMESFM = "google/timesfm-3.0-pytorch"
UNKNOWN = "UNVERIFIED_BLOCK_FINAL_LOCK"
ROW_FIELDS = {"catalog": "items", "queue": "candidates", "preparation": "items",
              "readiness": "records", "access": "entries"}
PROTECTED_BLOBS = {
    "catalog/effective-portfolio-2026-12-13-v117-r238-rasr-linux-cpu-lock.json": "afb4628be9b51a8a5f9a6405e7ad0e55a796a0ab",
    "queues/proposed-v117-2026-12-13-r238-rasr-linux-cpu-lock.json": "c7b093c8b438b1eb638aaf77d510b40b2f71621a",
    "catalog/preparation/2026-12-13-insurance-bundles-v117-r238-rasr-linux-cpu-lock.json": "64e1ec516ab41b561717a5ab2acddb4dffc5be9e",
    "catalog/readiness/v117-2026-12-13-r238-rasr-linux-cpu-lock-all245-gates.json": "e1c8068fdac2faf906a309a9c31c9ef9a7f5ae34",
    "catalog/access/2026-12-10-v117-conditional-hub-gates.json": "a67d3273a18f79d44a4fa811c6ddaa0da0adc431",
    "catalog/decisions/2026-12-10-owner-selection-contract-v116.json": "8a2bb448d0c8464d6af63e4e865075c45b0c72bc",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def hex_digest(value, length):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % length, value) is not None


def relative_path(value):
    require(isinstance(value, str) and bool(value), "missing relative path")
    path = PurePosixPath(value)
    require(not path.is_absolute() and ".." not in path.parts and "\\" not in value
            and str(path) == value and value != ".", "unsafe relative path: " + value)
    return path


def read_json(root, relative):
    path = (Path(root) / relative_path(relative)).resolve()
    require(path.is_relative_to(Path(root).resolve()), "path outside repository")
    return json.loads(path.read_text(encoding="utf-8"))


def blob_oid(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def file_map(rows, label):
    require(isinstance(rows, list) and bool(rows), label + ": missing file list")
    result = {}
    for row in rows:
        require(isinstance(row, dict), label + ": invalid file record")
        path = row.get("path")
        relative_path(path)
        require(path not in result, label + ": duplicate source file " + path)
        require(integer(row.get("size")) and row["size"] >= 0, label + ": invalid byte count")
        require(hex_digest(row.get("publisher_git_blob_oid"), 40), label + ": invalid Git blob OID")
        sha = row.get("publisher_sha256")
        require(sha is None or hex_digest(sha, 64), label + ": invalid payload SHA-256")
        require(isinstance(row.get("role"), str) and bool(row["role"]), label + ": missing role")
        if path.endswith(".safetensors"):
            require(row["role"] == "weight" and sha is not None, label + ": weight identity absent")
        result[path] = row
    return result


def identity(row):
    # metadata_read_sha256 is evidence from a text read, not a publisher identity.
    return row["size"], row["publisher_git_blob_oid"], row.get("publisher_sha256")


def verify_manifest(manifest, ledger, evidence=None):
    require(manifest.get("repo_id") == REPO_ID, "wrong model identity")
    require(hex_digest(manifest.get("revision"), 40), "source revision is not immutable")
    require(hex_digest(manifest.get("previous_revision"), 40), "previous revision is not immutable")
    for flag in ("selection_changed", "download_approved", "approval_ready", "complete_manifest",
                 "offline_restore_verified", "owner_hdd_verified", "model_weight_payload_fetched"):
        require(manifest.get(flag) is False, "unexpected authorization/completion: " + flag)
    require(manifest.get("actual_owner_incremental_bytes") is None
            and manifest.get("physical_savings_bytes") is None, "unmeasured physical capacity claimed")
    require(integer(manifest.get("reservation_change_bytes")) and manifest["reservation_change_bytes"] == 0,
            "unexpected acquisition reservation")

    files = file_map(manifest["files"], "current")
    previous = file_map(manifest["comparison"]["previous_files"], "previous")
    require(len(files) == manifest["publisher_file_count"] == 19, "publisher file census mismatch")
    total = sum(row["size"] for row in files.values())
    require(total == manifest["publisher_reference_bytes"], "publisher byte aggregate mismatch")
    weights = {p: r for p, r in files.items() if p.endswith(".safetensors")}
    old_weights = {p: r for p, r in previous.items() if p.endswith(".safetensors")}
    require(len(weights) == manifest["weight_file_count"] == 2, "weight file census mismatch")
    require(sum(r["size"] for r in weights.values()) == manifest["weight_reference_bytes"],
            "weight byte aggregate mismatch")
    same_weights = set(weights) == set(old_weights) and all(
        (r["size"], r["publisher_sha256"]) == (old_weights[p]["size"], old_weights[p]["publisher_sha256"])
        for p, r in weights.items())
    comparison = manifest["comparison"]
    require(comparison.get("weight_state_unchanged") is same_weights and same_weights,
            "weight drift cannot be classified as an unchanged trained state")
    changed = sorted(p for p in set(files) | set(previous)
                     if p not in files or p not in previous or identity(files[p]) != identity(previous[p]))
    require(comparison["changed_paths"] == changed, "changed publisher paths mismatch")
    require(changed == ["config.json", "modeling_nanbeige.py"], "R239 change scope mismatch")
    current_changed_bytes = sum(files[p]["size"] for p in changed if p in files)
    previous_changed_bytes = sum(previous[p]["size"] for p in changed if p in previous)
    require(comparison["changed_current_reference_bytes"] == current_changed_bytes
            and comparison["changed_previous_reference_bytes"] == previous_changed_bytes,
            "changed-path byte aggregate mismatch")
    require(comparison["reference_bytes_delta"] == total - sum(r["size"] for r in previous.values())
            == current_changed_bytes - previous_changed_bytes, "reference byte delta mismatch")
    require(comparison["unchanged_publisher_file_count"] == len(set(files) & set(previous)) - len(changed),
            "unchanged publisher file count mismatch")
    require(comparison.get("independent_performance_or_parity_tested") is False,
            "metadata comparison does not verify performance")

    subset = manifest["runtime_and_readme_subset"]
    require(len(subset["paths"]) == len(set(subset["paths"])) == subset["file_count"],
            "runtime reference subset has duplicate/missing paths")
    require(set(subset["paths"]) <= set(files) and set(weights) <= set(subset["paths"]),
            "runtime reference subset omits a weight shard or names an absent path")
    require(sum(files[p]["size"] for p in subset["paths"]) == subset["reference_bytes"],
            "runtime subset byte aggregate mismatch")
    require(subset.get("selection_not_final_runtime_lock") is True, "runtime subset promoted to a final lock")

    parameters = manifest["parameter_evidence"]
    require(parameters.get("publisher_reported_stored_tensor_elements") == 4_169_800_704,
            "publisher serialized element census mismatch")
    require(parameters.get("serialized_dtype_counts") == {"BF16": 4_169_800_704}
            and parameters["index_tensor_data_bytes"] == 4_169_800_704 * 2,
            "BF16 index byte/element consistency mismatch")
    require(parameters.get("complete_learned_dependency_total_verified") is False
            and parameters.get("owner_tensor_census_performed") is False,
            "stored tensor metadata promoted to complete owner/dependency census")
    require(manifest["weight_reference_bytes"] >= parameters["index_tensor_data_bytes"],
            "serialized files smaller than their reported tensor data")

    receipts = [r for r in ledger["models"] if r.get("repo_id") == REPO_ID]
    require(len(receipts) == 1, "missing/duplicate historical receipt")
    receipt = receipts[0]
    reconciliation = manifest["historical_receipt_reconciliation"]
    require(receipt["status"] == "VERIFIED", "historical receipt status mismatch")
    require(receipt["revision_sha"] == reconciliation["receipt_revision"] == manifest["revision"],
            "receipt/source revision mismatch")
    require(receipt["files_verified"] == receipt["files_total"] == reconciliation["reported_files"] == 18,
            "historical receipt file count mismatch")
    require(reconciliation["publisher_files"] == len(files)
            and reconciliation["reported_reference_bytes"] == receipt["source_bytes"] == total,
            "receipt/source reference aggregate mismatch")
    require(reconciliation.get("same_revision") is True
            and reconciliation.get("same_aggregate_reference_bytes") is True,
            "receipt reference comparison classification mismatch")
    receipt_hashes = {r["path"]: r["sha256"] for r in receipt["weight_files_sha256"]}
    require(len(receipt_hashes) == len(receipt["weight_files_sha256"]), "duplicate receipt SHA path")
    require(all(p in files and files[p]["publisher_sha256"] == sha for p, sha in receipt_hashes.items()),
            "receipt payload SHA-256 mismatch")
    require(reconciliation["matching_lfs_sha256_count"] == len(receipt_hashes) == 7
            and reconciliation["matching_weight_sha256_count"] == len(set(receipt_hashes) & set(weights)) == 2,
            "receipt matched-hash coverage mismatch")
    comparisons = reconciliation["lfs_comparisons"]
    require(len(comparisons) == len(receipt_hashes) and {r["path"] for r in comparisons} == set(receipt_hashes),
            "receipt comparison path coverage mismatch")
    for row in comparisons:
        require(row["receipt_sha256"] == row["publisher_sha256"] == receipt_hashes[row["path"]]
                and row["match"] is True, "receipt comparison row mismatch")
    for flag in ("entire_receipt_file_set_proven", "owner_local_rehash", "new_weight_transfer_required_by_this_review"):
        require(reconciliation.get(flag) is False, "unsupported receipt inference: " + flag)
    gap = reconciliation["file_count_discrepancy"]
    require(gap["publisher"] == 19 and gap["receipt"] == 18 and gap.get("resolved") is False,
            "unresolved receipt file-count gap incorrectly closed")
    require(gap["zero_byte_publisher_paths"] == sorted(p for p, row in files.items() if row["size"] == 0),
            "zero-byte publisher file evidence mismatch")
    if evidence is not None:
        verify_publisher_evidence(manifest, evidence, files, previous)
    return {"publisher_files": len(files), "publisher_reference_bytes": total,
            "weight_files": len(weights), "changed_paths": changed,
            "matching_receipt_sha256": len(receipt_hashes), "historical_receipt_files": 18,
            "entire_receipt_file_set_proven": False, "download_approved": False}


def verify_publisher_evidence(manifest, evidence, files=None, previous=None):
    files = files or file_map(manifest["files"], "current")
    previous = previous or file_map(manifest["comparison"]["previous_files"], "previous")
    require(evidence["repo_id"] == REPO_ID and evidence["immutable_revision"] == manifest["revision"],
            "publisher evidence source revision mismatch")
    api = evidence["api_observation"]
    require(api["id"] == REPO_ID and api["sha"] == manifest["revision"]
            and api["private"] is False and api["gated"] is False and api["disabled"] is False,
            "publisher API identity/access mismatch")
    for tree_key, expected in (("tree_current", files), ("tree_previous", previous)):
        tree = [r for r in evidence[tree_key] if r["type"] == "file"]
        require(len(tree) == len(expected) and {r["path"] for r in tree} == set(expected),
                tree_key + ": publisher tree completeness mismatch")
        for row in tree:
            expected_identity = identity(expected[row["path"]])
            actual_identity = (row["size"], row["oid"], (row.get("lfs") or {}).get("oid"))
            require(actual_identity == expected_identity, tree_key + ": publisher identity mismatch")
    parameters = manifest["parameter_evidence"]
    require(api["safetensors"]["total"] == parameters["publisher_reported_stored_tensor_elements"]
            and api["safetensors"]["parameters"] == parameters["serialized_dtype_counts"],
            "publisher API parameter metadata mismatch")
    require(evidence["model_index"]["metadata"]["total_size"] == parameters["index_tensor_data_bytes"],
            "publisher tensor index byte count mismatch")
    require(set(evidence["model_index"]["weight_map"].values())
            == {p for p in files if p.endswith(".safetensors")}, "publisher index shard coverage mismatch")
    require(evidence["model_weight_payload_fetched"] is False and evidence["custom_code_executed"] is False,
            "unexpected payload/code execution evidence")


def indexed(rows, label):
    result = {(r["asset_kind"], r["repo_id"]): r for r in rows}
    require(len(result) == len(rows), label + ": duplicate asset identity")
    return result


def verify_integration(manifest, before, after):
    target = ("model", REPO_ID)
    timesfm = ("model", TIMESFM)
    maps = {}
    changed_by_role = {}
    for role, field in ROW_FIELDS.items():
        old, new = indexed(before[role][field], role), indexed(after[role][field], role)
        require(set(old) == set(new), role + ": asset membership changed")
        changed = {key for key in old if old[key] != new[key]}
        allowed = {target} if role == "access" else {target, timesfm}
        require(changed <= allowed, role + ": unrelated asset row changed")
        if timesfm in changed:
            unchanged = dict(new[timesfm])
            review = unchanged.pop("upstream_runtime_review_r239", None)
            require(isinstance(review, dict) and unchanged == old[timesfm],
                    role + ": TimesFM pinned source or runtime changed")
        decision_field = {"catalog": "portfolio_decision", "queue": "selection", "readiness": "decision"}.get(role)
        if decision_field:
            require(all(old[k][decision_field] == new[k][decision_field] for k in old),
                    role + ": owner selection changed")
        if "owner_selection_contract_path" in before[role]:
            require(after[role].get("owner_selection_contract_path") == before[role]["owner_selection_contract_path"],
                    role + ": owner contract changed")
        maps[role] = new
        changed_by_role[role] = sorted(k[1] for k in changed)

    cat = after["catalog"]
    require(cat["revision_id"] == before["catalog"]["revision_id"] == "v117-20261210",
            "unexpected catalog version change")
    require(cat["budget"] == before["catalog"]["budget"], "catalog storage budget changed")
    for field in ("tracked", "active", "models", "datasets", "by_decision", "by_tier", "by_forecast_wave", "parameter_gate"):
        require(cat["counts"][field] == before["catalog"]["counts"][field], "selection/parameter counts changed: " + field)
    rows = list(maps["catalog"].values())
    active = {k for k, r in maps["catalog"].items() if r["portfolio_decision"] in ("select", "conditional")}
    conditional = {k for k in active if maps["catalog"][k]["portfolio_decision"] == "conditional"}
    require(set(maps["queue"]) == set(maps["preparation"]) == set(maps["readiness"]) == active,
            "active sidecar membership mismatch")
    require(set(maps["access"]) == conditional, "conditional access membership mismatch")
    resource = cat["counts"]["resource_screen"]
    require(resource["source_repo_bytes_unknown"] == sum(r.get("upstream_all_files_bytes_observed") is None for r in rows)
            and resource["active_source_repo_bytes_unknown"] == sum(
                maps["catalog"][k].get("upstream_all_files_bytes_observed") is None for k in active),
            "source-byte unknown counts mismatch")
    for role in ("queue", "preparation", "access"):
        require(after[role]["source_revision"] == cat["revision_id"], role + ": revision mismatch")
    ready = after["readiness"]
    require(ready["catalog_revision"] == cat["revision_id"]
            and ready["source_catalog_path"] == manifest["integration"]["snapshot_paths"]["catalog"],
            "readiness catalog pointer mismatch")
    require(Counter(g for row in ready["records"] for g in row["blocking_gates"])
            == ready["summary"]["blocking_gate_counts"], "readiness blocker counts mismatch")
    require(Counter(row["first_blocker"] for row in ready["records"])
            == ready["summary"]["first_blocker_counts"], "readiness first-blocker counts mismatch")
    require(all(r["first_blocker"] in r["blocking_gates"] and r["download_approved"] is False
                and r["ready_to_acquire"] is False and r["final_selected_file_bytes"] is None
                for r in ready["records"]), "unexpected acquisition readiness")
    require(ready["summary"]["unknown_total_active"] == sum(
        maps["catalog"][k].get("parameter_gate", {}).get("status") == UNKNOWN for k in active),
        "unknown trained-total count mismatch")

    model, queue = maps["catalog"][target], maps["queue"][target]
    prep, record, access = (maps[role][target] for role in ("preparation", "readiness", "access"))
    require(model["source_reference"]["revision"] == model["upstream_revision_sha_observed"]
            == queue["source_revision_observed"] == record["original_hub_revision_observed"]
            == access["observed_revision"] == manifest["revision"], "Nanbeige source revision join mismatch")
    require(model["source_reference"]["publisher_file_scope_complete"] is True
            and model["source_reference"]["full_file_manifest_verified"] is False,
            "publisher reference confused with a complete final manifest")
    require(model["fully_pinned_revision_sha"] is None and model["selected_file_bytes"] is None
            and prep["selected_bytes"] is None, "partial source metadata promoted to a final lock")
    require(model["upstream_all_files_bytes_observed"] == queue["candidate_source_reference_bytes"]
            == prep["preservation_bundle"]["publisher_source_reference_bytes"] == manifest["publisher_reference_bytes"],
            "Nanbeige reference-byte join mismatch")
    for row in (model, queue, record):
        require(row["source_manifest_path"] == MANIFEST and row["preservation_completion_level"] == "L2",
                "Nanbeige source manifest/level join mismatch")
    old_prep = indexed(before["preparation"]["items"], "prior preparation")[target]
    require(prep["preservation_bundle"]["source_manifest_path"] == MANIFEST
            and prep["preservation_completion_level"] == "L2" and prep["stage"] == old_prep["stage"],
            "Nanbeige preparation source/stage mismatch")
    require(model["parameter_gate"]["status"] == queue["parameter_gate"] == record["parameter_gate"] == UNKNOWN
            and model["parameter_gate"]["total_parameters"] is None
            and model["parameter_gate"]["allow_final_lock"] is False
            and model["parameter_gate"]["publisher_reported_stored_tensor_elements"] == 4_169_800_704,
            "publisher element count incorrectly closes the complete-trained-total gate")
    old_record = indexed(before["readiness"]["records"], "prior readiness")[target]
    require(record["blocking_gates"] == [g for g in old_record["blocking_gates"] if g != "SINGLE_IMMUTABLE_SOURCE_FILE_SET"]
            and record["first_blocker"] == "FINAL_SELECTED_BYTES_AND_SHA",
            "source metadata removed extra blockers or left its resolved source blocker")
    require(model["historical_acquisition_reported_verified"] is True
            and model["historical_acquisition_reference"] == manifest["historical_receipt_reconciliation"]
            and record["historical_receipt_whole_file_set_proven"] is False,
            "historical receipt evidence changed scope")
    require(access["hub_gated"] is False and access["owner_license_rights_verified"] is False
            and access["download_authorized"] is False, "public metadata promoted to owner rights/approval")
    require(after["access"]["unverified_hub_gate_count"] == sum(r["hub_gated"] is None for r in maps["access"].values()),
            "unverified access count mismatch")
    return {"changed_rows": changed_by_role, "tracked": len(rows), "active": len(active),
            "source_unknown": resource["source_repo_bytes_unknown"],
            "active_source_unknown": resource["active_source_repo_bytes_unknown"],
            "unknown_trained_total_active": ready["summary"]["unknown_total_active"]}


def load_snapshots(root, manifest):
    integration = manifest["integration"]
    require(integration["base_main_sha"] == "487c57689afdf024d651b9441655898c6579b6ce", "wrong baseline commit")
    for relative, expected in PROTECTED_BLOBS.items():
        require(blob_oid((Path(root) / relative).read_bytes()) == expected, "frozen baseline changed: " + relative)
    return tuple({role: read_json(root, paths[role]) for role in ROW_FIELDS}
                 for paths in (integration["prior_paths"], integration["snapshot_paths"]))


def checked(root=ROOT):
    root = Path(root)
    manifest = read_json(root, MANIFEST)
    current_ledger = read_json(root, manifest["historical_receipt_reconciliation"]["ledger_path"])
    evidence = read_json(root, manifest["publisher_evidence_path"])
    snapshot = evidence["historical_receipt_snapshot"]
    receipt_reference = manifest["historical_receipt_reconciliation"]
    require(snapshot["ledger_path"] == receipt_reference["ledger_path"]
            and snapshot["ledger_git_blob_oid"] == receipt_reference["ledger_git_blob_oid"]
            and snapshot["historical_report_not_current_owner_verification"] is True,
            "historical receipt snapshot provenance mismatch")
    frozen_ledger = {"models": [snapshot["record"]]}
    source = verify_manifest(manifest, frozen_ledger, evidence)
    before, after = load_snapshots(root, manifest)
    joins = verify_integration(manifest, before, after)
    current_rows = [r for r in current_ledger["models"] if r.get("repo_id") == REPO_ID]
    receipt_matches_now = len(current_rows) == 1 and current_rows[0] == frozen_ledger["models"][0]
    current = read_json(root, "catalog/CURRENT.json")
    pointer = current["latest_r239_source_reconciliation"]
    require(pointer["manifest_path"] == MANIFEST
            and pointer["prior_paths"] == manifest["integration"]["prior_paths"]
            and pointer["snapshot_paths"] == manifest["integration"]["snapshot_paths"], "R239 discovery pointer mismatch")
    if __package__:
        from .audit_portfolio_integrity import audit
    else:
        from audit_portfolio_integrity import audit
    live = audit(root)
    require(not live["errors"], "current portfolio audit failed: " + "; ".join(live["errors"]))
    return {"status": "PASS", "scope": "offline metadata; no owner disk, payload, model execution or restoration proof",
            "source": source, "integration": joins, "current_portfolio_errors": live["errors"],
            "current_receipt_matches_frozen_R239": receipt_matches_now,
            "later_receipt_review_required": not receipt_matches_now,
            "download_approved": False, "offline_restore_verified": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(checked(args.root), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, OSError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False))
        raise SystemExit(1)
