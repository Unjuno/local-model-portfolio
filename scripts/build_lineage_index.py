#!/usr/bin/env python3
"""Build a lineage index: many families, each with its best-matching member.

A lineage key is publisher + normalized model name (version/scale/serialization
tokens stripped). Each member is scored:
  +3 stored/verified locally, +2 original (not a quantized serialization),
  +1 publisher ungated, +1 permissive license, +version number.
For each lineage the top-scoring member is the "best match"; lineages with no
stored member are the acquisition candidates. Read-only; no downloads.
"""
import glob
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog/research/2026-12-22-lineage-index.json"
QUANT = re.compile(r"(-GGUF|-FP8|-FP4|-NVFP4|-INT4|-MLX(-4bit)?|-GPTQ|-AWQ|-W4A16|-W4AFP8|-A8W8|-bnb|-exl\d|-i1-GGUF|-imatrix)$", re.I)
VER = re.compile(r"[-_](v\d+(\.\d+)?|\d+(\.\d+)?)$", re.I)


def family_key(repo):
    owner, name = repo.split("/", 1)
    n = QUANT.sub("", name)
    n = VER.sub("", n)
    n = re.sub(r"[-_]\d+(\.\d+)?[mMbB]([-_].*)?$", "", n)
    return owner + "/" + n.lower()


def main():
    rec = json.loads((ROOT / "catalog/research/2026-12-20-org-sweep-research.json").read_text(encoding="utf-8"))
    meta = rec.get("candidate_metadata", {})
    fin = {x["repo_id"]: x.get("class", "") for x in rec.get("final_classification", [])}
    for g in rec.get("global_liked_discovery", []):
        if g.get("repo_id"):
            fin.setdefault(g["repo_id"], g.get("class", ""))
            meta.setdefault(g["repo_id"], g)
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    verified = {m["repo_id"] for m in led["models"] if m["status"] == "VERIFIED"}
    pf = set()
    for p in glob.glob(str(ROOT / "catalog/effective-portfolio-*.json")):
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        pf |= {i["repo_id"] for i in d.get("items", []) if i.get("repo_id")}
    universe = set(fin) | verified | pf
    fams = defaultdict(list)
    for r in universe:
        if "/" in r:
            fams[family_key(r)].append(r)
    index = {}
    for key, members in fams.items():
        scored = []
        for r in members:
            e = meta.get(r, {})
            s = 0
            if r in verified:
                s += 3
            if not QUANT.search(r):
                s += 2
            if not e.get("gated"):
                s += 1
            if any(k in str(e.get("license") or "").lower() for k in ("apache", "mit", "bsd", "cc-by-4", "openmdw")):
                s += 1
            scored.append((s, r))
        scored.sort(reverse=True)
        index[key] = {
            "members": len(members),
            "best_match": scored[0][1],
            "best_match_stored": scored[0][1] in verified,
            "top3": [r for _, r in scored[:3]],
            "any_stored": any(r in verified for r in members),
        }
    cands = sorted(((v["members"], k, v["best_match"]) for k, v in index.items() if not v["any_stored"]), reverse=True)
    report = {
        "schema_version": 1,
        "kind": "LINEAGE_INDEX",
        "date_jst": "2026-12-22",
        "universe_repos": len(universe),
        "lineages": len(index),
        "lineages_with_stored_representative": sum(1 for v in index.values() if v["any_stored"]),
        "lineages_without_stored_representative": len(cands),
        "top_unrepresented": [{"lineage": k, "members": n, "best_match": b} for n, k, b in cands[:40]],
        "index": index,
        "note": "Best match = stored first, then original (non-quantized), ungated, permissive, newest version. Read-only research artifact."
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("universe_repos", "lineages",
                                             "lineages_with_stored_representative",
                                             "lineages_without_stored_representative")}))
    for x in report["top_unrepresented"][:15]:
        print("  ", x["members"], x["lineage"], "->", x["best_match"])


if __name__ == "__main__":
    main()
