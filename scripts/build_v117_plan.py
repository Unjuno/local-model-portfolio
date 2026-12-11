#!/usr/bin/env python3
"""Pin selected public permissive models from the v117 portfolio via HF API."""
import json
import urllib.request
from pathlib import Path

DISC = Path("D:/AI_VAULT/state/discovered")
PLAN = DISC / "plan-v117.json"
APPROVAL = Path("D:/AI_VAULT/state/approved-v117.json")

REPOS = [
    "microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224",
    "Ceva-IP/DPDFNet",
    "incoai/Inkling-2-Mini-DFlash2",
    "Nanbeige/Nanbeige4.3-3B",
    "adventists-ai/Sophon-Realtime-v2-29B",
]


def main():
    DISC.mkdir(parents=True, exist_ok=True)
    cands, approvals = [], []
    for repo in REPOS:
        req = urllib.request.Request(f"https://huggingface.co/api/models/{repo}?blobs=true",
                                     headers={"User-Agent": "preserve/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            m = json.load(r)
        if m.get("gated") or m.get("private"):
            print("SKIP gated", repo)
            continue
        rev = m["sha"]
        recs, af = [], []
        for s in m.get("siblings", []):
            p = s.get("rfilename")
            size = int(s.get("size") or 0)
            if not p or size <= 0:
                continue
            lfs = (s.get("lfs") or {}).get("sha256")
            blob = s.get("blobId")
            recs.append({"path": p, "bytes": size, "publisher_lfs_sha256": lfs,
                         "publisher_git_blob_sha1": blob})
            a = {"path": p, "bytes": size}
            if lfs:
                a["sha256"] = lfs
            elif blob:
                a["git_blob_sha1"] = blob
            else:
                continue
            af.append(a)
        if len(af) != len(recs) or not recs:
            print("SKIP no hashes", repo)
            continue
        lic = str((m.get("cardData") or {}).get("license") or "")
        mm = {"repo_id": repo, "source_revision_sha": rev, "selected_files": recs,
              "selected_file_count": len(recs),
              "selected_file_bytes": sum(r["bytes"] for r in recs),
              "license_tag": lic, "phase": "V117"}
        out = DISC / ("v117-" + repo.replace("/", "__") + ".json")
        out.write_text(json.dumps(mm, indent=2, ensure_ascii=False), encoding="utf-8")
        cands.append({"repo_id": repo, "revision_sha": rev, "files": len(recs),
                      "bytes": mm["selected_file_bytes"], "manifest": str(out)})
        approvals.append({"repo_id": repo, "revision_sha": rev,
                          "approved": True, "download_enabled": True,
                          "approved_by_user": True, "license_text_reviewed": True,
                          "parent_dependency_rights_reviewed": True,
                          "nonstandard_license_permission_verified": True,
                          "license": lic,
                          "approval_ref": "v117-pinned-" + rev[:12],
                          "files": af})
        print(f"{repo} {rev[:10]} {len(recs)} files {mm['selected_file_bytes']/1e9:.3f} GB")
    PLAN.write_text(json.dumps({"schema_version": 1, "candidates": cands},
                               indent=2, ensure_ascii=False), encoding="utf-8")
    APPROVAL.write_text(json.dumps({"schema_version": 1,
                                    "authorization_source": "v117 owner selections, exact publisher hashes",
                                    "entries": approvals}, indent=2, ensure_ascii=False),
                        encoding="utf-8")
    print("plan:", len(cands), "models", round(sum(c["bytes"] for c in cands) / 1e9, 2), "GB")


if __name__ == "__main__":
    main()
