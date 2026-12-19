#!/usr/bin/env python3
"""Compare each stored/verified repo revision against the current publisher head.

A newer head means the publisher changed the repo after acquisition; the
stored revision stays the immutable reference, but the drift is recorded so
a later review can decide whether a new trained state was published.
Research only: nothing is downloaded.
"""
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog/research/2026-12-20-revision-drift-audit.json"


def head_sha(repo):
    """Current head for a model or dataset repo (datasets use a separate API)."""
    last = None
    for seg in ("models", "datasets"):
        try:
            req = urllib.request.Request(f"https://huggingface.co/api/{seg}/{repo}",
                                         headers={"User-Agent": "audit/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r).get("sha")
        except Exception as e:
            last = e
    raise last


def main():
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    rows = [m for m in led["models"] if m["status"] == "VERIFIED" and m.get("revision_sha")]
    drift, same, err = [], 0, []
    for m in rows:
        repo, stored = m["repo_id"], m["revision_sha"]
        try:
            head = head_sha(repo)
        except Exception:
            err.append(repo)
            continue
        if head == stored:
            same += 1
        else:
            drift.append({"repo_id": repo, "stored": stored, "current_head": head})
    report = {"schema_version": 1, "checked": len(rows), "unchanged": same,
              "drifted": len(drift), "errors": len(err),
              "drift": drift, "error_repos": err[:20],
              "note": "Stored revisions remain immutable references; drift is recorded for later review."}
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("checked", "unchanged", "drifted", "errors")}))
    for d in drift[:25]:
        print("  DRIFT", d["repo_id"], d["stored"][:10], "->", str(d["current_head"])[:10])


if __name__ == "__main__":
    main()
