import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from collections import Counter
R=Path(__file__).resolve().parents[1]
def read(p):return json.loads((R/p).read_text(encoding="utf-8"))
class TestTATR(unittest.TestCase):
 def test_source(self):
  m=read("manifests/drafts/r209-2026-12-05-tatr-fixed-source-receipt.candidate.json");s=m["scopes"][0];self.assertEqual(sum(f["bytes"] for f in s["files"]),115516866);self.assertEqual(len(s["files"]),5);self.assertTrue(all(len(f["sha256"])==64 for f in s["files"]));self.assertEqual(s["historical_receipt"]["source_bytes"],s["bytes"]);self.assertFalse(m["download_approved"]);self.assertIsNone(m["actual_owner_incremental_bytes"])
 def test_unchanged_other_rows(self):
  old=read("catalog/effective-portfolio-2026-12-04-v108.json")["items"];new=read("catalog/effective-portfolio-2026-12-05-v109.json")["items"];self.assertEqual(len(new),303);self.assertEqual([x for x in old if x["repo_id"]!="microsoft/table-transformer-structure-recognition-v1.1-all"],[x for x in new if x["repo_id"]!="microsoft/table-transformer-structure-recognition-v1.1-all"]);self.assertEqual([x["portfolio_decision"] for x in old],[x["portfolio_decision"] for x in new])
 def test_parallel_integrations_preserved(self):
  for prior,nxt,key in [("catalog/readiness/v108-2026-12-05-r208b-all247-gates.json","catalog/readiness/v109-2026-12-05-r209-all247-gates.json","records"),("catalog/preparation/2026-12-05-insurance-bundles-v108-r208b.json","catalog/preparation/2026-12-05-insurance-bundles-v109-r209.json","items"),("queues/proposed-v108-2026-12-05-r208b.json","queues/proposed-v109-2026-12-05-r209.json","candidates")]:
   a=read(prior)[key];b=read(nxt)[key];self.assertEqual([x for x in a if x["repo_id"]!="microsoft/table-transformer-structure-recognition-v1.1-all"],[x for x in b if x["repo_id"]!="microsoft/table-transformer-structure-recognition-v1.1-all"])
 def test_stops_and_counts(self):
  a=read("catalog/readiness/v109-2026-12-05-r209-all247-gates.json");r=a["records"];self.assertEqual(len(r),247);self.assertTrue(all(not x["ready_to_acquire"] and not x["download_approved"] for x in r));self.assertEqual(a["summary"]["first_blocker_counts"],dict(Counter(x["first_blocker"] for x in r)));self.assertEqual(a["summary"]["blocking_gate_counts"],dict(Counter(k for x in r for k in x["blocking_gates"])));self.assertEqual(read("queues/approved.json")["entries"],[])
 def test_missing_scope_fails_closed(self):
  with tempfile.TemporaryDirectory() as d:
   p=subprocess.run([sys.executable,"-B",str(R/"scripts/verify_r209_tatr_local_source.py"),"--root",d],capture_output=True,text=True);self.assertEqual(p.returncode,2);o=json.loads(p.stdout);self.assertEqual(o["matched_file_count"],0);self.assertFalse(o["download_approved"])
if __name__=="__main__":unittest.main()
