"""Offline checks for current owner exclusions and fixed source references."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def read(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class R217(unittest.TestCase):
    def setUp(self):
        self.c = read("catalog/CURRENT.json")
        self.s = self.c["latest_r217_owner_guard_and_source_corroboration"]
        self.e = read(self.s["evidence"])
        self.ids = set(self.e["owner_excluded_ids"])

    def test_catalog_and_ledger(self):
        rows = read(self.c["materialized_catalog_path"])["items"]
        self.assertEqual(len(rows),self.c["expected"]["tracked"])
        active = [r for r in rows if r["portfolio_decision"] in ("select","conditional")]
        self.assertEqual(len(active),self.c["expected"]["active"])
        excluded = {r["repo_id"] for r in rows if r["portfolio_decision"]=="excluded"}
        self.assertTrue(self.ids.issubset(excluded))
        self.assertEqual(len(self.ids),10)  # R217 historical exact scope
        self.assertEqual(len(excluded),self.c["expected"]["by_decision"]["excluded"])
        q = read(self.c["priority_worklist_path"])
        self.assertEqual(set(q["user_removed_repo_ids"]),excluded)
        l = read(self.c["latest_reported_ledger_summary"]["path"])
        self.assertEqual(self.c["latest_reported_ledger_summary"]["reported_VERIFIED_models"],l["summary"]["models_verified"])
        self.assertEqual(self.c["latest_reported_ledger_summary"]["reported_bytes"],l["summary"]["bytes_verified_total"])
        self.assertEqual(read("queues/approved.json")["entries"],[])

    def test_excluded_rejected_even_with_old_approval(self):
        mod = load("preserve_execute")
        for repo in self.ids:
            self.assertFalse(mod.owner_exclusion_allows(repo.swapcase()))
            if "/" not in repo:
                continue
            t={"repo_id":repo,"rev":"a"*40,"files":[{"path":"model.safetensors","bytes":1,"sha256":"b"*64}]}
            entry=dict(repo_id=repo,revision_sha=t["rev"],approved=True,download_enabled=True,
                       approved_by_user=True,license_text_reviewed=True,parent_dependency_rights_reviewed=True,
                       approval_ref="synthetic regression only",files=t["files"])
            with tempfile.TemporaryDirectory() as td:
                p=Path(td)/"approval.json";p.write_text(json.dumps({"entries":[entry]}))
                self.assertIsNone(mod.approval_for(t,approval_path=p))
        self.assertTrue(mod.owner_exclusion_allows("Publisher/Original"))

    def test_fail_closed_missing_and_stale_revision(self):
        mod=load("preserve_execute")
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            p=root/"catalog"/"CURRENT.json"
            self.assertFalse(mod.owner_exclusion_allows("test/repo",p))
            p.parent.mkdir()
            (root/"queues").mkdir()
            p.write_text(json.dumps({"revision_id":"v-new","priority_worklist_path":"queues/proposed.json",
                       "latest_reported_ledger_summary":{"path":"catalog/execution/ledger.json"}}))
            (root/"queues"/"proposed.json").write_text(json.dumps({"source_revision":"v-old","user_removed_repo_ids":[]}))
            self.assertFalse(mod.owner_exclusion_allows("test/repo",p))

    def test_discovery_current(self):
        p,active=load("discover_next_waves").current_active_models(ROOT)
        self.assertEqual(p,ROOT/self.c["materialized_catalog_path"])
        self.assertFalse(self.ids.intersection(x["repo_id"] for x in active))
        self.assertIn("Horizon-Labs/pii-redactor-small",{x["repo_id"] for x in active})

    def test_corroborated_source(self):
        m=read(self.e["canonical_manifest"])
        self.assertEqual(sum(x["all_file_count"] for x in self.e["source_checks"]),42)
        self.assertEqual(sum(x["selected_file_count"] for x in self.e["source_checks"]),40)
        for a,b in zip(m["source_models"],self.e["source_checks"]):
            self.assertEqual((a["repo_id"],a["revision"],a["selected_source_reference_bytes"]),
                             (b["repo_id"],b["revision"],b["selected_reference_bytes"]))
            for h in b["verified_text_sha256"].values():self.assertRegex(h,r"^[0-9a-f]{64}$")
        self.assertFalse(m["download_approved"])
        self.assertIsNone(m["complete_dependency_inclusive_bytes"])

    def test_runtime_reference(self):
        r=self.e["pii_runtime_reference"]
        h=read(r["reference_manifest"]);p=read(r["shared_pool_manifest"])
        w={(x["filename"],x["bytes"],x["sha256"]) for x in h["wheel_records"].values()}
        self.assertEqual(len(w),42)
        self.assertTrue(w.issubset({(x["path"],x["bytes"],x["sha256"]) for x in p["objects"] if x["kind"]=="wheel"}))
        self.assertEqual(r["new_unique_wheel_reference_bytes"],0)
        self.assertFalse(r["compatibility_verified"])
        self.assertIsNone(r["complete_dependency_inclusive_bytes"])

    def test_empty_local_source_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            for scope in ("smaug","pii"):
                p=subprocess.run([sys.executable,"-B",str(ROOT/"scripts/verify_r217_capacity_held_local.py"),
                                  "--scope",scope,"--root",td],capture_output=True,text=True)
                self.assertEqual(p.returncode,2,p.stderr)
                self.assertFalse(json.loads(p.stdout)["file_identity_pass"])

if __name__=="__main__":unittest.main()
