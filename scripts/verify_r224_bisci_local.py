#!/usr/bin/env python3
"""Read-only BiSCI source identity check; no model load, network or file changes."""
import argparse
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from verify_r207_local_source import verify_scope
ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "manifests/drafts/r224-2026-12-07-bisci-restoration-scope.candidate.json"
def main():
    m = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    flags = ("download_enabled", "download_approved", "approval_ready", "model_execution_authorized", "physical_delete_authorized")
    if any(m[k] is not False for k in flags):
        raise ValueError("unexpected authority")
    if m["repo_id"] != "CaiYuanhao/BiSCI" or m["minimum_free_bytes"] != 200000000000:
        raise ValueError("unexpected scope")
    scopes = {x["id"]: x for x in m["scopes"]}
    if len(scopes) != len(m["scopes"]) or set(scopes) != {"selected-model", "reported-full-model-repo", "source-code"}:
        raise ValueError("invalid scope")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scope", choices=sorted(scopes), required=True)
    p.add_argument("--root", type=Path, required=True, help="Explicit existing source directory")
    a = p.parse_args()
    result = verify_scope(scopes[a.scope], a.root, m["minimum_free_bytes"])
    print(json.dumps(result, indent=2))
    return 0 if result["file_identity_pass"] else 2
if __name__ == "__main__":
    sys.exit(main())
