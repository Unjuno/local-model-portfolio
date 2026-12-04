#!/usr/bin/env python3
"""Read-only TATR source verification. Does not download or execute model code."""
import argparse,json,sys
from pathlib import Path
from verify_r207_local_source import verify_scope
MANIFEST=Path(__file__).resolve().parents[1]/"manifests/drafts/r209-2026-12-05-tatr-fixed-source-receipt.candidate.json"
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,required=True)
    args=p.parse_args()
    m=json.loads(MANIFEST.read_text(encoding="utf-8"))
    if any(m.get(k) is not False for k in ("download_enabled","download_approved","model_execution_authorized")):
        raise ValueError("unexpected authorization")
    if len(m["scopes"])!=1 or m["scopes"][0]["id"]!="tatr-model":
        raise ValueError("unexpected scope")
    try:
        out=verify_scope(m["scopes"][0],args.root,m["minimum_free_bytes"])
    except (OSError,ValueError) as exc:
        print(json.dumps({"file_identity_pass":False,"error":type(exc).__name__,"download_approved":False}));return 2
    print(json.dumps(out,indent=2))
    return 0 if out["file_identity_pass"] else 2
if __name__=="__main__":sys.exit(main())
