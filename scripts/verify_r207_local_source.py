#!/usr/bin/env python3
"""R207 explicit-scope, read-only local file identity checks. Python >=3.10 stdlib.
No network, download, extraction, publisher code execution, deletion or writes.
Use a stable, trusted archive directory. This is not an adversarial filesystem sandbox.
A file identity match is NOT an L5/L6, legal, capacity, or acquisition authorization.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import zipfile
from email.parser import BytesParser
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[1] / "manifests/drafts/r207-2026-12-05-existing-three-assets-readonly.candidate.json"
CHUNK = 4 * 1024 * 1024
MAX_METADATA = 1024 * 1024
BAD = re.compile(r'[<>:"|?*\\\x00-\x1f]')
RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)", re.I)
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")

def parts(p):
    if not isinstance(p, str) or not p:
        raise ValueError("invalid relative path")
    xs = p.split("/")
    if any(not x or x in (".", "..") or BAD.search(x) or x[-1] in " ." or RESERVED.match(x) for x in xs):
        raise ValueError("unsafe or nonportable relative path")
    return xs

def validate(scope):
    if not HEX40.fullmatch(scope["revision"]):
        raise ValueError("invalid source revision")
    files = scope["files"]
    if not files:
        raise ValueError("empty file scope")
    seen = set()
    for f in files:
        parts(f["path"])
        key = f["path"].casefold()
        if key in seen:
            raise ValueError("duplicate or case-colliding path")
        seen.add(key)
        if type(f["bytes"]) is not int or f["bytes"] < 0:
            raise ValueError("invalid file size")
        a, b = f.get("sha256"), f.get("git_blob_sha1")
        if not (a or b) or (a is not None and not HEX64.fullmatch(a)) or (b is not None and not HEX40.fullmatch(b)):
            raise ValueError("invalid or missing file hash")
        if f.get("inspect_wheel_metadata") and (not a or not f["path"].endswith(".whl")):
            raise ValueError("wheel inspection requires exact SHA256")
    if scope["file_count"] != len(files) or scope["bytes"] != sum(f["bytes"] for f in files):
        raise ValueError("scope totals mismatch")

def is_link(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))

def safe_root(root):
    p = Path(os.path.abspath(os.fspath(root)))
    for q in [*reversed(p.parents), p]:
        s = q.lstat()
        if is_link(s) or not stat.S_ISDIR(s.st_mode):
            raise ValueError("root or ancestor is a link or not a directory")
    return p

def safe_file(root, name):
    p = root
    xs = parts(name)
    for i, x in enumerate(xs):
        p = p / x
        s = p.lstat()
        if is_link(s):
            raise ValueError("symlink/reparse point refused")
        if i < len(xs)-1 and not stat.S_ISDIR(s.st_mode):
            raise ValueError("non-directory ancestor")
        if i == len(xs)-1 and not stat.S_ISREG(s.st_mode):
            raise ValueError("nonregular file refused")
    return p, s

def same_stat(a,b):
    return (a.st_dev, a.st_ino, a.st_size, a.st_mtime_ns, a.st_ctime_ns) == (b.st_dev, b.st_ino, b.st_size, b.st_mtime_ns, b.st_ctime_ns)

def wheel_metadata(fileobj, expected):
    # Parse only bounded .dist-info/METADATA from hash-verified bytes, never extract/import.
    with zipfile.ZipFile(fileobj) as z:
        infos = [i for i in z.infolist() if re.fullmatch(r"[^/]+\.dist-info/METADATA", i.filename)]
        if len(infos) != 1 or infos[0].file_size > MAX_METADATA:
            raise ValueError("missing, ambiguous or oversized wheel METADATA")
        with z.open(infos[0]) as f:
            b = f.read(MAX_METADATA+1)
        if len(b) > MAX_METADATA:
            raise ValueError("oversized wheel METADATA")
        msg = BytesParser().parsebytes(b)
        name, version = msg.get("Name"), msg.get("Version")
        if (name or "").lower().replace("-", "_") != "seislm" or version != "0.2.1" or expected != "seislm-0.2.1-py3-none-any.whl":
            raise ValueError("unexpected wheel identity")
        return {"name":name,"version":version,"requires_python":msg.get("Requires-Python"),"requires_dist":msg.get_all("Requires-Dist", [])}

def check_file(root, f):
    out = {"path":f["path"],"expected_bytes":f["bytes"]}
    try:
        p, before = safe_file(root, f["path"])
        if before.st_size != f["bytes"]:
            return dict(out, status="SIZE_MISMATCH", observed_bytes=before.st_size)
        # POSIX nofollow on leaf where available, plus path checks on all systems.
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(p, flags)
        with os.fdopen(fd, "rb") as stream:
            opened = os.fstat(stream.fileno())
            if not same_stat(before, opened):
                return dict(out,status="CHANGED_DURING_CHECK")
            h256 = hashlib.sha256() if f.get("sha256") else None
            git = hashlib.sha1() if f.get("git_blob_sha1") else None
            if git:
                git.update(("blob %d\0" % f["bytes"]).encode("ascii"))
            n = 0
            for b in iter(lambda:stream.read(CHUNK),b""):
                n += len(b)
                if h256: h256.update(b)
                if git: git.update(b)
            if n != f["bytes"] or not same_stat(opened, os.fstat(stream.fileno())):
                return dict(out,status="CHANGED_DURING_CHECK")
            if (h256 and h256.hexdigest()!=f["sha256"]) or (git and git.hexdigest()!=f["git_blob_sha1"]):
                return dict(out,status="HASH_MISMATCH")
            if f.get("inspect_wheel_metadata"):
                try:
                    stream.seek(0)
                    out["wheel_metadata"] = wheel_metadata(stream, f["path"])
                except (ValueError, OSError, RuntimeError, zipfile.BadZipFile) as e:
                    out["wheel_metadata_error"] = type(e).__name__
            if not same_stat(opened,os.fstat(stream.fileno())):
                return dict(out,status="CHANGED_DURING_CHECK")
        _, after = safe_file(root, f["path"])
        if not same_stat(before,after):
            return dict(out,status="CHANGED_DURING_CHECK")
        return dict(out,status="MATCH")
    except FileNotFoundError:
        return dict(out,status="MISSING")
    except ValueError:
        return dict(out,status="UNSAFE")
    except OSError as e:
        return dict(out,status="ERROR",error_type=type(e).__name__)

def verify_scope(scope, root, floor=200000000000):
    validate(scope)
    root = safe_root(root)
    rows = [check_file(root,f) for f in scope["files"]]
    matched = [x for x in rows if x["status"]=="MATCH"]
    return {"scope_id":scope["id"],"repo_id":scope["repo_id"],"revision":scope["revision"],"file_count":len(rows),
            "matched_file_count":len(matched),"matched_bytes":sum(x["expected_bytes"] for x in matched),
            "scope_bytes":scope["bytes"],"file_identity_pass":len(matched)==len(rows),
            "wheel_metadata_complete":all("wheel_metadata_error" not in x for x in rows) and all(not f.get("inspect_wheel_metadata") or "wheel_metadata" in x for f,x in zip(scope["files"],rows)),
            "volume_free_bytes_observed":shutil.disk_usage(root).free,"minimum_free_bytes_policy":floor,
            "offline_restore_verified":False,"model_execution_authorized":False,"download_approved":False,
            "notes":"Only listed local files checked, no archive total or staging/rights/runtime verification. Extra files are not scanned or deleted.",
            "files":rows}

def main():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if m["download_approved"] or m["download_enabled"] or m["model_execution_authorized"]:
        raise ValueError("read-only manifest unexpectedly authorizes operations")
    by = {x["id"]:x for x in m["scopes"]}
    if len(by) != len(m["scopes"]):
        raise ValueError("duplicate scope")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scope",choices=sorted(by),required=True)
    p.add_argument("--root",type=Path,required=True,help="explicit existing scope directory; no search")
    a = p.parse_args()
    try:
        result = verify_scope(by[a.scope], a.root, m["minimum_free_bytes"])
    except (ValueError, OSError) as e:
        print(json.dumps({"file_identity_pass":False,"error":type(e).__name__,"download_approved":False}))
        return 2
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0 if result["file_identity_pass"] and result["wheel_metadata_complete"] else 2

if __name__=="__main__":
    sys.exit(main())
