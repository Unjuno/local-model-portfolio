import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
function regression(d){
 const A=(x,m)=>{if(!x)throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),s=a=>a.reduce((z,x)=>z+x.bytes,0),ids=a=>a.map(x=>x.repo_id).sort(),id="cisco-ai/cisco-time-series-model-1.5";
 const m=d.manifest,w=m.wheel_references,ws=new Map(w.map(x=>[x.name,x])),f=m.runtime_source.files,old=d.oldmanifest.source_models[0],rec=d.ledger.models.find(x=>x.repo_id===id),active=d.cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)),cond=active.filter(x=>x.portfolio_decision==="conditional"),ex=d.cat.items.filter(x=>x.portfolio_decision==="excluded");
 A(d.cat.items.length===304&&active.length===236&&cond.length===183&&ex.length===18,"catalog invariants");A([d.read.records,d.prep.items,d.queue.candidates].every(x=>eq(ids(x),ids(active)))&&eq(ids(d.access.entries),ids(cond)),"active joins");A(d.approved.entries.length===0&&d.read.records.every(x=>!x.download_approved&&!x.ready_to_acquire)&&d.prep.items.every(x=>!x.download_approved)&&d.queue.candidates.every(x=>!x.download_approved)&&d.access.entries.every(x=>!x.download_authorized),"approval fail closed");A(ex.every(x=>d.queue.user_removed_repo_ids.includes(x.repo_id)),"owner exclusions");
 for(const [a,b] of [[d.oldread.records,d.read.records],[d.oldprep.items,d.prep.items],[d.oldqueue.candidates,d.queue.candidates]]){A(a.length===b.length&&a.every((x,i)=>x.repo_id===b[i].repo_id&&(x.repo_id===id||eq(x,b[i]))),"unrelated rows preserved")}
 const prior=d.oldread.records.find(x=>x.repo_id===id),next=d.read.records.find(x=>x.repo_id===id);A(eq(prior.blocking_gates,next.blocking_gates)&&prior.first_blocker===next.first_blocker,"no gate bypass");
 A(rec.status==="VERIFIED"&&rec.revision_sha===m.source_model_revision&&rec.files_verified===m.model_files.length&&rec.source_bytes===s(m.model_files)&&eq(rec.weight_files_sha256,m.existing_receipt.explicit_weight_sha256),"receipt scope");A(rec.weight_files_sha256.every(x=>m.model_files.some(y=>y.path===x.path&&y.lfs_sha256===x.sha256)),"receipt SHA identity");
 A(f.length===19&&new Set(f.map(x=>x.path)).size===19&&f.every(x=>/^[0-9a-f]{40}$/.test(x.git_blob_sha1)&&x.bytes>0)&&["LICENSE","NOTICE","requirements.txt","README.pypi.md","pyproject.toml"].every(p=>f.some(x=>x.path===p)),"fixed code package");A(old.runtime_source.selected_code_reference_files.every(x=>f.some(y=>x.path===y.path&&x.git_oid===y.git_blob_sha1&&x.bytes===y.bytes)),"prior code references");A(m.runtime_source.direct_requirements.length===5&&m.runtime_source.requirements_blob_sha1===f.find(x=>x.path==="requirements.txt").git_blob_sha1,"source root requirements");
 const cmp=(a,b)=>{const x=a.split(".").map(y=>parseInt(y,10)||0),y=b.split(".").map(y=>parseInt(y,10)||0);for(let i=0;i<Math.max(x.length,y.length);i++){const z=(x[i]||0)-(y[i]||0);if(z)return Math.sign(z)}return 0};
 function satisfies(req,to){const v=ws.get(to)?.version;A(v,"missing dependency "+to);const cs=req.split(";")[0].trim().replace(/^[\w.-]+/,"").replace(/[()\s]/g,"");for(const c of cs?cs.split(","):[]){const k=c.match(/^(==|>=|<=|!=|>|<|~=)([\d.]+)(\*)?$/);A(k,"constraint syntax "+req);const [,op,b,star]=k,z=cmp(v,b);A(star?(op==="=="?v.startsWith(b):!v.startsWith(b)):({">=":z>=0,"<=":z<=0,">":z>0,"<":z<0,"==":z===0,"!=":z!==0,"~=":z>=0&&v.startsWith(b.split(".").slice(0,-1).join(".")+".")})[op],"constraint "+req+" version "+v)}}
 const norm=x=>x.toLowerCase().replace(/_/g,"-");
 for(const req of m.runtime_source.direct_requirements)satisfies(req,norm(req.match(/^[\w.-]+/)[0]));
 A(w.length===31&&ws.size===31&&new Set(w.map(x=>x.sha256)).size===31&&w.every(x=>/^[0-9a-f]{64}$/.test(x.sha256)&&x.bytes>0&&(/(?:-none-any|-cp311-win_amd64|-abi3-win_amd64)\.whl$/.test(x.filename))),"wheel identities and ABI tags");
 for(const e of m.active_dependency_edges){A(ws.has(e.from),"edge source");satisfies(e.requirement,e.to)}
 const expectedPandas=["numpy","python-dateutil","tzdata"].sort();A(eq(m.active_dependency_edges.filter(e=>e.from==="pandas").map(e=>e.to).sort(),expectedPandas)&&m.active_dependency_edges.some(e=>e.from==="python-dateutil"&&e.to==="six"),"pandas/dateutil closure");
 const oldDb=new Map(d.db.wheel_references.map(x=>[x.name,x])),oldTiny=new Map(d.tiny.wheel_references.map(x=>[x.name,x]));
 A(w.filter(x=>x.reference_origin!=="new_PyPI_release_metadata").every(x=>[oldDb.get(x.name),oldTiny.get(x.name)].some(y=>y?.sha256===x.sha256&&y?.filename===x.filename&&y?.bytes===x.bytes)),"reused metadata identities");A(d.db.active_dependency_edges.filter(e=>ws.has(e.from)&&!["numpy","pandas","python-dateutil","tzdata","six"].includes(e.from)).every(e=>m.active_dependency_edges.some(x=>eq(x,e))),"reused dependency graph");
 const newW=w.filter(x=>x.reference_origin==="new_PyPI_release_metadata"),p=m.summary;A(newW.length===2&&s(newW)===23589970&&ws.get("numpy").version==="2.4.6"&&ws.get("pandas").version==="3.1.1","new wheel minimum requirements");A(p.model_reference_bytes===s(m.model_files)&&p.code_reference_bytes===s(f)&&p.wheel_reference_bytes===s(w)&&p.new_wheel_reference_bytes===s(newW)&&p.existing_reference_bytes===s(w)-s(newW)&&p.gross_model_code_wheel_reference_bytes===s(m.model_files)+s(f)+s(w)&&p.remaining_code_and_new_wheel_reference_bytes_if_all_receipt_and_prior_wheels_match===s(f)+s(newW),"byte arithmetic");
 A(m.complete_dependency_inclusive_bytes===null&&m.actual_owner_incremental_bytes===null&&m.peak_staging_bytes===null&&m.peak_inference_ram_bytes===null&&m.physical_savings_bytes===null&&m.reservation_change_bytes===0&&!m.approval_ready&&!m.download_approved&&!m.model_execution_authorized&&!m.owner_local_hash_verified&&!m.offline_restore_verified,"unknown capacity and rights fail closed");A(m.archive_limit_bytes===4000000000000&&m.minimum_free_bytes===200000000000,"policy caps");A(d.current.latest_r221_ctsm15_runtime.manifest.endsWith("r221-2026-12-07-ctsm15-source-runtime.candidate.json")&&d.current.latest_r219_owner_exchange_and_dbs&&d.current.latest_r218_specialist_shared_runtime&&d.current.latest_r220_idol_dependency_closure,"current evidence pointers");
 A(!d.decision.selection_changed&&d.decision.decisions.find(x=>x.repo_id==="google/timesfm-3.0-pytorch").decision==="RESEARCH_HOLD_NOT_REGISTERED"&&!d.cat.items.some(x=>x.repo_id==="google/timesfm-3.0-pytorch"),"candidate not implicitly registered");
 return {active:active.length,code_files:f.length,wheel_count:w.length,dependency_edges:m.active_dependency_edges.length,new_wheel_bytes:s(newW),reference_bytes:p.gross_model_code_wheel_reference_bytes};
}
const paths={
  "current": "catalog/CURRENT.json",
  "cat": "catalog/effective-portfolio-2026-12-07-v112.json",
  "oldread": "catalog/readiness/v112-2026-12-07-r220-idol-all236-gates.json",
  "oldprep": "catalog/preparation/2026-12-07-insurance-bundles-v112-r220-idol.json",
  "oldqueue": "queues/proposed-v112-2026-12-07-r220-idol.json",
  "access": "catalog/access/2026-12-07-v112-conditional-hub-gates.json",
  "oldmanifest": "manifests/drafts/r173-2026-11-28-ctsm15-immutable-source.candidate.json",
  "ledger": "catalog/execution/2026-11-19-acquisition-ledger.json",
  "pool": "manifests/drafts/r214-2026-12-05-shared-runtime-pool.candidate.json",
  "db": "manifests/drafts/r218-2026-12-07-dbs-tiger-runtime.candidate.json",
  "tiny": "manifests/drafts/r204b-2026-12-04-tinycast-wheel-metadata.candidate.json",
  "approved": "queues/approved.json",
  "limits": "policies/limits.json",
  "manifest": "manifests/drafts/r221-2026-12-07-ctsm15-source-runtime.candidate.json",
  "read": "catalog/readiness/v112-2026-12-07-r221-all236-gates.json",
  "prep": "catalog/preparation/2026-12-07-insurance-bundles-v112-r221.json",
  "queue": "queues/proposed-v112-2026-12-07-r221.json",
  "decision": "catalog/decisions/2026-12-07-r221-ctsm15-timesfm3.json"
};
const docs=Object.fromEntries(Object.entries(paths).map(([k,p])=>[k,JSON.parse(fs.readFileSync(path.join(root,p),'utf8'))]));
console.log('PASS R221',regression(docs));
const negative=[["missing NOTICE",x=>x.manifest.runtime_source.files=x.manifest.runtime_source.files.filter(y=>y.path!=="NOTICE")],
["old NumPy",x=>x.manifest.wheel_references.find(y=>y.name==="numpy").version="2.4.4"],
["missing pandas dependency",x=>x.manifest.active_dependency_edges=x.manifest.active_dependency_edges.filter(y=>!(y.from==="pandas"&&y.to==="tzdata"))],
["receipt hash drift",x=>x.manifest.existing_receipt.explicit_weight_sha256[0].sha256="0".repeat(64)],
["false approval",x=>x.read.records[0].download_approved=true],
["owner bytes invented",x=>x.manifest.actual_owner_incremental_bytes=0],
["unrelated selection change",x=>x.queue.candidates.find(y=>y.repo_id!=="cisco-ai/cisco-time-series-model-1.5").selection="select"]];
for(const [name,mut] of negative){const x=JSON.parse(JSON.stringify(docs));mut(x);let rejected=false;try{regression(x)}catch(e){rejected=true}if(!rejected)throw Error('negative fixture accepted '+name);console.log('PASS rejection',name)}

