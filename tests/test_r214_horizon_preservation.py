"""Static reference, receipt, dependency and fail-closed regression; never loads a model."""
import collections,copy,json,pathlib,re,subprocess,sys,tempfile,unittest
from test_r210_tatr_runtime import norm,matches
ROOT=pathlib.Path(__file__).resolve().parents[1]
M='manifests/drafts/r214-2026-12-05-horizon-reranker-runtime-reference.candidate.json'
R='Horizon-Labs/multilingual-reranker-small'
def read(p):return json.loads((ROOT/p).read_text())
def closure(m):
    w=m['wheel_records'];seen=set();todo=list(m['roots'])
    while todo:
        n=todo.pop()
        if n in seen:continue
        assert n in w,n
        seen.add(n)
        for r in w[n]['active_requires_dist']:
            name,s=re.fullmatch(r'([\w.-]+)\s*(.*)',r.split(';',1)[0].strip()).groups()
            c=norm(name);assert c in w and matches(w[c]['version'],s),(n,r);todo.append(c)
    assert seen==set(w)
    return seen
class Horizon(unittest.TestCase):
    def setUp(self):self.m=read(M)
    def test_receipt_and_hash_scope(self):
        m=self.m;r=m['historical_receipt'];old=read(m['model_source_manifest'])
        receipt=next(x for x in read(r['ledger'])['models'] if x['repo_id']==R)
        self.assertEqual(receipt['revision_sha'],m['model_revision']);self.assertEqual(receipt['files_verified'],31)
        self.assertEqual(sum(x['bytes'] for x in m['model_files']),receipt['source_bytes'])
        self.assertEqual({(x['path'],x['sha256']) for x in m['model_files'] if x['sha256']},{(x['path'],x['sha256']) for x in receipt['weight_files_sha256']})
        for f in m['model_files']:
            self.assertTrue(bool(f['sha256']) != bool(f['git_blob_sha1']))
            prev=next(x for x in old['files'] if x['path']==f['path'])
            self.assertEqual(f['bytes'],prev['bytes'])
            self.assertEqual(f['sha256'],prev['lfs_sha256'])
            if not f['sha256']:self.assertEqual(f['git_blob_sha1'],prev['git_blob_sha'])
        self.assertEqual(len(m['archive_original_files']),28);self.assertEqual(len(m['optional_same_state_existing_exports']),3)
        self.assertEqual(sum(x['bytes'] for x in m['archive_original_files']),597202061)
        self.assertEqual(sum(x['bytes'] for x in m['optional_same_state_existing_exports']),831507851)
    def test_shared_closure(self):
        m=self.m;w=m['wheel_records'];old=read(m['shared_wheel_manifest'])['wheel_records']
        self.assertEqual(len(closure(m)),42);self.assertEqual(set(old)-set(w),{'torchvision','pillow'})
        self.assertEqual(sum(len(r['active_requires_dist']) for r in w.values()),57)
        self.assertEqual(sum(r['bytes'] for r in w.values()),182217061)
        self.assertEqual(w,{n:old[n] for n in w})
        for n,r in w.items():
            check=m['pypi_release_file_checks'][n];self.assertFalse(check['yanked'])
            self.assertTrue(check['url'].startswith('https://files.pythonhosted.org/'))
            self.assertRegex(r['sha256'],r'^[a-f0-9]{64}$')
        self.assertEqual(m['new_wheel_reference_bytes'],0)
        self.assertEqual(m['gross_original_and_wheel_reference_bytes'],779419122)
    def test_parallel_shared_pool_subset(self):
        c=read('catalog/CURRENT.json');s=c['latest_r214_horizon_runtime'];p=read(s['shared_pool_manifest'])
        pool={(x['path'],x['bytes'],x['sha256']) for x in p['objects'] if x['kind']=='wheel'}
        self.assertTrue({(x['filename'],x['bytes'],x['sha256']) for x in self.m['wheel_records'].values()} <= pool)
        self.assertEqual(s['shared_pool_additional_unique_wheel_bytes'],0)
    def test_missing_dependency_rejected(self):
        m=copy.deepcopy(self.m);del m['wheel_records']['numpy']
        with self.assertRaises(AssertionError):closure(m)
    def test_evidence_delta(self):
        m=self.m
        self.assertEqual({x['path'] for x in m['latest_metadata_only_changes']},{'README.md','eval/claim_set_nov2026.json'})
        self.assertEqual(sum(x['bytes'] for x in m['latest_metadata_only_changes']),17218)
        self.assertTrue(all(not x['sha256'] and len(x['git_blob_sha1'])==40 for x in m['latest_metadata_only_changes']))
        self.assertEqual(m['config']['transformers_version'],'5.17.0')
        self.assertEqual(m['model_parameters'],140641921)
    def test_canonical_joins_and_gates(self):
        m=self.m;c=read('catalog/CURRENT.json');s=c['latest_r214_horizon_runtime']
        for prior,new,key in [('prior_prep','catalog/preparation/2026-12-05-insurance-bundles-v109-r214-horizon.json','items'),('prior_readiness','catalog/readiness/v109-2026-12-05-r214-horizon-all247-gates.json','records'),('prior_queue','queues/proposed-v109-2026-12-05-r214-horizon.json','candidates')]:
            before=read(s[prior])[key];doc=read(new);after=doc[key]
            self.assertEqual(len(after),247)
            self.assertEqual([x for x in before if x['repo_id']!=R],[x for x in after if x['repo_id']!=R])
            self.assertTrue(all(x['download_approved'] is False for x in after))
            if key=='records':
                self.assertFalse(any(x['ready_to_acquire'] for x in after))
                self.assertEqual(doc['summary']['first_blocker_counts'],dict(collections.Counter(x['first_blocker'] for x in after)))
                self.assertEqual(doc['summary']['blocking_gate_counts'],dict(collections.Counter(g for x in after for g in x['blocking_gates'])))
                self.assertEqual(set(next(x for x in before if x['repo_id']==R)['blocking_gates']),set(next(x for x in after if x['repo_id']==R)['blocking_gates']))
        self.assertEqual(read('queues/approved.json')['entries'],[])
        self.assertEqual(c['expected']['tracked'],303);self.assertEqual(c['expected']['active'],247)
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):self.assertIs(m[k],False)
        for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','peak_staging_bytes','peak_inference_ram_bytes','final_selected_file_bytes','physical_savings_bytes'):self.assertIsNone(m[k])
    def test_empty_roots_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            for scope in ['original','full-receipt','optional-exports','new-evidence','wheelhouse']:
                p=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/verify_r214_horizon_local.py'),'--scope',scope,'--root',d],capture_output=True,text=True)
                self.assertEqual(p.returncode,2,p.stderr);self.assertFalse(json.loads(p.stdout)['file_identity_pass'])
if __name__=='__main__':unittest.main()
