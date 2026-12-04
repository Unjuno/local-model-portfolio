# R206 — v108 / 2026-12-05 JST

No selection changes; 303 tracked / 247 active, all STOP. Preserve prior decisions, all prior blockers and acquisition ledger. No new weights, model execution, deletion or approval.

CrocoSign: partial L3 on top of L2. Three pinned mT5 tokenizer files 4,310,243 B; model+SDK+tokenizer reference 1,180,485,658 B. Selected training-source references 25 files / 435,242 B (metadata only, rights unresolved): upstream Uni-Sign code is not covered by the fork's MIT grant. Original uses local mt5-base construction and strict=False loading; cannot infer complete tensor coverage or exact parent from observed current upstream. Fixed candidate Google mT5 and upstream OpenASL parent are research references, not additional selected weights. SDK uses rtmlib 0.0.15 Wholebody lightweight, YOLOX-tiny and RTMW ZIP URLs with HEAD sizes 138,889,805 B; no SHA256 or verified trained total, so not locked. Separate MediaPipe/YOLO11n and FLAN tokenizer weight assets 28,710,521 B are unnecessary for this route, not physical savings. Alternative ONNX graphs 2,351,697,153 B not selected; no exact parity claim. Full runtime rights, PTH review, dependency SHA, ABI, owner capacity unresolved.

Transcoda: partial L2 → full model-source L2. Pinned six model files 216,418,664 B plus prior 421 code references 9,456,925 B = 225,875,589 B. Extra source refs 47,912 B. Historical receipt matches revision, count, bytes, weight SHA; no retransfer. NC checkpoint and ConvNeXt notices retained; AGPL code, PolyForm NC vendor. Actual disk, safe load, ABI, offline evaluation and rights unverified.

New comparison: MoGloss (Nov 19, ASL motion+gloss) public dataset-hosted independent learned state 1,706,158,075 B; HOLD pending typed source scope, corpus terms, tensor census and runtime. BCP online adapter and ISLiM compact ISL HOLD: checkpoint identity/rights incomplete. No forced additions or replacement. BIS Nov 19 enacted rule reconfirmed; no new model-specific statutory restriction observed. See decision sources.

Capacity: 4TB/200GB unchanged, 0 reservation increase; owner physical delta and complete dependency-inclusive totals unknown. Existing 181 VERIFIED/4 HOLD reports not independent physical verification. Static JS assertions 57 passed before commit; Python regression ran on exact commit `eba3e3f392a2d6dcdb6d8ca138702a60bf80d516`: R206 tests 4/4 and existing canonical tests 4/4 passed. Subsequent readback found the derived first-blocker histogram was stale after Transcoda's first blocker changed (ALL_RUNTIME 19→18; OWNER_LOCAL 1→2); corrected histogram and added regression assertions. All existing blockers remain. This is not a model/runtime test. All blockers retained and no final lock.

- [CrocoSign manifest](../../manifests/drafts/r206-2026-12-05-crocosign-dependency-scope.candidate.json)
- [Transcoda manifest](../../manifests/drafts/r206-2026-12-05-transcoda-fixed-source-receipt.candidate.json)
- [Decision](../../catalog/decisions/2026-12-05-r206-dependency-and-receipt-selection.json)
- [Evidence](../../catalog/research/2026-12-05-r206-crocosign-transcoda-publisher-evidence.json)
- [Regression](../../tests/test_r206_dependency_scope_and_receipt.py)
