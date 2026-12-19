#!/usr/bin/env python3
"""Hash-verify a stored repo against a pinned manifest (publisher hashes).

Usage: python scripts/verify_repo_manifest.py <manifest.json> <ledger-out.json>
Compares LFS SHA-256 for weight files and Git blob SHA-1 otherwise.
"""
import hashlib
import json
import sys
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
CHUNK = 4 * 1024 * 1024


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(CHUNK), b""):
            h.update(c)
    return h.hexdigest()


def blob_sha1(p):
    h = hashlib.sha1()
    h.update(b"blob " + str(p.stat().st_size).encode() + b"\0")
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(CHUNK), b""):
            h.update(c)
    return h.hexdigest()


def main():
    m = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    repo, rev = m["repo_id"], m["source_revision_sha"]
    base = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
    files, ok, total, tb = [], 0, 0, 0
    for f in m["selected_files"]:
        p = f["path"]
        fp = base / p
        total += 1
        tb += int(f.get("bytes") or 0)
        if not fp.exists():
            files.append({"path": p, "status": "MISSING"})
            print("MISSING", p, flush=True)
            continue
        if f.get("publisher_lfs_sha256"):
            got = sha256_file(fp)
            good = got == f["publisher_lfs_sha256"].lower()
            method = "sha256-vs-publisher"
        elif f.get("publisher_git_blob_sha1"):
            good = blob_sha1(fp) == f["publisher_git_blob_sha1"].lower()
            got = None
            method = "git-blob-sha1-vs-publisher"
        else:
            good = fp.stat().st_size == int(f.get("bytes") or 0)
            got = None
            method = "size-only"
        ok += good
        rec = {"path": p, "bytes": fp.stat().st_size,
               "status": "VERIFIED" if good else "HASH_MISMATCH", "method": method}
        if got:
            rec["sha256"] = got
        files.append(rec)
        print(("VERIFIED" if good else "HASH_MISMATCH"), p, flush=True)
    ent = {"repo_id": repo, "revision_sha": rev, "source": "manifest-hash-verify",
           "status": "VERIFIED" if ok == total else "PARTIAL", "verified": ok,
           "total": total, "bytes": tb, "license": m.get("license_tag"),
           "group": "FRONTIER", "dry_run": False, "files": files}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"schema_version": 1, "entries": [ent]},
                              indent=2, ensure_ascii=False), encoding="utf-8")
    print("RESULT", ent["status"], f"{ok}/{total}", flush=True)


if __name__ == "__main__":
    main()
