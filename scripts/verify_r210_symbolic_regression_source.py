#!/usr/bin/env python3
"""Read-only R210 identity checks. No model code, deserialization, network or writes."""
import argparse, json, sys
from pathlib import Path
from verify_r207_local_source import verify_scope
MANIFEST = Path(__file__).resolve().parents[1] / "manifests/drafts/r210-2026-12-05-symbolic-regression-existing-source.candidate.json"
def main():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if any(m[k] for k in ("download_approved", "download_enabled", "model_execution_authorized")):
        return 2
    scopes = {s["id"]: s for s in m["scopes"]}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", choices=sorted(scopes), required=True)
    parser.add_argument("--root", type=Path, required=True)
    a = parser.parse_args()
    try:
        out = verify_scope(scopes[a.scope], a.root, m["minimum_free_bytes"])
    except (OSError, ValueError) as e:
        print(json.dumps({"file_identity_pass": False, "error": type(e).__name__, "download_approved": False}))
        return 2
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if out["file_identity_pass"] else 2
if __name__ == "__main__":
    sys.exit(main())
