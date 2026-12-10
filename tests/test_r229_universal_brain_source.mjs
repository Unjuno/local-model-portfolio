// Metadata-only regression; no model execution or network access.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
function verifyBundle({c,cat,q,p,r,a,approved,ledger,manifest,overlay,priorItems}){
 const checks=[];const check=(x,n)=>{if(!x)throw Error(n);checks.push(n)};
 const idx=x=>x.map(v=>v.asset_kind+":"+v.repo_id).sort().join("|");
 const stable=o=>JSON.stringify(o);
 const counts=arr=>Object.fromEntries(Object.entries(arr.reduce((m,x)=>(m[x]=(m[x]??0)+1,m),{})).sort());
 const act=cat.items.filter(x=>["select","conditional"].includes(x.portfolio_decision)),cond=act.filter(x=>x.portfolio_decision==="conditional");
 check(cat.items.length===318&&act.length===245&&cond.length===194&&new Set(cat.items.map(x=>x.asset_kind+":"+x.repo_id)).size===318,"selection identity and counts");
 check(idx(act)===idx(q.candidates)&&idx(act)===idx(p.items)&&idx(act)===idx(r.records)&&idx(cond)===idx(a.entries),"canonical sidecar membership");
 check([cat.revision_id,q.source_revision,p.source_revision,r.catalog_revision,a.source_revision].every(x=>x===c.revision_id),"canonical revision join");
 const op=overlay.metadata_operations[0],copy=priorItems.map(x=>x.repo_id===op.repo_id?{...x,...op.set_fields}:x);
 check(Object.entries(op.expected_prior).every(([k,v])=>stable(priorItems.find(x=>x.repo_id===op.repo_id)[k])===stable(v))&&stable(copy)===stable(cat.items),"one-row replay; other prior rows unchanged");
 check(stable(counts(r.records.flatMap(x=>x.blocking_gates)))===stable(Object.fromEntries(Object.entries(r.summary.blocking_gate_counts).sort()))&&stable(counts(r.records.map(x=>x.first_blocker)))===stable(Object.fromEntries(Object.entries(r.summary.first_blocker_counts).sort())),"readiness counts regenerated");
 check(r.records.every(x=>!x.download_approved&&!x.ready_to_acquire&&x.final_selected_file_bytes===null&&x.blocking_gates.includes(x.first_blocker)&&x.blocking_gates.some(g=>g==="EXPLICIT_ACQUISITION_AUTHORIZATION"||g==="EXPLICIT_NEW_ACQUISITION_AUTHORIZATION_IF_SCOPE_CHANGES"))&&approved.entries.length===0,"all acquisition stops and explicit authorization remain");
 check(q.candidates.every(x=>!x.download_approved)&&p.items.every(x=>!x.download_approved)&&a.entries.every(x=>!x.download_authorized)&&!c.statuses.download_approved,"no synthetic approvals");
 check(manifest.selected_files.length===4&&manifest.selected_files.reduce((s,x)=>s+x.bytes,0)===521635323&&manifest.selected_files.filter(x=>x.sha256).length===1&&manifest.selected_files.every(x=>/^[0-9a-f]{40}$/.test(x.git_blob_sha1)),"fixed model scope and digest fields");
 check(/^[0-9a-f]{40}$/.test(manifest.revision_sha)&&/^[0-9a-f]{40}$/.test(manifest.official_code.revision_sha)&&manifest.official_code.reference_files.every(x=>/^[0-9a-f]{40}$/.test(x.git_blob_sha1)&&x.bytes>0)&&manifest.official_code.reference_files.reduce((s,x)=>s+x.bytes,0)===manifest.summary.code_reference_bytes,"fixed official source scope");
 check(manifest.summary.gross_reference_bytes===manifest.summary.model_reference_bytes+manifest.summary.code_reference_bytes&&manifest.summary.actual_owner_incremental_bytes===null&&manifest.summary.complete_dependency_inclusive_bytes===null&&!manifest.approval_ready,"reference vs physical bytes and incomplete closure");
 check(a.gated_count===a.entries.filter(x=>x.hub_gated===true).length&&a.unverified_hub_gate_count===a.entries.filter(x=>x.hub_gated==null).length,"access counts");
 const rr=r.records.find(x=>x.repo_id===manifest.repo_id),cr=cat.items.find(x=>x.repo_id===manifest.repo_id);
 check(cr.portfolio_decision==="conditional"&&cr.parameter_gate.status==="UNVERIFIED_BLOCK_FINAL_LOCK"&&cr.preservation_completion_level==="L2"&&!rr.blocking_gates.includes("SINGLE_IMMUTABLE_SOURCE_FILE_SET")&&rr.blocking_gates.includes("ALL_RUNTIME_AND_LEARNED_DEPENDENCIES"),"L2 progress without final parameter or dependency promotion");
 check(ledger.summary.models_verified===177&&ledger.summary.bytes_verified_total===2671738552126&&manifest.model_payload_downloaded_bytes===0&&manifest.physical_files_deleted===0,"receipt unchanged and physical actions absent");
 return checks;
}
const paths={"cat":"catalog/effective-portfolio-2026-12-10-v117.json","queue":"queues/proposed-v117-2026-12-10-r229.json","prep":"catalog/preparation/2026-12-10-insurance-bundles-v117-r229.json","ready":"catalog/readiness/v117-2026-12-10-r229-all245-gates.json","access":"catalog/access/2026-12-10-v117-conditional-hub-gates.json","overlay":"catalog/revisions/v117-2026-12-10.json","manifest":"manifests/drafts/r229-2026-12-10-universal-brain-original-source.candidate.json","decision":"catalog/decisions/2026-12-10-r229-universal-brain-source-and-alternatives.json","report":"docs/strategy/229-v117-universal-brain-original-source.md","test":"tests/test_r229_universal_brain_source.mjs"};
const decision=read(paths.decision);
const currentSnapshot={...read('catalog/CURRENT.json'),revision_id:"v117-20261210",statuses:{download_approved:false}};
// Historical R229 snapshots remain immutable; do not impose R229 receipts on a future revision.
const receipt="catalog/execution/2026-11-19-acquisition-ledger.json";
const historicalLedger=read(receipt);
if (read('catalog/CURRENT.json').revision_id==="v117-20261210") {
 const checks=verifyBundle({c:read('catalog/CURRENT.json'),cat:read(paths.cat),q:read(paths.queue),p:read(paths.prep),r:read(paths.ready),a:read(paths.access),approved:read('queues/approved.json'),ledger:historicalLedger,manifest:read(paths.manifest),overlay:read(paths.overlay),priorItems:read(decision.prior_paths.cat).items});
 console.log(JSON.stringify({passed:checks.length,checks}));
} else { console.log('R229 historical snapshot; current revision differs, full current-state check skipped.'); }
