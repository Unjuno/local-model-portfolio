import fs from 'node:fs';
import crypto from 'node:crypto';
function validate(m,s,p){
 const req=(ok,msg)=>{if(!ok)throw Error(msg)};
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const sum=a=>a.reduce((n,x)=>n+x.bytes,0);
 const ishash=h=>typeof h==="string"&&/^[0-9a-f]{64}$/.test(h);
 req(m.repo_id==="google/timesfm-3.0-pytorch"&&m.model_revision===s.model_revision&&m.code_revision===s.code_revision,"identity");
 req(m.source_manifest.git_blob_sha1==="12eb557c5d72e6332a29b6faa17e7afc36c5bcdb"&&m.shared_pool_manifest.git_blob_sha1==="8a22afb3de227140e8671bfef3cdb6acddd35c2f","source blob pins");
 req(eq(m.reference_environment,s.reference_environment)&&eq(m.license,s.license),"environment and license");
 req(eq(m.scope.model,s.model_files)&&eq(m.scope.code,s.code_files),"model/code scope");
 req(eq(m.scope.wheels,s.wheel_references.map(({filename,bytes,sha256,metadata_sha256})=>({path:filename,bytes,sha256,metadata_sha256}))),"wheel scope");
 req(m.scope.bootstrap.length===2&&new Set(m.scope.bootstrap.map(x=>x.path)).size===2,"bootstrap count");
 for(const b of m.scope.bootstrap)req(["python-3.11.9-amd64.exe","python-3.11.9-amd64.exe.sigstore"].includes(b.path)&&p.objects.some(o=>o.path===b.path&&o.bytes===b.bytes&&o.sha256===b.sha256&&o.kind===b.kind)&&ishash(b.sha256),"bootstrap identity");
 req(m.scope.wheels.filter(w=>p.objects.some(o=>o.sha256===w.sha256&&o.bytes===w.bytes)).length===27,"shared wheel reuse");
 for(const a of Object.values(m.scope)){req(new Set(a.map(x=>x.path)).size===a.length&&a.every(x=>Number.isSafeInteger(x.bytes)&&x.bytes>=0&&!x.path.startsWith("/")&&!x.path.split("/").includes("..")&&(ishash(x.sha256)||(!x.lfs_payload&&/^[0-9a-f]{40}$/.test(x.git_blob_sha1||"")))),"path/size/hash");}
 req(m.scope.wheels.every(x=>ishash(x.metadata_sha256)),"metadata hash");
 req(m.summary.total_files===54&&Object.values(m.scope).reduce((n,a)=>n+a.length,0)===54,"file count");
 req(m.summary.gross_reference_bytes===1505065445&&Object.values(m.scope).reduce((n,a)=>n+sum(a),0)===m.summary.gross_reference_bytes,"total bytes");
 req(m.summary.bootstrap_bytes===26222743&&m.summary.shared_wheel_and_bootstrap_reference_bytes===181908040&&m.summary.new_pool_reference_bytes_this_round===0,"reuse arithmetic");
 req(m.alternative_not_selected.sha256==="4ba90a4ab8990891033d37ff04d2047fdae8948d0d2729a68d3a6a17c585b681"&&m.alternative_not_selected.bytes===32991581,"alternate reference");
 req(["complete_manifest","approval_ready","download_enabled","download_approved","model_execution_authorized","physical_delete_authorized","owner_local_hash_verified","offline_restore_verified"].every(k=>m[k]===false),"authorization");
 req(m.preservation_completion_level==="L2"&&m.partial_L3===true&&m.reservation_change_bytes===0&&["physical_savings_bytes","actual_owner_incremental_bytes","complete_dependency_inclusive_bytes","peak_staging_bytes"].every(k=>m.summary[k]===null),"completion/capacity unknown");
 return true;
}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const m=read("manifests/drafts/r236-2026-12-13-timesfm3-bootstrap-reference.candidate.json");
for(const pin of [m.source_manifest,m.shared_pool_manifest]){const b=fs.readFileSync(pin.path);const sha=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');if(sha!==pin.git_blob_sha1)throw Error('source blob mismatch');}
const s=read(m.source_manifest.path),p=read(m.shared_pool_manifest.path);
validate(m,s,p);
const negatives=[x=>x.scope.bootstrap[0].sha256="a".repeat(64),x=>x.scope.bootstrap.pop(),x=>x.scope.wheels.pop(),x=>x.scope.model[0].path="../bad",x=>x.summary.gross_reference_bytes++,x=>x.download_approved=true,x=>x.summary.actual_owner_incremental_bytes=0,x=>x.preservation_completion_level="L4",x=>x.source_manifest.git_blob_sha1="a".repeat(40),x=>x.model_revision="main"];
for(const change of negatives){const x=structuredClone(m);change(x);let rejected=false;try{validate(x,s,p)}catch{rejected=true}if(!rejected)throw Error('negative not rejected');}
console.log('PASS: 1 positive, 10 negative manifest cases; reference-only, no physical checks');
