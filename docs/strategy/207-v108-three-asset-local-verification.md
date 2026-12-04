# R207 — three-asset read-only source verification (2026-12-05 JST)

Selection remains v108: 303 tracked / 247 active, all STOP, no payload acquisition, model execution, deletion or approval. Owner 4TB archive not attached; connected Linux system had ~48GiB root, not owner HDD.

SeisLM: current pinned 9-file source (45,633,248 B) matches historical receipt exactly including weight SHA256; ordinary text Git blob and manifest SHA verified independently from public metadata. Two wheels are historic, not new learned assets; use 0.2.1 reference. Prior selected source was 45,546,712 B. Current upstream MIT license was added 2026-10-15, before R195, consistent with R195 model card; correct older external no-license description, not a December change. Upstream source reference 73 blobs / 833,609 B is 0.2.2.dev0 and not verified equivalent to the 0.2.1 wheel. CPython 3.11 TinyCast NumPy 2.4.4 / HF Hub 2.5.0 violate current upstream SeisLM <2 bounds; do not merge as-is or claim exact wheel constraints. Read verified local wheel METADATA before resolving a separate environment.

Implemented scripts/verify_r207_local_source.py using 7 explicit local scopes for three historical model repositories (21 files, 262,772,876 B), TinyCast code and reference wheels, Transcoda selected code, and SeisLM dev-source reference. No directory crawling, no download, no import of publisher code, no model loading. Reject unsafe paths, symlinks/reparse points, hashless entries and inconsistent totals; distinguish byte matches from wheel metadata availability and runtime. The SeisLM wheel METADATA is read only from hash-matched local wheel, not downloaded. Stable trusted filesystem required; no race-proof security claim. File identity match is not approval or L5/L6.

New comparisons: PAW 40Hz direct phase picking, SeismicXM multi-task phase/polarity/event classification, EQCCT format-port validation. HOLD pending exact dependency/rights and matched task evidence; no bulk 13.566GB reproduction archive. SeisLM Base is an encoder, not operational picker. No new selected capability or replacement. BIS Nov 19 rule reconfirmed (not universal weight ban); no candidate-specific restriction found.

All 4TB/200GB/512GB constraints and historical 181 VERIFIED/4 HOLD preserved. No physical storage delta known; no new reservation. 21-file scope is a historical receipt union by distinct model source paths, not deduped owner footprint. JS assertions 790 passed before commit. Executed Python 3 regression against exact committed snapshot `7f061ab14175634f2ea145376e53583a6c7da117` (15 pinned source/metadata files in temporary tmpfs; no model payload): 8/8 R207 tests and 4/4 existing canonical tests PASS, exit 0. Readback confirmed all 247 STOP, canonical pointers, first-blocker and blocking-gate histograms, three manifest links, and unchanged 4TB/200GB limits. The full historical test suite, actual owner files, wheel installation, model execution and offline restore were not tested.

Usage (from repository checkout; substitute actual existing scope directory): python -B scripts/verify_r207_local_source.py --scope seislm-model --root "D:/your/archive/model-directory"
The verifier outputs JSON to stdout only; physical checks require the actual owner volume.

- [Read-only scopes](../../manifests/drafts/r207-2026-12-05-existing-three-assets-readonly.candidate.json)
- [SeisLM source specification](../../manifests/drafts/r207-2026-12-05-seislm-source-and-receipt.candidate.json)
- [Decision](../../catalog/decisions/2026-12-05-r207-source-closure-and-runtime-separation.json)
- [Publisher evidence](../../catalog/research/2026-12-05-r207-seislm-fixed-source-evidence.json)
- [Verifier](../../scripts/verify_r207_local_source.py)
- [Tests](../../tests/test_r207_local_source.py)
