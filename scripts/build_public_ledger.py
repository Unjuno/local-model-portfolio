#!/usr/bin/env python3
"""Build a public-safe, machine-readable acquisition ledger from local receipts.

Local absolute paths, usernames and credentials are never written to the repo.
Only publisher identity (repo_id/revision), file counts, byte totals, hashes and
statuses are exported. Unacquired/held models are recorded as such, never as
acquired.
"""
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

LOCAL = Path("D:/AI_VAULT/state/ledger/acquisition-ledger.json")
LOCAL_WAVE2 = Path("D:/AI_VAULT/state/ledger/wave2-ledger.json")
LOCAL_CONT = Path("D:/AI_VAULT/state/ledger/waves3plus-ledger.json")
LOCAL_LARGE = Path("D:/AI_VAULT/state/ledger/waves-large-ledger.json")
LOCAL_OCT = Path("D:/AI_VAULT/state/ledger/octomed-ledger.json")
LOCAL_REPAIR = Path("D:/AI_VAULT/state/ledger/waves3plus-ledger.json")
LOCAL_INTEGRATE = Path("D:/AI_VAULT/state/ledger/existing-integrated-ledger.json")
LOCAL_EXCLUDED = Path("D:/AI_VAULT/state/ledger/excluded-rights-ledger.json")
LOCAL_FINALREPAIR = Path("D:/AI_VAULT/state/ledger/final-repairs-ledger.json")
LOCAL_FRONTIER = Path("D:/AI_VAULT/state/ledger/frontier-verify-ledger.json")
LOCAL_ORNITH = Path("D:/AI_VAULT/state/ledger/ornith-ledger.json")
LOCAL_MINISTRAL = Path("D:/AI_VAULT/state/ledger/ministral-ledger.json")
LOCAL_VOXTRAL = Path("D:/AI_VAULT/state/ledger/voxtral-ledger.json")
LOCAL_PENDING = Path("D:/AI_VAULT/state/ledger/pending-capacity-ledger.json")
LOCAL_MI_EMBED = Path("D:/AI_VAULT/state/ledger/ministral-instruct-embed-ledger.json")
LOCAL_OWNER_EXCL = Path("D:/AI_VAULT/state/ledger/owner-excluded-ledger.json")
LOCAL_QWEN4 = Path("D:/AI_VAULT/state/ledger/qwen4-verify-ledger.json")
LOCAL_MINICPM15 = Path("D:/AI_VAULT/state/ledger/minicpm15-verify-ledger.json")
LOCAL_MUSE15A = Path("D:/AI_VAULT/state/ledger/muse15-assistant-verify-ledger.json")
LOCAL_BULK = Path("D:/AI_VAULT/state/ledger/bulk-verify-ledger.json")
LOCAL_QJEV = Path("D:/AI_VAULT/state/ledger/qwen-audio-jev-verify-ledger.json")
LOCAL_RESTORE2 = Path("D:/AI_VAULT/state/ledger/restore2-verify-ledger.json")
LOCAL_HUIHUI = Path("D:/AI_VAULT/state/ledger/huihui-verify-ledger.json")
LOCAL_MORE = Path("D:/AI_VAULT/state/ledger/more-verify-ledger.json")
LOCAL_LINEAGE = Path("D:/AI_VAULT/state/ledger/lineage-verify-ledger.json")
LOCAL_LFM25VL3B = Path("D:/AI_VAULT/state/ledger/lfm25vl3b-verify-ledger.json")
LOCAL_AUDIO8 = Path("D:/AI_VAULT/state/ledger/audio8-verify-ledger.json")
LOCAL_NB3B = Path("D:/AI_VAULT/state/ledger/nanbeige3b-verify-ledger.json")
LOCAL_QJEV15B = Path("D:/AI_VAULT/state/ledger/qjev15b-verify-ledger.json")
LOCAL_CONCEPT2 = Path("D:/AI_VAULT/state/ledger/concept2-verify-ledger.json")
LOCAL_CONCEPT3 = Path("D:/AI_VAULT/state/ledger/concept3-verify-ledger.json")
LOCAL_TERNARY = Path("D:/AI_VAULT/state/ledger/ternary-bonsai-verify-ledger.json")
LOCAL_HJEPA = Path("D:/AI_VAULT/state/ledger/hjepa-verify-ledger.json")
LOCAL_RWKV169 = Path("D:/AI_VAULT/state/ledger/rwkv169m-verify-ledger.json")
LOCAL_RWKV430 = Path("D:/AI_VAULT/state/ledger/rwkv430m-verify-ledger.json")
LOCAL_RWKV1B5 = Path("D:/AI_VAULT/state/ledger/rwkv1b5-verify-ledger.json")
LOCAL_MOSSTTSD = Path("D:/AI_VAULT/state/ledger/moss-ttsd-verify-ledger.json")
LOCAL_MIMOAUDIO = Path("D:/AI_VAULT/state/ledger/mimoaudio-verify-ledger.json")
LOCAL_RWKV7B = Path("D:/AI_VAULT/state/ledger/rwkv7b-verify-ledger.json")
LOCAL_TERNARY25 = Path("D:/AI_VAULT/state/ledger/ternary25-verify-ledger.json")
LOCAL_MAMBA2H = Path("D:/AI_VAULT/state/ledger/mamba2hybrid-verify-ledger.json")
LOCAL_BIG2 = Path("D:/AI_VAULT/state/ledger/big2-verify-ledger.json")
LOCAL_GIGA = Path("D:/AI_VAULT/state/ledger/giga-verify-ledger.json")
LOCAL_SMALL2 = Path("D:/AI_VAULT/state/ledger/small2-verify-ledger.json")
LOCAL_NEUTRINO2 = Path("D:/AI_VAULT/state/ledger/neutrino2-verify-ledger.json")
LOCAL_INKLING = Path("D:/AI_VAULT/state/ledger/inkling2mini-verify-ledger.json")
LOCAL_HALOS = Path("D:/AI_VAULT/state/ledger/halos-verify-ledger.json")
LOCAL_XTOOLS = Path("D:/AI_VAULT/state/ledger/xtools-verify-ledger.json")
LOCAL_SCILLM = Path("D:/AI_VAULT/state/ledger/scillm-verify-ledger.json")
LOCAL_AGILLM = Path("D:/AI_VAULT/state/ledger/agillm-verify-ledger.json")
LOCAL_ONCODY = Path("D:/AI_VAULT/state/ledger/oncody-verify-ledger.json")
LOCAL_TINYREALM = Path("D:/AI_VAULT/state/ledger/tinyrealm-verify-ledger.json")
LOCAL_HUME = Path("D:/AI_VAULT/state/ledger/hume-verify-ledger.json")
LOCAL_DMJEPA = Path("D:/AI_VAULT/state/ledger/dmjepa-verify-ledger.json")
LOCAL_MRJEPA = Path("D:/AI_VAULT/state/ledger/mrjepa-verify-ledger.json")
LOCAL_LRJEPA = Path("D:/AI_VAULT/state/ledger/lrjepa-verify-ledger.json")
LOCAL_EPICWM = Path("D:/AI_VAULT/state/ledger/epicwm-verify-ledger.json")
LOCAL_SPEC = Path("D:/AI_VAULT/state/ledger/spec-verify-ledger.json")
LOCAL_GPI = Path("D:/AI_VAULT/state/ledger/groundingpi-verify-ledger.json")
LOCAL_CHALLENGE = Path("D:/AI_VAULT/state/ledger/challenge-verify-ledger.json")
LOCAL_D12B = Path("D:/AI_VAULT/state/ledger/d12b-verify-ledger.json")
LOCAL_MUSE15M = Path("D:/AI_VAULT/state/ledger/muse15-main-verify-ledger.json")
LOCAL_SAGE4B = Path("D:/AI_VAULT/state/ledger/sage4b-verify-ledger.json")
OUT = Path("catalog/execution/2026-11-19-acquisition-ledger.json")
MD = Path("docs/strategy/114-v48-execution-acquisition-results-2026-11-19.md")


