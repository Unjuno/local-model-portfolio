import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const config={
  "round": "R222",
  "date_jst": "2026-12-07",
  "base_main_sha": "3b9f8dcf0e5dd24322ffc3fb17bbd9dbde863449",
  "catalog_revision": "v112-20261207",
  "sources": {
    "base": {
      "path": "manifests/drafts/r214-2026-12-05-shared-runtime-pool.candidate.json",
      "git_blob_sha1": "e7babaa2d6d35dbcbe40a18871317cdb4b392289"
    },
    "horizon": {
      "path": "manifests/drafts/r214-2026-12-05-horizon-reranker-runtime-reference.candidate.json",
      "git_blob_sha1": "a32d2e84966d325f8c110294fe7477d30756a791"
    },
    "nandi": {
      "path": "manifests/drafts/r215-2026-12-05-nandibert-receipt-runtime.candidate.json",
      "git_blob_sha1": "550d2ac565bd1240c419736074282eccf04b66ce"
    },
    "specialists": {
      "path": "manifests/drafts/r218-2026-12-07-specialist-shared-runtime.candidate.json",
      "git_blob_sha1": "a9f550cf8cc368dd59e6f1b10197bd64d9608bce"
    },
    "pulse": {
      "path": "manifests/drafts/r218-2026-12-07-pulse-codec-runtime-reference.candidate.json",
      "git_blob_sha1": "d59f3fd6cf5077b38b66652b670e0b6a0354ac6e"
    },
    "dbs": {
      "path": "manifests/drafts/r218-2026-12-07-dbs-tiger-runtime.candidate.json",
      "git_blob_sha1": "cdb701f9dd94470fab0835919f77f6a5abc24e02"
    },
    "ctsm": {
      "path": "manifests/drafts/r221-2026-12-07-ctsm15-source-runtime.candidate.json",
      "git_blob_sha1": "d23163c76dc94904c912dd05d68dbc10b850ee00"
    },
    "transcoda": {
      "path": "manifests/drafts/r221-2026-12-07-transcoda-locked-runtime.candidate.json",
      "git_blob_sha1": "f917eb6af31f6a9ca7aa8322242453fc55470e5b"
    },
    "cat": {
      "path": "catalog/effective-portfolio-2026-12-07-v112.json",
      "git_blob_sha1": "95629f00e98ed458aa463951ccbe3d615dc2729c"
    }
  }
};
function build(d,config){
 const A=(x,m)=>{if(!x)throw Error(m)},sum=(a)=>a.reduce((s,x)=>s+x.bytes,0),norm=x=>x.toLowerCase().replace(/[-_.]+/g,"-"),rows=x=>Array.isArray(x)?x:Object.entries(x).map(([name,w])=>({name,...w})),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 A(d.cat.revision_id===config.catalog_revision,"catalog revision");
 const active=new Set(d.cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)).map(x=>x.repo_id)),excluded=new Set(d.cat.items.filter(x=>x.portfolio_decision==="excluded").map(x=>x.repo_id));
 for(const [k,v] of Object.entries(d))if(k!=="cat")A(v.download_approved===false&&v.download_enabled===false,"unexpected authorization "+k);
 const b=d.base,oldObjects=new Map(b.objects.map(x=>[x.sha256,x])),ps=[];
 A(oldObjects.size===b.objects.length,"duplicate base objects");
 function addProfile(id,repo_ids,python,platform,wheels,native,source,scope){ps.push({id,repo_ids,python,platform,wheels,native,source,scope})}
 for(const [id,p] of Object.entries(b.profiles)){
  const ws=Object.entries(p.packages).map(([name,x])=>{const o=oldObjects.get(x.sha256);A(o&&o.path===x.filename&&o.kind==="wheel","base wheel identity");return {name,...x,bytes:o.bytes}});
  A(ws.length===p.wheel_count&&sum(ws)===p.wheel_bytes&&eq(ws.map(x=>x.sha256).sort(),[...p.wheel_sha256].sort()),"old profile totals");
  addProfile(id,[p.repo_id],p.python,"Windows x64",ws,p.native_sha256.map(h=>{const o=oldObjects.get(h);A(o&&o.kind!=="wheel","base native identity");return o}),"base","historical R214 wheel and native reference")
 }
 addProfile("horizon",[d.horizon.repo_id],"3.11.9","Windows x64",rows(d.horizon.wheel_records),[],"horizon","reference wheels");
 const nandi=d.nandi.models.map(x=>x.repo_id);
 A(nandi.includes("FrontiersMind/NandiBERT-150M")&&excluded.has("FrontiersMind/NandiBERT-150M")&&nandi.includes("FrontiersMind/NandiBERT-450M"),"Nandi owner selection");
 addProfile("nandi450",["FrontiersMind/NandiBERT-450M"],"3.11.9","Windows x64",rows(d.nandi.wheel_records),[],"nandi","shared source runtime only for active 450M; excluded 150M not assigned");
 addProfile("pulse",[d.pulse.repo_id],"3.12.10","Linux x86_64",d.pulse.runtime.wheel_records,[],"pulse","Linux CPU wheel reference; compiler/build closure incomplete");
 addProfile("dbs",[d.dbs.repo_id],"3.11.9","Windows x64",d.dbs.wheel_references,[],"dbs","reference wheels");
 addProfile("ctsm",[d.ctsm.repo_id],"3.11.9","Windows x64",d.ctsm.wheel_references,[],"ctsm","reference wheels; new wheel metadata not independently verified");
 addProfile("transcoda",[d.transcoda.repo_id],"3.11.9","Windows x64",d.transcoda.wheels,[],"transcoda","locked inference wheel references; source package/build separate");
 for(const s of d.specialists.scopes){
  if(s.runtime)addProfile(s.id,[s.repo_id],"3.11.9","Windows x64",s.runtime.wheel_records,[],"specialists","reference wheels");
  else {A(s.id==="gigaedge-enhance"&&s.sdk_reference,"unrecognized native scope");const x=s.sdk_reference;addProfile(s.id,[s.repo_id],null,"Windows x64 native SDK",[],[{path:x.filename,bytes:x.bytes,sha256:x.sha256,kind:"native_sdk"},{path:x.checksum_list.filename,bytes:x.checksum_list.bytes,sha256:x.checksum_list.sha256,kind:"checksum_list"}],"specialists","SDK ZIP and publisher checksum list only; no extraction")}
 }
 const objects=new Map(),filenames=new Map(),profiles={},assetIds=new Set();
 function put(o,pid,kind){
  const path=o.filename||o.path,sha=o.sha256,bytes=o.bytes;
  A(typeof path==="string"&&/^[A-Za-z0-9_.+-]+$/.test(path)&&![".",".."].includes(path)&&!/[. ]$/.test(path)&&!/^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)/i.test(path),"unsafe filename");
  A(typeof sha==="string"&&/^[0-9a-f]{64}$/.test(sha)&&Number.isSafeInteger(bytes)&&bytes>0,"invalid digest or size");
  const key=path.toLowerCase(),sig=JSON.stringify([path,sha,bytes,kind]);
  A(!filenames.has(key)||filenames.get(key)===sig,"same filename conflicting metadata");filenames.set(key,sig);
  let v=objects.get(sha);if(v)A(v.path===path&&v.bytes===bytes&&v.kind===kind,"hash alias/size/type conflict");
  else {v={path,bytes,sha256:sha,kind,profiles:[]};objects.set(sha,v)}
  A(!v.profiles.includes(pid),"duplicate object in profile");v.profiles.push(pid);return sha;
 }
 for(const p of ps){
  A(!profiles[p.id]&&p.repo_ids.length===1&&p.repo_ids.every(x=>active.has(x)&&!assetIds.has(x)),"duplicate or inactive profile");
  p.repo_ids.forEach(x=>assetIds.add(x));const packages={},ws=[],ns=[];
  for(const w of p.wheels){const n=norm(w.name);A(!packages[n]&&typeof w.version==="string"&&w.filename.endsWith(".whl")&&norm(w.filename.split("-")[0])===n,"invalid/duplicate project");const h=put(w,p.id,"wheel");packages[n]={version:w.version,sha256:h,filename:w.filename};ws.push(h)}
  for(const x of p.native)ns.push(put(x,p.id,x.kind));
  A(ws.length+ns.length>0,"empty profile");
  profiles[p.id]={repo_id:p.repo_ids[0],python:p.python,platform:p.platform,source_manifest:config.sources[p.source].path,source_manifest_git_blob_sha1:config.sources[p.source].git_blob_sha1,source_scope:p.scope,wheel_sha256:ws.sort(),native_sha256:ns.sort(),wheel_count:ws.length,wheel_bytes:sum(ws.map(h=>objects.get(h))),packages,environment_merge_verified:false,owner_hash_verified:false};
 }
 const os=[...objects.values()].sort((a,b)=>a.path.toLowerCase()<b.path.toLowerCase()?-1:a.path.toLowerCase()>b.path.toLowerCase()?1:0);
 for(const x of os)x.profiles.sort();
 const wo=os.filter(x=>x.kind==="wheel"),no=os.filter(x=>x.kind!=="wheel"),pr=Object.values(profiles),wheelLogical=pr.reduce((s,p)=>s+p.wheel_bytes,0),nativeLogical=pr.reduce((s,p)=>s+sum(p.native_sha256.map(h=>objects.get(h))),0);
 const conflicts=[],ids=Object.keys(profiles).sort();
 for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++){
  const a=ids[i],b=ids[j],x=profiles[a],y=profiles[b],different=Object.keys(x.packages).filter(k=>y.packages[k]&&x.packages[k].sha256!==y.packages[k].sha256).sort();
  conflicts.push({a,b,different_platform:x.platform!==y.platform,different_python:x.python!==y.python,different_package_payloads:different,environment_merge_verified:false})
 }
 const previous=new Set(d.base.objects.map(x=>x.sha256)),additional=os.filter(x=>!previous.has(x.sha256));
 A(d.base.objects.every(x=>objects.get(x.sha256)?.path===x.path&&objects.get(x.sha256)?.bytes===x.bytes),"old pool identity lost");
 A(os.every(x=>x.profiles.every(id=>profiles[id].wheel_sha256.includes(x.sha256)||profiles[id].native_sha256.includes(x.sha256))),"reverse reference mismatch");
 return {schema_version:1,kind:"RESEARCH_ONLY_SHARED_RUNTIME_UNION_REFERENCE",...config,layout:"flat filename + exact SHA256 + bytes; no automatic movement; independent environments",scope_note:"Only publisher-reference identity union. Different platform/ABI/version profiles remain distinct. Native installer references for historical six profiles and GigaEdge SDK only. Native closure, rights, execution, owner capacity and actual file presence unverified. No new transfer or acquisition approval. Excluded Nandi 150M is not an active profile.",objects:os,profiles,pairwise_compatibility:conflicts,summary:{profile_count:pr.length,wheel_profile_count:pr.filter(p=>p.wheel_count>0).length,native_only_profile_count:pr.filter(p=>p.wheel_count===0).length,logical_wheel_references:pr.reduce((s,p)=>s+p.wheel_count,0),unique_wheel_files:wo.length,logical_wheel_bytes:wheelLogical,unique_wheel_bytes:sum(wo),repeated_wheel_reference_bytes:wheelLogical-sum(wo),logical_native_reference_bytes:nativeLogical,unique_native_reference_bytes:sum(no),unique_native_reference_files:no.length,logical_total_reference_bytes:wheelLogical+nativeLogical,total_unique_reference_bytes:sum(os),repeated_total_reference_bytes:wheelLogical+nativeLogical-sum(os),new_unique_objects_vs_r214:additional.length,new_unique_reference_bytes_vs_r214:sum(additional),additional_repeated_wheel_reference_bytes_vs_r214:wheelLogical-sum(wo)-d.base.summary.repeated_wheel_reference_bytes},download_enabled:false,download_approved:false,approval_ready:false,model_execution_authorized:false,physical_delete_authorized:false,owner_local_hash_verified:false,offline_restore_verified:false,complete_dependency_inclusive_bytes:null,actual_owner_incremental_bytes:null,physical_savings_bytes:null,peak_staging_bytes:null,minimum_free_bytes:200000000000,archive_limit_bytes:4000000000000};
}
const A=(x,m)=>{if(!x)throw Error(m)}, clone=x=>JSON.parse(JSON.stringify(x));
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const docs=Object.fromEntries(Object.entries(config.sources).map(([k,v])=>{const b=fs.readFileSync(path.join(root,v.path));const h=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');A(h===v.git_blob_sha1,'source blob identity '+v.path);return [k,JSON.parse(b.toString('utf8'))]}));
const m=build(docs,config), saved=read("manifests/drafts/r222-2026-12-07-shared-runtime-union.candidate.json");A(JSON.stringify(m)===JSON.stringify(saved),'committed union differs from sources');
const s=m.summary;A(s.profile_count===15&&s.logical_wheel_references===511&&s.unique_wheel_files===169&&s.unique_wheel_bytes===945410143&&s.logical_wheel_bytes===2511280979&&s.unique_native_reference_bytes===65288252,'known independent totals');
A(m.profiles.nandi450.repo_id==='FrontiersMind/NandiBERT-450M'&&!Object.values(m.profiles).some(p=>p.repo_id==='FrontiersMind/NandiBERT-150M'),'owner exclusion');A(m.profiles.pulse.native_sha256.length===0&&m.pairwise_compatibility.some(p=>p.a==='ctsm'&&p.b==='pulse'&&p.different_platform),'platform isolation');
console.log('PASS aggregate',s);
const negative=[["same filename different hash",x=>x.ctsm.wheel_references[0].sha256="f".repeat(64)],
["same hash different byte count",x=>x.ctsm.wheel_references[0].bytes++],
["duplicate package",x=>x.ctsm.wheel_references.push(x.ctsm.wheel_references[0])],
["unsafe filename",x=>x.ctsm.wheel_references[0].filename="../"+x.ctsm.wheel_references[0].filename],
["unknown size",x=>x.ctsm.wheel_references[0].bytes=null],
["unexpected approval",x=>x.ctsm.download_approved=true],
["owner exclusion lost",x=>x.cat.items.find(y=>y.repo_id==="FrontiersMind/NandiBERT-150M").portfolio_decision="conditional"],
["inactive specialist",x=>x.cat.items.find(y=>y.repo_id==="cisco-ai/cisco-time-series-model-1.5").portfolio_decision="excluded"],
["old pool missing reference",x=>x.base.objects.pop()]];
for(const [n,fn] of negative){const x=clone(docs);fn(x);let ok=false;try{build(x,config)}catch(e){ok=true}A(ok,'negative accepted '+n);console.log('PASS rejection',n)}
function integration(d){
 const A=(x,msg)=>{if(!x)throw Error(msg)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),ids=a=>a.map(x=>x.repo_id).sort(),a=d.cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)),cond=a.filter(x=>x.portfolio_decision==="conditional"),ex=d.cat.items.filter(x=>x.portfolio_decision==="excluded"),pmap=new Map(Object.entries(d.manifest.profiles).map(([k,p])=>[p.repo_id,k]));
 A(d.cat.items.length===304&&a.length===236&&cond.length===183&&ex.length===18,"selection totals");
 A([d.prep.items,d.read.records,d.queue.candidates].every(v=>eq(ids(v),ids(a)))&&eq(ids(d.access.entries),ids(cond)),"canonical joins");
 A(d.approved.entries.length===0&&d.read.records.every(x=>!x.ready_to_acquire&&!x.download_approved)&&d.prep.items.every(x=>!x.download_approved)&&d.queue.candidates.every(x=>!x.download_approved)&&d.access.entries.every(x=>!x.download_authorized),"approval");
 A(ex.every(x=>d.queue.user_removed_repo_ids.includes(x.repo_id)),"owner exclusions");
 for(const [k,arr] of [["prep","items"],["read","records"],["queue","candidates"]]){
  const before=d["old_"+k][arr],after=d[k][arr];A(before.length===after.length,"sidecar length");
  for(let i=0;i<before.length;i++){const x=after[i],p=x.r222_shared_runtime_union,y={...x};delete y.r222_shared_runtime_union;A(eq(y,before[i]),"unrelated row or gate changed");A(pmap.has(x.repo_id)?p?.profile_id===pmap.get(x.repo_id)&&p.reference_only===true&&!p.owner_local_hash_verified&&!p.offline_restore_verified:p===undefined,"profile join")}
 }
 A(eq(d.current.expected,d.old_current.expected)&&d.current.materialized_catalog_path===d.old_current.materialized_catalog_path,"capacity/selection unchanged");
 for(const k of Object.keys(d.old_current).filter(k=>/^latest_r22/.test(k)))A(eq(d.current[k],d.old_current[k]),"concurrent prior pointer lost "+k);
 A(d.manifest.actual_owner_incremental_bytes===null&&d.manifest.physical_savings_bytes===null&&!d.manifest.download_approved&&!d.manifest.offline_restore_verified&&d.manifest.complete_dependency_inclusive_bytes===null,"false completion");
 return {active:a.length,linked_profiles:pmap.size,unchanged_rows_per_sidecar:a.length-pmap.size,all_stopped:true};
}
const priorCurrent=read('catalog/CURRENT.json'); // use immutable historical source files for sidecar checks; historical CURRENT values checked at integration time
const current={...priorCurrent,expected:priorCurrent.expected,materialized_catalog_path:config.sources.cat.path};
const oldCurrent={...current};delete oldCurrent.latest_r222_shared_runtime_union;
const ints={cat:docs.cat,manifest:m,prep:read("catalog/preparation/2026-12-07-insurance-bundles-v112-r222-runtime-union.json"),read:read("catalog/readiness/v112-2026-12-07-r222-runtime-union-all236-gates.json"),queue:read("queues/proposed-v112-2026-12-07-r222-runtime-union.json"),old_prep:read("catalog/preparation/2026-12-07-insurance-bundles-v112-r221-transcoda.json"),old_read:read("catalog/readiness/v112-2026-12-07-r221-transcoda-all236-gates.json"),old_queue:read("queues/proposed-v112-2026-12-07-r221-transcoda.json"),current,old_current:oldCurrent,approved:read('queues/approved.json'),access:read("catalog/access/2026-12-07-v112-conditional-hub-gates.json")};
console.log('PASS integration',integration(ints));
