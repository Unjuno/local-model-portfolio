import copy,hashlib,json,pathlib,sys,tempfile,unittest,collections
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import verify_r217_cosmos_shared_source as check

class CosmosSource(unittest.TestCase):
    def setUp(self):self.m=check.checked()
    def test_exact_source_scope(self):
        s=self.m['summary']
        self.assertEqual((s['logical_file_refs'],s['lfs_payload_refs'],s['unique_lfs_payloads'],s['explicit_receipt_sha256_refs']),(180,48,42,29))
        self.assertEqual((s['logical_source_bytes'],s['lfs_only_dedup_reference_bytes'],s['conservative_unique_source_bytes']),(95945053859,2842154004,93102899855))
        self.assertEqual(s['vae_duplicate_reference_bytes'],2818801200)
        self.assertEqual(s['non_lfs_file_refs'],132)
        self.assertEqual(s['transfer_outside_receipt_scope_bytes'],130570075)
        self.assertEqual(sorted(x['file_count'] for x in self.m['scopes']),[44,45,91])
    def test_transfer_exact_prior_scope(self):
        old=json.loads((ROOT/self.m['selected_transfer_source_reference']).read_text())
        old=next(x for x in old['publisher_model_sources'] if x['repo_id'].endswith('Sim-Transfer'))
        new=next(x for x in self.m['scopes'] if x['repo_id'].endswith('Sim-Transfer'))
        self.assertEqual(old['immutable_revision_sha'],new['revision'])
        self.assertEqual({(x['path'],x['bytes'],x['publisher_lfs_sha256'],x['git_blob_sha1']) for x in old['selected_files']},{(x['path'],x['bytes'],x['sha256'],x['git_blob_sha1'] or x['publisher_pointer_git_blob_sha1']) for x in new['files']})
    def test_owner_receipt_subset_not_promoted(self):
        for x in self.m['scopes']:
            self.assertFalse(x['receipt']['owner_live_reverified'])
            self.assertEqual(x['preservation_completion_level'],'L2')
            self.assertFalse(x['full_runtime_dependency_closure'])
        b=next(x for x in self.m['scopes'] if x['repo_id'].endswith('Sim-Bimanual'))
        self.assertEqual(b['receipt']['explicit_sha256_count'],7)
        self.assertEqual(sum(bool(x['sha256']) for x in b['files']),26)
    def test_no_runtime_or_approval(self):
        self.assertFalse(self.m['framework_reference']['runtime_abi_verified'])
        self.assertIsNone(self.m['framework_reference']['docker_image_digest'])
        self.assertFalse(self.m['rights']['owner_act_rights_verified'])
        self.assertFalse(self.m['download_approved'])
    def test_canonical_preserves_other_rows(self):
        c=json.loads((ROOT/'catalog/CURRENT.json').read_text())
        r=c['latest_r217_cosmos_shared_source']
        self.assertEqual(r['manifest_sha256'],hashlib.sha256((ROOT/check.MANIFEST).read_bytes()).hexdigest())
        ids={s['repo_id'] for s in self.m['scopes']}
        for old,new,k in [(r['prior_preparation'],'catalog/preparation/2026-12-06-insurance-bundles-v110-r217-cosmos.json','items'),(r['prior_queue'],'queues/proposed-v110-2026-12-06-r217-cosmos.json','candidates'),(r['prior_readiness'],'catalog/readiness/v110-2026-12-06-r217-cosmos-all243-gates.json','records')]:
            a=json.loads((ROOT/old).read_text())[k];b=json.loads((ROOT/new).read_text())[k]
            self.assertEqual(len(a),243);self.assertEqual(len(b),243)
            self.assertEqual([x for x in a if x['repo_id'] not in ids],[x for x in b if x['repo_id'] not in ids])
            self.assertTrue(all(x['download_approved'] is False for x in b))
            if k=='records':
                self.assertTrue(all(x['ready_to_acquire'] is False for x in b))
                for x in b:
                    if x['repo_id'] in ids:self.assertIn('ALL_RUNTIME_AND_LEARNED_DEPENDENCIES',x['blocking_gates'])
        self.assertEqual(json.loads((ROOT/'queues/approved.json').read_text())['entries'],[])
    def test_collision_and_pointer_rejected(self):
        s=copy.deepcopy(self.m['scopes'])
        f=next(x for x in s[0]['files'] if x['sha256'])
        f['git_blob_sha1']='a'*40
        with self.assertRaises(ValueError):check.census(s)
        s=copy.deepcopy(self.m['scopes']);v=next(x for x in s[0]['files'] if x['path']=='vae/diffusion_pytorch_model.safetensors');v['bytes']+=1;s[0]['bytes']+=1
        with self.assertRaises(ValueError):check.census(s)
    def test_synthetic_cross_scope_reuse(self):
        data=b'synthetic-content';h=hashlib.sha256(data).hexdigest()
        def scope(id):return {'id':id,'repo_id':'test/'+id,'revision':'a'*40,'files':[dict(path='weight.bin',bytes=len(data),sha256=h,git_blob_sha1=None)],'file_count':1,'bytes':len(data)}
        m=copy.deepcopy(self.m);m['scopes']=[scope('a'),scope('b')]
        with tempfile.TemporaryDirectory() as d:
            a=pathlib.Path(d)/'a';b=pathlib.Path(d)/'b';a.mkdir();b.mkdir()
            (a/'weight.bin').write_bytes(data)
            out=check.inspect(m,{'a':str(a),'b':str(b)})
            self.assertEqual(out['matching_lfs_payload_identities'],1)
            self.assertTrue(out['profile_reference_coverage']['a']['all_reference_files_match_at_this_root'])
            self.assertFalse(out['profile_reference_coverage']['b']['all_reference_files_match_at_this_root'])
            self.assertEqual(out['profile_reference_coverage']['b']['other_verified_content_reference_bytes'],len(data))
            self.assertFalse(out['all_three_explicit_roots_pass'])
            self.assertIsNone(out['physical_savings_bytes'])
            (a/'weight.bin').write_bytes(b'X'+data[1:])
            out=check.inspect(m,{'a':str(a),'b':str(b)})
            self.assertEqual(out['matching_lfs_payload_identities'],0)
            self.assertEqual(out['profile_reference_coverage']['b']['other_verified_content_reference_bytes'],0)
if __name__=='__main__':unittest.main()
