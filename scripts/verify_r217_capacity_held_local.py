#!/usr/bin/env python3
"""Check an explicitly supplied local source root; no transfer or model execution."""
import argparse
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from verify_r207_local_source import verify_scope

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifests/drafts/r216-2026-12-06-capacity-hold-source.candidate.json"
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", required=True, choices=["smaug", "pii"])
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    try:
        m = json.loads(MANIFEST.read_text(encoding="utf-8"))
        for k in ("download_approved", "model_execution_authorized"):
            if m[k] is not False: raise ValueError("unexpected authorization")
        ids = {"smaug":"abacusai/Smaug-AI-Image-Detector", "pii":"Horizon-Labs/pii-redactor-small"}
        model = next(x for x in m["source_models"] if x["repo_id"] == ids[args.scope])
        fs = [dict(path=f["path"], bytes=f["bytes"], sha256=f["sha256"],
                   git_blob_sha1=None if f["sha256"] else f["git_blob_sha1"]) for f in model["selected_files"]]
        scope = dict(id="r217-"+args.scope, repo_id=model["repo_id"], revision=model["revision"],
                     files=fs, file_count=model["selected_file_count"], bytes=model["selected_source_reference_bytes"])
        result = verify_scope(scope, args.root, 200000000000)
        result.pop("wheel_metadata_complete", None)
        print(json.dumps(result, indent=2))
        return 0 if result["file_identity_pass"] else 2
    except (OSError, ValueError, TypeError, KeyError, StopIteration) as e:
        print(json.dumps(dict(file_identity_pass=False, error=type(e).__name__, download_approved=False)))
        return 2

if __name__ == "__main__":
    sys.exit(main())
