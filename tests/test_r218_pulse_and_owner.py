"""Static source/runtime identity and owner selection replay; no publisher code/model execution."""
import collections,copy,hashlib,json,pathlib,re,subprocess,sys,tempfile,unittest
from test_r210_tatr_runtime import norm,matches
ROOT=pathlib.Path(__file__).resolve().parents[1]
M='manifests/drafts/r218-2026-12-07-pulse-codec-runtime-reference.candidate.json'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def active(req):
    _,sep,marker=req.partition(';')
    if not sep:return True
    if 'extra ==' in marker:return False
    if marker.strip()=='platform_system == "Windows"':return False
    if marker.strip()=='python_version >= "3.12"':return True
    raise AssertionError(req)
class R218(unittest.TestCase):
    def setUp(self):
        self.m=read(M);self.c=read('catalog/CURRENT.json');self.s=self.c['latest_r218_owner_selection_and_pulse_runtime']
    def test_receipt_and_scope(self):
        m=self.m;r=m['historical_receipt'];old=read(m['prior_manifest'])
        l=next(x for x in read(r['ledger'])['models'] if x['repo_id']==m['repo_id'])
        self.assertEqual((l['revision_sha'],l['files_verified'],l['source_bytes'],l['status']),(m['revision'],18,373706354,'VERIFIED'))
        self.assertEqual({(x['path'],x['sha256']) for x in m['source_files'] if x['sha256']},{(x['path'],x['sha256']) for x in l['weight_files_sha256']})
        self.assertEqual(len(m['source_files']),18)
        self.assertEqual({(x['path'],x['bytes'],x['publisher_git_blob_oid'],x['sha256']) for x in m['source_files']},{(x['path'],x['bytes'],x['git_blob_sha'],x['publisher_lfs_sha256']) for x in old['source_models'][0]['source_files']})
        self.assertEqual({x['path'] for x in m['selected_model_files']},set(old['source_models'][0]['candidate_selected_files']))
        self.assertEqual(sum(x['bytes'] for x in m['selected_model_files']),88499234)
        self.assertEqual(len(m['code_source']['files']),218)
        self.assertEqual(sum(x['bytes'] for x in m['code_source']['files']),2165939)
        self.assertEqual({(x['path'],x['bytes'],x['git_blob_sha1']) for x in m['code_source']['files']},{(x['path'],x['bytes'],x['git_blob_sha']) for x in old['runtime_source']['source_files']})
        self.assertTrue(all(x['git_blob_sha1'] is None for x in m['source_files'] if x['sha256']))
        self.assertFalse(r['owner_live_reverified'])
    def test_wheel_metadata_closure(self):
        rt=self.m['runtime'];w={x['name']:x for x in rt['wheel_records']}
        self.assertEqual(len(w),17)
        self.assertEqual(w['torch']['version'],'2.10.0+cpu')
        edges=set()
        for n,x in w.items():
            self.assertTrue(x['metadata_verified'])
            self.assertRegex(x['sha256'],r'^[a-f0-9]{64}$')
            self.assertRegex(x['metadata_sha256'],r'^[a-f0-9]{64}$')
            self.assertTrue(matches('3.12.10',x['requires_python'] or ''))
            for req in x['requires_dist']:
                if not active(req):continue
                name,s=re.fullmatch(r'([\w.-]+)\s*(.*)',req.split(';',1)[0].strip()).groups()
                child=norm(name);self.assertIn(child,w)
                self.assertTrue(matches(w[child]['version'].split('+')[0],s),(n,req))
                edges.add((n,child,req))
        self.assertEqual(edges,{(x['parent'],x['child'],x['requirement']) for x in rt['active_dependency_edges']})
        self.assertEqual(len(edges),9)
        for req in rt['runtime_requires']+rt['build_requires']:
            name,s=re.fullmatch(r'([\w.-]+)\s*(.*)',req).groups()
            self.assertTrue(matches(w[norm(name)]['version'].split('+')[0],s),req)
        seen=set();todo=rt['roots'][:]
        while todo:
            n=todo.pop()
            if n not in seen:
                seen.add(n);todo.extend(b for a,b,_ in edges if a==n)
        self.assertEqual(seen,set(w))
    def test_shared_and_capacity(self):
        m=self.m;rt=m['runtime'];pool=read(rt['shared_wheel_manifest'])
        keys={(x['path'],x['bytes'],x['sha256']) for x in pool['objects'] if x['kind']=='wheel'}
        shared=[x for x in rt['wheel_records'] if (x['filename'],x['bytes'],x['sha256']) in keys]
        self.assertEqual(len(shared),9)
        self.assertEqual(sum(x['bytes'] for x in shared),12378382)
        self.assertEqual(sum(x['bytes'] for x in rt['wheel_records']),225834235)
        self.assertEqual(rt['new_wheel_reference_bytes'],213455853)
        self.assertEqual(m['gross_model_code_and_wheel_reference_bytes'],316499408)
        self.assertEqual(m['remaining_code_and_new_wheel_reference_bytes_if_model_and_all_shared_hash_match'],215621792)
        for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','peak_staging_bytes','peak_inference_ram_bytes'):self.assertIsNone(m[k])
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','offline_restore_verified','physical_delete_authorized'):self.assertIs(m[k],False)
    def test_overlay_and_historical_preservation(self):
        s=self.s;old=read(s['prior_paths']['catalog']);now=read('catalog/effective-portfolio-2026-12-07-v111.json')
        rows={x['repo_id']:x for x in old['items']};overlay=read(s['overlay'])
        ids=set(s['owner_excluded_ids']);self.assertEqual(len(ids),4)
        for o in overlay['replacement_operations']:
            r=rows[o['repo_id']];self.assertEqual((r['portfolio_decision'],r['risk_tier']),(o['from_decision'],o['from_tier']))
            r.update(o['set_fields'])
        for o in overlay['metadata_operations']:
            r=rows[o['repo_id']]
            for k,v in o['expected_prior'].items():self.assertEqual(r.get(k),v)
            r.update(o['set_fields'])
        self.assertEqual(old['items'],now['items'])
        self.assertEqual(now['counts']['active'],239);self.assertEqual(now['counts']['by_decision']['excluded'],14)
        self.assertEqual(rows['facebook/dinov3-vith16plus-pretrain-lvd1689m']['portfolio_decision'],'conditional')
        self.assertEqual(rows['zhaoyangjia/PULSE']['portfolio_decision'],'conditional')
        self.assertFalse(rows['Phips/PULSE']['owner_physical_removal_reported'])
        self.assertEqual(rows['Phips/PULSE']['owner_ledger_status'],'VERIFIED')
    def test_current_joins_and_no_reacquisition(self):
        sys.path.insert(0,str(ROOT/'scripts'))
        import preserve_execute,discover_next_waves
        ids=set(self.s['owner_excluded_ids'])
        p,active_models=discover_next_waves.current_active_models(ROOT)
        self.assertFalse(ids.intersection(x['repo_id'] for x in active_models))
        for repo in ids:self.assertFalse(preserve_execute.owner_exclusion_allows(repo))
        active={x['repo_id'] for x in read(self.c['materialized_catalog_path'])['items'] if x['portfolio_decision'] in ('select','conditional')}
        self.assertEqual(len(active),self.c['expected']['active'])
        for key,path,field in [('preparation',self.c['insurance_preparation_worklist_path'],'items'),('queue',self.c['priority_worklist_path'],'candidates'),('readiness',self.c['latest_active_readiness_audit']['summary_path'],'records')]:
            d=read(path);self.assertEqual({x['repo_id'] for x in d[field]},active);self.assertTrue(all(x['download_approved'] is False for x in d[field]))
            old=read(self.s['prior_paths'][key])[field]
            # Compare the R218 transition against its immutable v111 sidecars, not a later CURRENT revision.
            v111={'preparation':'catalog/preparation/2026-12-07-insurance-bundles-v111-r218.json','queue':'queues/proposed-v111-2026-12-07-r218.json','readiness':'catalog/readiness/v111-2026-12-07-r218-all239-gates.json'}
            historical=read(v111[key])[field]
            self.assertEqual([x for x in old if x['repo_id'] not in ids|{self.m['repo_id']}],[x for x in historical if x['repo_id']!=self.m['repo_id']])
            if field=='records':
                self.assertTrue(all(x['ready_to_acquire'] is False for x in d[field]))
                self.assertEqual(d['summary']['first_blocker_counts'],dict(collections.Counter(x['first_blocker'] for x in d[field])))
                self.assertEqual(d['summary']['blocking_gate_counts'],dict(collections.Counter(g for x in d[field] for g in x['blocking_gates'])))
        self.assertEqual(read('queues/approved.json')['entries'],[])
    def test_read_only_verifier_missing(self):
        with tempfile.TemporaryDirectory() as d:
            for which in ('selected-model','full-receipt','code','wheelhouse'):
                p=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/verify_r218_pulse_local.py'),'--scope',which,'--root',d],capture_output=True,text=True)
                self.assertEqual(p.returncode,2,p.stderr);self.assertFalse(json.loads(p.stdout)['file_identity_pass'])
if __name__=='__main__':unittest.main()
