#!/usr/bin/env python3
"""Sequentially acquire a plan via short staging + watchdog, then move to store.

Usage: python scripts/run_plan_queue.py <plan.json> <approval.json>
Each repo is downloaded into D:\\_hftmp\\<repo> and moved into the store on
success. One repo at a time (external HDD).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
STAGE = Path("D:/_hftmp")
WD = Path(__file__).with_name("hf_watchdog.py")


def main():
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    STAGE.mkdir(parents=True, exist_ok=True)
    for c in plan["candidates"]:
        repo, rev = c["repo_id"], c["revision_sha"]
        dest = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
        stage = STAGE / repo.replace("/", "__")
        print(f"=== {repo} @ {rev[:10]} stage={stage} ===", flush=True)
        rc = subprocess.call([sys.executable, str(WD), repo, rev, str(stage)])
        print(f"=== {repo} watchdog rc={rc} ===", flush=True)
        if rc != 0:
            continue
        dest.mkdir(parents=True, exist_ok=True)
        for item in stage.iterdir():
            if item.name == ".cache":
                continue
            target = dest / item.name
            if item.is_dir():
                shutil.copytree(item, target, dirs_exist_ok=True)
            else:
                shutil.copy2(item, target)
        print(f"=== {repo} copied to store ===", flush=True)
        shutil.rmtree(stage, ignore_errors=True)
    print("PLAN QUEUE COMPLETE", flush=True)


if __name__ == "__main__":
    main()
