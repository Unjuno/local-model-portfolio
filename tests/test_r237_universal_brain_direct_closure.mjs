import fs from 'node:fs';
import assert from 'node:assert/strict';
function validate(m,pool,cat,q,prep,rd,approved,limits){
const check=(v,s)=>{if(!v)throw Error(s)},id="facebook/universal-brain-base";
const req={neuraltrain:"neuraltrain[pretrain]==0.5.0",neuralbench:"neuralbench==0.5.0",neuralset:"neuralset==0.5.0",neuralfetch:"neuralfetch==0.5.0",exca:"exca>=0.6.2",nilearn:"nilearn",pyyaml:"pyyaml",tqdm:"tqdm",setuptools:"setuptools>=77"};
check(m.repo_id===id&&m.reference_environment.os==="Windows"&&m.reference_environment.architecture==="x86_64"&&m.reference_environment.python==="3.12"&&!m.reference_environment.owner_verified,"environment");
check(m.packages.length===9&&new Set(m.packages.map(p=>p.name)).size===9&&m.packages.every(p=>req[p.name]===p.source_requirement),"root coverage");
check(m.packages.filter(p=>p.role==="runtime").length===8&&m.packages.filter(p=>p.role==="build"&&p.name==="setuptools").length===1,"roles");
check(m.packages.every(p=>Number.isSafeInteger(p.wheel.bytes)&&p.wheel.bytes>0&&/^[a-f0-9]{64}$/.test(p.wheel.sha256)&&!p.wheel.yanked&&p.publisher_sha256_rechecked&&p.wheel.url.endsWith("/"+p.wheel.filename)),"identity");
check(m.packages.filter(p=>p.name.startsWith("neural")).every(p=>p.version==="0.5.0")&&m.packages.find(p=>p.name==="exca").version==="0.6.2"&&m.packages.find(p=>p.name==="setuptools").version==="84.2.1","versions");
check(m.packages.every(p=>p.wheel.filename.endsWith("py3-none-any.whl")||p.wheel.filename.endsWith("cp312-cp312-win_amd64.whl")),"tags");
const shared=m.packages.filter(p=>p.shared_pool_match),sum=xs=>xs.reduce((s,p)=>s+p.wheel.bytes,0);
check(shared.length===3&&shared.every(p=>pool.objects.some(x=>x.kind==="wheel"&&x.path===p.wheel.filename&&x.bytes===p.wheel.bytes&&x.sha256===p.wheel.sha256&&p.shared_pool_match.sha256===x.sha256&&p.shared_pool_match.bytes===x.bytes)),"shared");
check(m.summary.direct_wheel_reference_bytes===sum(m.packages)&&m.summary.shared_pool_reference_bytes===sum(shared)&&m.summary.gross_known_reference_bytes===m.summary.model_and_full_official_code_reference_bytes+sum(m.packages)&&m.summary.new_reference_bytes_vs_r230_excluding_existing_pool===sum(m.packages.filter(p=>!p.name.startsWith("neural")&&!p.shared_pool_match)),"bytes");
check(m.preservation_completion_level==="L2"&&m.l3_partial&&m.unresolved_transitive_requirements.length>0&&m.summary.complete_dependency_inclusive_bytes===null&&m.summary.actual_owner_incremental_bytes===null&&m.summary.physical_savings_bytes===null&&m.summary.peak_staging_bytes===null,"unknown");
check([m.complete_manifest,m.download_approved,m.download_enabled,m.approval_ready,m.owner_verified,m.offline_restore_verified].every(x=>x===false)&&m.reservation_change_bytes===0&&m.model_payload_downloaded_bytes===0&&m.wheel_payload_downloaded_bytes===0,"authority");
const key=x=>x.asset_kind+":"+x.repo_id,ids=xs=>xs.map(key).sort().join("\n"),active=cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision));
check(cat.items.length===318&&active.length===245&&new Set(cat.items.map(key)).size===318&&ids(active)===ids(q.candidates)&&ids(active)===ids(prep.items)&&ids(active)===ids(rd.records),"joins");
check(q.candidates.every(x=>x.download_approved===false&&x.not_authorized===true)&&rd.records.every(x=>x.download_approved===false&&x.ready_to_acquire===false)&&approved.entries.length===0,"STOP");
check(limits.archive_target_bytes===4000000000000&&limits.minimum_free_bytes===200000000000,"limits");
for(const xs of [cat.items,q.candidates,prep.items,rd.records]){const r=xs.find(x=>x.asset_kind==="model"&&x.repo_id===id);check(r?.r237_direct_runtime_reference?.direct_wheel_reference_bytes===m.summary.direct_wheel_reference_bytes&&r.r237_direct_runtime_reference.manifest&&r.r237_direct_runtime_reference.complete_manifest===false,"R237 joined");}
return true;
}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const m=read("manifests/drafts/r237-2026-12-13-universal-brain-direct-closure.candidate.json"),pool=read("manifests/drafts/r222-2026-12-07-shared-runtime-union.candidate.json"),cat=read("catalog/effective-portfolio-2026-12-13-v117-r237-brain-direct-closure.json"),q=read("queues/proposed-v117-2026-12-13-r237-brain-direct-closure.json"),p=read("catalog/preparation/2026-12-13-insurance-bundles-v117-r237-brain-direct-closure.json"),r=read("catalog/readiness/v117-2026-12-13-r237-brain-direct-closure-all245-gates.json"),approved=read('queues/approved.json'),limits=read('policies/limits.json');
assert.equal(validate(m,pool,cat,q,p,r,approved,limits),true);
const bad=[m=>m.packages.pop(),
m=>m.packages[4].wheel.sha256="bad",
m=>m.packages.find(p=>p.name==="pyyaml").wheel.filename="pyyaml-6.0.4-cp311-cp311-win_amd64.whl",
m=>m.packages.find(p=>p.name==="exca").version="0.6.4",
m=>m.summary.shared_pool_reference_bytes++,
m=>m.summary.actual_owner_incremental_bytes=0,
m=>m.download_approved=true,
m=>m.complete_manifest=true,
m=>m.preservation_completion_level="L3"];for(const f of bad){let copy=JSON.parse(JSON.stringify(m));f(copy);assert.throws(()=>validate(copy,pool,cat,q,p,r,approved,limits));}
console.log('R237 static 1 positive, '+bad.length+' rejection cases PASS; no physical runtime test');
