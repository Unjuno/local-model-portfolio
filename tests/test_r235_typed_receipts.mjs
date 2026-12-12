import {analyze} from "../scripts/audit_r235_typed_receipts.mjs";
const fixture=()=>{const rev="a".repeat(40),other="b".repeat(40),sha="1".repeat(64);return [{items:[{asset_kind:"dataset",repo_id:"a/d",portfolio_decision:"select",upstream_revision_sha_observed:other},{asset_kind:"model",repo_id:"a/m",portfolio_decision:"excluded"}]},{models:[{repo_id:"a/d",status:"VERIFIED",revision_sha:rev,source_bytes:12,files_total:1,files_verified:1,weight_files_sha256:[{path:"data.bin",sha256:sha}]},{repo_id:"a/m",status:"VERIFIED",revision_sha:rev,source_bytes:7,files_total:1,files_verified:1,weight_files_sha256:[]}],summary:{models_verified:2,bytes_verified_total:19,files_verified_total:2}},{entries:[]},[{path:"fixture.json",blob_sha:"c".repeat(40),data:{items:[{repo_id:"a/d",sha:other,files:[{path:"data.bin",size_bytes:12,upstream_lfs_sha256:sha}]}]}}],{path:"catalog.json",blob_sha:"d".repeat(40)}]};
function syntheticTests(analyze,fixture){
 const tests=[];const check=(n,p)=>{if(!p)throw Error(n);tests.push(n)};
 const reject=(n,change)=>{const z=fixture();change(z);let ok=false;try{analyze(...z)}catch(e){ok=true}check(n,ok)};
 let z=fixture(),o=analyze(...z);check("dataset classified active",o.active_verified_receipts===1&&o.receipt_groups.active_dataset.count===1);check("excluded not counted active",o.receipt_groups.inactive_excluded_model.count===1);
 check("same path hash match partial only",o.matched_scope_count===1&&o.full_offline_restore_verified===false&&o.revision_review[0].whole_checkpoint_equivalence_verified===false);
 z=fixture();z[3][0].data.items[0].files[0].upstream_lfs_sha256="2".repeat(64);o=analyze(...z);check("different hash blocks scope",o.matched_scope_count===0&&o.revision_review[0].hash_comparison_status==="DIFFERING_SHA_AT_SAME_PATH");
 z=fixture();z[3][0].data.items[0].sha="f".repeat(40);o=analyze(...z);check("unrelated revision cannot anchor scope",o.matched_scope_count===0);
 z=fixture();z[1].models[0].weight_files_sha256=[];o=analyze(...z);check("no SHA not a match",o.matched_scope_count===0&&o.revision_review[0].hash_comparison_status==="NO_RECEIPT_SHA_REFERENCES");
 reject("ambiguous cross-kind id",z=>z[0].items.push({...z[0].items[0],asset_kind:"model"}));
 reject("duplicate receipt",z=>z[1].models.push(z[1].models[0]));
 reject("duplicate file paths",z=>z[1].models[0].weight_files_sha256.push(z[1].models[0].weight_files_sha256[0]));
 reject("incorrect ledger totals",z=>z[1].summary.bytes_verified_total++);
 reject("nonempty approvals",z=>z[2].entries.push({}));
 return tests;
}
console.log(syntheticTests(analyze,fixture).length+" synthetic tests passed");
