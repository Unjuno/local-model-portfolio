import {reconcile} from "../scripts/audit_r234_ledger_capacity.mjs";
const fixture=()=>{const sha="a".repeat(40);const row={asset_kind:"model",repo_id:"example/archive",portfolio_decision:"select",fully_pinned_revision_sha:sha,download_approved:false};const record={repo_id:row.repo_id,revision_sha:sha,status:"VERIFIED",files_total:1,files_verified:1,source_bytes:50,free_bytes_after:100000000000,finished_at:"2026-12-01T00:00:00Z",weight_files_sha256:[]};return [{revision_id:"fixture",items:[row]}, {models:[record],generated_at:"2026-12-01",summary:{models_total:1,models_verified:1,files_verified_total:1,bytes_verified_total:50,minimum_free_bytes_observed:100000000000,minimum_free_floor_bytes:200000000000,free_floor_maintained:false}}, {items:[{...row}]},{records:[{...row,ready_to_acquire:false}]},{entries:[]},{required_active:[{...row,allowed_decisions:["select"]}],required_excluded:[],forbidden_active_repo_ids:[]}]};
const cases=[];
function test(name,fn){fn();cases.push(name)}
function reject(name,mut){test(name,()=>{const x=fixture();mut(x);let rejected=false;try{reconcile(...x)}catch(e){rejected=true}if(!rejected)throw Error("Expected reject "+name)})}
test("historic floor breach not current capacity",()=>{const z=reconcile(...fixture());if(z.historical_capacity.shortfall_bytes!==100000000000||z.historical_capacity.current_free_bytes!==null||z.full_offline_restore_verified!==0)throw Error("bad result")});
test("matching receipt not restore",()=>{const z=reconcile(...fixture());if(z.active_verified_pinned_revision_match!==1||z.download_approved!==false)throw Error("bad result")});
reject("duplicate receipt",x=>x[1].models.push(x[1].models[0]));
reject("duplicate catalog",x=>x[0].items.push(x[0].items[0]));
reject("missing readiness",x=>x[3].records=[]);
reject("approval entry present",x=>x[4].entries.push({}));
reject("owner decision mismatch",x=>x[5].required_active[0].allowed_decisions=["conditional"]);
reject("incorrect summary",x=>x[1].summary.bytes_verified_total++);
reject("invalid verified receipt",x=>x[1].models[0].files_verified=0);
reject("incorrect historic floor summary",x=>x[1].summary.free_floor_maintained=true);
reject("invalid free bytes",x=>x[1].models[0].free_bytes_after=-1);
reject("catalog approval",x=>x[0].items[0].download_approved=true);
console.log(cases.length+" synthetic cases passed");
