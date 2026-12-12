// Metadata-only audit; caller supplies trusted checked-out repository root.
import fs from "node:fs";
import path from "node:path";
import {pathToFileURL} from "node:url";
export function analyze(catalog,ledger,approved,sources,catalogSource){
 const assert=(x,s)=>{if(!x)throw Error(s)};
 const hex40=x=>typeof x==="string"&&/^[a-f0-9]{40}$/.test(x);
 const hex64=x=>typeof x==="string"&&/^[a-f0-9]{64}$/.test(x);
 const int=x=>Number.isSafeInteger(x)&&x>=0;
 const active=x=>x&&["select","conditional"].includes(x.portfolio_decision);
 const unique=(xs,fn)=>new Set(xs.map(fn)).size===xs.length;
 const sum=(xs,fn)=>xs.reduce((s,x)=>s+fn(x),0);
 const count=(xs,fn)=>xs.reduce((o,x)=>{const k=fn(x);o[k]=(o[k]||0)+1;return o},{});
 assert(approved.entries.length===0,"approved queue not empty");
 assert(unique(catalog.items,x=>JSON.stringify([x.asset_kind,x.repo_id])),"duplicate catalog typed identity");
 assert(unique(ledger.models,x=>x.repo_id),"duplicate receipt repo_id");
 const verified=ledger.models.filter(x=>x.status==="VERIFIED");
 assert(verified.every(x=>hex40(x.revision_sha)&&int(x.source_bytes)&&int(x.files_total)&&int(x.files_verified)&&x.files_total===x.files_verified&&x.files_verified>0),"invalid verified receipt");
 assert(verified.length===ledger.summary.models_verified&&sum(verified,x=>x.source_bytes)===ledger.summary.bytes_verified_total&&sum(verified,x=>x.files_verified)===ledger.summary.files_verified_total,"receipt totals mismatch");
 const byid=new Map();for(const x of catalog.items){const z=byid.get(x.repo_id)??[];z.push(x);byid.set(x.repo_id,z)}
 const rows=[];const details=[];const scopes=[];
 for(const x of verified){
  const matches=byid.get(x.repo_id)??[];
  const m=matches.length===1?matches[0]:null;
  assert(matches.length<=1,"ambiguous model/dataset name; manual typed receipt required");
  const group=!m?"unregistered":active(m)?`active_${m.asset_kind}`:`inactive_${m.portfolio_decision}_${m.asset_kind}`;
  const pin=hex40(m?.fully_pinned_revision_sha)?m.fully_pinned_revision_sha:null;
  const obs=hex40(m?.upstream_revision_sha_observed)?m.upstream_revision_sha_observed:null;
  const relation=!m?"NO_CATALOG_ROW":pin===x.revision_sha?"PINNED_MATCH":obs===x.revision_sha?"OBSERVED_MATCH":pin||obs?"DIFFERENT_REFERENCE_REVISION":"NO_CANONICAL_REVISION";
  const row={repo_id:x.repo_id,asset_kind:m?.asset_kind??null,decision:m?.portfolio_decision??null,receipt_group:group,receipt_revision:x.revision_sha,catalog_pinned_revision:pin,catalog_observed_revision:obs,revision_relation:relation,reported_source_bytes:x.source_bytes,reported_files:x.files_verified,receipt_type_explicitly_recorded:false,owner_rehash:false,physical_savings_bytes:null,delete_authorized:false};
  rows.push(row);
  if(!active(m)||["PINNED_MATCH","OBSERVED_MATCH"].includes(relation))continue;
  const receiptFiles=x.weight_files_sha256??[];
  assert(unique(receiptFiles,f=>f.path)&&receiptFiles.every(f=>typeof f.path==="string"&&hex64(f.sha256)),"invalid receipt hash list");
  const refs=[];
  function add(path,blob,revision,files){
   const normalized=files.map(f=>({path:f.path??f.file_path,sha256:f.publisher_lfs_sha256??f.upstream_lfs_sha256??f.lfs_sha256??f.lfs?.oid??f.sha256??f.publisher_pointer_sha256??f.source_reported_sha256,bytes:f.bytes??f.size_bytes??f.size??f.source_reported_bytes??f.file_bytes_exact??null})).filter(f=>typeof f.path==="string"&&hex64(f.sha256));
   assert(unique(normalized,f=>f.path),"duplicate publisher path");
   if(normalized.length)refs.push({path,blob_sha:blob,revision:hex40(revision)?revision:null,files:normalized});
  }
  for(const s of sources){
   const ds=s.data, entries=[...(Array.isArray(ds.items)?ds.items:[]),...(Array.isArray(ds.sources)?ds.sources:[]),...(Array.isArray(ds.source_repos)?ds.source_repos:[]),...(Array.isArray(ds.source_models)?ds.source_models:[]),...(ds.repo_id?[ds]:[])];
   for(const e of entries)if((e.repo_id??e.id)===x.repo_id){const revision=e.fixed_publisher_revision??e.revision??e.revision_sha??e.sha??e.pinned_revision??e.head_revision_observed;
    if(hex40(revision)&&(revision===pin||revision===obs))add(s.path,s.blob_sha,revision,e.files??e.source_files??[]);
   }
  }
  if(m.source_weight)add(catalogSource.path,catalogSource.blob_sha,m.source_weight.immutable_commit_sha,[m.source_weight]);
  if(m.upstream_source_weights){const z=m.upstream_source_weights;add(catalogSource.path,catalogSource.blob_sha,obs,z.shards??[z]);}
  const comparisons=refs.map(ref=>{
   const map=new Map(ref.files.map(f=>[f.path,f]));
   const matches=[],differences=[],notInReference=[];
   for(const r of receiptFiles){const p=map.get(r.path);if(!p){notInReference.push(r.path);continue}
    if(p.sha256===r.sha256)matches.push({path:r.path,sha256:r.sha256,bytes:int(p.bytes)?p.bytes:null});else differences.push({path:r.path,receipt_sha256:r.sha256,reference_sha256:p.sha256});
   }
   const receiptSet=new Set(receiptFiles.map(f=>f.path));
   return {source_path:ref.path,source_blob_sha:ref.blob_sha,reference_revision:ref.revision,reference_sha_paths:ref.files.length,receipt_sha_paths:receiptFiles.length,matched:matches,changed:differences,receipt_paths_absent_from_reference:notInReference,reference_paths_absent_from_receipt:ref.files.filter(f=>!receiptSet.has(f.path)).map(f=>f.path),all_reported_sha_paths_match:receiptFiles.length>0&&matches.length===receiptFiles.length,full_repository_equivalence_verified:false};
  });
  const matched=comparisons.some(z=>z.matched.length>0),changed=comparisons.some(z=>z.changed.length>0);
  const status=changed?"DIFFERING_SHA_AT_SAME_PATH":matched?"MATCHED_SHA_SUBSET":receiptFiles.length===0?"NO_RECEIPT_SHA_REFERENCES":comparisons.length?"NO_COMPARABLE_PATHS":"NO_ARCHIVED_COMPARISON_SOURCE";
  details.push({...row,receipt_sha_paths:receiptFiles.length,historical_receipt_revision_match:m.historical_receipt_revision===x.revision_sha,hash_comparison_status:status,comparisons,whole_checkpoint_equivalence_verified:false,offline_restore_verified:false,redownload_required:null});
  if(!changed){
   const eligible=comparisons.filter(z=>z.reference_revision&&z.matched.some(f=>int(f.bytes)));
   if(eligible.length){const z=eligible[0];const fs=z.matched.filter(f=>int(f.bytes)).map(f=>({path:f.path,bytes:f.bytes,sha256:f.sha256,git_blob_sha1:null}));
    scopes.push({id:`r235-scope-${scopes.length+1}`,repo_id:x.repo_id,asset_kind:m.asset_kind,revision:z.reference_revision,receipt_revision:x.revision_sha,reference_source_path:z.source_path,reference_source_blob_sha:z.source_blob_sha,files:fs,file_count:fs.length,bytes:sum(fs,f=>f.bytes),complete_repository:false,owner_local_hash_verified:false});
   }
  }
 }
 const groups={};for(const row of rows){const z=groups[row.receipt_group]??={count:0,source_bytes:0,reported_files:0};z.count++;z.source_bytes+=row.reported_source_bytes;z.reported_files+=row.reported_files}
 const activeCatalog=catalog.items.filter(active);
 const activeReceipts=rows.filter(x=>x.receipt_group.startsWith("active_"));
 return {tracked:catalog.items.length,active:activeCatalog.length,active_by_kind:count(activeCatalog,x=>x.asset_kind),verified_receipts:verified.length,receipt_groups:groups,active_verified_receipts:activeReceipts.length,active_revision_relations:count(activeReceipts,x=>x.revision_relation),active_revision_review_by_kind:count(details,x=>x.asset_kind),active_revision_review_status:count(details,x=>x.hash_comparison_status),active_revision_review_count:details.length,active_revision_review_bytes:sum(details,x=>x.reported_source_bytes),matched_scope_count:scopes.length,matched_scope_file_count:sum(scopes,x=>x.file_count),matched_scope_reference_bytes:sum(scopes,x=>x.bytes),rows,revision_review:details,local_rehash_scopes:scopes,download_approved:false,model_execution_authorized:false,physical_savings_bytes:null,full_offline_restore_verified:false};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(path.resolve(process.argv[1])).href){const root=path.resolve(process.argv[2]??".");const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),"utf8"));const audit=read("catalog/audits/2026-12-13-r235-typed-receipt-and-revision-review.json");const inputs=audit.inputs;const sources=inputs.archived_comparison_sources.map(s=>({...s,data:read(s.path)}));console.log(JSON.stringify(analyze(read(inputs.catalog.path),read(inputs.ledger.path),read(inputs.approved.path),sources,inputs.catalog),null,2));}
