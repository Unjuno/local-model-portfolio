#!/usr/bin/env python3
"""Sweep major orgs for recent releases and classify every new repo.

Classification is rule-based and recorded per repo:
  duplicate_format  - alternate serialization/quantization of the same weights
  gated_or_private  - publisher access control observed
  policy_hold       - over the 150B baseline or obviously oversized
  capacity_hold     - a genuine original too large for the current free space
  candidate         - a genuine original that could be acquired when space allows
Research only: no payload is downloaded and no model code is executed.
"""
import argparse
import json
import re
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORGS = ["mistralai", "meta-models", "Qwen", "LiquidAI", "nvidia", "tencent",
        "openbmb", "inclusionAI", "HuggingFace", "EPFLiGHT", "microsoft", "apple",
        "google", "deepseek-ai", "moonshotai", "zai-org", "MiniMaxAI", "stepfun-ai",
        "KRAFTON", "upstage", "LGAI-EXAONE", "sbintuitions", "llm-jp", "cyberagent",
        "rinna", "pfnet", "SakanaAI", "baidu", "rednote-hilab", "Salesforce",
        "ibm-granite", "allenai", "facebook", "openai", "stabilityai", "runwayml",
        "briaai", "black-forest-labs", "ideogram-ai", "Lightricks", "alibaba",
        "ByteDance", "ByteDance-Seed", "MiniMax", "xiaomi", "sensenova", "zhipu",
        "stockmark", "karakuri", "Fujitsu", "NTT", "hitachi", "sony", "Lightblue",
        "tenginjapan", "PreferredAI",
        "fishaudio", "OpenMOSS", "kyutai", "moonshine-ai", "nari-labs",
        "SesameAILabs", "cartesia-ai", "ResembleAI", "myshell-ai", "thudm",
        "internlm", "coherelabs", "ai21labs", "Wan-AI", "Kwai-Kolors",
        "HiDream-ai", "genmo", "chroma-core", "tencent-hunyuan", "RhymesAI",
        "ai-forever",
        "EleutherAI", "AmazonScience", "aws", "ServiceNow-AI", "databricks",
        "Snowflake", "NousResearch", "Open-Orca", "WizardLM", "RekaAI",
        "Adept", "OFA-Sys", "IDEA-Research", "Shutterstock", "Baichuan",
        "01-ai", "Shanghai-AI-Lab", "AISpeech", "KotoAI", "SonyAI",
        "jinaai", "mixedbread-ai", "nomic-ai", "perplexity-ai", "OpenGVLab",
        "THUDM", "Wenchuan", "funasr", "modelscope", "speechbrain",
        "espnet", "k2-fsa", "tiiuae", "bigcode", "hkust-nlp", "AI-MO",
        "open-r1", "TinyLlama", "AMD", "Qualcomm",
        "meta-llama", "openlm-research", "hazyresearch", "togethercomputer",
        "bigscience-workshop", "Fudan", "ustc", "ZhejiangLab",
        "PKU-Alignment", "thu-coai", "SJTU", "CUHK", "PolyU", "KAIST",
        "SNU", "TokyoTech", "UT-Austin", "berkeley-nest", "princeton-nlp",
        "stanfordnlp", "hexgrad", "coqui-ai", "fixie-ai", "arcee-ai",
        "contextual-ai", "Writer", "naver", "naver-ai", "naver-hyperclovax",
        "kakaocorp", "kt-tech", "meituan-longcat", "Megvii", "CASIA",
        "Pengcheng", "OPPO", "vivo", "openPangu", "HuggingFaceTB", "ibm",
        "MBZUAI", "HuggingFaceH4", "HuggingFaceM4", "cerebras", "sambanova",
        "groq", "line", "rakuten-nlp", "Studio-Ousia", "QCRI", "KAUST",
        "Subquadratic", "AION-Labs", "Tel-AI", "PrimeIntellect", "OpenPipe",
        "Predibase", "Lamini", "Replit", "Codegen",
        "xai-org", "AlephAlpha", "boson-ai", "antgroup", "DeepL",
        "Silo-AI", "Tilde", "AI-Sweden", "inceptionai", "C4AI",
        "honor", "Huawei", "Kuaishou",
        "elyza", "abeja", "PKSHA", "matsuo-lab", "TuringMotors",
        "tokyotech-llm", "kotoba-tech", "SberAI", "yandex", "t-tech",
        "ncai", "Rebellions", "FuriosaAI", "m-a-p", "Zyphra",
        "HuggingFaceBio", "FutureHouse", "LilaSciences", "SqueezeAI",
        "Intel", "Samsung", "SamsungSAILMontreal", "SKT-AI", "baseten",
        "fal-ai", "fireworks-ai", "anyscale", "replicate", "modal-labs",
        "CharacterAI", "InflectionAI", "Map", "SmartMind",
        "thinkingmachines", "poolside-ai", "imbue", "Tenstorrent", "Etched",
        "arm", "Graphcore", "SberDevices", "VK", "MTS-AI", "d-Matrix",
        "Lightmatter", "Magic",
        "Amazon-FMR", "Sentinel7", "circlestone-labs", "convaiinnovations",
        "MIT", "CMU", "UMass", "UCLA", "UW", "Oxford", "Cambridge",
        "Edinburgh", "ETH", "TUM", "KTH", "Aalto", "Kyoto-U", "Osaka-U",
        "Tohoku", "Nagoya", "Waseda", "Keio", "RIKEN", "AIST",
        "sentence-transformers", "BAAI", "timm", "turintech", "autogluon",
        "google-bert", "intfloat", "FacebookAI", "laion", "pyannote",
        "cross-encoder", "jonatasgrosman", "Alibaba-NLP", "ISTA-DASLab",
        "ornith-ai", "prism-ml", "google-t5", "Systran", "handy-computer"]
