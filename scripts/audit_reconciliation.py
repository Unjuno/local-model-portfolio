#!/usr/bin/env python3
"""Three-way reconciliation audit (read-only).

Compares the canonical portfolio (latest effective-portfolio JSON), the
public acquisition ledger, and the on-disk store, and scans the Hub for new
public candidates that are not yet in the portfolio. Writes a sanitized
JSON report; never downloads payloads or executes model code.
"""
import glob
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORE = Path("D:/AI_VAULT/store/huggingface/model")
OUT = ROOT / "catalog/audits/2026-12-18-reconciliation-audit.json"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "audit/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    ver = {m["repo_id"] for m in led["models"] if m["status"] == "VERIFIED"}
    held = {m["repo_id"] for m in led["models"] if str(m["status"]).startswith("HOLD")}
    excl = {m["repo_id"] for m in led["models"] if str(m["status"]).startswith("EXCLUDED")}
    eff_path = sorted(glob.glob(str(ROOT / "catalog/effective-portfolio-*.json")))[-1]
    eff = json.loads(Path(eff_path).read_text(encoding="utf-8"))
    active = {i["repo_id"]: i for i in eff["items"]
              if i.get("portfolio_decision") in ("select", "conditional")}
    pf_ids = {i.get("repo_id") for i in eff["items"]}
    stored = set()
    if STORE.exists():
        for o in os.listdir(STORE):
            for n in os.listdir(STORE / o):
                if (STORE / o / n).is_dir():
                    stored.add(f"{o}/{n}")

    # Hub research scan
    research = []
    seen = set()
    for q in ("uncensored", "heretic", "abliterated", "NSFW LoRA", "DFlash"):
        try:
            res = get(f"https://huggingface.co/api/models?search={urllib.parse.quote(q)}"
                      f"&sort=downloads&direction=-1&limit=30")
        except Exception:
            continue
        for m in res:
            mid = m.get("id")
            if not mid or mid in seen or mid in pf_ids or mid in ver:
                continue
            seen.add(mid)
            if (m.get("downloads") or 0) < 1000 and (m.get("likes") or 0) < 20:
                continue
            research.append({
                "repo_id": mid, "downloads": m.get("downloads"), "likes": m.get("likes"),
                "gated": m.get("gated"), "lastModified": (m.get("lastModified") or "")[:10],
                "query": q,
            })
    research.sort(key=lambda x: -(x["downloads"] or 0))

    report = {
        "schema_version": 1,
        "audit": "three-way-reconciliation",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "canonical_effective": os.path.basename(eff_path),
        "counts": {
            "active": len(active),
            "ledger_verified": len(ver),
            "ledger_held": len(held),
            "ledger_excluded_by_owner": len(excl),
            "stored_repos": len(stored),
        },
        "stored_not_in_ledger": sorted(stored - ver - held - excl),
        "ledger_verified_not_stored": sorted(ver - stored),
        "active_without_receipt_sample": sorted(set(active) - ver - held - excl)[:40],
        "active_without_receipt_count": len(set(active) - ver - held - excl),
        "research_new_candidates_sample": research[:25],
        "research_new_candidate_count": len(research),
        "notes": [
            "Stored-but-not-ledgered repos are normally in-flight frontier acquisitions awaiting hash receipts.",
            "Ledger-verified-but-not-stored must be empty after owner exclusions are applied.",
            "Research candidates require license/gated/size review before any acquisition.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report["counts"]))
    print("stored-not-ledgered:", report["stored_not_in_ledger"])
    print("verified-not-stored:", report["ledger_verified_not_stored"])
    print("active-without-receipt:", report["active_without_receipt_count"])
    print("research candidates:", report["research_new_candidate_count"])
    for r in report["research_new_candidates_sample"][:12]:
        print("  ", r["repo_id"], "dl=", r["downloads"], "gated=", r["gated"])


if __name__ == "__main__":
    main()
