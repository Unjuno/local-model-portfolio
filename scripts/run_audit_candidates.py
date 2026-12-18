#!/usr/bin/env python3
"""Acquire two newly researched uncensored originals (one quantization each)."""
import shutil
import subprocess
import sys
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
STAGE = Path("D:/_hftmp")
WD = Path(__file__).with_name("hf_watchdog.py")

TARGETS = [
    ("mradermacher/Ornith-1.5-9B-uncensored-GGUF", "6fd9d4f96f",
     [".gitattributes", "README.md", "Ornith-1.5-9B-uncensored.Q5_K_M.gguf"]),
    ("DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF",
     "44338b9e1d",
     [".gitattributes", "README.md",
      "Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-MTP-Q8_0.gguf"]),
]


def full_rev(repo, short):
    import json
    import urllib.request
    req = urllib.request.Request(
        f"https://huggingface.co/api/models/{repo}?blobs=true",
        headers={"User-Agent": "runner/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["sha"]


def main():
    STAGE.mkdir(parents=True, exist_ok=True)
    for repo, short, files in TARGETS:
        rev = full_rev(repo, short)
        dest = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
        stage = STAGE / repo.replace("/", "__")
        cmd = [sys.executable, str(WD), repo, rev, str(stage), *files]
        print(f"=== {repo} @ {rev} stage={stage} ===", flush=True)
        rc = subprocess.call(cmd)
        print(f"=== {repo} watchdog rc={rc} ===", flush=True)
        if rc != 0:
            continue
        dest.mkdir(parents=True, exist_ok=True)
        for item in stage.iterdir():
            if item.name == ".cache":
                continue
            if item.is_dir():
                shutil.copytree(item, dest / item.name, dirs_exist_ok=True)
            else:
                shutil.copy2(item, dest / item.name)
        print(f"=== {repo} copied to store ===", flush=True)
        shutil.rmtree(stage, ignore_errors=True)
    print("AUDIT CANDIDATES COMPLETE", flush=True)


if __name__ == "__main__":
    main()
