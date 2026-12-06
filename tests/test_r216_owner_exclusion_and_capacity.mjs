import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
function regression({cat,c,rd,p,q,a,m,o,d,l,ap}){
 const ck=(x,s)=>{if(!x)throw Error(s)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),ids=x=>x.map(y=>y.repo_id).sort(),active=cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)),cond=active.filter(x=>x.portfolio_decision==="conditional");ck(cat.items.length===303&&active.length===243&&cond.length===188&&cat.items.filter(x=>x.portfolio_decision==="excluded").length===10,"counts");ck(new Set(ids(cat.items)).size===303,"duplicate");ck([rd.records,p.items,q.candidates].every(x=>eq(ids(x),ids(active)))&&eq(ids(a.entries),ids(cond)),"joins");
 for(const id of d.owner_excluded_ids){const row=cat.items.find(x=>x.repo_id===id);ck(row.portfolio_decision==="excluded"&&row.risk_tier==="EXCLUDED"&&row.owner_reacquisition_blocked===true&&row.download_approved===false&&l.models.some(x=>x.repo_id===id&&x.status==="EXCLUDED_BY_OWNER")&&q.user_removed_repo_ids.includes(id),"owner exclusion")}
 ck(rd.records.every(x=>!x.ready_to_acquire&&!x.download_approved)&&p.items.every(x=>!x.download_approved)&&q.candidates.every(x=>!x.download_approved)&&a.entries.every(x=>!x.download_authorized)&&ap.entries.length===0,"approval");
 ck(c.revision_id===cat.revision_id&&c.expected.active===243&&c.expected.by_decision.excluded===10&&o.expected_active_count===243&&c.expected.parameter_evidence_review.remaining_active_unknown===39,"CURRENT");
 const u=new Map();let selected=0,full=0,omitted=0;for(const x of m.source_models){ck(x.selected_files.length===x.selected_file_count&&x.selected_files.reduce((n,f)=>n+f.bytes,0)===x.selected_source_reference_bytes&&x.selected_source_reference_bytes+x.excluded_same_state_export_bytes===x.full_repo_bytes&&l.models.some(y=>y.repo_id===x.repo_id&&y.revision_sha===x.revision&&y.status==="HOLD_CAPACITY_200GB_FLOOR"),"source/ledger");for(const f of x.selected_files){ck(/^[0-9a-f]{40}$/.test(f.git_blob_sha1)&&(!f.sha256||/^[0-9a-f]{64}$/.test(f.sha256)),"hash");const k=f.sha256?"sha256:"+f.sha256:"git:"+f.git_blob_sha1;ck(!u.has(k)||u.get(k)===f.bytes,"collision");u.set(k,f.bytes)}selected+=x.selected_source_reference_bytes;full+=x.full_repo_bytes;omitted+=x.excluded_same_state_export_bytes}
 ck(m.source_models[0].selected_files.some(x=>x.path==="3_Dense/model.safetensors")&&m.source_models[1].selected_files.some(x=>x.path==="code/pii/export_onnx_tok.py")&&omitted===831684570,"head/export");ck(selected===1507003844&&full===2338688414&&[...u.values()].reduce((s,x)=>s+x,0)===1506990916,"byte sums");ck(m.actual_owner_incremental_bytes===null&&m.peak_staging_bytes===null&&m.complete_dependency_inclusive_bytes===null&&m.download_approved===false&&m.model_execution_authorized===false,"capacity");
 return {tracked:303,active:243,conditional:188,excluded:10,selected_source_bytes:selected,source_union_bytes:[...u.values()].reduce((s,x)=>s+x,0),omitted};
}
const paths={
  "cat": "catalog/effective-portfolio-2026-12-06-v110.json",
  "c": "catalog/snapshots/2026-12-07-v110-current-test-fields.json",
  "rd": "catalog/readiness/v110-2026-12-06-r216-all243-gates.json",
  "p": "catalog/preparation/2026-12-06-insurance-bundles-v110-r216.json",
  "q": "queues/proposed-v110-2026-12-06-r216.json",
  "a": "catalog/access/2026-12-06-v110-conditional-hub-gates.json",
  "m": "manifests/drafts/r216-2026-12-06-capacity-hold-source.candidate.json",
  "o": "catalog/revisions/v110-2026-12-06.json",
  "d": "catalog/decisions/2026-12-06-r216-owner-exclusions-and-capacity-holds.json",
  "l": "catalog/execution/2026-11-19-acquisition-ledger.json",
  "ap": "queues/approved.json"
};
const docs=Object.fromEntries(Object.entries(paths).map(([k,p])=>[k,JSON.parse(fs.readFileSync(path.join(root,p),'utf8'))]));
console.log('PASS R216',regression(docs));