def sanitize_source(value):
    """Never export local absolute paths into the public repository."""
    if not value:
        return None
    s = str(value).replace("\\", "/")
    if "AI_VAULT" in s or s.lower().startswith("d:/"):
        return "local-discovered/" + s.rsplit("/", 1)[-1]
    return s


def main():
    all_entries = []
    for p in (LOCAL, LOCAL_WAVE2, LOCAL_CONT, LOCAL_LARGE, LOCAL_OCT,
              LOCAL_INTEGRATE, LOCAL_EXCLUDED, LOCAL_FINALREPAIR,
              LOCAL_OWNER_EXCL, LOCAL_FRONTIER, LOCAL_ORNITH,
              LOCAL_MINISTRAL, LOCAL_VOXTRAL, LOCAL_PENDING, LOCAL_MI_EMBED,
              LOCAL_QWEN4, LOCAL_MINICPM15, LOCAL_MUSE15A, LOCAL_MUSE15M, LOCAL_SAGE4B, LOCAL_BULK, LOCAL_QJEV, LOCAL_RESTORE2, LOCAL_HUIHUI, LOCAL_LINEAGE, LOCAL_LFM25VL3B, LOCAL_AUDIO8, LOCAL_QJEV15B, LOCAL_CONCEPT2, LOCAL_CONCEPT3, LOCAL_TERNARY, LOCAL_HJEPA, LOCAL_RWKV169, LOCAL_RWKV430, LOCAL_RWKV1B5, LOCAL_MOSSTTSD, LOCAL_MIMOAUDIO, LOCAL_RWKV7B, LOCAL_TERNARY25, LOCAL_MAMBA2H, LOCAL_BIG2, LOCAL_GIGA, LOCAL_SMALL2, LOCAL_NEUTRINO2, LOCAL_INKLING, LOCAL_HALOS, LOCAL_XTOOLS, LOCAL_SCILLM, LOCAL_AGILLM, LOCAL_ONCODY, LOCAL_EPICWM, LOCAL_TINYREALM, LOCAL_HUME, LOCAL_DMJEPA, LOCAL_MRJEPA, LOCAL_LRJEPA, LOCAL_NB3B, LOCAL_MORE, LOCAL_SPEC, LOCAL_GPI, LOCAL_CHALLENGE, LOCAL_D12B):
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            all_entries.extend(d.get("entries", []))
    # Owner exclusions are terminal: they supersede any earlier verified
    # receipt for the same repo, because the owner directed removal.
    owner_excluded = {}
    for e in all_entries:
        if str(e.get("status", "")).startswith("EXCLUDED_BY_OWNER"):
            owner_excluded[e.get("repo_id")] = e
    all_entries = [e for e in all_entries
                   if e.get("repo_id") not in owner_excluded
                   or str(e.get("status", "")).startswith("EXCLUDED_BY_OWNER")]
    # Merge receipts for the same exact publisher identity. Repair receipts
    # contain only the fixed shards, so union every file path and prefer the
    # verified version of each path. The full scope comes from the largest
    # receipt, preventing a narrow repair from undercounting a model.
    grouped = {}
    for e in all_entries:
        key = (e.get("repo_id"), e.get("revision_sha"))
        grouped.setdefault(key, []).append(e)

    good = {"VERIFIED", "DEDUP_VERIFIED"}
    entries = []
    for (repo, rev), group in grouped.items():
        files = {}
        for e in group:
            for f in e.get("files", []):
                p = f.get("path")
                if not p:
                    continue
                old = files.get(p)
                if old is None or (f.get("status") in good and
                                   old.get("status") not in good):
                    files[p] = f
        expected = max((int(e.get("total") or 0) for e in group), default=0)
        verified_count = sum(1 for f in files.values() if f.get("status") in good)
        holds = [str(e.get("status")) for e in group
                 if str(e.get("status", "")).startswith("HOLD")]
        # A verified receipt always supersedes a stale HOLD from a blocked attempt.
        if expected and verified_count >= expected:
            status = "VERIFIED"
        elif verified_count:
            status = "PARTIAL"
        elif holds:
            status = holds[0]
        else:
            status = max((str(e.get("status")) for e in group), default="FAILED")
        base = max(group, key=lambda e: (int(e.get("total") or 0),
                                         str(e.get("finished_at", ""))))
        methods = Counter(f.get("method") for f in files.values() if f.get("method"))
        statuses = Counter(f.get("status") for f in files.values())
        entries.append({
            "repo_id": repo,
            "revision_sha": rev,
            "source_manifest": sanitize_source(base.get("source")),
            "priority_group": base.get("group"),
            "status": status,
            "license": base.get("license"),
            "hold_reason": next((e.get("hold_reason") for e in group
                                 if e.get("hold_reason")), None),
            "files_total": max(expected, len(files)),
            "files_verified": verified_count,
            "source_bytes": max((int(e.get("bytes") or 0) for e in group), default=0),
            "verification_methods": dict(methods),
            "file_status_counts": dict(statuses),
            "weight_files_sha256": [
                {"path": f["path"], "sha256": f["sha256"]}
                for f in files.values()
                if f.get("method") == "sha256-vs-publisher" and f.get("sha256")
            ],
            "started_at": base.get("started_at"),
            "finished_at": base.get("finished_at"),
            "free_bytes_after": base.get("free_bytes_after"),
        })
    summary = {
        "models_total": len(entries),
        "models_verified": sum(1 for e in entries if e["status"] == "VERIFIED"),
        "models_partial": sum(1 for e in entries if e["status"] == "PARTIAL"),
        "models_failed": sum(1 for e in entries if e["status"] == "FAILED"),
        "models_held": sum(1 for e in entries if str(e["status"]).startswith("HOLD")),
        "files_verified_total": sum(e["files_verified"] or 0 for e in entries
                                    if e["status"] == "VERIFIED"),
        "bytes_verified_total": sum(e["source_bytes"] or 0 for e in entries
                                    if e["status"] == "VERIFIED"),
        "partial_files_not_counted": sum(e["files_verified"] or 0 for e in entries
                                         if e["status"] == "PARTIAL"),
        "minimum_free_bytes_observed": min(
            (e["free_bytes_after"] for e in entries if e.get("free_bytes_after") is not None),
            default=None),
        "minimum_free_floor_bytes": 200_000_000_000,
    }
    summary["free_floor_maintained"] = bool(
        summary["minimum_free_bytes_observed"] is not None and
        summary["minimum_free_bytes_observed"] >= summary["minimum_free_floor_bytes"])
    out = {
        "schema_version": 1,
        "ledger_id": "2026-11-19-v48-execution",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "canonical_revision": "v48-20261118",
        "source_plan": "queues/proposed-v48-r113-source-pinned-15.json",
        "policy": {
            "pinned_revision_only": True,
            "publisher_hash_verification": True,
            "dedupe_by_hash": True,
            "resume_partial_downloads": True,
            "model_code_executed": False,
            "gated_without_entitlement": "HOLD",
            "unclear_license": "HOLD",
        },
        "summary": summary,
        "models": entries,
        "notes": [
            "Local absolute paths, usernames and credentials are intentionally omitted.",
            "A HOLD entry means no payload was acquired for that model.",
            "Publisher LFS SHA-256 compared for weight files; ordinary Git blobs "
            "compared by Git blob SHA-1; 'size-only' means no publisher hash existed.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = [
        "# v48 Acquisition Execution Results (2026-11-19)",
        "",
        "Results of executing the unified pinned-source plan "
        "`queues/proposed-v48-r113-source-pinned-15.json` from canonical "
        "`catalog/CURRENT.json` (v48-20261118).",
        "",
        f"- Models: {summary['models_total']} "
        f"(verified {summary['models_verified']}, partial {summary['models_partial']}, "
        f"failed {summary['models_failed']}, held {summary['models_held']})",
        f"- Verified files: {summary['files_verified_total']}",
        f"- Verified source bytes: {summary['bytes_verified_total']}",
        f"- Minimum observed free bytes: {summary['minimum_free_bytes_observed']} "
        f"(200 GB floor maintained: {summary['free_floor_maintained']})",
        "",
        "| repo_id | revision | status | verified files | license |",
        "| --- | --- | --- | --- | --- |",
    ]
    for e in entries:
        md.append(f"| `{e['repo_id']}` | `{e['revision_sha']}` | {e['status']} | "
                  f"{e['files_verified']}/{e['files_total']} | {e['license']} |")
    md += [
        "",
        "Weight files were compared against publisher LFS SHA-256; ordinary Git blobs "
        "were compared by Git blob SHA-1. 'size-only' means no publisher hash existed.",
        "Gated models without verified owner entitlement were recorded as HOLD and no "
        "payload was acquired for them.",
        "No model code, pickle payload or weights were imported or executed.",
        "Local absolute paths, usernames and credentials are not exported to the repo.",
        "",
    ]
    MD.parent.mkdir(parents=True, exist_ok=True)
    MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"wrote {OUT} and {MD}: {summary}")


if __name__ == "__main__":
    main()

