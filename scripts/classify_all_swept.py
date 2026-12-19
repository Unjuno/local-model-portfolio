#!/usr/bin/env python3
"""Exhaustively classify every raw_found sweep entry with exact metadata.

For each repo not yet individually classified, query the Hub API once and
assign: duplicate_format / gated_access_hold / rights_review_hold /
policy_hold_large / capacity_hold / small_original_candidate / unavailable.
Research only; no payload is downloaded.
"""
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path

REC = Path("catalog/research/2026-12-20-org-sweep-research.json")
FREE_RESERVE = 5_000_000_000
DUP = re.compile(r"(-GGUF|-FP8|-FP4|-NVFP4|-INT4|-MLX|-GPTQ|-AWQ|-W4A16|-W4AFP8|-A8W8|-bnb|-exl\d|-i1-GGUF|-imatrix)$", re.I)


def api(repo):
    req = urllib.request.Request(f"https://huggingface.co/api/models/{repo}?blobs=true",
                                 headers={"User-Agent": "research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        m = json.load(r)
    return {"repo_id": repo, "gated": m.get("gated"), "private": m.get("private"),
            "license": (m.get("cardData") or {}).get("license"),
            "bytes": sum(int(s.get("size") or 0) for s in m.get("siblings", [])),
            "revision": m.get("sha")}


OWNER_EXCLUDED_PREFIXES = ("autogluon/chronos", "mistralai/Timestral", "Datadog/Toto",
                           "abel-lab/Simons", "raws-labs/tinycast")


def owner_excluded_ids():
    ids = set()
    for p in Path("D:/AI_VAULT/state/ledger").glob("*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        for e in d.get("entries", []):
            if str(e.get("status", "")).startswith("EXCLUDED_BY_OWNER"):
                ids.add(e.get("repo_id"))
    return ids


def main():
    d = json.loads(REC.read_text(encoding="utf-8"))
    owner_excl = owner_excluded_ids()
    raw = {x["id"] for x in d.get("raw_found", [])}
    meta = d.setdefault("candidate_metadata", {})
    done = {x.get("repo_id") for x in d.get("final_classification", [])}
    todo = sorted(raw - done)
    print("raw:", len(raw), "classified:", len(done), "todo:", len(todo), flush=True)
    import shutil
    free = shutil.disk_usage("D:/").free
    budget = free - FREE_RESERVE
    final = list(d.get("final_classification", []))
    for repo in todo:
        try:
            e = meta.get(repo) or api(repo)
            meta[repo] = e
        except Exception:
            final.append({"repo_id": repo, "class": "unavailable_or_deleted"})
            print("unavailable", repo, flush=True)
            continue
        gb = (e.get("bytes") or 0) / 1e9
        lic = str(e.get("license") or "").lower()
        if repo in owner_excl or repo.startswith(OWNER_EXCLUDED_PREFIXES):
            cls = "owner_excluded"
        elif e.get("gated"):
            cls = "gated_access_hold"
        elif DUP.search(repo):
            cls = "duplicate_format"
        elif any(b in lic for b in ("nc", "noncommercial", "research license",
                                    "community license", "gemma", "plamo")):
            cls = "rights_review_hold"
        elif gb > 150:
            cls = "policy_hold_large"
        elif e.get("bytes", 0) > budget:
            cls = "capacity_hold"
        else:
            cls = "small_original_candidate"
        final.append({"repo_id": repo, "class": cls, "gated": e.get("gated"),
                      "license": e.get("license"), "GB": round(gb, 3)})
        print(f"{cls:24s} {repo}", flush=True)
    d["final_classification"] = final
    d["classification_counts"] = dict(Counter(x["class"] for x in final))
    d["classification_complete"] = len({x["repo_id"] for x in final}) >= len(raw)
    REC.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print("COUNTS", d["classification_counts"], flush=True)
    print("COMPLETE", d["classification_complete"], flush=True)


if __name__ == "__main__":
    main()
