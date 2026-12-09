"""Read-only check that the current catalog preserves explicit owner decisions.

The contract is independent of generated membership sidecars: updating all those
sidecars together must not make a reversed owner decision pass the audit.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACTIVE_DECISIONS = frozenset({"select", "conditional"})
CONTRACT_LISTS = (
    "required_active", "required_excluded", "forbidden_active_repo_ids",
    "dependency_only", "required_preservation_profiles", "source_decision_paths",
)


def audit(root=ROOT, *, current=None, catalog=None, require_contract=True):
    """Return errors; only explicit historical callers may omit a contract.

    ``revision_id`` in a contract identifies its decision snapshot. The same
    contract can remain binding in later catalog revisions through CURRENT.
    ``require_contract=False`` only tolerates an absent pointer, never an invalid
    contract which CURRENT actually references.
    """
    root = Path(root).resolve()
    errors = []

    def error(message):
        errors.append("owner selection: " + message)

    def local_path(path):
        if not isinstance(path, str) or not path or Path(path).is_absolute():
            raise ValueError("expected a repository-relative path")
        target = (root / path).resolve()
        target.relative_to(root)
        return target

    def read(path):
        value = json.loads(local_path(path).read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError("expected a JSON object")
        return value

    try:
        current = read("catalog/CURRENT.json") if current is None else current
        path = current.get("owner_selection_contract_path")
        if path is None:
            if require_contract:
                error("CURRENT is missing owner_selection_contract_path")
            return errors
        contract = read(path)
        catalog = read(current["materialized_catalog_path"]) if catalog is None else catalog
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        error("cannot load contract/catalog: " + str(exc))
        return errors

    if type(contract.get("schema_version")) is not int or contract["schema_version"] != 1:
        error("unsupported contract schema_version")
    if not isinstance(contract.get("revision_id"), str) or not contract["revision_id"]:
        error("contract is missing revision_id")
    for field in CONTRACT_LISTS:
        if not isinstance(contract.get(field), list):
            error("contract field must be a list: " + field)
    if not isinstance(contract.get("version_restrictions", []), list):
        error("contract field must be a list: version_restrictions")
    if errors:
        return errors

    def asset_key(record, label):
        if not isinstance(record, dict):
            error(label + " must be an object")
            return None
        kind, repo_id = record.get("asset_kind"), record.get("repo_id")
        if not isinstance(kind, str) or not kind or not isinstance(repo_id, str) or not repo_id:
            error(label + " requires asset_kind and repo_id")
            return None
        return kind, repo_id

    def decision_sources(record, label):
        paths = record.get("source_decision_paths", [])
        if not isinstance(paths, list):
            error(label + " source_decision_paths must be a list")
            return
        for source in paths:
            try:
                if not local_path(source).is_file():
                    error(label + " missing decision source: " + str(source))
            except (OSError, ValueError, TypeError) as exc:
                error(label + " invalid decision source: " + str(exc))

    decision_sources(contract, "contract")
    items = catalog.get("items")
    if not isinstance(items, list):
        error("catalog items must be a list")
        return errors
    rows = {}
    for row in items:
        key = asset_key(row, "catalog row")
        if key is None:
            continue
        if key in rows:
            error("duplicate catalog asset: " + "/".join(key))
        rows[key] = row
    active = {key for key, row in rows.items() if row.get("portfolio_decision") in ACTIVE_DECISIONS}
    active_repo_ids = {key[1] for key in active}

    requirements = {}
    for field in ("required_active", "required_excluded", "dependency_only"):
        seen = set()
        for requirement in contract[field]:
            key = asset_key(requirement, field)
            if key is None:
                continue
            decision_sources(requirement, field + " " + key[1])
            if key in seen:
                error("duplicate " + field + " requirement: " + key[1])
            seen.add(key)
            requirements.setdefault(key, set()).add(field)
            row = rows.get(key)
            if field == "required_active":
                allowed = requirement.get("allowed_decisions")
                if (not isinstance(allowed, list) or not allowed
                        or any(not isinstance(value, str) or value not in ACTIVE_DECISIONS for value in allowed)):
                    error("invalid allowed_decisions for " + key[1])
                elif row is None:
                    error("required active asset missing: " + key[1])
                elif row.get("portfolio_decision") not in allowed:
                    error("required active decision reversed: " + key[1])
            elif field == "required_excluded":
                if row is None or row.get("portfolio_decision") != "excluded":
                    error("required exclusion missing or reversed: " + key[1])
            else:
                # Learned dependencies remain active catalog rows. Their role
                # markers, rather than inactivity, prevent standalone adoption.
                if key not in active:
                    error("required dependency-only asset missing or inactive: " + key[1])
                if row is not None and (row.get("portfolio_role") != "dependency_only"
                                        or row.get("standalone_selected") is not False):
                    error("dependency-only asset revived as standalone selection: " + key[1])
                parents = requirement.get("required_by")
                if (not isinstance(parents, list) or not parents
                        or any(not isinstance(parent, str) or not parent for parent in parents)):
                    error("dependency_only required_by must contain repo IDs: " + key[1])
                else:
                    row_parents = row.get("required_by") if row is not None else None
                    if (not isinstance(row_parents, list)
                            or any(not isinstance(parent, str) or not parent for parent in row_parents)
                            or set(row_parents) != set(parents)):
                        error("dependency-only required_by mismatch: " + key[1])
                    for parent in parents:
                        if parent not in active_repo_ids:
                            error("dependency-only consumer is not active: " + parent)
    for key, fields in requirements.items():
        if "required_excluded" in fields and fields & {"required_active", "dependency_only"}:
            error("conflicting owner requirements for " + key[1])

    for repo_id in contract["forbidden_active_repo_ids"]:
        if not isinstance(repo_id, str) or not repo_id:
            error("forbidden_active_repo_ids must contain repo IDs")
        elif repo_id in active_repo_ids:
            error("forbidden asset is active: " + repo_id)

    seen_profiles = set()
    for requirement in contract["required_preservation_profiles"]:
        if not isinstance(requirement, dict):
            error("preservation profile requirement must be an object")
            continue
        fields = ("asset_kind", "parent_repo_id", "profile_repo_id", "profile_id")
        if any(not isinstance(requirement.get(field), str) or not requirement[field] for field in fields):
            error("preservation profile requirement is missing an identity field")
            continue
        kind, parent_id, repo_id, profile_id = (requirement[field] for field in fields)
        profile_key = (kind, parent_id, repo_id, profile_id)
        if profile_key in seen_profiles:
            error("duplicate preservation profile requirement: " + profile_id)
        seen_profiles.add(profile_key)
        parent = rows.get((kind, parent_id))
        if (kind, parent_id) not in active:
            error("preservation profile parent is not active: " + parent_id)
        profiles = parent.get("preservation_profiles", []) if parent else []
        if not isinstance(profiles, list):
            error("preservation_profiles must be a list: " + parent_id)
            continue
        matches = [profile for profile in profiles if isinstance(profile, dict)
                   and profile.get("repo_id") == repo_id and profile.get("profile_id") == profile_id]
        if len(matches) != 1:
            error("required preservation profile missing or duplicated: " + profile_id)
        elif matches[0].get("independently_trained_state") is not False:
            error("preservation profile incorrectly counted as independently trained: " + profile_id)
        if repo_id != parent_id and (kind, repo_id) in active:
            error("preservation profile duplicated as standalone active model: " + repo_id)

    for restriction in contract.get("version_restrictions", []):
        fields = ("repo_id", "retained_version", "excluded_version", "expected_source_manifest_path")
        if (not isinstance(restriction, dict)
                or any(not isinstance(restriction.get(field), str) or not restriction[field] for field in fields)):
            error("version restriction is missing an identity or manifest field")
            continue
        repo_id = restriction["repo_id"]
        if restriction["retained_version"] == restriction["excluded_version"]:
            error("retained and excluded versions conflict: " + repo_id)
        matches = [row for key, row in rows.items() if key[1] == repo_id]
        if len(matches) != 1:
            error("version-restricted asset missing or ambiguous: " + repo_id)
            continue
        expected_path = restriction["expected_source_manifest_path"]
        if matches[0].get("source_manifest_path") != expected_path:
            error("retained version source manifest changed: " + repo_id)
        try:
            if not local_path(expected_path).is_file():
                error("retained version source manifest missing: " + repo_id)
        except (OSError, ValueError, TypeError) as exc:
            error("invalid retained version source manifest: " + str(exc))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    result = audit(parser.parse_args().root)
    print(json.dumps({"scope": "owner selection metadata only", "errors": result}, ensure_ascii=False, indent=2))
    raise SystemExit(bool(result))
