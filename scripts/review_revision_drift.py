#!/usr/bin/env python3
"""Review each drifted repo: compare publisher head files to the stored pin.

Classification per repo:
  metadata_only      - weight files identical; only docs/config/small files changed
  duplicate_format   - new files are quantized/alternate serializations only
  new_trained_state  - weight files changed or new weight files appeared
  unavailable        - API error persists
Research only; nothing is downloaded.
"""
import json
import re
from pathlib import Path

import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DRIFT = ROOT / "catalog/research/2026-12-20-revision-drift-audit.json"
OUT = ROOT / "catalog/research/2026-12-20-revision-drift-review.json"
DISC = Path("D:/AI_VAULT/state/discovered")
WEIGHT = re.compile(r"\.(safetensors|bin|pt|pth|ckpt|gguf|onnx|npz|h5|msgpack)$", re.I)


def api(repo, rev):
    req = urllib.request.Request(
        f"https://huggingface.co/api/models/{repo}/revision/{rev}?blobs=true",
        headers={"User-Agent": "review/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def stored_manifest(repo):
    for p in DISC.glob("*.json"):
        try:
            m = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if m.get("repo_id") == repo and isinstance(m.get("selected_files"), list):
            return m
    return None


def main():
    drift = json.loads(DRIFT.read_text(encoding="utf-8"))["drift"]
    rows = []
    for d in drift:
        repo = d["repo_id"]
        sm = stored_manifest(repo)
        try:
            head = api(repo, d["current_head"])
        except Exception:
            rows.append({"repo_id": repo, "class": "unavailable"})
            print("unavailable", repo, flush=True)
            continue
        hf = {}
        for s in head.get("siblings", []):
            p = s.get("rfilename")
            if p:
                hf[p] = int(s.get("size") or 0)
        sf = {f["path"]: int(f.get("bytes") or 0) for f in (sm or {}).get("selected_files", [])}
        if not sf:
            rows.append({"repo_id": repo, "class": "no_stored_manifest",
                         "stored_revision": d["stored"], "current_head": d["current_head"]})
            print("no_stored_manifest", repo, flush=True)
            continue
        added = {p: hf[p] for p in set(hf) - set(sf)}
        removed = sorted(set(sf) - set(hf))
        changed = {p: (sf[p], hf[p]) for p in set(hf) & set(sf) if sf[p] != hf[p]}
        weight_changes = {p: v for p, v in changed.items() if WEIGHT.search(p)}
        weight_added = {p: v for p, v in added.items() if WEIGHT.search(p)}
        if weight_changes or weight_added:
            # all-new files being quantized formats only?
            non_dup_added = [p for p in weight_added
                             if not re.search(r"(gguf|onnx|fp8|nvfp4|int4|mlx|w4a16|awq|gptq)", p, re.I)]
            cls = "duplicate_format" if (not weight_changes and not non_dup_added) else "new_trained_state"
        else:
            cls = "metadata_only"
        rows.append({"repo_id": repo, "class": cls,
                     "stored_revision": d["stored"], "current_head": d["current_head"],
                     "added_files": len(added), "removed_files": len(removed),
                     "changed_files": len(changed),
                     "weight_changes": {k: v for k, v in list(weight_changes.items())[:5]},
                     "weight_added": {k: v for k, v in list(weight_added.items())[:8]},
                     "head_gated": head.get("gated"),
                     "head_license": (head.get("cardData") or {}).get("license")})
        print(cls, repo, "added", len(added), "changed", len(changed), flush=True)
    from collections import Counter
    report = {"schema_version": 1, "reviewed": len(rows),
              "counts": dict(Counter(r["class"] for r in rows)), "rows": rows,
              "note": "Stored pins remain immutable references; classification only guides later selection."}
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("COUNTS", report["counts"], flush=True)


if __name__ == "__main__":
    main()
