#!/usr/bin/env python3
"""Resume Ornith, then acquire Ministral-3-14B-Reasoning (sharded format only)."""
import shutil
import subprocess
import sys
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
STAGE = Path("D:/_hftmp")
WD = Path(__file__).with_name("hf_watchdog.py")

MINISTRAL_FILES = [
    ".gitattributes", "README.md", "SYSTEM_PROMPT.txt", "chat_template.jinja",
    "config.json", "generation_config.json",
    "model-00001-of-00006.safetensors", "model-00002-of-00006.safetensors",
    "model-00003-of-00006.safetensors", "model-00004-of-00006.safetensors",
    "model-00005-of-00006.safetensors", "model-00006-of-00006.safetensors",
    "model.safetensors.index.json", "params.json", "processor_config.json",
    "special_tokens_map.json", "tekken.json", "tokenizer.json",
    "tokenizer_config.json",
]

TARGETS = [
    ("mradermacher/Ornith-1.5-9B-uncensored-GGUF",
     "6fd9d4f96fc8efe5032032a2635898f744903d01",
     [".gitattributes", "README.md", "Ornith-1.5-9B-uncensored.Q5_K_M.gguf"]),
    ("mistralai/Ministral-3-14B-Reasoning-2512",
     "5d85865c0abc856c74b7e34088d66660f3d6db40", MINISTRAL_FILES),
]


def main():
    STAGE.mkdir(parents=True, exist_ok=True)
    for repo, rev, files in TARGETS:
        dest = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
        stage = STAGE / repo.replace("/", "__")
        cmd = [sys.executable, str(WD), repo, rev, str(stage), *files]
        print(f"=== {repo} @ {rev[:10]} stage={stage} ===", flush=True)
        rc = subprocess.call(cmd)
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
    print("MISTRAL QUEUE COMPLETE", flush=True)


if __name__ == "__main__":
    main()
