"""R208 metadata regression, uses packaging already installed in test environment.
No wheel download or installation, no model code or inference.
"""
import json
import unittest
from pathlib import Path
from collections import Counter
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.tags import cpython_tags, compatible_tags
from packaging.utils import canonicalize_name, parse_wheel_filename
ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads((ROOT/p).read_text(encoding="utf-8"))
def size(xs):return sum(x["bytes"] for x in xs)
def actual(x):return x.get("lfs_sha256") or x.get("observed_text_sha256")
def paths(xs):return {x["path"]:x for x in xs}
class R208(unittest.TestCase):
    def setUp(self):
        self.m=read("manifests/drafts/r208-2026-12-05-openthai-source-runtime-delta.candidate.json")
        self.e=read("catalog/research/2026-12-05-r208-openthai-revision-evidence.json")
    def test_checksum_and_tag_history(self):
        main,tag,canon,delta=self.e
        self.assertNotEqual(tag["requested_revision"],tag["api_reported_revision"])
        self.assertEqual(tag["api_reported_revision"],canon["requested_revision"])
        self.assertEqual(tag["files"],canon["files"])
        a,b=paths(main["files"]),paths(canon["files"])
        self.assertEqual({p for p in a if a[p]!=b[p]},{"README.md"})
        self.assertEqual(a["README.md"]["publisher_sha256sum"],actual(b["README.md"]))
        for snap,expected in ((main,["README.md"]),(tag,[]),(canon,[]),(delta,[])):
            self.assertEqual([x["path"] for x in snap["files"] if x.get("publisher_sha256sum") and x["publisher_sha256sum"]!=actual(x)],expected)
        self.assertFalse(self.m["checksum_reconciliation"]["publisher_main_checksum_file_preserved"] is False)
    def test_runtime_delta_no_weight_retransfer(self):
        a,b=paths(self.e[0]["files"]),paths(self.e[3]["files"])
        changed={p for p in a if a[p]!=b[p]}
        self.assertEqual(changed,{"README.md","SHA256SUMS","config.json","runtime/line_engine.py"})
        self.assertEqual(size([b[p] for p in changed]),123239)
        for p in a:
            if a[p].get("lfs_sha256"): self.assertEqual(a[p],b[p])
        self.assertFalse(self.m["runtime_v23_delta"]["independent_learned_state"])
        self.assertEqual(self.m["runtime_v23_delta"]["avoided_duplicate_reference_bytes"],size(b.values())-123239)
    def test_receipt_not_promoted(self):
        h=self.m["historical_receipt"]
        self.assertEqual((h["reported_files_verified"],h["publisher_files"]),(17,18))
        self.assertEqual(h["source_bytes"],size(self.m["publisher_files"]))
        self.assertTrue(h["count_mismatch_unresolved"])
        self.assertFalse(h["owner_live_hash_verified"])
        self.assertEqual(size(self.m["default_inference_reference_files"]),8360306)
    def test_wheel_dependency_closure(self):
        m=self.m;env=m["reference_environment"];w={canonicalize_name(x["name"]):x for x in m["wheel_references"]}
        self.assertEqual(len(w),13)
        tags=set(cpython_tags((3,11),platforms=["win_amd64"]))|set(compatible_tags((3,11),interpreter="cp311",platforms=["win_amd64"]))
        reached=set();todo=list(m["python_wheel_roots"]);edges=[]
        for machine in ("AMD64","amd64"):
            env=dict(env,platform_machine=machine);reached=set();todo=list(m["python_wheel_roots"]);edges=[]
            while todo:
                name=canonicalize_name(todo.pop())
                if name in reached:continue
                x=w[name];reached.add(name)
                n,v,_,ts=parse_wheel_filename(x["filename"])
                self.assertEqual(n,name);self.assertEqual(str(v),x["version"])
                self.assertTrue(tags&ts)
                if x["requires_python"]:self.assertTrue(SpecifierSet(x["requires_python"]).contains(env["python_full_version"]))
                for raw in x["requires_dist"]:
                    q=Requirement(raw)
                    if q.marker and not q.marker.evaluate(environment=env):continue
                    self.assertFalse(q.extras)
                    dep=canonicalize_name(q.name)
                    self.assertIn(dep,w)
                    self.assertTrue(q.specifier.contains(w[dep]["version"],prereleases=True),raw)
                    todo.append(dep);edges.append((name,dep))
            self.assertEqual(reached,set(w))
            self.assertEqual(set(edges),{
                ("opencv-python-headless","numpy"),
                ("onnxruntime","coloredlogs"),("onnxruntime","flatbuffers"),
                ("onnxruntime","numpy"),("onnxruntime","packaging"),
                ("onnxruntime","protobuf"),("onnxruntime","sympy"),
                ("sympy","mpmath"),("coloredlogs","humanfriendly"),
                ("humanfriendly","pyreadline3"),
            })
            self.assertEqual(len(edges),10)
        self.assertEqual(size(w.values()),m["wheel_reference_bytes"])
        self.assertEqual(m["wheel_references"],read("catalog/research/2026-12-05-r208-openthai-wheel-metadata.json"))
        old=read("manifests/drafts/r204b-2026-12-04-tinycast-wheel-metadata.candidate.json")["wheel_references"]
        shared=[x for x in w.values() if any(x["sha256"]==y["sha256"] and x["bytes"]==y["bytes"] and x["filename"]==y["filename"] for y in old)]
        self.assertEqual(len(shared),5);self.assertEqual(size(shared),m["shared_with_tinycast"]["reference_bytes"])
        self.assertEqual(m["wheel_reference_bytes"]-size(shared),m["shared_with_tinycast"]["remaining_wheel_reference_bytes_before_owner_reuse"])
        lock=(ROOT/"manifests/drafts/r208-2026-12-05-openthai-win-cp311-wheel-references.txt").read_text(encoding="utf-8")
        self.assertEqual({x for x in lock.splitlines() if not x.startswith("#")},{x["name"]+"=="+x["version"]+" --hash=sha256:"+x["sha256"] for x in w.values()})
    def test_current_gates_and_histogram(self):
        old=read("catalog/readiness/v108-2026-12-05-r208-all247-gates.json")["records"];new=read("catalog/readiness/v108-2026-12-05-r208b-all247-gates.json")
        self.assertEqual(len(new["records"]),247)
        self.assertEqual(new["summary"]["first_blocker_counts"],dict(Counter(x["first_blocker"] for x in new["records"])))
        self.assertEqual(new["summary"]["blocking_gate_counts"],dict(Counter(g for x in new["records"] for g in x["blocking_gates"])))
        for a,b in zip(old,new["records"]):
            self.assertEqual(a["blocking_gates"],b["blocking_gates"])
            if a["repo_id"]!="iapp/OpenThai2.2-OCR-Text-20261127":self.assertEqual(a,b)
            self.assertFalse(b["ready_to_acquire"]);self.assertFalse(b["download_approved"])
        for k in ("download_approved","download_enabled","model_execution_authorized","owner_physical_hash_verified","offline_restore_verified"):self.assertFalse(self.m[k])
        for k in ("complete_dependency_inclusive_bytes","actual_owner_incremental_bytes","final_selected_file_bytes"):self.assertIsNone(self.m[k])
if __name__=="__main__": unittest.main(verbosity=2)
