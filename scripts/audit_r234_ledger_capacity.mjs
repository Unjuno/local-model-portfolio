// Read-only metadata reconciliation. No network, local archive traversal or model execution.
import fs from "node:fs";
import path from "node:path";
import {pathToFileURL} from "node:url";
export function reconcile(catalog,ledger,prep,ready,approved,contract){
 const fail=(ok,msg)=>{if(!ok)throw new Error(msg)};
 const key=x=>JSON.stringify([x.asset_kind,x.repo_id]);
 const integer=x=>Number.isSafeInteger(x)&&x>=0;
 const pin=x=>typeof x==="string"&&/^[a-f0-9]{40}$/.test(x);
 const count=(xs,fn)=>xs.reduce((o,x)=>{const k=fn(x);o[k]=(o[k]||0)+1;return o},{});
 const unique=(xs,fn,msg)=>fail(new Set(xs.map(fn)).size===xs.length,msg);
 const sum=(xs,k)=>xs.reduce((s,x)=>s+x[k],0);
 const active=x=>["select","conditional"].includes(x.portfolio_decision);
 fail(Array.isArray(catalog.items)&&Array.isArray(ledger.models),"missing data");
 unique(catalog.items,key,"duplicate catalog key");
 unique(ledger.models,x=>x.repo_id,"duplicate receipt repo; manual revision review required");
 const catalogMap=new Map(catalog.items.map(x=>[key(x),x]));
 const modelMap=new Map(catalog.items.filter(x=>x.asset_kind==="model").map(x=>[x.repo_id,x]));
 const activeRows=catalog.items.filter(active), modelRows=activeRows.filter(x=>x.asset_kind==="model");
 const expected=new Set(activeRows.map(key));
 for(const [label,rows] of [["prep",prep.items],["readiness",ready.records]]){
  unique(rows,key,label+" duplicate key");fail(rows.length===expected.size&&rows.every(x=>expected.has(key(x))),label+" active set mismatch");
  fail(rows.every(x=>x.download_approved===false),label+" unauthorized state");
 }
 fail(catalog.items.every(x=>x.download_approved!==true&&x.download_ready!==true),"catalog unauthorized state");
 fail(ready.records.every(x=>x.ready_to_acquire===false),"unexpected readiness");
 fail(Array.isArray(approved.entries)&&approved.entries.length===0,"approved queue not empty; review separately");
 for(const x of contract.required_active){const y=catalogMap.get(key(x));fail(y&&x.allowed_decisions.includes(y.portfolio_decision),"required active mismatch")}
 for(const x of contract.required_excluded){const y=catalogMap.get(key(x));fail(y&&y.portfolio_decision==="excluded","required excluded mismatch")}
 for(const id of contract.forbidden_active_repo_ids)fail(!activeRows.some(x=>x.repo_id===id),"forbidden active mismatch");
 for(const x of ledger.models){
  fail(typeof x.repo_id==="string"&&typeof x.status==="string","invalid receipt identity");
  fail(integer(x.files_verified)&&integer(x.files_total)&&integer(x.source_bytes)&&x.files_verified<=x.files_total,"invalid receipt numbers");
  if(x.status==="VERIFIED")fail(x.files_total>0&&x.files_verified===x.files_total&&pin(x.revision_sha),"invalid verified receipt");
  if(x.free_bytes_after!=null)fail(integer(x.free_bytes_after),"invalid capacity sample");
 }
 const verified=ledger.models.filter(x=>x.status==="VERIFIED");
 const receiptMap=new Map(ledger.models.map(x=>[x.repo_id,x]));
 const joins=verified.map(x=>{const m=modelMap.get(x.repo_id);return {decision:m?.portfolio_decision??"unmatched",bytes:x.source_bytes,files:x.files_verified,pinned:pin(m?.fully_pinned_revision_sha)&&m.fully_pinned_revision_sha===x.revision_sha,observed:pin(m?.upstream_revision_sha_observed)&&m.upstream_revision_sha_observed===x.revision_sha}});
 const activeJoins=joins.filter(x=>["select","conditional"].includes(x.decision));
 const summary=ledger.summary;
 fail(summary.models_total===ledger.models.length&&summary.models_verified===verified.length&&summary.files_verified_total===sum(verified,"files_verified")&&summary.bytes_verified_total===sum(verified,"source_bytes"),"ledger summary mismatch");
 const floor=summary.minimum_free_floor_bytes;fail(integer(floor)&&floor===200000000000,"floor mismatch");
 const samples=ledger.models.filter(x=>x.free_bytes_after!=null);
 fail(samples.length>0,"no historic capacity evidence");
 const min=samples.reduce((v,x)=>Math.min(v,x.free_bytes_after),Infinity);
 fail(min===summary.minimum_free_bytes_observed&&summary.free_floor_maintained===(min>=floor),"capacity summary mismatch");
 const dated=samples.filter(x=>typeof x.finished_at==="string"&&Number.isFinite(Date.parse(x.finished_at))).sort((x,y)=>Date.parse(y.finished_at)-Date.parse(x.finished_at));
 const latest=dated[0];
 const hashes=verified.flatMap(x=>x.weight_files_sha256??[]);
 fail(hashes.every(x=>typeof x.sha256==="string"&&/^[a-f0-9]{64}$/.test(x.sha256)),"invalid hash reference");
 const groups={};for(const j of joins){const z=groups[j.decision]??={receipts:0,source_bytes:0,files:0};z.receipts++;z.source_bytes+=j.bytes;z.files+=j.files;}
 return {catalog_revision:catalog.revision_id,ledger_generated_at:ledger.generated_at,tracked:catalog.items.length,active:activeRows.length,active_models:modelRows.length,active_datasets:activeRows.length-modelRows.length,receipt_status_counts:count(ledger.models,x=>x.status),verified_receipt_groups:groups,active_model_receipt_statuses:count(modelRows,x=>receiptMap.get(x.repo_id)?.status??"NO_REPORT"),active_verified_identity_match_count:activeJoins.length,active_verified_pinned_revision_match:activeJoins.filter(x=>x.pinned).length,active_verified_observed_revision_match:activeJoins.filter(x=>x.observed).length,active_verified_neither_revision_match:activeJoins.filter(x=>!x.pinned&&!x.observed).length,active_verified_either_revision_match:activeJoins.filter(x=>x.pinned||x.observed).length,reported_files:summary.files_verified_total,reported_bytes:summary.bytes_verified_total,hash_reference_count:hashes.length,distinct_hash_reference_count:new Set(hashes.map(x=>x.sha256)).size,historical_capacity:{minimum_free_bytes:min,floor_bytes:floor,shortfall_bytes:Math.max(0,floor-min),samples_below_floor:samples.filter(x=>x.free_bytes_after<floor).length,latest_dated_sample:latest?{finished_at:latest.finished_at,free_bytes_after:latest.free_bytes_after}:null,all_samples_dated:dated.length===samples.length,free_floor_maintained:summary.free_floor_maintained,current_free_bytes:null,physical_savings_bytes:null,actual_archive_bytes:null,acquisition_gate:"STOP_PENDING_FRESH_OWNER_CAPACITY_AND_APPROVAL"},selection_checks:{required_active:contract.required_active.length,required_excluded:contract.required_excluded.length,forbidden_active:contract.forbidden_active_repo_ids.length,prep_and_readiness_active_sets_match:true,approved_entries:0},full_offline_restore_verified:0,owner_disk_rehashed:false,model_execution_authorized:false,download_approved:false,deletion_authorized:false};
}
if(process.argv[1] && import.meta.url===pathToFileURL(path.resolve(process.argv[1])).href){
 const args=process.argv.slice(2);if(args.length!==6)throw Error("usage: node scripts/audit_r234_ledger_capacity.mjs CATALOG LEDGER PREP READINESS APPROVED CONTRACT");
 const inputs=args.map(p=>JSON.parse(fs.readFileSync(p,"utf8")));console.log(JSON.stringify(reconcile(...inputs),null,2));
}
