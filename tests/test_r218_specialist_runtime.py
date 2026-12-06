import copy,hashlib,json,pathlib,sys,tempfile,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import verify_r218_specialist_runtime as v
from verify_r207_local_source import verify_scope
try:
 from packaging.requirements import Requirement
 from packaging.utils import canonicalize_name,parse_wheel_filename
 from packaging.tags import cpython_tags,compatible_tags
 from packaging.specifiers import SpecifierSet
 PACKAGING=True
except ImportError: PACKAGING=False
class R218(unittest.TestCase):
 def setUp(self):self.m=v.checked()
 def test_exact_totals(self):
  s=self.m['summary']
  self.assertEqual((s['model_file_refs'],s['source_reference_bytes'],s['receipt_explicit_sha256_refs']),(32,890536373,10))
  self.assertEqual((s['logical_wheel_refs'],s['unique_wheel_refs'],s['unique_wheel_reference_bytes']),(53,42,182217061))
  self.assertEqual((s['new_unique_wheel_reference_bytes'],s['new_native_reference_bytes']),(0,12096226))
 def test_original_nemotron_scope(self):
  s=next(x for x in self.m['scopes'] if x['id']=='nemotron-3-diarization')
  p=v.read(self.m['prior_nemotron_selected_scope']);p=next(x for x in p['selected_models'] if x['repo_id']==s['repo_id'])
  self.assertEqual({(f['path'],f['bytes'],f['sha256'],f['git_blob_sha1'] or f['publisher_pointer_git_blob_sha1']) for f in s['files']},{(f['path'],f['source_bytes'],f['source_sha256'],f['source_git_blob_sha1']) for f in p['selected_original_files']})
  self.assertEqual(s['outside_receipt_scope_bytes'],312825467)
 @unittest.skipUnless(PACKAGING,'packaging needed for dependency graph')
 def test_dependency_graph(self):
  for s in self.m['scopes']:
   if 'runtime' not in s:continue
   r=s['runtime'];target=r['reference_target'];w={canonicalize_name(f['name']):f for f in r['wheel_records']}
   tags=set(cpython_tags((3,11),['cp311'],['win_amd64']))|set(compatible_tags((3,11),'cp311',['win_amd64']))
   todo=[('root',q) for q in r['roots']];seen=set();edges=set()
   while todo:
    p,q=todo.pop();x=Requirement(q)
    if x.marker and not x.marker.evaluate(target):continue
    self.assertFalse(x.extras);self.assertIsNone(x.url);n=canonicalize_name(x.name);f=w[n]
    self.assertTrue(x.specifier.contains(f['version']))
    self.assertTrue(SpecifierSet(f.get('requires_python') or '').contains('3.11.9'))
    self.assertTrue(parse_wheel_filename(f['filename'])[3]&tags)
    edges.add((p,str(x),n))
    if n not in seen:seen.add(n);todo.extend((n,a) for a in f['requires_dist'])
   self.assertEqual(seen,set(w));self.assertEqual(edges,{(e['from'],e['requirement'],e['to']) for e in r['active_dependency_edges']})
 def test_runtime_scope(self):
  for s in self.m['scopes']:
   r=v.scope_runtime(self.m,s)
   self.assertEqual(r['file_count'],len(r['files']))
   self.assertEqual(r['bytes'],sum(f['bytes'] for f in r['files']))
   with tempfile.TemporaryDirectory() as d:
    out=verify_scope(r,pathlib.Path(d),self.m['minimum_free_bytes'])
    self.assertFalse(out['file_identity_pass']);self.assertEqual(out['matched_file_count'],0);self.assertFalse(out['download_approved'])
 def test_synthetic_corruption(self):
  b=b'local-synthetic';f={'path':'fixture.bin','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha1':None}
  s={'id':'synthetic','repo_id':'test/synthetic','revision':'a'*40,'files':[f],'file_count':1,'bytes':len(b)}
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/f['path'];p.write_bytes(b);self.assertTrue(verify_scope(s,pathlib.Path(d))['file_identity_pass'])
   p.write_bytes(b'X'+b[1:]);self.assertEqual(verify_scope(s,pathlib.Path(d))['files'][0]['status'],'HASH_MISMATCH')
 def test_canonical_gates_and_other_rows(self):
  c=v.read('catalog/CURRENT.json');ref=c['latest_r218_specialist_shared_runtime'];ids={s['repo_id'] for s in self.m['scopes']}
  self.assertEqual(ref['manifest_sha256'],hashlib.sha256((ROOT/v.MANIFEST).read_bytes()).hexdigest())
  for old,new,k in [(ref['prior_preparation'],'catalog/preparation/2026-12-07-insurance-bundles-v110-r218-specialists.json','items'),(ref['prior_queue'],'queues/proposed-v110-2026-12-07-r218-specialists.json','candidates'),(ref['prior_readiness'],'catalog/readiness/v110-2026-12-07-r218-specialists-all243-gates.json','records')]:
   a=v.read(old)[k];b=v.read(new)[k];self.assertEqual(len(a),243);self.assertEqual(len(b),243)
   self.assertEqual([x for x in a if x['repo_id'] not in ids],[x for x in b if x['repo_id'] not in ids])
   self.assertTrue(all(x['download_approved'] is False for x in b))
   if k=='records':
    self.assertTrue(all(x['ready_to_acquire'] is False for x in b))
    for x in b:
     if x['repo_id'] in ids:self.assertIn('ALL_RUNTIME_AND_LEARNED_DEPENDENCIES',x['blocking_gates'])
  self.assertEqual(v.read('queues/approved.json')['entries'],[])
if __name__=='__main__':unittest.main()
