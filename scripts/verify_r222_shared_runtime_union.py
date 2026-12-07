#!/usr/bin/env python3
"""R222 read-only local runtime identity preflight; no acquisition or execution.
Requires Node.js for immutable registry/source comparison and Python >=3.10.
Uses trusted stable local archive directory; no package installation or extraction.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from shared_runtime_pool import inspect
ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifests/drafts/r222-2026-12-07-shared-runtime-union.candidate.json"
TEST = ROOT / "tests/test_r222_shared_runtime_union.mjs"
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True, help="Explicit existing flat archive directory; read only")
    p.add_argument("--profile", help="Exact profile ID, or omit to check all reference files")
    a = p.parse_args()
    try:
        subprocess.run(["node", str(TEST)], cwd=ROOT, check=True, capture_output=True, text=True)
        m = json.loads(MANIFEST.read_text(encoding="utf-8"))
        result = inspect(m, a.root, a.profile)
        result["manifest_source_check_pass"] = True
        result["download_approved"] = False
        result["offline_restore_verified"] = False
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["file_identity_pass"] else 2
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as e:
        print(json.dumps({"file_identity_pass": False, "download_approved": False, "error": type(e).__name__}))
        return 2
if __name__ == "__main__":
    sys.exit(main())
