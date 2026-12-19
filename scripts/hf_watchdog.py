#!/usr/bin/env python3
"""Watchdog around `hf download` for a flaky external drive.

Runs hf download, watches the on-disk size of the destination, and if no
progress occurs for STALL_SECONDS, kills the hung child and restarts it.
hf resumes from .incomplete files, so no transferred bytes are lost.
Exits successfully when hf returns 0 or every expected file is present.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

STALL_SECONDS = 420
WORKERS = os.environ.get("HF_MAX_WORKERS", "1")
MAX_RESTARTS = 60


def tree_bytes(root):
    total = 0
    for r, _, fs in os.walk(root):
        for f in fs:
            try:
                total += os.path.getsize(os.path.join(r, f))
            except OSError:
                pass
    return total


def expected_files(repo, rev):
    url = f"https://huggingface.co/api/models/{repo}/revision/{rev}?blobs=true"
    req = urllib.request.Request(url, headers={"User-Agent": "watchdog/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return [s["rfilename"] for s in json.load(r).get("siblings", [])]


def complete(dest, names):
    return all((dest / n).exists() for n in names)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("revision")
    ap.add_argument("local_dir")
    ap.add_argument("files", nargs="*", help="optional subset of filenames to download")
    args = ap.parse_args()
    dest = Path(args.local_dir)
    dest.mkdir(parents=True, exist_ok=True)
    names = list(args.files) if args.files else expected_files(args.repo, args.revision)
    env = dict(os.environ, HF_HOME="D:\\_hfhome")
    for attempt in range(1, MAX_RESTARTS + 1):
        if complete(dest, names):
            print(f"ALL {len(names)} FILES PRESENT", flush=True)
            return 0
        print(f"=== attempt {attempt}: starting hf download ===", flush=True)
        cmd = ["hf", "download", args.repo, *names, "--revision", args.revision,
               "--local-dir", str(dest), "--max-workers", WORKERS]
        child = subprocess.Popen(
            cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        last_size, last_change = tree_bytes(dest), time.time()
        while child.poll() is None:
            time.sleep(30)
            size = tree_bytes(dest)
            if size != last_size:
                last_size, last_change = size, time.time()
            elif time.time() - last_change > STALL_SECONDS:
                print(f"stalled {int(time.time()-last_change)}s; restarting", flush=True)
                child.kill()
                child.wait()
                break
        rc = child.poll()
        if rc == 0 and complete(dest, names):
            print("hf completed successfully", flush=True)
            return 0
        time.sleep(10)
        # clear stale zero-byte locks left by the killed child
        for p in dest.rglob("*.lock"):
            try:
                if p.stat().st_size == 0:
                    p.unlink()
            except OSError:
                pass
    print("MAX RESTARTS REACHED", flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