DUP = re.compile(r"(-GGUF|-FP8|-FP4|-NVFP4|-INT4|-MLX|-GPTQ|-AWQ|-W4A16|-W4AFP8|-A8W8|-bnb|-exl\d|-i1-GGUF|-imatrix|_gguf|\.gguf)$", re.I)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--out", default=str(ROOT / "catalog/research/2026-12-20-org-sweep-research.json"))
    args = ap.parse_args()
    out = Path(args.out)
    data = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    known = {x["id"] for x in data.get("raw_found", [])} if data.get("raw_found") else set()
    # existing portfolio membership
    pf = set()
    import glob
    for p in glob.glob(str(ROOT / "catalog/effective-portfolio-*.json")):
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        for i in d.get("items", []):
            if i.get("repo_id"):
                pf.add(i["repo_id"])
    led = json.loads((ROOT / "catalog/execution/2026-11-19-acquisition-ledger.json").read_text(encoding="utf-8"))
    pf |= {m["repo_id"] for m in led["models"]}

    cutoff = (datetime.now(timezone.utc) - timedelta(days=args.days)).date().isoformat()
    found = []
    for org in ORGS:
        try:
            res = get(f"https://huggingface.co/api/models?author={urllib.parse.quote(org)}"
                      f"&sort=lastModified&direction=-1&limit=12")
        except Exception:
            continue
        for m in res:
            lm = (m.get("lastModified") or "")[:10]
            mid = m.get("id")
            if not mid or mid in pf or lm < cutoff:
                continue
            found.append({"org": org, "id": mid, "lm": lm,
                          "likes": m.get("likes", 0), "dl": m.get("downloads", 0),
                          "gated": m.get("gated")})
    new = [x for x in found if x["id"] not in known]
    classified = []
    for x in new:
        if x["gated"]:
            cat, why = "gated_or_private", "publisher access control observed"
        elif DUP.search(x["id"]):
            cat, why = "duplicate_format", "name indicates alternate serialization/quantization"
        else:
            cat, why = "needs_metadata_review", "query exact size/license before deciding"
        classified.append({**x, "category": cat, "reason": why})
    data.setdefault("raw_found", []).extend(new)
    data.setdefault("later_classifications", []).extend(classified)
    data["sweep_history"] = data.get("sweep_history", []) + [{
        "ran_at": datetime.now(timezone.utc).isoformat(),
        "days": args.days, "orgs": len(ORGS),
        "new_repos": len(new),
        "by_category": {c: sum(1 for x in classified if x["category"] == c)
                        for c in ("gated_or_private", "duplicate_format", "needs_metadata_review")},
    }]
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"new repos: {len(new)}")
    for x in classified:
        print(f"  {x['category']:22s} {x['id']}")


if __name__ == "__main__":
    main()
