> **2026-12-09 R225 correction:** The selection recommendation below to keep Chronos/Toto and leave TimesFM3 outside the catalog is superseded by the earlier owner decision, now materialized in [v113](225-v113-owner-selection-correction.md). Source/runtime/license observations remain historical evidence.

# R221 / v112 — CTSM 1.5 fixed runtime references and TimesFM 3.0 licensing boundary

2026-12-07 JST. Base main `ad342c6f93860c4bc0bd4a1913b43c8f1a56c89b`. No selection change, 304 tracked / 236 active (53 SELECT, 183 CONDITIONAL); all STOP. Owner exclusions preserved. Latest receipt ledger: 177 reported VERIFIED, 2671738552126 bytes, not locally reverified.

## Actual preservation preparation

CTSM 1.5 receipt: 5 files, 1017721228 B at revision `955e6d768451bbe86f8143caf3236e80414c74ea`, two LFS SHA-256 entries match prior publisher evidence. Do not retransfer before local verification. Fixed source tree `5f9de54ce6c79179289682971f0de8d7f4800cc8` reveals omitted NOTICE, requirements.txt, README.pypi.md and five legacy package files needed for source packaging; direct 1.5 runtime is the nine modeling modules plus legal/provenance files. Direct local `checkpoint_path` route avoids Hub download. No external model code executed. Source packaging build is a different unverified route.

- Fixed source: 19 files, 170214 B; newly fixed 8 files / 61949 B.
- Windows x64 CPython 3.11.9 CPU FP32 reference: 31 exact wheel identities / 167256013 B; 34 active inter-package metadata dependency edges. Root requirements from publisher: torch>=2.6.0, numpy>=2.4.6, pandas>=3.1.1, safetensors>=0.8.0, huggingface-hub>=1.0. NumPy 2.4.4 and pandas 2.3.3 in prior pool do not meet lower bounds. New NumPy 2.4.6 and pandas 3.1.1 pinned using PyPI release JSON with advertised per-wheel hash and core metadata hash; wheel-specific metadata bodies/native DLL/ABI and licenses not yet verified. 29 prior references / 143666043 B; new 2 / 23589970 B. Prior references are not proof of owner files.
- Gross known model+code+wheel reference 1185147455 B. If all receipt and previous wheel identities are locally matched, residual code+two new wheels 23760184 B, not owner increment, not final storage. Complete dependencies/native runtime, staging, RAM, owner free space and rights remain unknown. 4 TB and 200 GB reserve unchanged.
- L2 plus partial L3 reference; L3/L4 not complete. No acquisition, runtime execution, physical deletion or approval. Final readiness gates unchanged. Catalog v112 remains canonical; R221 updates CURRENT and new sidecars, not the immutable selection snapshot.

## Comparison / release policy

Cisco publisher O11y-Seasonal MASE: CTSM 1.5 0.404, Toto-2.0-313m 0.427, TimesFM-3 0.458, Chronos-2 0.503. GIFT-Eval: TimesFM-3 0.667 vs CTSM 0.689. These are publisher benchmark comparisons, not owner tests; 313M result is not transferable to existing Toto 4M. Keep CTSM, Chronos-2 and Toto 4M. TimesFM 3 (330M, native multivariate covariates) remains research HOLD outside formal catalog until fixed scope, matched benefit, rights and budget are resolved. Its code remains Apache-2.0; weights through 2.5 Apache-2.0, 3.0 non-commercial/non-production, with commercial use through authorized Google Cloud services. Actual license boundary, no takedown or blanket ban inferred. EU open-source GPAI exemption is conditional and not applicable to systemic-risk models.

Primary sources: [CTSM model](https://huggingface.co/cisco-ai/cisco-time-series-model-1.5), [runtime](https://github.com/splunk/cisco-time-series-model/tree/5f9de54ce6c79179289682971f0de8d7f4800cc8), [NumPy metadata](https://pypi.org/pypi/numpy/2.4.6/json), [pandas metadata](https://pypi.org/pypi/pandas/3.1.1/json), [TimesFM weights](https://huggingface.co/google/timesfm-3.0-pytorch), [TimesFM source and licensing](https://github.com/google-research/timesfm), [Google research 2026-08-31](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/), [EU Commission FAQ](https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/how-does-ai-act-apply-general-purpose-ai-models-released-open-source).

## Validation

Executed R221 data regression against parsed repository documents and proposed updated documents in JavaScript: positive {"active":236,"code_files":19,"wheel_count":31,"dependency_edges":34,"new_wheel_bytes":23589970,"reference_bytes":1185147455}; rejected 7 negative fixtures (missing NOTICE; old NumPy; missing pandas dependency; receipt hash drift; false approval; owner bytes invented; unrelated selection change). Static metadata only; full repository CI, model runtime, physical hash and performance tests not executed. Next: owner read-only hash, exact new METADATA and native ABI/rights closure, then separately approved offline smoke test.

## Parallel integration

Main advanced to `f96d8a2d6218ae44855f08af889cbd8ba81f55cd` with R220 Idol learned-dependency closure during the initial commit attempt. Reconstructed from that main, preserving its CURRENT pointer, every unrelated row and all gates. Executed integration checks: {"tracked":304,"active":236,"conditional":183,"excluded":18,"preserved_concurrent_rows":235,"stopped":236}; rejected four negative fixtures (lost concurrent pointer, concurrent row mutation, approval drift, invented owner bytes). Original R221 data regression executed against proposal before integration: 1 positive + 7 negative. No full CI or runtime test.
