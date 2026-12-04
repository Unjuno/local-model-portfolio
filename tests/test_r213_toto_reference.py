import json,pathlib,subprocess,sys,tempfile,unittest
from collections import defaultdict
ROOT=pathlib.Path(__file__).resolve().parents[1]
M='manifests/drafts/r213-2026-12-05-toto4m-runtime-reference.candidate.json'
def read(p):return json.loads((ROOT/p).read_text())
try:
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name,parse_wheel_filename
    from packaging.specifiers import SpecifierSet
    from packaging.tags import cpython_tags,compatible_tags
    HAVE_PACKAGING=True
except ImportError:
    HAVE_PACKAGING=False
class R213(unittest.TestCase):
    def setUp(self):self.m=read(M)
    def test_receipt(self):
        m=self.m; r=m['historical_receipt']
        ledger=read(r['ledger'])
        receipt=next(x for x in ledger['models'] if x['repo_id']==m['repo_id'])
        self.assertEqual(ledger['summary']['models_verified'],181)
        self.assertEqual(ledger['summary']['minimum_free_bytes_observed'],202869846016)
        self.assertEqual(receipt['revision_sha'],m['model_revision'])
        self.assertEqual(receipt['files_verified'],len(m['model_files']))
        self.assertEqual(receipt['source_bytes'],sum(x['bytes'] for x in m['model_files']))
        self.assertEqual({(x['path'],x['sha256']) for x in m['model_files'] if x['sha256']},{(x['path'],x['sha256']) for x in receipt['weight_files_sha256']})
        self.assertTrue(all(x['git_blob_sha1'] is None for x in m['model_files'] if x['sha256']))
        self.assertFalse(r['owner_live_reverified'])
    def test_source_and_sizes(self):
        m=self.m;code=m['code_source'];w=m['wheel_references']
        self.assertEqual(len(code['files']),25)
        self.assertEqual(sum(x['bytes'] for x in code['files']),219574)
        self.assertTrue({'LICENSE','NOTICE','LICENSE-3rdparty.csv'}.issubset({x['path'] for x in code['files']}))
        self.assertEqual(len(w),67)
        self.assertEqual(len({x['filename'].casefold() for x in w}),67)
        self.assertEqual(sum(x['bytes'] for x in w),233760853)
        self.assertEqual(m['gross_model_code_and_wheel_reference_bytes'],251707891)
        self.assertEqual(m['remaining_code_and_new_wheel_reference_bytes_if_model_and_shared_wheels_hash_match'],213245946)
    def test_shared_wheel_hashes(self):
        m=self.m;pool=set()
        for p in m['shared_wheel_source_manifests']:
            d=read(p)
            pool.update((w['filename'],w['bytes'],w['sha256']) for w in d.get('wheel_references',d.get('new_wheels',[])))
        shared=[w for w in m['wheel_references'] if (w['filename'],w['bytes'],w['sha256']) in pool]
        self.assertEqual(len(shared),34)
        self.assertEqual(sum(x['bytes'] for x in shared),20734481)
        self.assertEqual(sum(w['bytes'] for w in m['wheel_references'] if w not in shared),213026372)
        for w in m['wheel_references']:
            self.assertTrue(w['pypi_simple_hash_matched'])
            self.assertEqual(w['shared_existing_reference'],w in shared)
            self.assertRegex(w['sha256'],r'^[a-f0-9]{64}$')
            self.assertRegex(w['metadata_sha256'],r'^[a-f0-9]{64}$')
    @unittest.skipUnless(HAVE_PACKAGING,'packaging missing; full dependency closure not tested')
    def test_dependency_closure_with_extras(self):
        m=self.m;env=m['target_environment']
        self.assertEqual(env['python_full_version'],'3.12.10')
        self.assertEqual(env['sys_platform'],'win32')
        rows={canonicalize_name(w['name']):w for w in m['wheel_references']}
        self.assertEqual(len(rows),67)
        tags=set(cpython_tags((3,12),['cp312'],['win_amd64']))|set(compatible_tags((3,12),'cp312',['win_amd64']))
        for n,w in rows.items():
            name,version,_,wtags=parse_wheel_filename(w['filename'])
            self.assertEqual(name,n);self.assertEqual(str(version),w['version'])
            self.assertTrue(tags & wtags)
            self.assertTrue(SpecifierSet(w.get('requires_python') or '').contains('3.12.10'))
        todo=[('root',Requirement(x),'') for x in m['roots']]
        extras=defaultdict(set);visited=set();edges=set();reached=set()
        while todo:
            parent,r,e=todo.pop()
            if r.marker and not r.marker.evaluate(dict(env,extra=e)):continue
            n=canonicalize_name(r.name)
            self.assertIsNone(r.url);self.assertIn(n,rows)
            self.assertTrue(r.specifier.contains(rows[n]['version']),str(r))
            reached.add(n);edges.add((parent,str(r),n,e))
            extras[n].update(canonicalize_name(x) for x in r.extras)
            for extra in {''}|extras[n]:
                if (n,extra) in visited:continue
                if extra:self.assertIn(extra,{canonicalize_name(x) for x in rows[n]['provides_extra']})
                visited.add((n,extra))
                todo.extend((n,Requirement(x),extra) for x in rows[n]['requires_dist'])
        self.assertEqual(reached,set(rows))
        self.assertEqual(edges,{(x['from'],x['requirement'],x['to'],x['marker_extra']) for x in m['active_dependency_edges']})
        self.assertEqual(len(edges),124)
        self.assertEqual({k:sorted(v) for k,v in extras.items() if v},{'fsspec':['http'],'gluonts':['torch']})
    def test_other_assets_and_stop(self):
        m=self.m;c=read('catalog/CURRENT.json');r=c['latest_r213_toto_runtime']
        for oldkey,new,field in [('prior_prep','catalog/preparation/2026-12-05-insurance-bundles-v109-r213-toto.json','items'),('prior_queue','queues/proposed-v109-2026-12-05-r213-toto.json','candidates'),('prior_readiness','catalog/readiness/v109-2026-12-05-r213-toto-all247-gates.json','records')]:
            before=read(r[oldkey])[field];after=read(new)[field]
            self.assertEqual(len(after),247)
            self.assertEqual([x for x in before if x['repo_id']!=m['repo_id']],[x for x in after if x['repo_id']!=m['repo_id']])
            self.assertTrue(all(x['download_approved'] is False for x in after))
            if field=='records':self.assertFalse(any(x['ready_to_acquire'] for x in after))
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):self.assertIs(m[k],False)
        for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','peak_staging_bytes','peak_inference_ram_bytes','final_selected_file_bytes','physical_savings_bytes'):self.assertIsNone(m[k])
        self.assertEqual(m['preservation_completion_level'],'L2')
        self.assertEqual(read('queues/approved.json')['entries'],[])
    def test_empty_scope_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            for scope in ['model','code','wheelhouse']:
                p=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/verify_r213_toto_local.py'),'--scope',scope,'--root',d],capture_output=True,text=True)
                self.assertEqual(p.returncode,2,p.stderr)
                self.assertFalse(json.loads(p.stdout)['file_identity_pass'])
if __name__=='__main__':unittest.main()
