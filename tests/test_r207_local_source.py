"""R207 regression: synthetic files only; no model payload or model execution."""
import hashlib
import importlib.util
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("r207",ROOT/"scripts/verify_r207_local_source.py")
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
def read(p):return json.loads((ROOT/p).read_text(encoding="utf-8"))
def row(path,b,git=False,wheel=False):
    return {"path":path,"bytes":len(b),"sha256":None if git else hashlib.sha256(b).hexdigest(),
            "git_blob_sha1":hashlib.sha1(("blob %d\0"%len(b)).encode()+b).hexdigest() if git else None,
            **({"inspect_wheel_metadata":True} if wheel else {})}
def scope(*rows):
    return {"id":"test","repo_id":"test/test","revision":"a"*40,"files":list(rows),"file_count":len(rows),"bytes":sum(x["bytes"] for x in rows)}
class LocalVerify(unittest.TestCase):
    def test_exact_and_same_length_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a").write_bytes(b"abc");(p/"b").write_bytes(b"xyz")
            s=scope(row("a",b"abc"),row("b",b"xyz",git=True))
            r=v.verify_scope(s,p)
            self.assertTrue(r["file_identity_pass"]);self.assertEqual(r["matched_bytes"],6)
            self.assertFalse(r["offline_restore_verified"]);self.assertFalse(r["download_approved"])
            (p/"a").write_bytes(b"abd")
            r=v.verify_scope(s,p);self.assertFalse(r["file_identity_pass"])
            self.assertEqual(r["files"][0]["status"],"HASH_MISMATCH")
    def test_missing_and_wrong_size(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"b").write_bytes(b"long")
            r=v.verify_scope(scope(row("a",b"abc"),row("b",b"x")),p)
            self.assertEqual([x["status"] for x in r["files"]],["MISSING","SIZE_MISMATCH"])
    def test_traversal_reserved_duplicate(self):
        for bad in ("../x","/x","a\\b","C:x","NUL.txt","a/../x","a."):
            with self.assertRaises(ValueError):v.validate(scope(row(bad,b"a")))
        with self.assertRaises(ValueError):v.validate(scope(row("A",b"a"),row("a",b"b")))
    def test_unknown_hash_fails_closed(self):
        f=row("a",b"x");f["sha256"]=None
        with self.assertRaises(ValueError):v.validate(scope(f))
    def test_symlink_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"target").write_bytes(b"x")
            try:(p/"link").symlink_to(p/"target")
            except OSError:self.skipTest("symlink unavailable")
            self.assertEqual(v.verify_scope(scope(row("link",b"x")),p)["files"][0]["status"],"UNSAFE")
    def test_lfs_payload_not_pointer(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);b=b"weights";(p/"w").write_bytes(b)
            self.assertTrue(v.verify_scope(scope(row("w",b)),p)["file_identity_pass"])
            (p/"w").write_bytes(b"pointer")
            self.assertFalse(v.verify_scope(scope(row("w",b)),p)["file_identity_pass"])
    def test_wheel_metadata_without_execution(self):
        pth="seislm-0.2.1-py3-none-any.whl";buf=io.BytesIO()
        with zipfile.ZipFile(buf,"w") as z:
            z.writestr("seislm-0.2.1.dist-info/METADATA","Name: seisLM\nVersion: 0.2.1\nRequires-Python: >=3.11\nRequires-Dist: numpy<2\n")
            z.writestr("seisLM/__init__.py","raise AssertionError('must never execute')\n")
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);b=buf.getvalue();(p/pth).write_bytes(b)
            r=v.verify_scope(scope(row(pth,b,wheel=True)),p)
            self.assertTrue(r["file_identity_pass"]);self.assertTrue(r["wheel_metadata_complete"])
            self.assertEqual(r["files"][0]["wheel_metadata"]["requires_dist"],["numpy<2"])
            b=b"not a wheel";(p/pth).write_bytes(b)
            r=v.verify_scope(scope(row(pth,b,wheel=True)),p)
            self.assertTrue(r["file_identity_pass"]);self.assertFalse(r["wheel_metadata_complete"])
    def test_committed_reference_and_current_gates(self):
        m=read("manifests/drafts/r207-2026-12-05-existing-three-assets-readonly.candidate.json")
        self.assertEqual(len(m["scopes"]),7)
        for s in m["scopes"]:v.validate(s)
        self.assertEqual(m["model_receipt_scope_bytes"],262772876)
        self.assertEqual(sum(s["file_count"] for s in m["scopes"][:3]),21)
        self.assertFalse(m["download_approved"]);self.assertFalse(m["model_execution_authorized"])
        old=read("catalog/readiness/v108-2026-12-05-r206-all247-gates.json")["records"]
        new=read("catalog/readiness/v108-2026-12-05-r207-all247-gates.json")
        self.assertEqual(len(new["records"]),247)
        self.assertEqual(new["summary"]["first_blocker_counts"],dict(Counter(x["first_blocker"] for x in new["records"])))
        self.assertEqual(new["summary"]["blocking_gate_counts"],dict(Counter(g for x in new["records"] for g in x["blocking_gates"])))
        for a,b in zip(old,new["records"]):
            self.assertEqual(a["repo_id"],b["repo_id"])
            self.assertEqual(a["blocking_gates"],b["blocking_gates"])
            self.assertFalse(b["download_approved"]);self.assertFalse(b["ready_to_acquire"])
if __name__=="__main__":unittest.main(verbosity=2)
