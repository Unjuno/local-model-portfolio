#!/usr/bin/env python3
"""Classify every stored artifact as individually operable ("cell") or not.

A cell-operable artifact can be loaded/used on its own: a complete standalone
model (all shards verified), a self-contained GGUF, or an adapter/draft whose
required base/target is also stored. Non-operable cases:
  - incomplete file set (verified < total)
  - adapter (LoRA/DoRA) whose base model is absent
  - draft (DFlash2/DSpark/speculator/eagle) whose target is absent
  - mmproj / projector without its main model
  - configuration-only repos with no learned weights
Read-only; no model code is executed.
"""
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog/research/2026-12-22-cell-operability.json"
ADAPTER = re.compile(r"(lora|adapter|dora)", re.I)
DRAFT = re.compile(r"(dflash2?|dspark|speculator|eagle3?|mtp-draft)", re.I)
PROJ = re.compile(r"(mmproj|projector|vision_tower)", re.I)


def family(repo):
    o, n = repo.split("/", 1)
    n = re.sub(r"(-GGUF|-FP8|-FP4|-NVFP4|-INT4|-MLX(-4bit)?|-GPTQ|-AWQ|-W4A16|-W4AFP8|-A8W8|-bnb)$", "", n, flags=re.I)
    n = re.sub(r"[-_]\d+(\.\d+)?[mMbB]([-_].*)?$", "", n)
    return o + "/" + n.lower()


def main():
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    rows = [m for m in led["models"] if m["status"] in ("VERIFIED", "PARTIAL")]
    fams = {}
    for m in rows:
        fams.setdefault(family(m["repo_id"]), []).append(m["repo_id"])
    cells, noncells = [], []
    for m in rows:
        repo = m["repo_id"]
        total = m.get("files_total") or 0
        verified = m.get("files_verified") or 0
        weights = m.get("weight_files_sha256") or []
        reasons = []
        if m["status"] == "PARTIAL" or (total and verified < total):
            reasons.append(f"incomplete file set ({verified}/{total})")
        store = Path("D:/AI_VAULT/store/huggingface/model") / repo
        store_bytes = 0
        if store.exists():
            for r, _, fs in os.walk(store):
                for f in fs:
                    try:
                        store_bytes += os.path.getsize(os.path.join(r, f))
                    except OSError:
                        pass
        if store_bytes < 1_000_000 and not re.search(r"(tokenizer|vad|embedding)", repo, re.I):
            reasons.append("no learned weights stored")
        if ADAPTER.search(repo):
            base = family(repo)
            sibs = [x for x in fams.get(base, []) if x != repo]
            if not sibs:
                reasons.append("adapter without stored base")
        if DRAFT.search(repo):
            sibs = [x for x in fams.get(family(repo), []) if x != repo]
            if not sibs:
                reasons.append("draft without stored target")
        if PROJ.search(repo):
            sibs = [x for x in fams.get(family(repo), []) if x != repo]
            if not sibs:
                reasons.append("projector without main model")
        rec = {"repo_id": repo, "files": f"{verified}/{total}",
               "bytes": m.get("source_bytes"),
               "license": m.get("license")}
        if reasons:
            noncells.append({**rec, "reasons": reasons})
        else:
            cells.append(rec)
    report = {
        "schema_version": 1,
        "kind": "CELL_OPERABILITY_RESEARCH",
        "date_jst": "2026-12-22",
        "definition": "Cell-operable = usable as an individual unit with all required companions present in the archive.",
        "total_artifacts": len(rows),
        "cell_operable": len(cells),
        "not_cell_operable": len(noncells),
        "non_operable_reason_counts": {
            k: sum(1 for x in noncells for r in x["reasons"] if r.startswith(k) or k in r)
            for k in ("incomplete", "adapter", "draft", "projector", "no learned weights")
        },
        "non_operable_sample": sorted(noncells, key=lambda x: -(x.get("bytes") or 0))[:40],
        "cell_operable_sample": sorted(cells, key=lambda x: -(x.get("bytes") or 0))[:20],
        "note": "Dependencies listed here are archive-internal; runtime/ABI and rights gates remain separate."
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("total_artifacts", "cell_operable", "not_cell_operable", "non_operable_reason_counts")}))
    for x in report["non_operable_sample"][:12]:
        print("  NOT", x["repo_id"], x["reasons"])


if __name__ == "__main__":
    main()
