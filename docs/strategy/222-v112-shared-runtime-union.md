# R222 / v112 — Shared runtime identity union and local read-only preflight

2026-12-07 JST. Base `3b9f8dcf0e5dd24322ffc3fb17bbd9dbde863449`. Selection remains 304 tracked / 236 active (53 SELECT, 183 CONDITIONAL), all STOP; owner 18 exclusions preserved. Historical ledger 177 VERIFIED / 2671738552126 bytes, not owner-live evidence.

## Operational change

R214 covered six profiles; this candidate merges exact wheel file references across 14 independent wheel environments plus GigaEdge native SDK profile (15 active model IDs), not installed environments. NandiBERT 150M explicitly excluded; use shared source manifest for 450M only. Preserve R214's four native objects and GigaEdge SDK/checksum list; no automatic assignment of native installers to new profiles. Windows CP311/CP312 and Linux CP312 references are distinct; profile version/ABI conflicts explicit. Source blob SHA-1 references identify metadata files, not wheel SHA-256 or authenticity. New local verifier checks source-bound manifest with Node and calls existing standard-library read-only verifier to hash only explicit local files, no network/install/extract/execute/write/delete. Extra files untouched. A file-identity pass is not installation/restore, rights, or actual owner free-space certification.

| Scope | logical reference bytes | unique reference bytes | repeated reference bytes |
|---|---:|---:|---:|
| Wheel | 2511280979 | 945410143 | 1565870836 |
| Native metadata and SDK | 170179224 | 65288252 | 104890972 |
| Total | 2681460203 | 1010698395 | 1670761808 |

511 logical wheel refs, 169 exact objects. Additional repeated wheel reference bytes vs R214: 1061315383. Unique scope expansion vs R214: 70 objects / 465211084 bytes. No claim of physical savings, complete dependency size, peak staging, RAM, or owner increments. Reservation delta 0. Archive limit 4 TB, minimum free 200 GB unchanged. L2 plus partial L3 across linked profiles, no new full L3/L4/L5/L6.

## External screening

WAFT (ICLR 2026; arXiv:2506.21526) uses dense high-resolution warping rather than a cost volume, publisher claims up to 4.1x comparable-method speed. SEA-RAFT (ECCV 2024; arXiv:2405.14793) reports Spring EPE 3.69 with learned initial flow and mixture-of-Laplace loss. Dense optical flow is a distinct research role compared with sparse long-term RoboTracker and stereo C-Fast-FoundationStereo; no head-to-head owner evidence, fixed full checkpoint and ABI/rights/storage incomplete. Research hold for both outside selection. No new capability claimed actually preserved. Sources: https://github.com/princeton-vl/WAFT , https://arxiv.org/abs/2506.21526 , https://github.com/princeton-vl/SEA-RAFT , https://arxiv.org/abs/2405.14793 . Current EU GPAI obligations (in force since 2025-08-02) and nonbinding Commission guidelines rechecked; conditional open-source exemptions are not universal or applicable to systemic-risk models; no model-specific restriction observed. https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-general-purpose-ai-providers .

## Validation performed

JavaScript aggregate executed on real source metadata, independently expected totals, owner exclusion/platform separation, 9 negative cases; integration checks on actual canonical sidecars and 5 negative cases. {"active":236,"linked_profiles":15,"unchanged_rows_per_sidecar":221,"all_stopped":true}. No full repository CI, no user disk verification, no model code executed. Run node tests/test_r222_shared_runtime_union.mjs for local immutable-source registry comparison and tests; run python -B scripts/verify_r222_shared_runtime_union.py --root <explicit-existing-flat-directory> --profile <id> for read-only identity check after confirming directory. Native ABI and license review still required. No approval inferred.
