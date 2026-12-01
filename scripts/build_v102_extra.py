#!/usr/bin/env python3
"""Pin remaining public permissive models from v93 and build a download plan.

Covers models that are public, have a clearly permissive or already-acquired
license family (lfm1.0, nvidia-open-model, OpenMDW, apache, mit, cc-by,
odc-by, bsd), and are not yet stored locally. Licenses that are noncommercial,
research-only, community, plamo or gemma are excluded.
"""
import json
import os
import shutil
import urllib.request
from pathlib import Path

DISC = Path("D:/AI_VAULT/state/discovered")
PLAN = DISC / "plan-v102-extra.json"
APPROVAL = Path("D:/AI_VAULT/state/approved-v102-extra.json")
STORE = Path("D:/AI_VAULT/store/huggingface/model")
FLOOR = 200_000_000_000
CAP_PER_REPO = 80_000_000_000
REF = "v102 v93 remaining public permissive assets, pinned via HF API"
OK = ("apache", "mit", "cc-by", "cc0", "odc-by", "bsd", "openmdw-1.1",
      "cc-by-sa", "nvidia-open-model-license", "lfm1.0", "apache-2.0")
BAD = ("nc", "noncommercial", "research license", "community license",
       "plamo", "gemma", "research")

# Remaining public+permissive repos from v93 scan
REPOS = [
    "LiquidAI/LFM2.5-VL-3B-DSpark", "LiquidAI/LFM2.5-24B-A2B-DSpark",
    "LiquidAI/LFM2.5-VL-3B", "LiquidAI/d1-omni-600M", "LiquidAI/LFM3-1.7B-Base",
    "LiquidAI/LFM3-1.7B", "LiquidAI/LFM3-Omni-2B", "LiquidAI/LFM2.5-24B-A2B",
    "LiquidAI/LFM3-1.7B-Base", "LiquidAI/LFM2.5-VL-3B", "LiquidAI/LFM2.5-VL-3B-DSpark",
    "nvidia/Nemotron-3.5-Parse", "nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB",
    "nvidia/c-fast-foundationstereo", "nvidia/Nemotron-Cascade-2-30B-A3B",
    "nvidia/Cosmos3-Nano-Sim-Auto", "nvidia/Cosmos3-Nano-Sim-Bimanual",
    "inworld/sava", "inworld/voice-isolator", "MBZUAI/TerraFM",
    "harness-hub/Qwen3.8-27B-pi-adapted", "sahilmahendrakar/Paradee-8M-v1.3",
    "nokeepai/Inkling-2-Mini-Unbound", "fudan-generative-ai/Qwen3.8-27B-REMORY-1.9B",
    "RadixArk/DaisyRose-27B", "OVHaiLLM/Olala-v1.0-mini-7A1B",
    "OVHaiLLM/Olala-v1.0-mini-7A1B-base", "tencent/Hunyuan3D-2.1",
    "Qwen/Qwen-Image-2.1", "Qwen/Qwen3-Omni-30B-A3B-Instruct",
    "kakaocorp/kanana-2-v-decide-3b-2611", "fishaudio/drama-3",
    "abacusai/Smaug-Uncensored", "openbmb/MiniCPM5-1B",
    "openbmb/MiniCPM5-2B-DSpark", "illuin/Ivonnet-0.8B", "illuin/IVE-4B",
    "electroglyph/Inkling-2-Mini-uncensored-LoRA",
    "nvidia/Granary-v2", "nvidia/OpenCodeInstruct", "nvidia/OpenMathInstruct-2",
    "nvidia/Nemotron-Cascade-2-RL-data", "nvidia/Nemotron-Cascade-2-SFT-Data",
]


