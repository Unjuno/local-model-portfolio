#!/usr/bin/env python3
"""First step of the lineage-tree design: nodes with usage facets.

For stored repos and the top unrepresented lineages, read pipeline_tag,
architectures, library_name and base_model from the Hub API, derive
representation/state heuristics from names+files, and group by
(origin root x task family x post-training stage). Each group reports its
representative and whether the archive has it.
Read-only; no payloads are downloaded.
"""
import json
import re
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog/research/2026-12-22-lineage-nodes.json"

REP = [
    (re.compile(r"adapter_config", re.I), "adapter"),
    (re.compile(r"(dflash2?|dspark|speculator|eagle)", re.I), "draft"),
    (re.compile(r"(mmproj|projector)", re.I), "projector"),
    (re.compile(r"(-GGUF|-FP8|-FP4|-NVFP4|-INT4|-MLX|-GPTQ|-AWQ|-W4A16)$", re.I), "quant_profile"),
]
STAGE = [
    (re.compile(r"(instruct|chat|it$|-it-)", re.I), "sft"),
    (re.compile(r"(reasoning|think)", re.I), "reasoning"),
    (re.compile(r"(rl|dpo|ppo|grpo)", re.I), "rl"),
    (re.compile(r"(distill)", re.I), "distill"),
    (re.compile(r"(abliterat|heretic|uncensored|nsfw|unbound)", re.I), "edit"),
    (re.compile(r"(base|pretrain)", re.I), "base"),
]


def api(repo):
    req = urllib.request.Request(f"https://huggingface.co/api/models/{repo}",
                                 headers={"User-Agent": "research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def representation(repo):
    for rx, name in REP:
        if rx.search(repo):
            return name
    return "original"


def stage(repo):
    for rx, name in STAGE:
        if rx.search(repo.split("/", 1)[1]):
            return name
    return "unknown"


def main():
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    verified = {m["repo_id"] for m in led["models"] if m["status"] == "VERIFIED"}
    graph = json.loads((ROOT / "catalog/research/2026-12-22-lineage-graph.json").read_text(encoding="utf-8"))
    root_of = {}
    for lin in graph.get("top_lineages", []):
        for m in lin.get("stored_members", []) + lin.get("unstored_members", []):
            root_of[m] = lin["root"]
    targets = sorted(verified | set(root_of))
    nodes = {}
    for repo in targets:
        try:
            meta = api(repo)
        except Exception:
            continue
        cd = meta.get("cardData") or {}
        base = cd.get("base_model")
        if isinstance(base, list):
            base = base[0] if base else None
        tags = [t for t in (meta.get("tags") or []) if isinstance(t, str)]
        arch = [t.split(":", 1)[1] for t in tags if t.startswith("architectures:")]
        rel = {}
        for t in tags:
            if t.startswith("base_model:"):
                parts = t.split(":")
                if len(parts) >= 3:
                    rel[parts[1]] = parts[2]
        # usage facet from hub task tags, not names
        TASKS = {"text-generation", "image-text-to-text", "text-to-image",
                 "automatic-speech-recognition", "text-to-speech", "any-to-any",
                 "text-to-video", "video-text-to-text", "image-segmentation",
                 "text-classification", "token-classification", "feature-extraction",
                 "sentence-similarity", "tabular-classification", "robotics",
                 "image-feature-extraction", "audio-classification", "zero-shot-image-classification"}
        task_tags = sorted(TASKS & set(tags))
        nodes[repo] = {
            "repo_id": repo,
            "pipeline_tag": meta.get("pipeline_tag"),
            "library_name": meta.get("library_name"),
            "architectures": arch,
            "declared_base": base,
            "origin_root": root_of.get(repo) or (base if isinstance(base, str) else repo),
            "representation": representation(repo),
            "declared_relations": rel,
            "stage": ("quant_profile" if "quantized" in rel else
                      "adapter" if "adapter" in rel else
                      "merge" if "merge" in rel else
                      "finetune" if "finetune" in rel else stage(repo)),
            "task_tags": task_tags,
            "stored": repo in verified,
            "gated": meta.get("gated"),
            "license": cd.get("license"),
        }
    groups = defaultdict(list)
    for n in nodes.values():
        fam = (n["task_tags"][0] if n["task_tags"] else None) or (n["pipeline_tag"]
               or (n["architectures"][0] if n["architectures"] else None)
               or "unknown")
        groups[(n["origin_root"], fam, n["stage"])].append(n)
    lines = []
    for key, members in sorted(groups.items(), key=lambda x: -len(x[1])):
        members.sort(key=lambda n: (not n["stored"], n["representation"] != "original"))
        lines.append({"origin_root": key[0], "task_family": key[1], "stage": key[2],
                      "members": len(members),
                      "representative": members[0]["repo_id"],
                      "representative_stored": members[0]["stored"]})
    report = {
        "schema_version": 1,
        "kind": "LINEAGE_NODES_STEP1",
        "date_jst": "2026-12-22",
        "nodes": len(nodes),
        "groups": len(lines),
        "groups_with_stored_representative": sum(1 for x in lines if x["representative_stored"]),
        "groups_missing": [x for x in lines if not x["representative_stored"]][:40],
        "node_sample": list(nodes.values())[:30],
        "note": "usage facet = pipeline_tag (fallback architectures); stage/representation are name+file heuristics flagged as such."
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("nodes", "groups", "groups_with_stored_representative")}))
    for x in report["groups_missing"][:12]:
        print("  MISSING", x["members"], x["task_family"], x["stage"], "->", x["representative"])


if __name__ == "__main__":
    main()