function rebaseTest(x){
 const A=(v,msg)=>{if(!v)throw Error(msg)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),id="cisco-ai/cisco-time-series-model-1.5",ids=a=>a.map(z=>z.repo_id).sort();
 const a=x.cat.items.filter(z=>["conditional","select"].includes(z.portfolio_decision)),cond=a.filter(z=>z.portfolio_decision==="conditional"),ex=x.cat.items.filter(z=>z.portfolio_decision==="excluded");
 A(x.cat.items.length===304&&a.length===236&&cond.length===183&&ex.length===18,"catalog counts");
 A([x.read.records,x.prep.items,x.queue.candidates].every(z=>eq(ids(z),ids(a)))&&eq(ids(x.access.entries),ids(cond)),"active joins");
 A(x.approved.entries.length===0&&x.read.records.every(z=>!z.download_approved&&!z.ready_to_acquire)&&x.prep.items.every(z=>!z.download_approved)&&x.queue.candidates.every(z=>!z.download_approved)&&x.access.entries.every(z=>!z.download_authorized),"stop/approvals");
 A(ex.every(z=>x.queue.user_removed_repo_ids.includes(z.repo_id)),"excluded denylist");
 for(const [k,arr] of [["read","records"],["prep","items"],["queue","candidates"]]){
 A(x["prior_"+k][arr].every((z,i)=>z.repo_id===x[k][arr][i].repo_id&&(z.repo_id===id||eq(z,x[k][arr][i]))),"parallel rows "+k);
 A(eq(x["prior_"+k].r220_idol_dependency_closure,x[k].r220_idol_dependency_closure),"parallel pointer "+k);
 }
 A(eq(x.current.latest_r220_idol_dependency_closure,x.prior_current.latest_r220_idol_dependency_closure)&&eq(x.current.expected,x.prior_current.expected)&&x.current.materialized_catalog_path===x.prior_current.materialized_catalog_path,"parallel CURRENT and catalog");
 const old=x.prior_read.records.find(z=>z.repo_id===id),now=x.read.records.find(z=>z.repo_id===id);A(eq(old.blocking_gates,now.blocking_gates)&&old.first_blocker===now.first_blocker,"gates");
 const m=x.manifest;A(m.wheel_references.length===31&&m.runtime_source.files.length===19&&m.active_dependency_edges.length===34,"manifest scope");
 const rec=x.ledger.models.find(z=>z.repo_id===id);A(rec.status==="VERIFIED"&&rec.source_bytes===m.source_model_full_reference_bytes&&rec.revision_sha===m.source_model_revision&&eq(rec.weight_files_sha256,m.existing_receipt.explicit_weight_sha256),"receipt unchanged");
 A(m.actual_owner_incremental_bytes===null&&m.complete_dependency_inclusive_bytes===null&&!m.download_approved&&!m.model_execution_authorized&&!m.offline_restore_verified,"no false completion");
 return {tracked:x.cat.items.length,active:a.length,conditional:cond.length,excluded:ex.length,preserved_concurrent_rows:235,stopped:x.read.records.length};
}
// The immutable R220 sidecar rows are checked by regression() above; preservation of CURRENT's Idol pointer is also required.
