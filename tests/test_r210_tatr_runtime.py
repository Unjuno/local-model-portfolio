"""Static metadata and fail-closed checks; no wheel installation or model load."""
import copy,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='manifests/drafts/r210-2026-12-05-tatr-runtime-reference.candidate.json'
def read(p):return json.loads((ROOT/p).read_text())
def norm(n):return re.sub(r'[-_.]+','-',n).lower()
def ver(s):
    assert re.fullmatch(r'\d+(?:\.\d+)*',s),s
    return tuple(map(int,s.split('.')))
def matches(v,s):
    for spec in s.strip().strip('()').split(','):
        if not spec.strip():continue
        op,t=re.fullmatch(r'(>=|<=|==|!=|~=|>|<)\s*([\d.]+(?:\*)?)',spec.strip()).groups()
        a=ver(v)
        if t.endswith('.*'):
            assert op in ('==','!=')
            eq=a[:len(ver(t[:-2]))]==ver(t[:-2])
            if eq!=(op=='=='):return False
            continue
        b=ver(t); n=max(len(a),len(b)); aa=a+(0,)*(n-len(a));bb=b+(0,)*(n-len(b))
        if not {'>=':aa>=bb,'<=':aa<=bb,'==':aa==bb,'!=':aa!=bb,'>':aa>bb,'<':aa<bb,'~=':aa>=bb and a[:len(b)-1]==b[:-1]}[op]:return False
    return True
def closure(m):
    w=m['wheel_records']; seen=set(); todo=list(m['roots'])
    while todo:
        n=todo.pop()
        if n in seen:continue
        assert n in w,n
        seen.add(n)
        for r in w[n]['active_requires_dist']:
            name,s=re.fullmatch(r'([\w.-]+)\s*(.*)',r.split(';',1)[0].strip()).groups()
            c=norm(name)
            assert c in w and matches(w[c]['version'],s),(n,r,w.get(c))
            todo.append(c)
    assert seen==set(w)
    assert matches(w['torch']['version'],'>=2.6')
    assert matches(w['pillow']['version'],'>=10.0.1,<=15.0')
    return seen
def active(r):
    if ';' not in r:return True
    a=r.split(';',1)[1].strip()
    if a.startswith('extra == ') or a=='(sys_platform == "linux" or sys_platform == "darwin") and extra == "tests"':return False
    if a in ['platform_system == "Windows"', "platform_system == 'Windows'"]:return True
    if a in ['python_full_version < "3.11"', "python_full_version < '3.11'"]:return False
    raise AssertionError(a)
class Runtime(unittest.TestCase):
    def setUp(self):self.m=read(MANIFEST)
    def test_closure(self):
        self.assertEqual(len(closure(self.m)),44)
        self.assertEqual(sum(len(v['active_requires_dist']) for v in self.m['wheel_records'].values()),60)
    def test_exact_shared(self):
        old=read(self.m['shared_wheel_manifest'])
        w={norm(r['name']):r for r in old['wheel_references']}
        meta={norm(r['name']):r for r in old['wheel_specific_metadata_audit']['rows']}
        for n,r in self.m['wheel_records'].items():
            if r['origin']=='r204b':
                for k in ['version','filename','bytes','sha256']:self.assertEqual(r[k],w[n][k])
                self.assertEqual(r['active_requires_dist'],meta[n]['active_requires_dist'])
    def test_exact_new(self):
        for r in self.m['new_wheels']:
            w=self.m['wheel_records'][r['name']]
            for k in ['version','filename','bytes','sha256']:self.assertEqual(w[k],r[k])
            self.assertTrue(r['pypi_simple_hash_matched'])
            self.assertRegex(r['metadata_sha256'],r'^[a-f0-9]{64}$')
            self.assertTrue(matches('3.11.9',r['requires_python'] or ''))
            self.assertEqual(w['active_requires_dist'],[x for x in r['requires_dist'] if active(x)])
    def test_bytes(self):
        m=self.m; w=m['wheel_records']; old=read(m['model_source_manifest'])
        a=sum(r['bytes'] for r in w.values() if r['origin']=='r204b')
        b=sum(r['bytes'] for r in w.values() if r['origin']=='new_pypi')
        self.assertEqual((a,b),(160632592,30242061))
        self.assertEqual((m['shared_wheel_count'],m['new_wheel_count']),(30,14))
        self.assertEqual(m['wheel_reference_bytes'],a+b)
        self.assertEqual(m['model_source_bytes'],old['scopes'][0]['bytes'])
        self.assertEqual(m['gross_model_license_and_wheel_reference_bytes'],a+b+old['model_and_code_license_reference_bytes'])
        self.assertEqual(m['remaining_reference_bytes_if_model_and_all_shared_wheels_hash_match'],b+old['code_license_reference']['bytes'])
    def test_fail_closed(self):
        m=self.m
        for k in ['approval_ready','download_enabled','download_approved','model_execution_authorized','owner_local_hash_verified','offline_restore_verified','physical_delete_authorized']:self.assertIs(m[k],False)
        for k in ['complete_dependency_inclusive_bytes','actual_owner_incremental_bytes','peak_inference_ram_bytes','peak_staging_bytes','final_selected_file_bytes','physical_savings_bytes']:self.assertIsNone(m[k])
        self.assertEqual(m['reservation_change_bytes'],0)
        self.assertEqual(m['preservation_completion_level'],'L2')
        self.assertNotIn('timm',m['wheel_records'])
    def test_missing_and_wrong_version(self):
        m=copy.deepcopy(self.m);del m['wheel_records']['numpy']
        with self.assertRaises(AssertionError):closure(m)
        m=copy.deepcopy(self.m);m['wheel_records']['torch']['version']='2.0.0'
        with self.assertRaises(AssertionError):closure(m)
    def test_alternative(self):
        a=self.m['alternative']
        self.assertEqual(sum(r['bytes'] for r in a['files']),a['full_repo_reference_bytes'])
        self.assertTrue(a['decision'].startswith('HOLD_OUTSIDE_CATALOG'))
if __name__=='__main__':unittest.main()
