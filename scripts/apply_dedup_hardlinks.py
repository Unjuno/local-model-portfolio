#!/usr/bin/env python3
"""Replace confirmed byte-identical files with hardlinks (logical paths kept).

Reads state/dedup-audit.json (full SHA-256 confirmed groups). For each group,
keeps the first path as the master and replaces the others with hardlinks.
Never touches files whose hashes differ. Reports reclaimed bytes.
"""
import json
import os
from pathlib import Path

AUDIT = Path("D:/AI_VAULT/state/dedup-audit.json")
REPORT = Path("D:/AI_VAULT/state/dedup-applied.json")


def main():
    data = json.loads(AUDIT.read_text(encoding="utf-8"))
    groups = data.get("confirmed_duplicate_groups", [])
    applied, reclaimed, failed = [], 0, []
    for g in groups:
        paths = g.get("paths", [])
        if len(paths) < 2:
            continue
        master = paths[0]
        if not os.path.exists(master):
            continue
        for dup in paths[1:]:
            try:
                if os.path.samefile(master, dup):
                    continue  # already a hardlink
                size = os.path.getsize(dup)
                tmp = dup + ".dedup-tmp"
                os.replace(dup, tmp)          # keep data until link succeeds
                os.link(master, dup)          # create hardlink at logical path
                os.remove(tmp)               # drop the old duplicate name
                reclaimed += size
                applied.append({"master": master, "linked": dup,
                                "bytes": size, "sha256": g.get("sha256")})
            except OSError as e:
                failed.append({"path": dup, "error": str(e)})
    REPORT.write_text(json.dumps({
        "schema_version": 1,
        "linked_files": len(applied),
        "reclaimed_bytes": reclaimed,
        "failed": failed,
        "applied": applied,
        "note": "Logical paths preserved; only byte-identical files were linked.",
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"linked={len(applied)} reclaimed={reclaimed/1e9:.2f} GB failed={len(failed)}")


if __name__ == "__main__":
    main()
