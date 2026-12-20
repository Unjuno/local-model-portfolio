#!/usr/bin/env python3
"""Fast content-duplicate audit for the store.

Skips files that already have multiple hardlinks, groups by size, then by a
cheap first/last-1MB fingerprint, and only fully hashes groups whose members
live on distinct inodes. Writes a confirmed group list for hardlinking.
"""
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path

ROOT = "D:/AI_VAULT/store"
OUT = Path("D:/AI_VAULT/state/dedup-audit-new.json")


def quick(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read(1048576))
        f.seek(-1048576, 2)
        h.update(f.read(1048576))
    return h.hexdigest()


def full(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(c)
    return h.hexdigest()


def main():
    by_size = defaultdict(list)
    for r, _, fs in os.walk(ROOT):
        for f in fs:
            p = os.path.join(r, f)
            try:
                st = os.stat(p)
            except OSError:
                continue
            if st.st_size >= 10_000_000 and st.st_nlink == 1:
                by_size[st.st_size].append(p)
    groups, savings = [], 0
    for s, ps in by_size.items():
        if len(ps) < 2:
            continue
        by_q = defaultdict(list)
        for p in ps:
            try:
                by_q[quick(p)].append(p)
            except OSError:
                pass
        for g in by_q.values():
            if len(g) < 2:
                continue
            by_f = defaultdict(list)
            for p in g:
                try:
                    by_f[full(p)].append(p)
                except OSError:
                    pass
            for h, gg in by_f.items():
                if len(gg) > 1:
                    groups.append({"bytes": s, "sha256": h, "paths": gg})
                    savings += s * (len(gg) - 1)
    OUT.write_text(json.dumps({"confirmed_duplicate_groups": groups,
                               "potential_savings_bytes": savings},
                              indent=2), encoding="utf-8")
    print(f"groups={len(groups)} savings_GB={savings / 1e9:.2f}", flush=True)


if __name__ == "__main__":
    main()
