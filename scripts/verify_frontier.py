#!/usr/bin/env python3
"""Directly hash-verify already-downloaded frontier files against publisher hashes."""
import hashlib
import json
import urllib.request
from pathlib import Path

STORE = Path("D:/AI_VAULT/store/huggingface/model")
OUT = Path("D:/AI_VAULT/state/ledger/frontier-verify-ledger.json")
CHUNK = 1024 * 1024

TARGETS = {
    "RedHatAI/Inkling-2-Mini-speculator.dflash2": None,
    "Qwen/Qwen3-Reranker-4B": None,
    "Qwen/Qwen3.5-4B": None,
    "microsoft/Phi-4-mini-instruct": None,
    "openai/gpt-oss-20b": {
        ".gitattributes", "LICENSE", "README.md", "USAGE_POLICY",
        "chat_template.jinja", "config.json", "generation_config.json",
        "model-00000-of-00002.safetensors", "model-00001-of-00002.safetensors",
        "model-00002-of-00002.safetensors", "model.safetensors.index.json",
        "special_tokens_map.json", "tokenizer.json", "tokenizer_config.json"},
    "HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive": {
        ".gitattributes", "README.md",
        "Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf",
        "mmproj-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-BF16.gguf"},
    "ScottzillaSystems/qwen-image-edit-plus-nsfw-lora": None,
    "lopi999/Wan2.2-I2V_General-NSFW-LoRA": {
        ".gitattributes", "README.md",
        "NSFW-22-H-e8.safetensors", "NSFW-22-L-e8.safetensors"},
    "axiomofmind/Moss-image-nsfw-uncensored-lora-GGUF": {
        ".gitattributes", "LICENSE", "README.md", "SHA256SUMS", "conversion.json",
        "MOSS-Image-NSFW-Uncensored-LoRA-Alternative-1750-F16.gguf",
        "MOSS-Image-NSFW-Uncensored-LoRA-F16.gguf"},
    "nvidia/Alpamayo2-Edge-DFlash2": None,
}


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
    entries = []
    for repo, subset in TARGETS.items():
        req = urllib.request.Request(
            f"https://huggingface.co/api/models/{repo}?blobs=true",
            headers={"User-Agent": "verify/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            meta = json.load(r)
        rev = meta["sha"]
        base = STORE / repo.split("/")[0] / repo.split("/", 1)[1] / rev
        files, ok, total_bytes = [], 0, 0
        for s in meta.get("siblings", []):
            p = s.get("rfilename")
            if not p or (subset and p not in subset):
                continue
            size = int(s.get("size") or 0)
            if size <= 0:
                continue
            total_bytes += size
            fpath = base / p
            rec = {"path": p, "bytes": size}
            if not fpath.exists():
                rec["status"] = "MISSING"
            else:
                lfs = (s.get("lfs") or {}).get("sha256")
                blob = s.get("blobId")
                if lfs:
                    got = sha256_file(fpath)
                    rec.update(status="VERIFIED" if got == lfs.lower() else "HASH_MISMATCH",
                               method="sha256-vs-publisher", sha256=got)
                elif blob:
                    good = blob_sha1(fpath) == blob.lower()
                    rec.update(status="VERIFIED" if good else "HASH_MISMATCH",
                               method="git-blob-sha1-vs-publisher")
                else:
                    rec.update(status="VERIFIED" if fpath.stat().st_size == size else "HASH_MISMATCH",
                               method="size-only")
                if rec["status"] == "VERIFIED":
                    ok += 1
            files.append(rec)
            print(f"{repo} {rec['status']} {p}", flush=True)
        entries.append({
            "repo_id": repo, "revision_sha": rev,
            "source": "direct-hash-verify-vs-publisher",
            "status": "VERIFIED" if files and ok == len(files) else "PARTIAL",
            "verified": ok, "total": len(files), "bytes": total_bytes,
            "license": str((meta.get("cardData") or {}).get("license") or ""),
            "group": "FRONTIER", "dry_run": False, "files": files,
        })
    OUT.write_text(json.dumps({"schema_version": 1, "entries": entries},
                              indent=2, ensure_ascii=False), encoding="utf-8")
    for e in entries:
        print(e["status"], e["repo_id"], f"{e['verified']}/{e['total']}", flush=True)


if __name__ == "__main__":
    main()
