# R217 — Cosmos3 shared learned-source preservation (2026-12-06 JST)

Research baseline e09b72c; integrated on 239f67a (v110). Retain the parallel R215 work and all four confirmed owner exclusions, six held ledger rows and two capacity-floor source pins. v110 has 303 tracked / 243 active; no exclusions reversed. The latest ledger (2026-12-05) reports 177 VERIFIED, 6 HELD and 4 EXCLUDED_BY_OWNER; 2,671,738,552,126 historical reported bytes. Historical minimum free 202,869,846,016 B, not today's disk measurement. All 243 active acquisition candidates remain STOP.

## Substantive source closure

Sim-Transfer, Sim-Bimanual and Sim-Auto have separate six-shard transformer learned states. Reconcile exactly the acquired-reported revisions with publisher blob metadata, preserving every recorded source path (44/91/45, respectively). Transfer retains its 44-file R144 selected scope, not the 60-file publisher repo. Its 16 omitted files (130,570,075 B) are explicitly outside the historical receipt, not silently added or removed. Bimanual and Auto formerly referenced older publisher revisions in readiness; now the receipt revisions and fixed source paths are available. The 29 explicitly enumerated receipt SHA-256 values match (8/7/14); Bimanual's remaining 19 LFS values are current fixed-revision publisher metadata, not individual receipt hashes. Each transformer's index text was checked against its Git blob identity and enumerates all six existing shards. All 18 transformer SHA-256 values differ. RGB VAE SHA-256 matches across all three; Auto's learned LiDAR VAE remains separate. Non-LFS files retain Git blob SHA-1 identities, not raw SHA-256, and are never deduplicated in the conservative total.

| Scope | Bytes |
|---|---:|
| Gross reported source scope | 95,945,053,859 |
| LFS repeated references | 2,842,154,004 |
| of which repeated RGB VAE | 2,818,801,200 |
| Conservative unique reference scope | 93,102,899,855 |

Includes identical tokenizer and two repeated sample images. This is a content identity union, not actual saved bytes. Historical Bimanual receipt already reports 80 DEDUP_VERIFIED paths, so no new physical saving claimed. No learned state removed. No retransfer or physical deletion. Source reference closure moves Bimanual/Auto to L2, Transfer L2 preserved; L3 incomplete.

Framework reference a3fb34690e157972a9d04244c11b16022c9d6479 is inherited from R144. Listed top-level files, including uv.lock, match main 064d7ac6798727d439b7bf8e5784c271ef8372e8; no claim of whole-tree equality or tested compatibility. Code tree census is Git blob metadata, not complete source/OCI image size. Actual Docker digest, Linux/NVIDIA driver/CUDA/torch ABI, all external learned/safety components, evaluation data, license/NOTICE texts and owner act rights remain open. OpenMDW1.1 terms are identified, not universal legal clearance. No safety-control bypass.

## Alternative decision and external evidence

Keep all three. Transfer-Auto is the independent bidirectional teacher for Sim-Auto; 34,497,446,065 B full repo. Tencent HY-WorldPlay uses action-conditioned long-horizon memory (189,273,988,816 B full multi-checkpoint repo); HY-World-2.0 addresses 3D generation/reconstruction (174,734,767,315 B full repo). These are different capability/weight scopes, not equivalent files; no matched marginal value and dependency-complete size justify new selection now. All research HOLD outside catalog. Sources and fixed IDs in decision JSON. European Commission enforcement overview confirms provider-level measures including availability restrictions where necessary; not a general ban on local possession. All scoped model and candidate metadata observed public/ungated; no actual new restriction observed.

## Implementation and validation

Run python -B scripts/verify_r217_cosmos_shared_source.py --check for metadata reconciliation. With a separately created JSON mapping of scope IDs to explicitly chosen existing local model directories, --roots-json checks each supplied path, reports matches and distinguishes matching content elsewhere from a restored path. No network, loading, copying, deletion, or writes. Actual owner roots not supplied or accessible here. Test synthetic matches, corruption, pointer-vs-payload and size conflicts. All 243 STOP, zero approval, zero reservation change. No complete L3/L4/L5/L6 claim.
