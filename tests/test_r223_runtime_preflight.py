import copy
import hashlib
import pathlib
import sys
import tempfile
import unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
sys.dont_write_bytecode=True
import verify_r222_shared_runtime_union as v

class R223(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m,cls.audit=v.checked()

    def test_exact_union(self):
        s=self.audit["summary"]
        self.assertEqual((s["profile_count"],s["unique_wheel_files"],s["unique_native_reference_files"],s["total_unique_reference_bytes"]),(15,169,6,1010698395))
        self.assertEqual(self.audit["additional_cross_profile_reference_reuse_bytes"],12608406)
        self.assertEqual(len(self.m["sources"]),9)
        self.assertEqual(self.m["profiles"]["pulse"]["native_sha256"],[])
        self.assertEqual(self.m["profiles"]["pulse"]["platform"],"Linux x86_64")
        self.assertEqual(self.m["profiles"]["gigaedge-enhance"]["wheel_count"],0)

    def test_changed_source_and_registry(self):
        for mutate in [
            lambda d:d["ctsm"]["wheel_references"][0].__setitem__("bytes",None),
            lambda d:d["transcoda"]["wheels"][0].__setitem__("filename","../bad.whl"),
            lambda d:d["ctsm"]["wheel_references"][0].__setitem__("sha256","f"*64),
        ]:
            d=copy.deepcopy(v.frozen_sources(self.m));mutate(d)
            with self.assertRaises(ValueError):v.identity_union(self.m,d)
        m=copy.deepcopy(self.m);m["profiles"]["pulse"]["native_sha256"]=m["profiles"]["tinycast"]["native_sha256"]
        with self.assertRaises(ValueError):v.identity_union(m,v.frozen_sources(self.m))

    def guard_args(self):
        c=v.read("catalog/CURRENT.json")
        return [self.m,c,v.read(c["materialized_catalog_path"]),v.read(c["insurance_preparation_worklist_path"]),
            v.read(c["priority_worklist_path"]),v.read(c["latest_active_readiness_audit"]["summary_path"]),
            v.read("catalog/readiness/CURRENT.json"),v.read("catalog/estimates/CURRENT.json"),v.read("policies/limits.json"),v.read("queues/approved.json")]

    def test_current_guard(self):
        v.current_guard(*self.guard_args())
        for mutate in [
            lambda x:x[2]["items"].remove(next(y for y in x[2]["items"] if y["repo_id"]=="btrkeks/transcoda-v2.1")),
            lambda x:x[4]["user_removed_repo_ids"].append("btrkeks/transcoda-v2.1"),
            lambda x:x[6].__setitem__("source_ledger","old.json"),
            lambda x:x[8].__setitem__("minimum_free_bytes",0),
            lambda x:x[9]["entries"].append({"test":"unexpected"}),
            lambda x:next(y for y in x[5]["records"] if y["repo_id"]=="btrkeks/transcoda-v2.1").__setitem__("download_approved",True),
        ]:
            args=self.guard_args();mutate(args)
            with self.assertRaises(ValueError):v.current_guard(*args)

    def test_empty_real_registry(self):
        with tempfile.TemporaryDirectory() as a,tempfile.TemporaryDirectory() as b:
            z=v.inspect_roots(self.m,[pathlib.Path(a),pathlib.Path(b)])
            self.assertEqual(z["missing_reference_bytes"],1010698395)
            self.assertEqual(z["file_count"],175)
            self.assertEqual(z["matched_file_count"],0)
            self.assertEqual(len(z["root_observations"]),2)
            self.assertFalse(z["download_approved"])
            self.assertIsNone(z["actual_owner_incremental_bytes"])

    def test_multi_root_synthetic(self):
        def row(name,data):
            return dict(name=name,version="1",filename=name+"-1-py3-none-any.whl",bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        wa,wb=row("samplea",b"alpha"),row("sampleb",b"bravo")
        p=dict(id="a",repo_id="test/a",python="3.11.9",source_manifest="a",source_manifest_sha256="a"*64,wheels=[wa,wb])
        q=dict(p,id="b",repo_id="test/b",wheels=[wa])
        m=copy.deepcopy(self.m);m.update(v.legacy.aggregate([p,q],{}))
        with tempfile.TemporaryDirectory() as a,tempfile.TemporaryDirectory() as b:
            A,B=pathlib.Path(a),pathlib.Path(b)
            (A/wa["filename"]).write_bytes(b"alpha");(B/wb["filename"]).write_bytes(b"bravo")
            (B/wa["filename"]).write_bytes(b"alpha")
            z=v.inspect_roots(m,[A,B]);self.assertTrue(z["file_identity_pass"])
            self.assertEqual(z["matched_bytes"],10);self.assertEqual(z["matched_file_count"],2)
            self.assertEqual(z["files"][0]["matching_root_indices"],[0,1])
            (B/wa["filename"]).write_bytes(b"wrong")
            z=v.inspect_roots(m,[A,B]);self.assertTrue(z["file_identity_pass"])
            self.assertEqual(z["files"][0]["root_statuses"],["MATCH","HASH_MISMATCH"])
            (A/wa["filename"]).unlink()
            z=v.inspect_roots(m,[A,B]);self.assertFalse(z["file_identity_pass"])
            self.assertEqual(z["unverified_reference_bytes"],5);self.assertEqual(z["missing_reference_bytes"],0)
            (B/wa["filename"]).unlink()
            z=v.inspect_roots(m,[A,B]);self.assertEqual(z["missing_reference_bytes"],5)
            (B/wa["filename"]).symlink_to(B/"missing")
            z=v.inspect_roots(m,[A,B]);self.assertEqual(z["files"][0]["root_statuses"],["MISSING","UNSAFE"])
            with self.assertRaises(ValueError):v.inspect_roots(dict(m,download_approved=True),[A,B])
            z=v.inspect_roots(m,[A,B],"b");self.assertEqual(z["file_count"],1)

if __name__=="__main__":unittest.main()