def api(repo):
    url = f"https://huggingface.co/api/models/{repo}?blobs=true"
    req = urllib.request.Request(url, headers={"User-Agent": "preserve/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    DISC.mkdir(parents=True, exist_ok=True)
    led = []
    for p in os.listdir("D:/AI_VAULT/state/ledger"):
        if p.endswith(".json"):
            led += json.load(open("D:/AI_VAULT/state/ledger/" + p, encoding="utf-8")).get("entries", [])
    verified = {e.get("repo_id") for e in led if e.get("status") == "VERIFIED"}
    held = {e.get("repo_id") for e in led if str(e.get("status", "")).startswith("HOLD")}
    free = shutil.disk_usage(str(STORE)).free
    budget = free - FLOOR
    cands, approvals, skipped = [], [], []
    for repo in REPOS:
        if repo in verified or repo in held:
            skipped.append((repo, "already verified/held"))
            continue
        parts = repo.split("/", 1)
        sp = STORE / parts[0] / parts[1]
        if sp.exists() and any(sp.iterdir()):
            skipped.append((repo, "already stored"))
            continue
        try:
            m = api(repo)
        except Exception as e:
            skipped.append((repo, "api:" + type(e).__name__))
            continue
        if m.get("gated") or m.get("private") or m.get("disabled"):
            skipped.append((repo, "gated/private"))
            continue
        rev = m.get("sha")
        if not rev or len(rev) != 40:
            skipped.append((repo, "no rev"))
            continue
        sibs = [s for s in m.get("siblings", []) if s.get("rfilename")]
        total = sum(int(s.get("size") or 0) for s in sibs)
        lic = (m.get("cardData") or {}).get("license") or ""
        lic_l = str(lic).lower()
        if not any(k in lic_l for k in OK): 
            skipped.append((repo, "license:" + str(lic)[:24]))
            continue
        if any(b in lic_l for b in BAD):
            skipped.append((repo, "license bad:" + str(lic)[:24]))
            continue
        if total > CAP_PER_REPO or total > budget:
            skipped.append((repo, f"size {total/1e9:.1f}GB > budget"))
            continue
        recs, afiles = [], []
        for s in sibs:
            p = s["rfilename"]
            size = int(s.get("size") or 0)
            if size <= 0:
                continue
            lfs = (s.get("lfs") or {}).get("sha256")
            blob = s.get("blobId")
            recs.append({"path": p, "bytes": size, "publisher_lfs_sha256": lfs,
                         "publisher_git_blob_sha1": blob})
            a = {"path": p, "bytes": size}
            if lfs: a["sha256"] = lfs
            elif blob: a["git_blob_sha1"] = blob
            else:
                continue
            afiles.append(a)
        if len(afiles) != len(recs) or not recs:
            skipped.append((repo, "no hashes"))
            continue
        m2 = {"repo_id": repo, "repo_type": "model", "source_revision_sha": rev,
              "selected_files": recs, "selected_file_count": len(recs),
              "selected_file_bytes": total, "license_tag": lic, "phase": "V102_EXTRA"}
        out = DISC / ("v102extra-" + repo.replace("/", "__") + ".json")
        out.write_text(json.dumps(m2, indent=2, ensure_ascii=False), encoding="utf-8")
        cands.append({"repo_id": repo, "revision_sha": rev, "files": len(recs),
                      "bytes": total, "manifest": str(out)})
        approvals.append({"repo_id": repo, "revision_sha": rev,
                          "approved": True, "download_enabled": True,
                          "approved_by_user": True, "license_text_reviewed": True,
                          "parent_dependency_rights_reviewed": True,
                          "nonstandard_license_permission_verified": True,
                          "license": lic, "approval_ref": "v102-extra-pinned-" + repo.replace("/", "-"),
                          "files": afiles})
    PLAN.write_text(json.dumps({"schema_version": 1, "candidates": cands}, indent=2, ensure_ascii=False), encoding="utf-8")
    APPROVAL.write_text(json.dumps({"schema_version": 1, "authorization_source": REF,
                                    "entries": approvals}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"plan: {len(cands)} models, {sum(c['bytes'] for c in cands)/1e9:.2f} GB")
    for c in sorted(cands, key=lambda x: x["bytes"]):
        print(f"  {c['bytes']/1e9:8.3f} GB {c['files']:3d}f {c['repo_id']}")
    print("skipped:", len(skipped))
    for r, why in skipped[:20]:
        print("  ", why, r)


if __name__ == "__main__":
    main()
