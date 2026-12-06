import fs from "node:fs";
function verify(x){
const {m,pool,s,c,prep,ready,queue,rs,es,approved,view,access,before}=x;
const ok=(cond,msg)=>{if(!cond)throw Error(msg)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), ids=a=>a.map(z=>z.asset_kind+":"+z.repo_id).sort(), sum=a=>a.reduce((n,z)=>n+z.bytes,0), w=m.wheels;
ok(m.repo_id==="btrkeks/transcoda-v2.1"&&m.model_revision===s.model_revision&&m.code_revision===s.code_scope_revision&&m.checkpoint.publisher_lfs_sha256===s.model_files.find(z=>z.path==="transcoda-v2.1.ckpt").publisher_lfs_sha256,"source identity");
ok(m.lock.git_blob_sha==="12e238a60ecbbadc62191540c77b3828586d971b"&&m.lock.bytes===593757,"lock identity");
ok(w.length===78&&m.active_dependency_edges.length===146&&new Set(w.map(z=>z.name)).size===78,"wheel or edge count");
ok(w.every(z=>/^[0-9a-f]{64}$/.test(z.sha256)&&Number.isSafeInteger(z.bytes)&&z.bytes>0&&z.filename.endsWith(".whl")&&z.url.startsWith("https://")),"wheel identity");
const names=new Map(w.map(z=>[z.name,z.version]));names.set("transcoda",m.root_package.version);
ok(m.active_dependency_edges.every(e=>names.has(e.from)&&names.has(e.to)&&(!e.version||names.get(e.to)===e.version)),"edge coverage");
const reach=new Set(["transcoda"]);for(let i=0;i<79;i++)for(const e of m.active_dependency_edges)if(reach.has(e.from))reach.add(e.to);ok(reach.size===79,"reachability");
ok(names.get("torch")==="2.9.1"&&names.get("torchvision")==="0.24.1"&&names.has("xgrammar"),"runtime pins");
const matches=w.filter(z=>pool.objects.some(o=>o.kind==="wheel"&&o.path===z.filename&&o.sha256===z.sha256&&o.bytes===z.bytes));
ok(w.every(z=>z.shared_pool_exact_match===matches.includes(z)),"pool match");
ok(sum(w)===277125373&&m.summary.wheel_reference_bytes===sum(w)&&m.summary.exact_shared_pool_wheels===matches.length&&m.summary.exact_shared_pool_reference_bytes===sum(matches)&&m.summary.unmatched_wheel_reference_bytes===sum(w)-sum(matches)&&m.summary.gross_model_code_wheel_reference_bytes===s.model_plus_code_reference_bytes+sum(w),"byte accounting");
ok(m.preservation_completion_level==="L2"&&m.l3_partial===true&&m.final_selected_file_bytes===null&&m.complete_dependency_inclusive_bytes===null&&m.actual_owner_incremental_bytes===null&&m.peak_staging_bytes===null&&m.offline_restore_verified===false&&!m.download_enabled&&!m.download_approved&&!m.model_execution_authorized&&!m.physical_delete_authorized,"fail closed");
const active=view.items.filter(z=>["select","conditional"].includes(z.portfolio_decision)),conditional=active.filter(z=>z.portfolio_decision==="conditional");
ok(view.items.length===304&&active.length===236&&conditional.length===183&&c.expected.active===236&&c.expected.tracked===304,"catalog counts");
ok(eq(ids(active),ids(prep.items))&&eq(ids(active),ids(ready.records))&&eq(ids(active),ids(queue.candidates))&&eq(ids(conditional),ids(access.entries)),"sidecar coverage");
ok(ready.records.every(z=>!z.download_approved&&!z.ready_to_acquire)&&queue.candidates.every(z=>!z.download_approved&&z.not_authorized)&&!queue.download_enabled&&!prep.download_enabled&&approved.entries.length===0,"no approval");
for(const [i,rows,key] of [[0,prep.items,"items"],[1,ready.records,"records"],[2,queue.candidates,"candidates"]]){const old=before[i][key];ok(eq(rows.filter(z=>z.repo_id!==m.repo_id),old.filter(z=>z.repo_id!==m.repo_id)),"unrelated row changed");const a=rows.find(z=>z.repo_id===m.repo_id),b=old.find(z=>z.repo_id===m.repo_id);ok(a.preservation_completion_level==="L2"&&a.r221_partial_L3&&a.r221_locked_wheel_count===78,"stage");if(i===1)ok(eq(a.blocking_gates,b.blocking_gates),"gate removed");}
ok(rs.catalog_revision===c.revision_id&&es.portfolio_revision===c.revision_id&&rs.tracked_assets===304&&es.tracked_assets===304&&rs.active_assets===236&&es.active_assets===236&&rs.source_ledger===c.latest_active_readiness_audit.summary_path&&!rs.owner_HDD_verified&&!es.physical_HDD_capacity_verified,"status pointer");
ok(c.expected.budget_scenario.final_selected_total_bytes===null&&c.expected.budget_scenario.final_headroom_bytes===null&&c.expected.budget_scenario.r221_new_reservation_cap_change_bytes===0,"budget unknown");return "PASS";}
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
const paths={"m":"manifests/drafts/r221-2026-12-07-transcoda-locked-runtime.candidate.json","pool":"manifests/drafts/r214-2026-12-05-shared-runtime-pool.candidate.json","s":"manifests/drafts/r206-2026-12-05-transcoda-fixed-source-receipt.candidate.json","c":"catalog/CURRENT.json","prep":"catalog/preparation/2026-12-07-insurance-bundles-v112-r221-transcoda.json","ready":"catalog/readiness/v112-2026-12-07-r221-transcoda-all236-gates.json","queue":"queues/proposed-v112-2026-12-07-r221-transcoda.json","rs":"catalog/readiness/CURRENT.json","es":"catalog/estimates/CURRENT.json","approved":"queues/approved.json","view":"catalog/effective-portfolio-2026-12-07-v112.json","access":"catalog/access/2026-12-07-v112-conditional-hub-gates.json"};
const x=Object.fromEntries(Object.entries(paths).map(([k,p])=>[k,read(p)]));
x.before=["catalog/preparation/2026-12-07-insurance-bundles-v112-r221.json","catalog/readiness/v112-2026-12-07-r221-all236-gates.json","queues/proposed-v112-2026-12-07-r221.json"].map(read);
console.log(verify(x));
const cases=[z=>z.m.wheels.pop(),z=>z.m.wheels[0].sha256="bad",z=>z.m.summary.wheel_reference_bytes++,z=>z.m.active_dependency_edges[0].to="absent",z=>z.m.download_approved=true,z=>z.ready.records.find(a=>a.repo_id===z.m.repo_id).blocking_gates.pop(),z=>z.rs.active_assets=247,z=>z.m.preservation_completion_level="L4"];
for(const mutate of cases){const y=JSON.parse(JSON.stringify(x));mutate(y);let rejected=false;try{verify(y)}catch(e){rejected=true}if(!rejected)throw Error("negative test failed");}console.log("8 negative cases rejected");
