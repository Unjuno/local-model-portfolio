import base64,copy,hashlib,json,pathlib,sys,tempfile,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import shared_runtime_pool as pool

class SharedRuntimePool(unittest.TestCase):
    def setUp(self):
        self.m=pool.checked()
    def test_exact_union(self):
        s=self.m['summary']
        self.assertEqual((s['profile_count'],s['logical_wheel_references'],s['unique_wheel_files']),(6,217,101))
        self.assertEqual((s['logical_wheel_bytes'],s['unique_wheel_bytes'],s['repeated_wheel_reference_bytes']),(996850738,492295285,504555453))
        self.assertEqual((s['native_metadata_and_installer_files'],s['native_metadata_and_installer_bytes'],s['total_unique_reference_bytes']),(4,53192026,545487311))
        self.assertEqual(len({x['sha256'] for x in self.m['objects']}),105)
        self.assertEqual(len({x['path'].casefold() for x in self.m['objects']}),105)
    def test_profile_boundaries(self):
        p=self.m['profiles']
        self.assertTrue(set(p['matrixformer']['wheel_sha256'])<set(p['tinycast']['wheel_sha256']))
        self.assertTrue(set(p['matrixformer']['wheel_sha256'])<set(p['tatr']['wheel_sha256']))
        pairs={frozenset([x['a'],x['b']]):x for x in self.m['pairwise_compatibility']}
        self.assertEqual(len(pairs),15)
        self.assertEqual(set(pairs[frozenset(['tinycast','seislm'])]['different_package_payloads']),{'numpy','huggingface-hub'})
        self.assertTrue(pairs[frozenset(['tinycast','toto4m'])]['different_python'])
        self.assertTrue(all(x['environment_merge_verified'] is False for x in pairs.values()))
    def test_source_evidence(self):
        e=pool.read(self.m['evidence'])
        for r in e['python_installer_references']:
            b=base64.b64decode(r['bundle_bytes_base64'],validate=True)
            self.assertEqual(hashlib.sha256(b).hexdigest(),r['sigstore_sha256'])
            self.assertEqual(len(b),r['sigstore_bytes'])
            d=json.loads(b)['messageSignature']['messageDigest']
            self.assertEqual(d['algorithm'],'SHA2_256')
            self.assertEqual(base64.b64decode(d['digest'],validate=True).hex(),r['publisher_sha256'])
            self.assertFalse(r['signature_verification_performed'])
        self.assertEqual({r['version'] for r in e['python_installer_references']},{'3.11.9','3.12.10'})
        self.assertTrue(all(x['decision']=='HOLD_OUTSIDE_CATALOG' for x in e['candidate_comparison']))
    def test_metadata_collision_rejected(self):
        h='a'*64
        w=dict(name='example',version='1',filename='example-1-py3-none-any.whl',bytes=4,sha256=h)
        p=dict(id='x',repo_id='test/x',python='3.11.9',source_manifest='a',source_manifest_sha256='b'*64,wheels=[w])
        q=copy.deepcopy(p);q.update(id='y',repo_id='test/y')
        for k,v in [('bytes',5),('sha256','c'*64),('filename','Example-1-py3-none-any.whl')]:
            z=copy.deepcopy(q);z['wheels'][0][k]=v
            with self.assertRaises(ValueError):pool.aggregate([p,z],{})
        z=copy.deepcopy(q);z['wheels'][0]['filename']='example-1-py2.py3-none-any.whl'
        with self.assertRaises(ValueError):pool.aggregate([p,z],{})
        z=copy.deepcopy(p);z['wheels'].append(w)
        with self.assertRaises(ValueError):pool.aggregate([z],{})
    def test_existing_root_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=pool.inspect(self.m,pathlib.Path(tmp))
            self.assertFalse(a['file_identity_pass'])
            self.assertEqual(a['missing_reference_bytes'],545487311)
            self.assertEqual(a['unverified_reference_bytes'],545487311)
            self.assertTrue(all(not r['all_reference_file_identities_match'] for r in a['profiles'].values()))
            self.assertFalse(a['download_approved'])
            self.assertIsNone(a['actual_owner_incremental_bytes'])
    def test_synthetic_identity_and_corruption(self):
        b=b'example-data'
        w=dict(name='sample',version='1',filename='sample-1-py3-none-any.whl',bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        p=dict(id='x',repo_id='test/x',python='3.11.9',source_manifest='a',source_manifest_sha256='a'*64,wheels=[w])
        q=copy.deepcopy(p);q.update(id='y',repo_id='test/y')
        m=copy.deepcopy(self.m);m.update(pool.aggregate([p,q],{}))
        with tempfile.TemporaryDirectory() as tmp:
            f=pathlib.Path(tmp)/w['filename'];f.write_bytes(b)
            a=pool.inspect(m,pathlib.Path(tmp))
            self.assertTrue(a['file_identity_pass'])
            self.assertEqual(a['matched_file_count'],1)
            self.assertTrue(all(r['all_reference_file_identities_match'] for r in a['profiles'].values()))
            f.write_bytes(b'X'+b[1:])
            a=pool.inspect(m,pathlib.Path(tmp))
            self.assertFalse(a['file_identity_pass'])
            self.assertEqual(a['files'][0]['status'],'HASH_MISMATCH')
            self.assertEqual(a['missing_reference_bytes'],0)
            self.assertEqual(a['unverified_reference_bytes'],len(b))
            m['download_approved']=True
            with self.assertRaises(ValueError):pool.inspect(m,pathlib.Path(tmp))
    def test_canonical_and_approval(self):
        c=pool.read('catalog/CURRENT.json')
        r=c['latest_r214_shared_runtime_pool']
        self.assertEqual(r['manifest_sha256'],pool.sha(pool.MANIFEST))
        self.assertEqual(r['summary'],self.m['summary'])
        self.assertEqual(len(r['profiles']),6)
        self.assertEqual(pool.read('queues/approved.json')['entries'],[])
        for k in ('download_approved','download_enabled','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):self.assertIs(self.m[k],False)
        for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','physical_savings_bytes','peak_staging_bytes'):self.assertIsNone(self.m[k])
if __name__=='__main__':unittest.main()
