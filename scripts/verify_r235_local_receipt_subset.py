#!/usr/bin/env python3
"""Read-only R235 owner preflight. Python >=3.10, no model execution or network."""
import sys
sys.dont_write_bytecode = True
import argparse
import json
import shutil
from pathlib import Path
from verify_r207_local_source import safe_root, verify_scope

MANIFEST = Path(__file__).resolve().parents[1] / "manifests/drafts/r235-2026-12-13-receipt-reference-rehash.candidate.json"
FLOOR = 200_000_000_000

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--archive-root", required=True, type=Path)
    ap.add_argument("--scope", help="Explicit scope ID from R235 candidate manifest")
    ap.add_argument("--source-root", type=Path, help="Exact local directory containing scope files")
    args = ap.parse_args()
    try:
        root = safe_root(args.archive_root)
        usage = shutil.disk_usage(root)
        out = dict(volume_total_bytes=usage.total, volume_free_bytes_observed=usage.free,
                   volume_used_bytes=usage.used, minimum_free_bytes_policy=FLOOR,
                   floor_pass=usage.free >= FLOOR, shortfall_bytes=max(0, FLOOR-usage.free),
                   archive_allocated_bytes=None, physical_savings_bytes=None,
                   download_approved=False, model_execution_authorized=False,
                   deletion_authorized=False, offline_restore_verified=False)
        if bool(args.scope) != bool(args.source_root):
            raise ValueError("scope and source-root must be supplied together")
        if args.scope:
            m = json.loads(MANIFEST.read_text(encoding="utf-8"))
            for k in ("download_enabled", "download_approved", "model_execution_authorized", "deletion_authorized"):
                if m.get(k) is not False: raise ValueError("unexpected authorization")
            scopes = [s for s in m["scopes"] if s["id"] == args.scope]
            if len(scopes) != 1: raise ValueError("unknown or duplicate scope")
            source = safe_root(args.source_root)
            if not source.is_relative_to(root) or source.stat().st_dev != root.stat().st_dev:
                raise ValueError("source outside supplied archive volume")
            out["scope_verification"] = verify_scope(scopes[0], source, FLOOR)
            out["scope_verification"].pop("wheel_metadata_complete", None)
            out["scope_verification"]["reference_subset_only"] = True
        print(json.dumps(out, indent=2))
        scope_result = out.get("scope_verification", {})
        return 0 if out["floor_pass"] and scope_result.get("file_identity_pass", True) else 2
    except (ValueError, OSError, KeyError, TypeError) as e:
        print(json.dumps(dict(error=type(e).__name__, download_approved=False, offline_restore_verified=False)))
        return 2

if __name__ == "__main__":
    sys.exit(main())
