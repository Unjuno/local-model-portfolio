#!/usr/bin/env python3
"""Sequential frontier queue via short staging paths.

Downloads each repo into D:\\_hftmp\\<short> with hf_watchdog (stall restart +
resume), then copies the finished files into the store destination. Short
paths avoid the flaky-drive/long-path stalls seen on direct store writes.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
STAGE = Path("D:/_hftmp")
WD = Path(__file__).with_name("hf_watchdog.py")

GPT_OSS_FILES = [
    ".gitattributes", "LICENSE", "README.md", "USAGE_POLICY",
    "chat_template.jinja", "config.json", "generation_config.json",
    "model-00000-of-00002.safetensors", "model-00001-of-00002.safetensors",
    "model-00002-of-00002.safetensors", "model.safetensors.index.json",
    "special_tokens_map.json", "tokenizer.json", "tokenizer_config.json",
]
HAUHAU_QWEN_FILES = [
    ".gitattributes", "README.md",
    "Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf",
    "mmproj-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-BF16.gguf",
]
WAN_FILES = [".gitattributes", "README.md",
             "NSFW-22-H-e8.safetensors", "NSFW-22-L-e8.safetensors"]
MOSS_FILES = [
    ".gitattributes", "LICENSE", "README.md", "SHA256SUMS", "conversion.json",
    "MOSS-Image-NSFW-Uncensored-LoRA-Alternative-1750-F16.gguf",
    "MOSS-Image-NSFW-Uncensored-LoRA-F16.gguf",
]

TARGETS = [
    ("RedHatAI/Inkling-2-Mini-speculator.dflash2",
     "f3eba5ec029eece91bf24092d4ce28a939bdd8e1", None),
    ("Qwen/Qwen3-Reranker-4B", "22e683669bc0f0bd69640a1354a6d0aebcfeede5", None),
    ("Qwen/Qwen3.5-4B", "851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a", None),
    ("microsoft/Phi-4-mini-instruct", "cfbefacb99257ffa30c83adab238a50856ac3083", None),
    ("openai/gpt-oss-20b", "6cee5e81ee83917806bbde320786a8fb61efebee", GPT_OSS_FILES),
    ("HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive",
     "c09cdbcdb1fefad6d335809d445621b5f5ba0c6e", HAUHAU_QWEN_FILES),
    ("ScottzillaSystems/qwen-image-edit-plus-nsfw-lora",
     "66e89e998dd4ea1a359c4bf0dd5e17d2f0b06ef0", None),
    ("lopi999/Wan2.2-I2V_General-NSFW-LoRA",
     "9fe7b18187b02e4bd403f353e5aeea130b471111", WAN_FILES),
    ("axiomofmind/Moss-image-nsfw-uncensored-lora-GGUF",
     "a21e2465ff6a3ba099439fa9b8c4af708ed19761", MOSS_FILES),
]


def main():
    STAGE.mkdir(parents=True, exist_ok=True)
    for repo, rev, files in TARGETS:
        dest = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
        stage = STAGE / repo.replace("/", "__")
        cmd = [sys.executable, str(WD), repo, rev, str(stage)]
        if files:
            cmd += files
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
    print("QUEUE2 COMPLETE", flush=True)


if __name__ == "__main__":
    main()
