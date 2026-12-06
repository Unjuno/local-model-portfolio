import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
function regression({cat,c,r,p,q,a,w,db,o,d,ledger,ap,old,pool}){
 const A=(x,m)=>{if(!x)throw Error(m)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),ids=x=>x.map(y=>y.repo_id).sort(),sum=x=>x.reduce((s,n)=>s+n,0);
 const active=cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)),cond=active.filter(x=>x.portfolio_decision==="conditional"),excluded=cat.items.filter(x=>x.portfolio_decision==="excluded");
 A(cat.items.length===304&&new Set(ids(cat.items)).size===304&&active.length===236&&cond.length===183&&excluded.length===18,"catalog counts");A([r.records,p.items,q.candidates].every(x=>eq(ids(x),ids(active)))&&eq(ids(a.entries),ids(cond)),"sidecar joins");A(c.revision_id===cat.revision_id&&c.expected.active===236&&c.expected.by_decision.excluded===18&&r.summary.unknown_total_active===38&&o.expected_asset_count===304&&o.expected_active_count===236&&o.previous_active_count===239,"CURRENT/overlay");
 const changed=new Set([...d.excluded_ids,d.metadata_only_id]);A(cat.items.slice(0,303).every((x,i)=>x.repo_id===old.items[i].repo_id&&(changed.has(x.repo_id)||eq(x,old.items[i]))),"unrelated row");
 for(const id of [...d.excluded_ids,...d.parallel_preservation.previous_owner_exclusions]){const row=cat.items.find(x=>x.repo_id===id);A(row.portfolio_decision==="excluded"&&q.user_removed_repo_ids.includes(id)&&!active.some(x=>x.repo_id===id),"owner exclusion "+id)}
 A(q.user_removed_repo_ids.length===18&&excluded.every(x=>q.user_removed_repo_ids.includes(x.repo_id)),"denylist covers all exclusions");A(cat.items.find(x=>x.repo_id==="zhaoyangjia/PULSE").portfolio_decision==="conditional"&&cat.items.find(x=>x.repo_id==="facebook/dinov3-vith16plus-pretrain-lvd1689m").portfolio_decision==="conditional","codec / dependency preserved");A(c.latest_r218_specialist_shared_runtime&&c.latest_r218_owner_selection_and_pulse_runtime&&c.latest_r217_cosmos_shared_source,"parallel historical pointers");
 A(r.records.every(x=>!x.ready_to_acquire&&!x.download_approved)&&p.items.every(x=>!x.download_approved)&&q.candidates.every(x=>!x.download_approved)&&a.entries.every(x=>!x.download_authorized)&&ap.entries.length===0,"approval");
 A(w.model_source_files.length===22&&sum(w.model_source_files.map(x=>x.bytes))===4492710970&&w.model_source_reference_reduction_bytes===4660216008,"WePM size");A(Object.keys(w.export_complete_crosscheck).length===4&&Object.entries(w.export_complete_crosscheck).every(([path,[bytes,sha]])=>w.model_source_files.some(x=>x.path===path&&x.bytes===bytes&&x.lfs_sha256===sha))&&"unimodel_aux.safetensors" in w.export_complete_crosscheck,"WePM auxiliary");
 A(w.runtime_source.files.length===22&&sum(w.runtime_source.files.map(x=>x.bytes))===151103&&w.identity_union_reference_bytes===4492798779&&w.runtime_roots_publisher.length===10,"WePM code");
 const rec=ledger.models.find(x=>x.repo_id===db.repo_id);A(rec.status==="VERIFIED"&&rec.revision_sha===db.model_revision&&rec.source_bytes===4116715&&rec.files_verified===4,"DBS receipt");const wheels=new Map(db.wheel_references.map(x=>[x.name,x])),objects=new Map(pool.objects.map(x=>[x.sha256,x]));A(wheels.size===33&&db.active_dependency_edges.length===44&&db.active_dependency_edges.every(x=>wheels.has(x.to)),"wheel closure");const reused=db.wheel_references.filter(x=>objects.get(x.sha256)?.bytes===x.bytes&&objects.get(x.sha256)?.path===x.filename);A(reused.length===29&&sum(reused.map(x=>x.bytes))===160904114&&sum(db.wheel_references.map(x=>x.bytes))===162230108&&db.new_wheel_reference_bytes===1325994,"wheel reuse/bytes");
 const cmp=(a,b)=>{const x=a.split(".").map(Number),y=b.split(".").map(Number);for(let i=0;i<Math.max(x.length,y.length);i++){const d=(x[i]||0)-(y[i]||0);if(d)return Math.sign(d)}return 0};
 for(const e of db.active_dependency_edges){const v=wheels.get(e.to).version,s=e.requirement.split(";")[0].replace(/^[\w.-]+/,"").replace(/[()\s]/g,"");for(const k of s?s.split(","):[]){const m=k.match(/^(==|>=|<=|!=|>|<|~=)([\d.]+)(\*)?$/);A(m,"constraint syntax");const [,op,b,star]=m,n=cmp(v,b);A(star?(op==="=="?v.startsWith(b):!v.startsWith(b)):({">=":n>=0,"<=":n<=0,">":n>0,"<":n<0,"==":n===0,"!=":n!==0,"~=":n>=0&&v.startsWith(b.split(".").slice(0,-1).join(".")+".")})[op],"constraint "+e.to)}}
 A([w,db].every(x=>x.complete_dependency_inclusive_bytes===null&&x.actual_owner_incremental_bytes===null&&!x.download_approved&&!x.model_execution_authorized&&!x.offline_restore_verified),"capacity/authorization");
 return {active:236,excluded:18,conditional:183,shared_wheels:29,dependency_edges:44,wepm_reduction:4660216008};
}
const paths={
  "cat": "catalog/effective-portfolio-2026-12-07-v112.json",
  "c": "catalog/CURRENT.json",
  "r": "catalog/readiness/v112-2026-12-07-r219-all236-gates.json",
  "p": "catalog/preparation/2026-12-07-insurance-bundles-v112-r219.json",
  "q": "queues/proposed-v112-2026-12-07-r219.json",
  "a": "catalog/access/2026-12-07-v112-conditional-hub-gates.json",
  "w": "manifests/drafts/r218-2026-12-07-wepm2b-source-runtime.candidate.json",
  "db": "manifests/drafts/r218-2026-12-07-dbs-tiger-runtime.candidate.json",
  "o": "catalog/revisions/v112-2026-12-07.json",
  "d": "catalog/decisions/2026-12-07-r219-owner-exchange-wepm-dbs.json",
  "ledger": "catalog/execution/2026-11-19-acquisition-ledger.json",
  "ap": "queues/approved.json",
  "old": "catalog/effective-portfolio-2026-12-07-v111.json",
  "pool": "manifests/drafts/r214-2026-12-05-shared-runtime-pool.candidate.json"
};
const docs=Object.fromEntries(Object.entries(paths).map(([k,p])=>[k,JSON.parse(fs.readFileSync(path.join(root,p),'utf8'))]));
console.log('PASS R219',regression(docs));
for(const [name,mut] of [["missing auxiliary",x=>delete x.w.export_complete_crosscheck["unimodel_aux.safetensors"]],["stale owner denylist",x=>x.q.user_removed_repo_ids=x.q.user_removed_repo_ids.filter(id=>id!==x.d.excluded_ids[0])],["wrong wheel version",x=>x.db.wheel_references.find(y=>y.name==="rotary-embedding-torch").version="0.1.0"],["approval drift",x=>x.r.records[0].download_approved=true],["lost concurrent PULSE metadata",x=>delete x.c.latest_r218_owner_selection_and_pulse_runtime]]){const cloned=JSON.parse(JSON.stringify(docs));mut(cloned);let rejected=false;try{regression(cloned)}catch(e){rejected=true}if(!rejected)throw Error("negative test failed "+name);console.log("PASS rejection",name);}
