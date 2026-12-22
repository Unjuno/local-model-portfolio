#!/usr/bin/env python3
"""Build a real lineage graph from publisher-declared base_model relations.

For each tracked repo (ledger + portfolio + top unrepresented lineages) read
cardData.base_model (and base_model tags) from the Hub API, then union repos
that share a declared ancestor. Produces nodes, declared edges, lineage roots
and the stored state of each lineage. Read-only; no downloads.
"""
import json
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog/research/2026-12-22-lineage-graph.json"


def api(repo):
    req = urllib.request.Request(f"https://huggingface.co/api/models/{repo}",
                                 headers={"User-Agent": "research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def declared_bases(meta):
    cd = meta.get("cardData") or {}
    out = []
    b = cd.get("base_model")
    if isinstance(b, str):
        out.append(b)
    elif isinstance(b, list):
        out += [x for x in b if isinstance(x, str)]
    for t in meta.get("tags", []) or []:
        if isinstance(t, str) and t.startswith("base_model:"):
            out.append(t.split(":", 1)[1])
    return [x for x in out if "/" in x]


def find(parent, x):
    while parent.get(x, x) != x:
        parent[x] = parent.get(parent[x], parent[x])
        x = parent[x]
    return x


def union(parent, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra != rb:
        parent[rb] = ra


def main():
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    verified = {m["repo_id"] for m in led["models"] if m["status"] == "VERIFIED"}
    idx = json.loads((ROOT / "catalog/research/2026-12-22-lineage-index.json").read_text(encoding="utf-8"))
    top = [x["best_match"] for x in idx.get("top_unrepresented", [])]
    targets = sorted(verified | set(top))
    parent = {}
    edges = []
    for repo in targets:
        try:
            meta = api(repo)
        except Exception:
            continue
        for base in declared_bases(meta):
            edges.append({"child": repo, "base": base})
            union(parent, repo, base)
    roots = defaultdict(list)
    for node in parent:
        roots[find(parent, node)].append(node)
    lineages = []
    for root, members in sorted(roots.items(), key=lambda x: -len(x[1])):
        lineages.append({
            "root": root,
            "members": len(members),
            "stored_members": sorted(m for m in members if m in verified),
            "unstored_members": sorted(m for m in members if m not in verified)[:20],
        })
    report = {
        "schema_version": 1,
        "kind": "LINEAGE_GRAPH_DECLARED_BASES",
        "date_jst": "2026-12-22",
        "method": "cardData.base_model and base_model tags from the Hub API; union-find over declared relations",
        "queried": len(targets),
        "edges": len(edges),
        "lineages": len(lineages),
        "lineages_with_stored_member": sum(1 for x in lineages if x["stored_members"]),
        "top_lineages": lineages[:50],
        "declared_edges_sample": edges[:100],
        "note": "Declared relations are publisher claims; they are evidence, not runtime proof."
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("queried", "edges", "lineages", "lineages_with_stored_member")}))
    for x in lineages[:10]:
        print(f"  {x['members']:3d} members  root={x['root']}  stored={len(x['stored_members'])}")


if __name__ == "__main__":
    main()
