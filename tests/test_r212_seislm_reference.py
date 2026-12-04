import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from hashlib import sha256

ROOT = pathlib.Path(__file__).resolve().parents[1]
def read(p):
    return json.loads((ROOT/p).read_text())
M = 'manifests/drafts/r212-2026-12-05-seislm-runtime-reference.candidate.json'
try:
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name, parse_wheel_filename
    from packaging.specifiers import SpecifierSet
    from packaging.tags import cpython_tags, compatible_tags
    PACKAGING = True
except ImportError:
    PACKAGING = False

class R212Reference(unittest.TestCase):
    def setUp(self):
        self.m = read(M)
    def test_byte_counts(self):
        m = self.m
        w = m['wheel_references']
        self.assertEqual(len(w), 31)
        self.assertEqual(len({x['filename'].casefold() for x in w}), 31)
        self.assertEqual(len({x['sha256'] for x in w}), 31)
        self.assertEqual(sum(x['bytes'] for x in w), 161116632)
        self.assertEqual(sum(x['bytes'] for x in m['model_files']), 45633248)
        self.assertEqual(m['gross_model_and_wheel_reference_bytes'], 206749880)
        self.assertEqual(m['gross_model_and_wheel_reference_bytes'], sum(x['bytes'] for x in w + m['model_files']))
        self.assertEqual(m['remaining_reference_bytes_if_all_model_and_shared_wheels_owner_hash_match'], 16951535)
        md = m['model_package_metadata']
        self.assertEqual(sum(b-a+1 for a,b in md['range_requests_inclusive']), 9463)
        self.assertFalse(md['full_wheel_downloaded_or_rehashed'])
    def test_shared_exact_identity(self):
        m = self.m
        pool = set()
        for p in m['shared_wheel_source_manifests']:
            obj = read(p)
            for w in obj.get('wheel_references', obj.get('new_wheels', [])):
                pool.add((w['filename'],w['bytes'],w['sha256']))
        shared = [w for w in m['wheel_references'] if (w['filename'],w['bytes'],w['sha256']) in pool]
        self.assertEqual(len(shared),22)
        self.assertEqual(sum(w['bytes'] for w in shared),144165097)
        self.assertEqual(sum(w['bytes'] for w in m['wheel_references'] if w not in shared),16951535)
        for w in m['wheel_references']:
            self.assertTrue(w['pypi_simple_hash_matched'])
            self.assertRegex(w['sha256'],r'^[0-9a-f]{64}$')
            self.assertRegex(w['metadata_sha256'],r'^[0-9a-f]{64}$')
    @unittest.skipUnless(PACKAGING,'packaging unavailable; graph validation requires it')
    def test_dependency_closure_and_platform(self):
        m = self.m
        env = {'implementation_name':'cpython','implementation_version':'3.11.9',
               'os_name':'nt','platform_machine':'AMD64','platform_release':'10',
               'platform_system':'Windows','platform_version':'10.0',
               'python_full_version':'3.11.9','platform_python_implementation':'CPython',
               'python_version':'3.11','sys_platform':'win32','extra':''}
        tags = set(cpython_tags((3,11),['cp311'],['win_amd64'])) | set(compatible_tags((3,11),'cp311',['win_amd64']))
        rows = {canonicalize_name(w['name']):w for w in m['wheel_references']}
        self.assertEqual(len(rows),31)
        for k,w in rows.items():
            name,version,_,wtags = parse_wheel_filename(w['filename'])
            self.assertEqual(name,k)
            self.assertEqual(str(version),w['version'])
            self.assertTrue(tags & wtags,w['filename'])
            self.assertTrue(SpecifierSet(w.get('requires_python') or '').contains('3.11.9'))
        pending = [('bootstrap' if r=='pip' else 'seislm',r) for r in m['roots']]
        edges = set()
        visited = set()
        while pending:
            parent,raw = pending.pop()
            r = Requirement(raw)
            if r.marker and not r.marker.evaluate(env):
                continue
            self.assertFalse(r.extras)
            self.assertIsNone(r.url)
            k = canonicalize_name(r.name)
            self.assertIn(k,rows)
            self.assertTrue(r.specifier.contains(rows[k]['version']),raw)
            edges.add((parent,str(r),k))
            if k not in visited:
                visited.add(k)
                pending.extend((k,req) for req in rows[k]['requires_dist'])
        self.assertEqual(visited,set(rows))
        self.assertEqual(edges,{(e['from'],e['requirement'],e['to']) for e in m['active_dependency_edges']})
        self.assertEqual(len(edges),39)
    def test_gates_and_unchanged_other_rows(self):
        m = self.m
        for k in ('download_enabled','download_approved','approval_ready','model_execution_authorized','physical_delete_authorized','owner_local_hash_verified','offline_restore_verified'):
            self.assertIs(m[k],False)
        for k in ('complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','peak_staging_bytes','peak_inference_ram_bytes','final_selected_file_bytes','physical_savings_bytes'):
            self.assertIsNone(m[k])
        c = read('catalog/CURRENT.json')
        r = c['latest_r212_seislm_runtime']
        # Read exact R212 sidecars rather than later CURRENT pointers.
        for key,new,field in [('prior_prep','catalog/preparation/2026-12-05-insurance-bundles-v109-r212-seislm.json','items'),
                             ('prior_queue','queues/proposed-v109-2026-12-05-r212-seislm.json','candidates'),
                             ('prior_readiness','catalog/readiness/v109-2026-12-05-r212-seislm-all247-gates.json','records')]:
            old=read(r[key])[field]; newrows=read(new)[field]
            self.assertEqual(len(old),247)
            self.assertEqual(len(newrows),247)
            self.assertEqual([x for x in old if x['repo_id']!=m['repo_id']],[x for x in newrows if x['repo_id']!=m['repo_id']])
            self.assertTrue(all(x['download_approved'] is False for x in newrows))
            row = next(x for x in newrows if x['repo_id']==m['repo_id'])
            self.assertEqual(row['preservation_completion_level'],'L2')
            self.assertTrue(row['l3_partial'])
            if field=='records':
                self.assertFalse(any(x['ready_to_acquire'] for x in newrows))
            elif field=='items':
                self.assertFalse(row['preservation_bundle']['fixed_manifest_complete'])
    def test_verifier_empty_directory_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/verify_r212_seislm_wheelhouse.py'),'--root',tmp],capture_output=True,text=True)
            self.assertEqual(p.returncode,2,p.stderr)
            self.assertIs(json.loads(p.stdout)['file_identity_pass'],False)

if __name__ == '__main__':
    unittest.main()
