# 現行 v117 / R239：最新版調査とNanbeigeソース・取得報告の統合（2026-12-15 JST）

正式状態は [catalog/CURRENT.json](catalog/CURRENT.json)。318登録・245有効（SELECT 51 / CONDITIONAL 194）、採否変更なし。主要7系統と専門4候補を一次資料で確認し、調査した範囲では12月13日以降の新しい重み版を確認しなかった。全318資産の最新性を保証する調査ではない。

既存採用Nanbeige4.3-3Bについて、現行revisionが既取得報告と一致することを確認し、19ファイル・8,362,019,582 Bの配布元参照と7件のLFS SHA照合を追加。カタログの未固定ソース・取得未報告という不整合を訂正した。現物再ハッシュ・オフライン復元・取得承認には読み替えない。配布元19ファイルと取得台帳18ファイルの差は未解決として保持。

TimesFM3は重みを維持し、ソースversion 3.0.2と既存固定コードとの差を要審査として記録。ライブラリの最新版とチェックポイント互換性を分離した。所有者の確定採否・4 TB計画・200 GB空き条件・空の承認キューを維持する。

[調査・技術保全報告](docs/strategy/239-v117-latest-source-and-nanbeige-reconciliation.md) ／ [固定参照マニフェスト](manifests/drafts/r239-2026-12-15-nanbeige-source-reconciliation.candidate.json) ／ [更新判断・一次資料](catalog/research/2026-12-15-r239-upstream-review.json)。以下の版別記録は履歴。

---

# v113 / R225：反映漏れと選定方針の訂正（2026-12-09 JST）

正式状態は [catalog/CURRENT.json](catalog/CURRENT.json) を参照する。`owner_selection_contract_path` の [採否拘束記録](catalog/decisions/2026-12-09-owner-selection-contract.json) に沿い、ユーザーが決めた追加・維持・除外をカタログと候補キュー・依存準備・アクセス・readinessへ同じrevisionで統合する。判断記録だけを追加して完了にせず、現行表のID集合・採否・参照先を検証する。後日のアシスタント推奨だけで確定判断を逆転させない。

本プロジェクトの目的は、将来の規制・配布制限・公開停止等に備え、合法的に取得可能な重要AI技術を限られた容量で保存・復元・実行できる状態へ近づけ、技術的自立性と研究の継続性を確保すること。通常タスク品質の比較や防御的用途だけに対象を限定しない。配布変更の観測事実と、S1/S2/S3等の将来シナリオを区別して保全優先度を判断する。[選定基準](policies/selection.md)・[保全方針](policies/archival-insurance.json)・[反映手順](docs/workflow.md)。

`Qwen/Qwen4-35B-A3B` と `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` は公式と編集済みの別状態として登録する。`SyzygyResearch/Majorana-1` は既存 `thinkingmachines/Inkling-2-Mini` の名前付き `preservation_profiles` に反映し、独立モデルとして二重計上しない。圧縮・共有の証拠を、原本の可逆復元の証明と扱わない。

今回のカタログ修正は、新規の重み取得、モデル実行、所有者HDD操作や物理削除の実績ではない。過去の取得台帳と履歴を保持し、未確認の現物保存・復元を完了扱いしない。以下の版別件数と作業記録は当時の履歴であり、現在の件数・採否はCURRENTが示す正式カタログに従う。

---

> **R203 / v107 (2026-12-04 JST):** Watermark Anything (MIT-declared SA-1B) conditional research-only; preserve all 302 prior rows incl. AudioSeal. 303 tracked / 247 active / 56 select / 191 conditional; all 247 STOP, 0 approvals, zero physical acquisition/deletion. Publisher checkpoint reference 377,825,938 B, final capacity unknown. See docs/strategy/203-v107-watermark-provenance.md and catalog/CURRENT.json.

> **現行 v106 / R202 (2026-12-04)**：302登録、246有効（SELECT 56 / CONDITIONAL 190）、全246 STOP。AudioSeal base detectorを防御的研究限定で追加。旧301行不変、取得・承認・実行・削除・予約増分0。固定core pointer 34,667,641 B、依存込み・実機増分未確定。[R202報告](docs/strategy/202-v106-audio-watermark-detector.md)／[正式CURRENT](catalog/CURRENT.json)。以下の旧版記述は履歴。

## 現行 v105 / R201（2026-12-04）

301登録・245有効（SELECT 56、CONDITIONAL 189）。Smaug AI Image Detector / PII Redactor Smallを研究限定CONDITIONAL追加、並行v103 CrocoSign・v104 VeriSpoofを含む既存299行維持。全245取得STOP、承認・重みDL・実行・物理削除・予約増分0。配布元表示総量約2.34GB、完全依存・owner増分未確定。取得台帳181 VERIFIED/4 HOLDは報告値のみ。[研究報告](docs/strategy/201-v105-provenance-privacy-specialists.md)。正式正本は `catalog/CURRENT.json`。以下は履歴。

## 現行 v104 / R200（2026-12-04）

299登録・243有効（SELECT 56、CONDITIONAL 187）。VeriSpoof-Plusを研究限定CONDITIONAL追加、並行v103のCrocoSignを含む既存298行保持。取得台帳の最新履歴報告181 VERIFIED・4 HOLD（2,676,616,027,626 B）。全243取得STOP、承認・重みDL・実行・物理削除0。配布元表示6.41GB、完全依存・owner増分未確定。[研究報告](docs/strategy/200-v104-verispoof-audio-authenticity.md)、正式参照は `catalog/CURRENT.json`。以下の旧版記述は履歴。

## 旧版 v103 / R199（2026-12-04）

298登録・242有効（SELECT 56、CONDITIONAL 186）。CrocoSign Uni-Sign OpenASL SI 手話翻訳原本1構成を研究限定CONDITIONAL追加。既存297行を変更せず、全242取得STOP。原本チェックポイント配布元参照1,175,634,096 B、依存込み・owner増分未確定。12月1日付取得台帳の181 VERIFIED / 4 HELDは報告値（実機再検証なし）。承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/199-v103-sign-language-specialists.md)。正式正本は `catalog/CURRENT.json`。以下は履歴。

## 現行 v102 / R198（2026-11-28）

288登録・232有効（SELECT 56、CONDITIONAL 185）。独立全パラメータ後学習Tofazzol v2.1 1.544B検索計画生成を研究限定CONDITIONAL追加。既存287行・133取得報告保持。候補原本34ファイル3,099,316,333 B、依存込み・owner増分未確定。全232取得STOP、承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/198-v102-tofazzol-local-search-plan-specialist.md)。

## 現行 v101 / R197（2026-11-28）

296登録・240有効（SELECT 56、CONDITIONAL 184）。Atto独立学習2モデル研究限定追加、並行更新を含む旧294行・133報告保存。配布元3931097 B、hash union 3918055 B、全依存/owner増分未確定。全240取得STOP、承認・重みDL・実行・削除0。[研究報告](docs/strategy/197-v101-atto-840-950k-retrieval.md)。

## 現行 v100 / R196（2026-11-28）

294登録・238有効（SELECT 56、CONDITIONAL 182）。Shorter Formulaeの145M原本・ノイズ追加学習済み2状態を研究限定CONDITIONAL追加。RASR維持。既存293行・133取得報告不変。配布元参照1,173,518,813 B、依存・owner増分未確定。全238取得STOP、承認・重みDL・実行・物理削除0。回帰テスト4/4 PASS。[研究報告](docs/strategy/196-v100-shorter-formulae-symbolic-regression.md)。正式参照は `catalog/CURRENT.json`。

## v98 / R194 (2026-11-28 JST)
PULSE MSE 独立学習画像コーデック研究限定CONDITIONAL。292登録 / 236 active / 180 conditional / 56 select、全STOP。依存・総数未確認、承認0、既存行維持。[R194](docs/strategy/194-v98-pulse-learned-image-codec.md)。


> 2026-11-28 R193/v97: BiSCI simulation BiSRNet research-only CONDITIONAL, 291 tracked / 235 active, 179 conditional, all STOP; 133 historical reported acquisitions unchanged; source 3155532 B model+code only; owner increment unknown. [Research](docs/strategy/193-v97-bisci-spectral-reconstruction.md). No acquisition, approval or deletion.

> **v96 / R192 (2026-11-28)**: 290 tracked / 234 active (SELECT 56, CONDITIONAL 178); ADD davidotte/RASR-94M-S, research only. All acquisition STOP. See `docs/strategy/192-v96-symbolic-regression-originals.md`. Exact tensor census, complete source, act rights, owner storage and offline runtime unresolved; no approval/download/deletion.

## 現行 v95 / R191（2026-11-28）

289登録・233有効（SELECT 56、CONDITIONAL 177）。NeuML ColBERT-Atto 90K独立蒸留検索を研究限定CONDITIONAL追加。並行v94 Transcoda含む既存288行・133取得報告不変。固定重みポインタ362,720 B、全依存・owner増分未確定。全233取得STOP、承認・重みDL・実行・物理削除0。v93計画生成の合成承認を遮断。[研究報告](docs/strategy/191-v95-atto-extreme-compact-retrieval.md)。

## 現行 v94 / R190（2026-11-28）

288登録・232有効（SELECT 56、CONDITIONAL 176）。Transcoda v2.1独立学習108M楽譜認識を研究限定CONDITIONAL追加。既存287行・133取得報告不変。重み＋固定コード部分参照225,827,677 B、全依存・owner増分未確定。全232取得STOP、承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/190-v94-transcoda-optical-music-recognition.md)。

## 現行 v93 / R189（2026-11-28）

287登録・231有効（SELECT 56、CONDITIONAL 175）。TinyCast独立学習14.65万パラメータを研究限定CONDITIONAL追加。既存286行・133取得報告不変。配布元候補モデル＋コード3,408,694 B、依存込み・owner増分未確定。全231取得STOP、承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/189-v93-tinycast-compact-forecast.md)。

## 履歴 v92 / R188（2026-11-28）

286登録・230有効（SELECT 56、CONDITIONAL 174）。独立学習MatrixFormer数値行列補完を研究限定CONDITIONAL追加。並行更新を含む既存285行・133取得報告不変。配布元モデル＋コード312,326,958 B（依存込み・owner増分未確定）。全230取得STOP、承認・重量DL・実行・物理削除0。[調査・正式選定](docs/strategy/188-v92-matrix-completion-and-tabular-specialists.md)。

## 履歴 v91 / R185（2026-11-28）

283登録・227有効（SELECT 56、CONDITIONAL 171）。独立学習STSF+TPLS計測列直接セグメンテーション2状態を研究限定CONDITIONAL追加。並行DGNO・TATR含む旧282行・133取得報告不変。配布元候補＋固定コード295,762,791 B、依存込み・owner増分未確定。全227取得STOP、承認・重量DL・実行・物理削除0。[研究報告](docs/strategy/185-v89-stsf-computational-imaging.md)。

## 履歴 v88 / R184（2026-11-28）

282登録・226 active（SELECT 56、CONDITIONAL 170）、全取得STOP。TATR-v1.1-All独立表構造認識を研究限定追加、VETime HOLD。並行v87 DGNOを含む281旧行と133既取得報告は保持。重みLFS参照115,437,156 B（全依存・実増分未確定）。承認・実DL・実行・削除0。 [研究報告](docs/strategy/184-v88-table-structure-and-vetime-research.md)。

## 現行 v87 / R183（2026-11-28）

281登録・225有効（SELECT 56、CONDITIONAL 169）。独立学習DGNO蛍光顕微鏡逆問題（w1 Cell・w2 Faceの2状態）を研究限定CONDITIONAL追加。既存280行・133取得報告不変。配布元モデル＋コード205,898,868 B、依存込み・owner増分未確定。全225取得STOP、承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/183-v87-dgno-scientific-inverse-problems.md)。

## 履歴 v86 / R182（2026-11-28）

280登録・224有効（SELECT 56、CONDITIONAL 168）。独立学習DBS-TIGER-DnR（3ステム分離）を研究限定CONDITIONAL追加。既存279行・133取得報告不変。配布元モデル＋コード4,323,204 B、依存込み・owner増分未確定。全224取得STOP、承認・重みDL・実行・物理削除0。[研究報告](docs/strategy/182-v86-compact-dynamic-band-audio-separation.md)。

## 履歴 v85 / R181

- 279登録 / 223有効（SELECT 56、CONDITIONAL 167）。PULSE_fast 4xを研究限定追加。並行v84のTerraFM等と既存278件を保持。全223取得STOP、承認・物理削除0。[調査報告](docs/strategy/181-v85-terrafm-pulse-specialist-research.md)。正式正本は catalog/CURRENT.json。

## 履歴 v84 / R180（2026-11-28）

278登録・222有効（SELECT 56、CONDITIONAL 166）。独立学習済みTerraFM-B（多センサー地球観測）を研究限定CONDITIONALへ追加、Fluid Speech Proは研究HOLD、Granite 470Mは同一重みKEEP。並行更新を含む旧277行・133取得報告保持。全222取得STOP、承認・重量DL・実行・物理削除0。配布元候補451,895,030 B、依存込みowner増分未確定。[調査と正式選定](docs/strategy/180-v84-terrafm-and-asr-source-research.md)。

## 現行 v83 / R180（2026-11-28）

277登録・221有効（SELECT56、CONDITIONAL165）。GigaEdge独立2profileを1資産で研究限定追加。Inworld・PAWP含む旧276行・133取得報告維持、全221 STOP、候補7file 11,058,505 B、依存・学習数・権利・owner HDD未解決、承認/DL/実行/削除0。[調査・正式選定](docs/strategy/180-v83-gigaedge-cpu-speech-enhancement.md)。

## 履歴 v82 / R179（2026-11-28）

276登録・220有効（SELECT 56、CONDITIONAL 164）。英語・ネパール語混在PAWP 300Kの共有基底・Dense独立学習2状態を1研究限定CONDITIONAL repoとして追加。並行v81の2音声前処理モデルを含む既存275行、133取得報告不変。候補原本参照2,306,237 B、完全依存容量・owner増分未確定。全220取得STOP、承認・重みDL・実行・物理削除0。[調査と正式選定](docs/strategy/179-v82-pawp-bilingual-compact-tts-and-provenance-gaps.md)。

## 履歴 v81 / R178（2026-11-28）

275登録・219有効（SELECT 56、CONDITIONAL 163）。SAVA（音声活動・発話終端判定）とInworld Voice Isolator（48kHz雑音抑制・2独立チェックポイント）を研究限定CONDITIONALに追加。既存273行・133取得報告不変。3配布元LFS重み参照540,092,596 B、完全依存込み容量とowner増分は未確定。全219取得STOP、承認・重量DL・実行・物理削除0。 [調査と正式選定](docs/strategy/178-v81-audio-front-end-specialists.md)。

## 履歴 v80 / R177（2026-11-28）

273登録・217有効（SELECT 56、CONDITIONAL 161）。独立学習された極小タイ語・英語印刷文書CPU OCRを研究限定CONDITIONALに追加。既存272行・133取得報告不変。全217取得STOP、取得承認・重量DL・実行・物理削除0。[調査と正式選定](docs/strategy/177-v80-openthai22-cpu-ocr.md)。配布元README checksum・完全学習パラメータ数・権利・依存・owner HDD未解決。旧版は履歴。

## 履歴 v79 / R176（2026-11-28）

272登録・216有効（SELECT 56、CONDITIONAL 160）。NandiBERT教師450Mと蒸留生徒150Mを研究限定追加、OCR2候補は研究HOLD。旧270行不変、全216取得STOP、既取得報告133件保持、承認・重みDL・物理削除0。1.563GBは配布元参考値。[研究報告](docs/strategy/176-v79-nandi-encoder-distillation-and-ocr-comparison.md)。

## 履歴 v78 / R175（2026-11-28）

270登録・214有効（SELECT 56、CONDITIONAL 158）。ステレオ視差推定 C-Fast-FoundationStereo を研究限定CONDITIONALに追加。既存269行不変、133取得報告保存、全214取得STOP、承認・重量DL・物理削除0。 [一次調査・比較・容量](docs/strategy/175-v78-new-specialist-stereo-forecast-retrieval-research.md)。以下は履歴。

## 履歴 v77 / R174（2026-11-28）

269登録・213有効（SELECT 56、CONDITIONAL 157）。WePM 4BとNemotron 3.5 Parse（任意DFlash2部品）を研究限定追加。WePM 2Bは研究HOLD。並行R172研究・R173 CTSM 1.5含む旧267行不変。全213取得STOP、承認・重量DL・物理削除0。[研究報告](docs/strategy/174-v77-unified-pocket-and-document-parser-originals.md)。

## 現行 v76 / R173（2026-11-28）

CTSM 1.5を研究限定CONDITIONAL追加。267登録・211有効（SELECT 56 / CONDITIONAL 155）、従来266行不変、取得報告133件維持、全211 STOP。承認・重みDL・物理削除0。並行R172 OCR/depth研究を維持。 [根拠](docs/strategy/173-v76-ctsm-seasonality-and-specialist-source-research.md) / [CURRENT](catalog/CURRENT.json)。

## 履歴 v75 / R171（2026-11-28）

266登録・210有効（SELECT 56、CONDITIONAL 154）。Qwen3-OmniをHOLD、独立した小型動画点追跡モデルRoboTrackerを研究限定CONDITIONALへ追加。全210取得STOP、既取得報告133件保存、取得承認・重量DL・物理削除0。[監査](docs/strategy/171-v75-dependency-aware-composition-exchange.md)。以下の旧版記録は履歴。

## 履歴 v74 / R169（2026-11-27）

[CURRENT](catalog/CURRENT.json)：265登録・210有効。Llama 4 Scoutのみ正式HOLD、264行不変、既取得報告133件を保存。追加・交換・除外・重量DL・承認・物理削除0。[監査](docs/strategy/169-v74-portfolio-composition-and-ledger-reconciliation.md)。

---

**R168／2026-11-27：v73維持・133取得報告の履歴不変SHA監査・v73偽承認生成をfail-closed修正・小型無検閲4原本の優先研究**：[報告](docs/strategy/168-v73-small-uncensored-and-133-ledger-authorization-integrity.md)／[全53出版社ファイルSHAと4親](manifests/drafts/r168-2026-11-27-four-small-uncensored-source-frozen.candidate.json)／[取得未承認の研究キュー](queues/proposed-v73-r168-four-small-uncensored-ranked-UNAPPROVED.json)／[旧117報告と現行133報告のcore SHA](catalog/audits/2026-11-27-r168-133-receipts-original117-signedness-and-historical-integrity.json)。P0は2.174GBのMiniCPM5-1B別ARA編集原本、133件取得報告中の親ac83f...は再ダウンロードしない。Luciole1.3BとLFM3-1.7BはHOLD、Qwen3-4B fullを重複高KLのためREJECT。旧scripts/build_v73_candidates.pyは出版社タグからapproved_by_user=true等を捏造して承認ファイルを書き得たため、**現在のbuilderは未承認レビューだけ生成**し、preserve_executeは旧合成v73-pinned-candidate系を拒否。新しい所有者承認/重みDL/owner D現物再ハッシュは0。現行v73 **265登録／211有効**、取得台帳133 VERIFIED・4 HOLDは履歴として残す。下記R167以前は履歴。

**R167／v73（2026-11-25）— 無検閲モデルを「拒否方向の編集」と「独立後学習SFT/DPO」の別成果として保存：Inkling 2 Mini Unbound v2.1を新たにCONDITIONAL選定**。[公開元98ファイル全メタデータ・Publisher SHAと3段階復元16ファイル／141,452,942byte](manifests/drafts/r167-2026-11-25-inkling2-mini-unbound-v21-compact-3stage-replay-scope.candidate.json)／[正式差分](catalog/revisions/v73-2026-11-25.json)／[再現性・AUP・バックエンドの条件付き選定根拠](docs/strategy/167-v73-inkling-unbound21-compact-dpo-replay-vs-full-checkpoint.md)／[全211資産の取得STOP](catalog/readiness/v73-2026-11-25-r167-all211-gates.json)。原版Inkling 2 Miniは116件取得履歴で報告済み（親の発行者SHA一致、本人HDD現物は未検証）。3段階からの最終weight再現は未実測、外部.pt/コードの実行・本人ライセンス許諾・取得承認0。**v73：265資産／211有効、SELECT56・CONDITIONAL155・HOLD35**。以下は過去履歴。

**R167／現行v72を維持（2026-11-25）—新しい17Mロボット点追跡原本RoboTrackerをP0研究選定、1B非商用WarpはHOLD**：[作者一次比較・性能悪化・保存用途とH/T/D/C/U](docs/strategy/167-v72-robotrack-small17m-vs-warp-original-safety.md)／[2repo全6ファイルの固定SHA、GitHubコード56blobとLean19blob、AllTracker親との差](manifests/drafts/r167-2026-11-25-robotracker17m-vs-warp-nc-publisher-source-frozen.candidate.json)／[選定・非商用HOLDの機械可読監査](catalog/decisions/2026-11-25-r167-v72-robotracker-small-vs-warp-source-adjudication.json)／[取得未承認の研究キュー](queues/proposed-v72-r167-robotrack-two-independent-specialists-UNAPPROVED.json)。RoboTracker17Mの出版社source66,011,293byte／weight66,004,399byteとコード19blob164,989byteを保全候補に固定。Publisher比較ではRoboTrack-Bench AJ +0.84、RoboTAP AJ −0.07であり優越性未保証。Warpは3,898,587,949byte/CC BY-NC4.0+FAIR Noncommercialコード、依存/権利/実GPU未確認でHOLD。正本v72 **264登録／210有効**・取得台帳116報告は変更なし、ユーザー承認/重量DL/Gated迂回/owner D変更0。以下R166以前は履歴。

**R166／現行v72・2026-11-25 — 前R164のHugging Faceファイル一覧ページ送り漏れを訂正し、Inkling Small系4独立原本・無検閲編集を研究HOLD収録**：[5配布元263ファイル・全ページPublisher SHA/参照容量](manifests/drafts/r166-2026-11-25-inkling-small-five-complete-paginated-original-sources.candidate.json)／[v72正式差分・旧260資産不変](catalog/revisions/v72-2026-11-25.json)／[訂正レポート・重み依存と容量](docs/strategy/166-v72-full-pagination-correction-and-frontier-inkling-hold-selection.md)／[実行形式IQ2/Q3/Q4は非独立の量子化研究代替](manifests/drafts/r166-2026-11-25-inkling2-small-three-gguf-format-alternatives-UNAPPROVED.candidate.json)／[全210有効モデル停止](catalog/readiness/v72-2026-11-25-r166-all210-gates.json)／[次ページ取り忘れ防止コード](scripts/audit_hf_tree_pagination.py)。**264登録／210有効／HOLD35**、5 repoフル原本2.869TBは配布元参考値でowner現在占有ではない。既取得116報告を再DLせず、実モデル取得0／承認0／コード実行0。前回の未計上は27ファイル（MXFP8親＋無検閲各12含む）。以下は履歴。

**R166／現行v71維持（2026-11-25）—極小TTSと無検閲ARA LoRA、3repo全89ファイルのPublisher SHA/bytes/パスを完全固定**：[選定・省容量・ABI・危険性の詳細](docs/strategy/166-v71-small-tts-and-uncensored-adapter-source-closure.md)／[全89ソース、優先32ファイル・127,809,861byte、外部Paradee GitHub38blob](manifests/drafts/r166-2026-11-25-tiny-tts-inkling-adapter-complete-publisher-scope.candidate.json)／[Inkling親コミット異同と本体・MTP・tokenizer同SHA・config dtype 1項だけ相違](catalog/research/2026-11-25-r166-inkling-heretic-parent-source-parity-no-redownload.json)／[モデル重みDL未承認の研究scope](queues/proposed-v71-r166-three-small-complete-source-UNAPPROVED.json)。対象は既選定Paradee-8M-v1.3（59file）、TiHon-TTS（20file）、Inkling v2.2 ARA LoRA（10file）。ParadeeのHF API 50件打切りをlimit100で訂正。TiHonはCC BY-NC・TFLiteグラフ欠落・作者100118対HF保存要素100125の差がある。正式v71 **260登録／210有効は変更なし**、取得済み116報告を再取得0、owner権利/実SHA/完全offline実行未検証、重量DL/承認/Gated回避0。以下R165以前は履歴。

**R165／v71公開後の整合修復（2026-11-25）—条件付きアクセス154件・全210STOPの正本参照修正とQJev親ヘッドSHA差分監査**：[調査報告](docs/strategy/165-v71-postpublication-stop-sidecars-and-qjev-aligned-parent.md)／[Aligned QJevと拒否編集版のヘッド同SHA・バックボーン別SHA](catalog/research/2026-11-25-r165-qjev-parent-head-immutable-provenance.json)／[オフライン回帰検証](tests/test_r165_v71_all210_access_estimate_and_qjev_parent.py)。正式v71 **260登録／210有効、SELECT56・CONDITIONAL154**は不変更、取得116モデル報告と新規2原本の再ダウンロードなし。旧v70を誤参照していたCURRENT条件付きアクセス／readiness／estimatesをv71に更新し、過去版テストのv71互換を修復。**全797件PASS／1件SKIP**（公開main新規チェックアウト）、Owner Dの独立実SHA／本人ライセンス権利／完全off-line復元は未確認、承認0・重量DL0。下記R164等は独立調査履歴。

**R164・2026-11-25｜重要な選定漏れの修正**：従来の小型・150B未満・即時実行優先の調査では、[Inkling Small／Inkling 2 Smallの原版・無検閲編集版5配布元](manifests/drafts/r164-2026-11-25-inkling-small-uncensored-missing-family-publisher-research.candidate.json)を見落としていました。[原因と保全優先度・実行ゲートの分離](docs/strategy/164-v71-inkling-small-2small-and-uncensored-omission-correction.md)／[正式採否・再評価方針](catalog/decisions/2026-11-25-r164-missed-inkling-uncensored-family-archive-audit.json)／[取得未承認の研究キュー](queues/proposed-v71-r164-missed-inkling-small-and-uncensored-UNAPPROVED.json)。**Inkling 2 MiniとSmallは別モデル**で、原版594B級・無検閲MXFP8約553GB・依存する編集記録39,174byteは別途扱う。`Inkling Small-abliterated`はauto gatedで権限を推定せず、原本・実行メモリ・親・権利の条件を満たすまでHOLD。**v71正本は変更しない／重みDL0／承認0／本人媒体SHA未検証**。「無限スマイル」は同定できず、特定を保留。

**R163／現行v71（2026-11-25）—Aurum2B＋QJev1.5B無検閲・独立編集原本をCONDITIONAL正式追加**：[正本260登録／210有効・SELECT56／CONDITIONAL154](catalog/CURRENT.json)。[完全Publisherファイルsource全5repo66件（うち新2repo38files・7,674,695,120byte）](manifests/drafts/r163-2026-11-25-five-uncensored-source-complete-publisher-OID-SHA.candidate.json)は原本40桁revision、Git OID/LFS SHAすべて固定。前R162の非重みハッシュ欠落を解消。[詳細R163](docs/strategy/163-v71-aurum-qjev-complete-source-and-uncensored-originals.md)／[ユーザー未承認研究キュー](queues/proposed-v71-r163-next2-uncensored-full-source-UNAPPROVED.json)／[全210取得STOP](catalog/readiness/v71-2026-11-25-r163-all210-gates.json)。作者の無検閲拒否率は一般精度・安全性と異なる。Aion/DoryはHOLD、空Spark LoRAは拒否。メタデータだけを用いるPythonの**回帰10件実行PASS**、owner D現SHAやLICENSE/オフライン再生は未検証、承認0、新規重量DL0。

**R161／v70（2026-11-25）—小型1B Finalと独立学習済みDSparkをCONDITIONAL、長文SALAをHOLD**：[公式不変3原本30ファイル／21,778,440,013byte・LFS SHA参照7件](manifests/drafts/r161-2026-11-25-three-novel-small-dspark-sala-origins.candidate.json)／[前v69の255資産をそのまま保持したv70差分](catalog/revisions/v70-2026-11-25.json)／[厳密な原本と実行依存の比較](docs/strategy/161-v70-minicpm1b-dspark-sala-original-selection.md)／[全208有効資産の取得STOP](catalog/readiness/v70-2026-11-25-r161-all208-gates.json)／[2回目Publisher sourceハッシュ照合](catalog/research/2026-11-25-r161-mini1b-dspark-sala-publisher-second-immutable-tree-audit.json)／[全レポジトリ回帰テスト](tests/test_r161_v70_three_origins_and_no_implicit_approval.py)。正本**258登録／208有効（SELECT56／CONDITIONAL152／HOLD31）**、前v69の小型TTS/無検閲Inkling LoRAも完全保持。116過去取得報告を再転送せず、本人用途別権利・owner実媒体SHA・GPU ABI未検証につき重量DL0／明示承認0。以下は履歴。

**R162／現行v69（2026-11-25）—7.88M多言語TTS、100Kベトナム語マイコンTTS、Inkling Heretic v2.2別ARA LoRAをCONDITIONAL追加**：[正本255件／206有効（SELECT56、CONDITIONAL150）](catalog/CURRENT.json)。[新3状態の採否・負の性能・ライセンス・実行依存](docs/strategy/162-v69-novel-multilingual-edge-tts-and-small-uncensored-ara.md)、[Paradee/TiHonの4本公開元SHA](manifests/drafts/r162-2026-11-25-paradee13-tihon100k-core-weight-pins.candidate.json)、[Electroglyph LoRA 1本SHAと不変Heretic設定](manifests/drafts/r162-2026-11-25-electroglyph-inkling-heretic-v22-adapter-core.candidate.json)、[実ディスク用read-only SHA verifier](scripts/verify_r162_tiny_original_weight_sha.py)。5原本重量のPublisher LFS core合計**92,138,387 byte**は全repo＋依存容量ではない。元252行不変更、取得報告116件二重転送0、承認queue0、新規モデル重量DL0・未審査code実行0。**5重量は固定したが非重み全ファイルscopeは未閉包→取得STOP**。

**R162／v68維持（2026-11-25）—小型無検閲原本の追加選定を研究確定**：[新P0 Aurum-2B-Uncensored＋P1 QJev-1.5B-Abliterated、Publisher原本合計38file／7,674,695,120byte](docs/strategy/162-v68-post116-uncensored-vision-and-decision-originals-no-approval.md)。[次の取得対象研究キュー・未承認](queues/proposed-v68-r162-post116-uncensored-specialists-UNAPPROVED.json)／[重みSHAと未完成ファイル別OID](manifests/drafts/r162-2026-11-25-new-uncensored-and-decision-partial-publisher-sha-RESEARCH.candidate.json)を記録。Aion Abliterated／Dory HereticはHOLD、Sparkの空LoRAは却下。**正式v68＝252資産／203有効を変更せず**、全203取得STOP、owner D実SHA・利用権・全非重みPublisher OID未確認、明示承認0、重量DL0。

---

**R161（2026-11-25）並行研究の誤上書き防止・現行v68監査PASS**：[正式4原本75file／17.608GB、252資産・203有効・147条件付きの統合報告](docs/strategy/161-v68-concurrent-merge-four-originals-and-203-authorization-stops.md)／[機械可読の競合解消記録](catalog/audits/2026-11-25-r161-v68-four-model-concurrency-reconciliation.json)。先行3原本の全52file SHA/byteは4原本版と一致。**IVE-4Bを除いて251へ戻すことは不可**。現行readinessは全203 STOP。Owner現物SHA、本人のLICENSE/ファイル別承認0、重み新規DL0、既存削除0。

**R160／現行v68（2026-11-25）—4独立trained小型モデル正式CONDITIONAL追加（MiniCPM5-2B／Ivonnet0.8B／IVE4B／WeMM-Ecom0.8B）**：[正本252登録／203有効、SELECT56・CONDITIONAL147・HOLD30](catalog/CURRENT.json)。[全75Publisher原本ファイル17,608,061,719byte・SHA](manifests/drafts/r160-2026-11-25-four-small-trained-states-75file-publisher-frozen.candidate.json)を[報告](docs/strategy/160-v68-small-posttrained-decision-and-ecommerce-portfolio.md)で独立学習/蒸留/後学習と厳密分類。Publisher同一hash補助12組20,076,087byteはOwner D現物で再確認するまで実容量節約を断定しない。[未承認の新全203 source研究キュー](queues/proposed-v68-2026-11-25.json)。116既取得報告モデル再DL0、既存248の採否不変更、本人実媒体SHA0、モデル重量DL0、承認0、未審査source code実行0。

**R158／現行v67（2026-11-24）—日本語Drama3独立学習原本＋StudioYebisu small蒸留原本をCONDITIONAL正式追加**：[正本248登録／199有効、SELECT56／CONDITIONAL143](catalog/CURRENT.json)。[Aratako学習原本20files／41,502,599,201byte、StudioYebisu MoE枝刈り・日本語KL蒸留small12files／9,762,550,467byteのPublisher固定SHA](manifests/drafts/r158-2026-11-24-aratako-trained-and-studio-distilled-publisher-originals.candidate.json)、[性能の負面評価・Fish Audio Community／JSUT／JVNV権利](docs/strategy/158-v67-aratako-japanese-drama3-and-studio-distilled-12gb-tts.md)、[今後の研究用取得前未承認2source](queues/proposed-v67-r159-japanese-tts-originals-UNAPPROVED.json)。Studio smallは4,624 expert slotsへの縮退後にKL蒸留した**別の学習済み成果**。Full Q4_K／Q5_KはAratakoの単なる量子化形式で、別モデルIDに数えない。公開者RTX4090・CUDA12.8・small IQ3_XXSの総合RTFx3.88／単例最大4.18、パッチ相対高速化2.96倍、実機測定は未実施。**旧246件保持、取得済み116報告とは独立、承認0・重量DL0・ユーザー現物再SHA0**。以下R159以下の資料は履歴研究または今後の候補。

**R159-Ive／現行v66研究追補（2026-11-24）—小型文書判定モデル2原本の不変ソース確定と旧v65偽承認の修正**：[調査・比較・反証計画](docs/strategy/159-v66-after116-nov23-decision-models-and-approval-hardening.md)／[Ivonnet0.8B 21file 1,728,496,331B、IVE4B 23file 9,102,712,961BのPublisher SHA/bytes・readout・原作者推論ソース](manifests/drafts/r159-2026-11-24-ive-ivonnet-ccore-immutable-publisher-source.candidate.json)／[研究用非実行キュー](queues/proposed-v66-r159-after116-novel-decision-models-UNAPPROVED.json)／[既取得116IDのv66 backfill監査](catalog/research/2026-11-24-r159-ledger116-reconciliation.json)。正式v66 **246登録・197有効を不変更**。CCORE Web Coder4Bは多重形式HOLD。旧build_v65_planの偽approved_by_user:trueを停止し、旧自動承認refを実行器で拒否。未知総パラメータ有効15、全29、150B超HOLD3に安全ゲート整合。**今回重みDL・承認・Gated回避・owner D変更0**。下記の同日R159他調査は独立した履歴として保持。

**R159（2026-11-24）**：正本v66 246資産/197有効を維持し、[新2小型Publisher原本31ファイル・6.777GBを未承認の保存選定候補へ](docs/strategy/159-v66-two-compact-originals-and-plamo-license-drift.md)。[固定ソース6repo229ファイルと既選定PLaMoのLICENSE/テンプレートだけ変更されたrevision差分](manifests/drafts/r159-2026-11-24-wemm-ecom-plamo-ernie-immutable-sources.candidate.json)、[研究専用キュー](queues/proposed-v66-r159-post116-edge-UNAPPROVED.json)。WeMM-Ecom-0.8BとMiniCPM5-2Bを次期CONDITIONAL候補、ERNIE 280Bをメモリ例外未測定でHOLD。取得116件の再DL禁止、owner実媒体/権利/ABI/承認は未検証、approved queue0、モデル重量新規DL0。

---

**R158／現行v66・2026-11-24 — MiniCPM5-2Bの最終学習原本とBase、Kolibri 1.1独立MoEを不変ソース固定**：[3配布元63ファイル／87,643,606,305byte／Publisher LFS SHA256参照34件の取得前資料](manifests/drafts/r158-2026-11-24-minicpm5-kolibri-stage-fixed.candidate.json)、[全3件の選定・交換・HOLDと116報告重複排除](catalog/decisions/2026-11-24-r158-v66-mini-final-base-kolibri-selection.json)、[未承認の原本レビュー順](queues/proposed-v66-r158-three-new-originals-UNAPPROVED.json)、[詳細比較・Base/SFT/Midtrain/Final学習重み相違とKolibri 75B総数差分](docs/strategy/158-v66-mini-2b-training-stages-kolibri11-archive-comparison.md)、[63ファイル公式不変木の再照合](catalog/research/2026-11-24-r158-live-three-original-source-check.json)、[オフライン4テスト](tests/test_r158_v66_minicpm5_kolibri_source_scope.py)。MiniCPM5 Finalを次期CONDITIONAL追加の第一候補、Baseを研究次点、Kolibri 1.1はGPU/ABI未検証HOLD。中間SFT/MidtrainとKolibri旧版は別学習済み重みだが取得を保留。**現行正本v66は246登録・197有効、最新116 VERIFIED取得報告を再取得せず、明示的取得承認0・重量転送0・所有者D現物再SHA0。** 以下のv65以前は履歴。

**R158／v66維持（2026-11-24）—116取得後の重複排除済み次期保存順**：[P0 Smaug・P1 LingSante air-VL・P2 Pico INT8の未承認研究キュー](queues/proposed-v66-r158-post116-prioritized-UNAPPROVED.json)／[容量とHOLD理由・権利/ABI停止条件](docs/strategy/158-v66-post116-source-priority-and-holds.md)。既取得116件の再DL禁止、R157 v66正式246/197は変更なし。Smaug+LingSante air-VLのPublisher全原本参照**305,307,994,489byte**（実追加量ではない）、本人ファイル別承認0、Owner D独立現物SHA0、第三者コード実行0。

**R157／現行v66（2026-11-24）—取得済み116モデルの未登録3件を無再取得で追加、Smaug DPO・医療VLMを条件付き選定、560B医療量子化はHOLD**：[正本246資産／197有効（SELECT56・CONDITIONAL141、HOLD30）](catalog/CURRENT.json)。[全体監査](docs/strategy/157-v66-post116-small-medical-and-uncensored-originals.md)／[5原本134ファイル・不変SHA](manifests/drafts/r157-2026-11-24-post116-five-originals-medical-moe.candidate.json)／[非実行197研究キュー](queues/proposed-v66-2026-11-24.json)。最新取得報告116件を全て正本へ照合。新たに正式選定したSmaug55.586GBとLingSante-air-VL249.722GBはPublisher参照値で**取得未承認**。560B LingSante-flash MXFP4は元モデル総数と測定済みメモリ例外を満たさないため研究HOLD。旧240件変更0、ユーザーD現物SHA実測0、重量転送・自動許可0。

**R156／現行v65追補（2026-11-22）—旧v64の無断承認生成を修正し、Toto4MとKitten Pico INT8差分を固定**：[安全修正と採否・検証](docs/strategy/156-v65-after112-toto-pico-qad-and-synthetic-v64-approval-repair.md)／[Toto7file＋Pico追加INT8 8fileの公開元SHA・参照量81,355,672byte](manifests/drafts/r156-2026-11-22-toto4m-pico8-post112-publisher-source.candidate.json)／[取得未承認の差分研究キュー](queues/proposed-v65-r156-toto4m-pico8-UNAPPROVED.json)。旧R152の13source（140,553,833,221byte）は112件取得報告で既に検証済みのため重複取得しない。旧`build_v64_plan.py`の`approved_by_user:true`偽装を排除し、旧承認refも実行器で停止。正式v65 **240登録／192有効（SELECT56、CONDITIONAL136）**は不変更。今回の重量DL・取得承認・ユーザーD現物変更は0、実ディスク独立SHA／法的利用許諾／実機推論は未検証。以下R154以前は履歴。 

**R151／現行v64（2026-11-22）—非生成マルチモーダル確率判定Bison原本1件CONDITIONAL追加**：[236登録／189有効 (SELECT55/CONDITIONAL134)](catalog/CURRENT.json)。[Bison全16ファイルとLFS SHA](manifests/drafts/r151-2026-11-22-baseten-bison-and-groundhog-frozen.candidate.json)・[新モデルとGroundhog/Ayb比較](docs/strategy/151-v64-baseten-decision-original-selection-and-drift.md)・[取得後の次期13＋1研究source](queues/proposed-v64-r152-post99-13-plus-bison-research-only.json)。新原本は公開元65.398GBの研究用固定ソース、ダウンロード実行は**未承認**。既存99の重複再取得・無断承認・owner Windows D更新0。歴史的v63以前は以下。


**R151／v63統合再選定（2026-11-22）—取得済み99報告との重複を避けた15原本ソースの再審査**：[15配布元・最初の6件214ファイル/2,559,656,195byte／Publisher LFS SHA160件の未承認審査キュー](queues/proposed-v63-r151-unified-15-research-scopes-UNAPPROVED.json)／[既存11＋新規研究4件・独立学習原本の採否一覧](catalog/decisions/2026-11-22-r151-v63-unified-source-and-license-adjudication.json)／[全文レポート・Pico INT8量子化認識蒸留の独立学習訂正・無検閲親/編集ペア・WeMMとロボット制御](docs/strategy/151-v63-unified-post99-fifteen-sources-and-pico-qad-correction.md)／[stdlib回帰テスト](tests/test_r151_v63_unified_fifteen_publisher_sources.py)。新規凍結研究候補はTimestral 5M、Cartwheel、WeMM-Video-2B、Groundhog。PicoのINT8 QADは別学習の可能性がある8ファイルのPublisher SHA未凍結HOLD。Qwen0.8B Heretic-LoRAの別学習2重みも全source OID/親・許諾未閉包HOLD。Stellon LabsモデルライセンスのKittenTTS 1.7Bも取得保留。**正本v63／235登録・188有効・以前の99取得報告を不変更、今回の新規重量DL0／正式追加0／approved0／owner D現物再SHA0**。

**R150-次期原本候補の追加選定（現行v63維持／2026-11-22）**：Timestral-5MとTencent WeMM-Video-2Bの**固定公開元33ファイル／6,611,554,027 byte**を[Publisher immutable source](manifests/drafts/r150-2026-11-22-wemm-timestral5m-publisher-fixed.candidate.json)として研究用確定。[Timestral5M/WeMMの2件次期CONDITIONAL推薦・Smaug DPO/Inkling XQはHOLDの判断](docs/strategy/149-r150-small-omnimodal-and-uncensored-source-selection-2026-11-22.md)／[従来11件を変更しない13件の非実行調査キュー](queues/proposed-v63-r150-after99-13-research-only.json)／[静的回帰テスト](tests/test_r150_v63_new_small_and_uncensored_research.py)。現行カタログ235件／188有効、99取得報告との重複取得0、**新規正式採用0／新規承認0／重量転送0**。

**R150-QAD／v63継続調査（2026-11-22）—Pico INT8の量子化認識蒸留を再評価**：[学習原本除外理由の訂正と取得STOP条件](docs/strategy/150-v63-kitten-pico-int8-qad-source-delta-2026-11-22.md)／[8 INT8ファイル・63,628,208byteの未承認追加候補](manifests/drafts/r150-2026-11-22-kitten-pico-int8-qad-source-delta.candidate.json)／[read-onlyのオフライン回帰テスト](tests/test_r150_v63_pico_qad_source_delta.py)。旧R143の「INT8は単なる変換重複」という判断を原作者のQAD学習・公式INT8デフォルト実行コードで訂正。ただし追加8ファイルの公開元LFS SHA・所有者権利・実機ABI・完全復元は未確認であり**取得STOP、正式v63・235/188維持、既取得99再取得0、承認0、重量転送0**。以下の他のR150調査と独立した追補。

**R150追加監査／WeMM-Video-2B SHA25件・27ファイル完全サイズ一致（2026-11-22）**：[原本比較と無検閲・Gated判断](docs/strategy/150-v63-post99-wemm-video2b-uncensored-and-armenian-evidence.md)／[25発行者SHA相互照合](manifests/drafts/r150-2026-11-22-wemm-video2b-publisher-sha256.candidate.json)／[全27ファイルpublisher sizeとTimestral-5M](manifests/drafts/r150-2026-11-22-wemm-timestral5m-publisher-fixed.candidate.json)。WeMM 6,590,699,556 byte はPublisher原本sourceの正確な参照値（ユーザーD現物の再SHAではない）。独立小型音声動画の新規研究候補として保持し、Inkling無検閲フル重みの既存LoRA重複を見送り、AybはGated/NC HOLD。**現行v63は235登録・188有効のまま、取得新規承認・重量転送ともゼロ。**

**R149／v63（2026-11-22）—既取得99モデルを除外した11原本の厳密優先順位・新規特殊5件の研究監視**：[固定済み11原本と追加候補の判断](docs/strategy/149-v63-post99-prioritization-and-novel-specialists.md)／[11source・5watchlistの非実行順位表](queues/proposed-v63-r150-prioritized-sources-and-watchlist.json)／[調査の静的証拠](catalog/research/2026-11-22-r149-post99-compact-and-rare-source-screen.json)。**正本v63／235登録・188有効、既存99件の再取得0、approved0、今回の新規重量DL0・新規正式資産0**。小型独立原本（Kitten Pico・Aurora2・InternDecision）→Cactus/Timestral独立ゲート→LFM Heretic親子→動画依存大型→Ripple保留。新規watchlist5件は不変Publisherファイル未固定のため研究だけ。以下のR148は正本の直前の更新履歴。

# Local Model Portfolio

# 現行v65／R154（2026-11-22）：112取得報告IDを完全照合し、超小型・無検閲LoRAと3ロボット制御sourceを審査

唯一の正本[CURRENT](catalog/CURRENT.json)→**240登録／192有効（SELECT56、CONDITIONAL136）**。旧236項目全件不変。[Timestral-5MとWeMM-Video-2Bを取得報告再DL0で正式収録、Heretic rank3 LoRA2 stateを条件付き、Cartwheel policy3件はRP1第三者権利でHOLD](docs/strategy/154-v65-post112-backfill-small-heretic-and-robot-rights.md)。[4原本203ファイル固定](manifests/drafts/r154-2026-11-22-four-primary-sources-after112.candidate.json)。Kitten Picoの[追加INT8 8件SHA](catalog/research/2026-11-22-r154-pico-eight-int8-extra-publisher-sha.json)は別学習結果と断定しない。112モデル／1,714files／2.021TBは取得台帳報告でowner Dの今回独立SHAではない。[次期未承認差分キュー](queues/proposed-v65-r155-after112-unapproved-source-scopes.json)。承認0、重量DL0、ユーザーD変更0、未審査コード実行0、Gated回避0。mainのみ。

---


**R150／v63維持（2026-11-22）—取得済み99報告後の11原本再選定・小型4件の正確な未承認審査順**：[全11件の機械可読採否・無検閲LFM3親/編集ペア審査繰上げ](catalog/decisions/2026-11-22-r150-v63-post99-reselection.json)／[初回4配布元54ファイル2,234,744,280byte・SHA参照29件の未承認審査キュー](queues/proposed-v63-r150-first-four-UNAPPROVED.json)／[実体・依存・KittenTTS 1.7BライセンスHOLD・規制事実を分離した監査](docs/strategy/150-v63-post99-reselection-and-four-source-review.md)。既存v63の235登録・188有効（SELECT55／CONDITIONAL133）と99件VERIFIED取得**報告**は不変更。先行4件を静的source審査、次に無検閲LFM3-VL-2Bの親＋Heretic編集済み別重量ペアを共に審査。Apple FastFrames単体は追加17.567GB依存未確認のため復元READYではない。KittenML/kitten-tts-2（1.7B）はStellon Labsモデル専用ライセンスと全原本依存未閉包につき研究HOLD。**ユーザー所有媒体の現物SHA再測定0、新重量取得0、取得承認0、既存ファイル削除0。** 旧R148以下は履歴。

**R149／現行v63維持（2026-11-22）—取得報告99件を除く11原本の公式再審査**：[一次調査・権利・規制・依存](docs/strategy/149-v63-post99-next11-live-primary-adjudication-2026-11-22.md)／[11件機械可読判定](catalog/decisions/2026-11-22-r149-v63-next11-source-adjudication.json)／[退行テスト](tests/test_r149_v63_post99_live_source_adjudication.py)。P0小型4原本 **2,234,744,280 byte**、P1専門/無検閲親4原本 **11,871,408,047 byte**、P2大きい専門2原本 **54,438,018,606 byte**、P3 Ripple65B **129,572,889,973 byteは研究HOLD**。Timestral Modified MITの月商条件、Heretic原本＋量子化は同一編集状態、Apple FastFrames外部親、Mirage独自engine、Kitten Nanoの言語あたり17MはPico 7.2Mより大きく直ちに交換しないことを確認。2026-11-19米BIS旧ECCN4E091撤回を「全面禁止が確定」と誤読しない。**v63正本235登録/188有効・99件報告・承認ゼロは不変更。owner D現物再SHA／実追加byte／全依存・権利／オフライン推論は未検証、重量取得0**。以下R148以前は履歴。

**R148／現行v63（2026-11-22）—取得済み99モデルの完全ID照合と無断承認経路修正**：[正本235登録／188有効、SELECT55・CONDITIONAL133](catalog/CURRENT.json)。[99報告・9異なるrevisionの公式重みSHA監査](catalog/research/2026-11-22-r148-ledger99-immutable-revision-drift.json)、[未登録4件の取得済み原本49file・27,418,360,473byte Publisher source](manifests/drafts/r148-2026-11-22-ledger99-four-untracked-trained-sources.candidate.json)、[選定基準と自動許可不具合の修正](docs/strategy/148-v63-reconcile-99-acquisitions-and-block-implicit-approval.md)、[修正後の11source未承認審査キュー](queues/proposed-v63-r149-after99-11-research-only.json)。RikiyaT Qwen0.8B weight-space editとJetBrains Mellum2.1 MTPを**既取得済みSELECT**、SpeechBrain ECAPAとKyutai Mimiを**既取得済みCONDITIONAL**として追加し、旧231件の判定は不変更。99/99の取得報告repo IDを正式選定へ対応付け、**8件重量SHA一致（ただしコード/テンプレート差あり）とRFD4の別重量1件**を識別。自動生成スクリプトの偽の`approved_by_user:true`を廃止、歴史的自動承認refを実行器で拒否。**取得追加・承認・既存削除・未審査コード実行0、所有者D現物SHAの今回再検証は未実施。** 以下の旧v62以前は履歴。

**R146｜現行v62（2026-11-22）｜小型独立MoE＋Tiny視覚＋LFM3-VL親・Heretic別編集重みを正式CONDITIONAL追加**：[231登録／184有効（SELECT53＋CONDITIONAL131）](catalog/CURRENT.json)／[58選択Publisherファイル11,026,306,599byte・LFS SHA256 9件とCactus4.1.4 Windows/Linux実行依存5参照](manifests/drafts/r146-2026-11-22-aurora-mirage-lfm3-paired-source.candidate.json)／[4原本の性能・権利・ソースSHAを比較した判断](docs/strategy/146-v62-rare-small-uncensored-vision-dual-master-selection.md)／[96取得報告後の11件非実行調査キュー](queues/proposed-v62-r147-post96-next-research-sources.json)／[全184件停止台帳](catalog/readiness/v62-2026-11-22-r146-all184-gates.json)。Aurora FP32 Masterのみ、Heretic BF16＋1 Q4_K_M＋mmprojを同一trained outcomeとし、通常変換の多重モデル登録を行わない。Heretic親は作者再現レシピの正確なHF SHAで固定。旧227件全て不変更、承認0／今回の重量DL0／所有者D再SHA0／未審査コード実行0。以下v61以前は歴史。

**R144／現行v61・2026-11-22｜リアルタイム映像とローカル動画生成の独立3原本を正式CONDITIONAL追加**：[正本227登録／180有効（SELECT53＋CONDITIONAL127）](catalog/CURRENT.json)／[全93Publisherファイルから選んだ70ファイル55,385,946,049byte・LFS SHA16件の固定source](manifests/drafts/r144-2026-11-22-video-world-and-streaming-publisher-sources.candidate.json)／[全180件の取得STOP](catalog/readiness/v61-2026-11-22-r144-all180-gates.json)／[Apple FastFrames-S・MOSS-VL-Realtime・NVIDIA Cosmos Sim-Transfer選定根拠](docs/strategy/144-v61-video-realtime-world-model-source-selection.md)／[96件取得報告後の7repo重複排除キュー](queues/proposed-v61-r145-post96-next-research-sources.json)。FastFramesはCF++/Wan親17,567,235,949byteが**別途必須**、Cosmos共有VAE1.409GBは出版社SHA一致のみでowner HDD再SHAなし。既存224採否不変更。**承認0／モデル重量取得0／未審査コード実行0／既存削除0。** 以下v60以前は履歴。

**R143／現行v60（2026-11-22）**：[正本224登録・177有効／SELECT53＋CONDITIONAL124](catalog/CURRENT.json)。[Timestral28M・InternDecision0.8B・Kitten Pico8言語原本の正式CONDITIONAL選定](docs/strategy/143-v60-three-small-originals-and-regulatory-triage.md)／[59ファイル・2,131,918,285byteの不変Publisher source](manifests/drafts/r143-2026-11-22-three-specialists-originals.candidate.json)／[v60 overlay](catalog/revisions/v60-2026-11-22.json)／[全177停止台帳](catalog/readiness/v60-2026-11-22-r143-all177-gates.json)。Picoでは同一学習成果のINT8 ONNX8件を除外し、F32とINT4、声・G2Pを保存候補にした。**取得実行台帳は96モデル・1,370ファイル／1.752TB検証済みを報告**（所有者Windows D現物の今回の独立再SHAではない）。本作業の重みDL0、取得承認0、owner HDD/権利/ABI未確認、従来221件変更なし。v59以下は履歴。

**現行v59／R142（2026-11-21）**：[221登録・174有効／SELECT53＋CONDITIONAL121](catalog/CURRENT.json)。[4B MTP原本とInkling軽量編集2件の条件付き採用、取得STOP](docs/strategy/142-v59-canonical-selection-and-stop-gates.md)／[正式overlay](catalog/revisions/v59-2026-11-21.json)／[固定42ファイル・追加参照9.347GB](manifests/drafts/r139-2026-11-21-inkling-micro-edits-and-deepseek4b-varloop.candidate.json)／[重複排除済み次期21配布元](queues/proposed-v59-r140-ledger76-next-21-deduplicated-sources.json)。既取得報告76モデル（今回の所有者現物再SHAではない）、171→174の全件readinessは承認可能0、`queues/approved.json`空。**Gated回避・未承認取得・未審査custom code実行・既存削除0。** 以下のv58以前は履歴。

**R141｜現行v59・2026-11-21｜新規3件をCONDITIONAL採用・最小無検閲編集差分を固定**：[v59 221登録・174有効／SELECT53＋CONDITIONAL121](catalog/effective-portfolio-2026-11-21-v59.json)／[旧218資産無変更の正式選定差分](catalog/revisions/v59-2026-11-21.json)／[新たな4B BF16＋MTP原本17file9.345GB、Inkling ingine編集差分20file1.191MB、OpenUncensored rank2 LoRA5file0.878MBの不変sourceと可変loop研究HOLD](manifests/drafts/r139-2026-11-21-inkling-micro-edits-and-deepseek4b-varloop.candidate.json)／[取得台帳76報告を反映した21配布元・324ファイルの段階別未承認source](queues/proposed-v59-r140-ledger76-next-21-deduplicated-sources.json)／[作者評価の限界、親ハッシュ再利用・ライセンスと取得保留の詳細監査](docs/strategy/141-v59-inkling-tiny-ablations-and-4b-model-selection-ledger76.md)／[機械可読採否決定](catalog/decisions/2026-11-21-r141-v59-small-edit-and-ledger76-selection.json)／[v56〜v59の20/20オフライン回帰テスト](tests/test_r141_v59_parent_dedup_and_ledger76.py)。配布元SHA一致の元Inkling13files20.1916GBを再取得対象から排除。4B/9Bでは同一tokenizer SHA256による19.989MB重複を検出（owner媒体実体未確認）。**取得報告は76モデル・1,078ファイル・1.6578TBの過去報告で、本人Dの今回の独立再hashではない**。新規3件の選定source42files9.347GB、最優先P0全9repo約609.36MB、P0〜P2約94.264GB、P3 Ripple129.573GB大型保留。**ユーザー個別権利・親SHA・ABI／量子化とstaging容量確認前の実重み取得禁止：approved0・新規モデル重量DL0・コード実行0・既存削除0。** 以下のv58以前のR137等は履歴。

**R137｜現行v58・2026-11-21｜Inkling 2 Miniのnative looped MoE原本＋Dettato音楽→MIDI四段原本を正式CONDITIONAL追加**：[218登録・171有効／SELECT53＋CONDITIONAL118](catalog/effective-portfolio-2026-11-21-v58.json)／[元213の判断を不変更で5原本追加したv58 overlay](catalog/revisions/v58-2026-11-21.json)／[Thinking Machines 1原本20,191,643,271byte・Dettato4原本120,466,597byte、計39ファイル・17 publisher LFS SHA256参照の固定source](manifests/drafts/r137-2026-11-21-inkling2mini-and-dettato-four-publisher-sources.candidate.json)／[ライセンス・native NVFP4/MXFP8・MTP・Dettato作者F1（全4段ではない）と権利限界の詳細調査](docs/strategy/137-v58-inkling2mini-and-dettato-four-original-selection.md)／[機械可読採否・反証・保留条件](catalog/decisions/2026-11-21-r137-v58-inkling2mini-dettato-original-selection.json)／[171件研究用非実行キュー](queues/proposed-v58-2026-11-21.json)／[14/14オフライン回帰テスト（v56–v58選定を跨ぐ）](tests/test_r137_v58_inkling_dettato_source.py)。Dettatoは15.3M転写器・4.9M補正・2.9M楽器Grouper・5.0M drumsの計28.144M、独立コードcommit `9b724251794f2bbd5eaa43e54734e5a251829130`を特定。Inkling原本は約26.4Bで追加MTPもあり、32GB以上の実行メモリをメーカー推奨。TML可変loop研究版は別重みだが約20GBの重複容量を要するため研究HOLD。**正式取得承認0、今回の重量モデルDL0、owner物理HDD再ハッシュ0、コード実行0、既存資産削除0。** 以下のv57以前は履歴。

**R136｜2026-11-20・v57現行213登録／166有効・取得台帳66モデルに更新**：[3独立原本の66ファイル・不変publisher source（Rikiya 0.8B／JetBrains Mellum2.1 MTP／Ripple65B）](manifests/drafts/r134-2026-11-20-rikiya08b-mellum-mtp-ripple65b.candidate.json)／[13配布元243ファイルの重複排除・段階別未承認取得候補](queues/proposed-v57-r135-ledger66-next-deduplicated-sources.json)／[小型原本優先、MTP重複回避、Qwen親の再利用、公開政策を区別した調査報告](docs/strategy/136-v57-ledger66-rikiya-mellum-mtp-and-next-archive-phases.md)／[モデル採否・反証・停止条件の機械可読判断](catalog/decisions/2026-11-20-r136-v57-next-original-model-source-and-triage.json)／[オフライン回帰テスト5/5 PASS](tests/test_r135_v57_ledger66_phases_and_mtp.py)。取得台帳は**66モデル／801ファイル／851.290GB検証報告**（現物Dドライブの今回の独立re-hashではない）、Qwen 27B親の固定SHAはPhalaのAdapter設定と一致。**Rikiya/Mellumは正式CONDITIONAL追加を提案した段階**でv57正本には未追加、Ripple 129.573GBはP3取得保留。P0約0.487GB、P1約11.382GB、P2約52.736GB（合計64.605GB）はpublisherの未承認source容量で実転送・実占有ではない。**owner個別権利・容量／MTP/ABI・ローカルSHAの閉包前に取得しない。正式承認0・実重みダウンロード0・既存削除0。**

**現行v56・R130（2026-11-20）｜小型無検閲の独立原本2件を正式CONDITIONAL追加**：[v56 211登録・164有効（SELECT53・CONDITIONAL111）](catalog/effective-portfolio-2026-11-20-v56.json)／[FrostWolf LFM3-1.7B BF16 13ファイル3.476GBとPhala Qwen3.8 rank3 LoRA 7ファイル13.035MBの不変原本](manifests/drafts/r130-2026-11-20-frostwolf-and-phala-originals-fixed.candidate.json)／[v56選定・系譜・権利審査とR129訂正](docs/strategy/130-v56-public-uncensored-selection-source-and-rights.md)／[R130機械可読判断](catalog/decisions/2026-11-20-r130-v56-uncensored-original-selection.json)。旧209件不変更、親LFM元重みとFrostWolfはSHAが異なる編集済み原本。PhalaのLoRAはconfig内で親Qwen revisionを明示しているが、本人HDD上の親の存在・SGLang互換性は未検証。LFM Open License年商制限とAlpaca由来データの権利審査を維持。**取得承認0、Gated回避0、実モデルDL0、既存削除0。**


**R128｜現行v54・取得を開始できる最小4資産に絞り込み（2026-11-20）**：[2学習済み原本＋2評価データ・101ファイル・6.127GBの不変source一覧](queues/proposed-v54-r128-first-four-delta-source.json)／[61取得報告・Gated1・未報告98の160全件監査とREMORYのQwen訓練親未保存を明示](catalog/decisions/2026-11-20-r128-v54-live-ledger61-and-parent-gap.json)／[取得優先順位・承認手順・71/71無通信テスト](docs/strategy/128-v54-first-four-source-owner-approval-and-remory-parent.md)／[Windows D向け取得器](scripts/download_r115_windows.py)・[未承認の一括レビュー用テンプレート生成器](scripts/prepare_owner_scope_approval.py)。v54 207登録/160有効は維持、親依存REMORYは現物Qwen親SHAまでoffline-readyでない。所有者Dドライブ未接続、正式承認0、今回の重み取得0。


**R129｜小型無検閲原本の新規比較・v54時点で固定（2026-11-20）**：[FrostWolf LFM3-1.7B BF16（公開・非Gated）をP0原本source固定候補、PhalaのQwen3.8-27B rank3 LoRA（約13MB）を親・学習データ権利確認後P1候補とした](docs/strategy/129-v54-public-small-uncensored-vs-13mb-lora-2026-11-20.md)／[モデル固有の配布権・ベンチマーク条件・無検閲系譜の機械可読比較](catalog/decisions/2026-11-20-r129-small-public-uncensored-and-lora-source-priority.json)／[取得禁止のsource lock研究提案](catalog/proposals/2026-11-20-r129-uncensored-source-lock-pending.json)。OrcaRouter LFM3原本はGatedで、FrostWolfとは別重み。PhalaにはStanford Alpaca由来CC BY-NCの権利課題がある。**40桁revision・全source SHA・本人権利/実機ハッシュ未閉包、正式選定追加0、承認0、重量DL0。旧v52の205件に巻き戻さず、最新CURRENTを尊重。**


**現行v54・2026-11-20**：[正式ポートフォリオ207登録／160有効（SELECT53・CONDITIONAL107）](catalog/effective-portfolio-2026-11-20-v54.json) ／ [唯一の正本ポインタ](catalog/CURRENT.json)。[新しいREMORY 2B residual-memory学習済み原本の保存判断](docs/strategy/127-v54-remory-original-and-parent-delta-2026-11-20.md)、[20Publisher source＋Qwen訓練親3メタデータ差分](manifests/drafts/r127-2026-11-20-remory-20file-online250-and-parent-delta.candidate.json)。公開source原本8,023,113,280byte（実機の完全保存容量ではない）。**既存61モデル／708ファイル／409.835GBは取得台帳の報告、本人HDDの独立re-hashやoffline復元の証明ではない。承認キューは0件、新規転送なし。** [米2026-11-19規則](https://www.govinfo.gov/content/pkg/FR-2026-11-19/pdf/2026-23529.pdf)は旧AI Diffusion Ruleのモデル重み規定4E091を撤廃、一律のopen-weight所有禁止は確認されていない。Gated/親利用権や本人媒体・コードABIは独立の取得STOP。以下のv51以前を「現行」と表記した段落は履歴。


**R126｜v53 Aion 2.3B原本＋既存61取得報告に対する次期原本の確定（2026-11-20）**：[現行206登録／159有効（SELECT53・CONDITIONAL106）](catalog/effective-portfolio-2026-11-20-v53.json)／[v53・旧205不変のAion独立BF16学習済み重み追加](catalog/revisions/v53-2026-11-20.json)／[Publisher固定11ファイル・4.593GB・MIT原本SHA](manifests/drafts/v53-2026-11-20-aion-instruct-2.3b-original-bf16.candidate.json)／[Aion単独取得候補キュー](queues/proposed-v53-r126-aion-bf16-first-public-source.json)／[61件の取得報告と旧R122から47.152GBの重複重みを排除したR125差分15ソース327.549GB](queues/proposed-v52-r125-ledger61-delta-next15.json)／[R126選定・D-drive容量とライセンス・2026年BIS規制一次資料](docs/strategy/126-v53-aion-small-source-and-ledger61-acquisition-priority-2026-11-20.md)／[Windows取得器](scripts/download_r115_windows.py)・[無通信テスト](tests/test_r126_aion_single_source.py)。合計次期source16repo・332.142GB（現在のD占有の実測ではない）。Box Linux環境にて**現行正本5件・R125 17件・R126 5件・v53整合性8件＝合計35/35テストPASS、スクリプト構文検査PASS**。保有者Dドライブ再ハッシュ・モデルコード実行・新規重量DLは今回0、`queues/approved.json`は0件。Gated原本の無断取得禁止。研究sourceと実行承認を区別。

**R125｜v52最新取得報告61モデルを反映、次期15配布元の重複再転送を縮約（2026-11-20）**：[61件報告＋Gated保留1＋未報告96件の全158有効資産監査](catalog/decisions/2026-11-20-r125-all158-ledger61-reconciliation.json)／[15配布元・287files・publisher SHA118件・327.549GBの差分候補](queues/proposed-v52-r125-ledger61-delta-next15.json)／[既存重みSHAを前提にRWKV7/iLLaDA/TRELLISの付属12ファイルのみ補完、48/48テストPASS](docs/strategy/125-v52-ledger61-next15-delta-preservation-2026-11-20.md)。旧R122から約47.152GBの再転送候補を除外。実Windows Dの現物は再ハッシュ未実施、承認0、新重量DL0。**現行v52 205登録／158有効**、DaisyRoseや親版不明pi LoRAは勝手に追加取得しない。


**R123補遺｜Dドライブ現物ハッシュ監査（2026-11-20）**：[v52当時の17配布元・61取得報告とのSHA再利用台帳](catalog/decisions/2026-11-20-r123-v52-delta-aware-17-source-preservation.json)／[読取専用・無通信の現物検証器](scripts/audit_r123_owner_readonly.py)／[5件PASSのオフラインテスト](tests/test_audit_r123_owner_readonly.py)／[v53への移行を明記したR123補足](docs/strategy/123-v52-17-source-hash-reuse-and-new-rl-originals-2026-11-20.md)。過去の20ファイル・47.956GBのPublisher SHA一致は**現物D再ハッシュではない**。R123は歴史的v52の比較資料であり、**最新の正本v53・R125/R126 source計画を上書きしない**。承認・新規重量DL・モデル実行0。

**R122｜v51現行正本と整合した次期15配布元の重複排除・取得準備（2026-11-19）**：[R117/R119/R121の四つの完全重複sourceを統合し15repo・332ファイル・publisher SHA135件・374.701GBへ整理](queues/proposed-v50-r122-deduplicated-next15-sources.json)／[R122全件監査とNTFS非互換ELYZA CSVの初回除外、35/35テストPASS](docs/strategy/122-v50-deduplicated-15-source-acquisition-plan.md)／[Windows取得器のdataset repo_type・権利承認・hash・空き200GB保護](scripts/download_r115_windows.py)。重複179.484GB相当の二重要求を削除。15 sourceは**v51の204登録・157有効の内数**。v51で別途追加のDaisyRose 27Bは今回のsourceに混入させない。D実測未実施、承認0、新重量DL0。


**R119｜現行v49、保存すべき新しい原本を確定（2026-11-19）**：正式[202/155（SELECT53・CONDITIONAL102）](catalog/effective-portfolio-2026-11-19-v49.json)、v48の201資産を全件不変更で[SenseNova-Loop-9Bの独立したLoop 9B学習成果1件](catalog/revisions/v49-2026-11-19.json)を条件付き追加（公式はauto Gated／作者の公開BF16 GGUFとmmprojは非Gated）。[R119最新調査・取得実績53件VERIFIED報告・選定交換と規制一次資料](docs/strategy/119-v49-acquisition-firstwave-53-ledger-and-regulatory-review.md)／[今後6学習結果・公開配布元7ソース・258.965GBの固定ファイル](queues/proposed-v49-r119-next7-public-source-entries.json)／[SenseNova配布元SHAと不一致のPreview設定除外](manifests/drafts/r117-2026-11-19-sensenova-loop9b-public-bf16-master-and-official-gated.json)／[R119 source対応Windows取得器](scripts/download_r115_windows.py)・[無通信テスト](tests/test_r119_public_firstwave.py)。LFM3の商用利用条件、MOSS codecの外部依存、推論コード実行は別ゲート。過去の53件/579ファイル/270.836GBは取得台帳報告であり今回のDドライブ再ハッシュではない。新規実重みDL0、Gated回避0、ownerのDを未検証、明示的なsource scope承認なしに実行不可。

**R117｜取得実績を反映した次期保存8資産を確定（2026-11-19）**：[最新取得台帳の53モデル・579ファイル・270.836GBのVERIFIED報告と全154件の差分監査](catalog/decisions/2026-11-19-r117-all154-acquisition-gap-and-next-wave.json)／[未報告の6モデル＋2データセット、188ファイル・上流SHA48件・169.094GBの固定source](queues/proposed-v48-r117-next-wave-eight-source-pinned.json)／[選定順位・容量・10/10テスト・注意事項](docs/strategy/117-v48-154-acquisition-reconciliation-next-eight-originals.md)。取得報告53・Gated保留1・取得報告なし100。R116文書の22件は古い報告値。最優先は所有者Dドライブの再ハッシュとR115原本3スコープの差分確認であり、今回実重みDL0、承認キュー0。v48 201/154維持。


**R117｜2026-11-19・最新実行台帳53件の再照合と取得器の安全強化**：[154有効資産の取得報告・次の5原本・実HDD条件](docs/strategy/117-v48-ledger-aware-priority-and-acquisition-policy-2026-11-19.md)／[全154件の機械可読監査](catalog/decisions/2026-11-19-r117-v48-reported-acquisition-and-next-originals.json)。取得台帳は現在**53モデル/579ファイル/270.836GBをソースハッシュ検証済みと報告**（所有者Dのこの回答からの独立再ハッシュではない）、**OrcaRouter1件はGated HOLD**。R115 GO10件では**7件が既報告の原本scopeと一致、3件は別原本124.740GBで未完了**。その次はRaon-1 nanoとSimons-297M（23files/8.371GB）を研究優先。Windows実行器の`--execute`は**正確な使用権を審査した`--approval-file`を必須**に変更し、HF一時キャッシュ用の安全余白も増やした。追加テスト3件は作成・未実行。現行v48 201/154と`queues/approved.json`空を維持、今回の重み取得0。下記R116の22件は更新前の履歴値。

**R116｜取得履歴を照合してWindows Dドライブの次の3原本を確定（2026-11-19）**：[22件・227ファイル／162.326GBの取得報告と新原本124.740GBを分離した実行手順](docs/strategy/116-v48-r115-windows-d-unattended-acquisition-and-reconciliation.md)／[R115:16件・237ファイルの固定sourceキュー（10件GO・6件HOLD）](queues/proposed-v48-r115-master-sources-16.json)／[Windows DドライブのSHA検証・容量床・再開に対応する実行器](scripts/download_r115_windows.py)／[無通信のユニットテスト](tests/test_r115_download_manifest.py)。既存台帳で7件は同一source scopeのVERIFIED**報告**があり、物理ドライブで未発見なら再取得しない。新3件はZONOS3-Mini original+codec 15.346GB、Interpretic v2 BF16 55.586GB、RVN-F16 GGUF 53.808GB。既存モデル削除0、Gated回避0、v48の201/154不変更。**現在のDドライブをこの調査環境から独立に再ハッシュしたわけではない。**

**R115｜保存原本の形式・容量・規制リスクを統合決定（2026-11-19）**：[無検閲2系統の元checkpoint選定、2026-11-19米BISのモデル重み規制撤廃予定を一次資料で検証](docs/strategy/115-v48-regulatory-correction-and-master-selection-budget.md)／[15資産・212ファイルの原本保全優先別案](queues/proposed-v48-r115-archival-master-alternative-15.json)／[根拠と容量差・新候補v3保留](catalog/decisions/2026-11-19-r115-original-master-capacity-and-bis-policy.json)。既存容量優先212.023GBに対し原本優先286.420GB（+74.397GB）。Kitten重複ONNX除外、RVN F16と再構成Safetensorsの二重保存保留。歴史的仮想余白は条件付き-53.987GB、実4TB未測定。v48 201/154・承認0維持。


**R114｜R113の原本系譜を訂正（2026-11-19）**：[配布者一次資料・RVN F16 GGUF 53.808GBの固定SHAと正確な優先順位](docs/strategy/114-v48-uncensored-rvn-source-lineage-and-gguf-f16-pin-2026-11-19.md)／[機械可読の訂正](catalog/decisions/2026-11-19-r114-uncensored-lineage-correction.json)。**InterpreticAIはフルBF16を優先**。一方**0bserverxのSafetensorsはRVN-F16.ggufからの再構成物**であり、元の学習時BF16ではない。RVNはF16 GGUFを確認済み再構成元として優先し、GSQ-3bit・Q4・再構成Safetensorsの重複取得を保留。旧R113「2系統のSafetensorsをともに原本とする」判断は訂正済み。v48 201登録/154有効・承認0は不変更。

**R114｜無検閲27B原本の誤交換防止（2026-11-19）**：[Interpretic原本と0bserverx RVNの同一性を区別した監査](docs/strategy/114-v48-uncensored-rvn-parent-provenance-correction.md)／[機械可読停止判定](catalog/decisions/2026-11-19-r114-uncensored-provenance-stop.json)。0bserverx RVN-Q4と別Safetensors 13 shardの厳密な変換元同一性は未立証。RVNを自動削除・交換しない。v48 201/154、承認0。


**R113｜無検閲27B原本の取得優先見直し（2026-11-19）**：[2系統のFP16系Safetensors原本・109.397GBの公開元固定ファイル](manifests/drafts/r113-v48-two-uncensored-original-fp16-parents.candidate.json)／[原本優先とGGUF重複保留の根拠](docs/strategy/113-v48-uncensored-original-parent-replacement-review-2026-11-19.md)。InterpreticAIと0bserverxの元の学習済み原本を確認したため、既存GGUFだけを保全マスターとする方針を修正。既存v48 **201登録・154有効は不変更**。Dドライブ実空き・本人の権利・依存/復元・ローカルSHA未確認、取得承認0。

**R113｜現行v48の15原本を一つの取得候補表に統合（2026-11-19）**：[15モデル・187選択ファイル・publisher SHA74件の単一未承認sourceキュー](queues/proposed-v48-r113-source-pinned-15.json)／[A11・B1・C2・D1の選定、重複量子化除外と容量照合](docs/strategy/113-v48-unified-15-source-selection.md)。v47旧14原本を変更せずtiny-vocaのFP32原本14ファイルだけ統合。合計212,023,095,122byteはv48選定の内数。承認0・実モデルDL0。


**現行v48・R112（2026-11-18）**：[201登録／154有効、SELECT53・CONDITIONAL101](catalog/effective-portfolio-2026-11-18-v48.json)。独立学習済み極小英語TTS [tiny-voca](https://huggingface.co/n4ze3m/tiny-voca)（4,537,291コアパラメータ）をR2/CONDITIONALで正式選定。[固定publisher原本14ファイル・23,626,858bytes・2 LFS SHAの候補](manifests/drafts/v48-2026-11-18-tiny-voca-immutable-source.candidate.json)／[新たな採否と不利益・安全条件](docs/strategy/112-v48-tiny-voca-source-closure-and-portability.md)／[154件取得停止ゲート](catalog/readiness/v48-2026-11-18-r112-all154-gates.json)／[条件付きアクセス101件](catalog/access/2026-11-18-v48-conditional-hub-gates.json)／[研究キュー154](queues/proposed-v48-2026-11-18.json)／[依存準備154](catalog/preparation/2026-11-18-insurance-bundles-v48.json)。同モデルのGGUF四形式・ONNX変換版は重複別資産として追加せず、FP32原本と辞書のみ保存候補に固定。**20 Gated、学習済み総数不明の有効9、本人の使用権・4TB HDD実容量・コード/ABI/G2P総数・ローカルSHA/完全オフライン復元は未確認。承認・重み取得0。** 旧R111以前は履歴。

**R112｜14原本の取得前チェックを実測検証（2026-11-18）**：[v47の14モデル173ファイル・上流SHA72件、11件のテスト全PASS](docs/strategy/112-v47-source-preflight-results.md)／[読取専用の容量・既存ファイルSHA監査器](scripts/verify_v47_download_preflight.py)。接続Linux空き約29.27GBは最低空き200GBに不足、4TB保存先は未確認。新規選定0、実モデルDL0、承認0。


**R111｜v47・保存原本の取得準備順位を再確定（2026-11-18）**：[研究判断と14モデル全件表](docs/strategy/111-v47-preservation-tranche-tiny-voca-and-licensing-review.md)／[173選択ファイル・publisher SHA72件の機械可読監査](catalog/decisions/2026-11-18-r111-preservation-tranche-and-swap-audit.json)。既存14原本を**先行10件47.031GB／依存1件0.671GB／大型品質差保留2件108.711GB／Gated許諾先行1件55.586GB**へ分け、公開者の新規4.5M学習済み極小TTS tiny-vocaは追加調査とした。v47 **200登録・153有効は不変更**、本人権利・実4TB HDD・完全offline依存・取得承認は未解決、モデル本体取得0。以下R110以前は履歴。

**現行v47・R110（2026-11-18）**：[200登録／153有効、SELECT53・CONDITIONAL100](catalog/effective-portfolio-2026-11-18-v47.json)に更新。独立した事前学習[ARLoop 1.2B](https://huggingface.co/osunlp/ARLoop-1.2B)と、日本語を含む16言語・118声の[Kitten TTS 2 Mini](https://huggingface.co/KittenML/kitten-tts-2-mini)を研究CONDITIONAL追加。[判断根拠と誤記訂正](docs/strategy/110-v47-arloop-kitten-original-selection-and-rvn-correction-2026-11-18.md)／[Publisher固定source42ファイル・5,316,015,835byte・22 LFS SHA](manifests/drafts/v46-2026-11-18-r110-arloop-kitten-fixed-source.candidate.json)／[153件取得前ゲート](catalog/readiness/v47-2026-11-18-r110-all153-gates.json)／[条件付きアクセス100件](catalog/access/2026-11-18-v47-conditional-hub-gates.json)／[提案キュー153](queues/proposed-v47-2026-11-18.json)／[固定出版社原本14件のsource-only queue](queues/proposed-v47-r110-source-pinned-14.json)を統合。旧v46のRVN`chat_template.jinja`を「存在しない」とした説明を訂正。**20 Gated、9件の学習済み総数不明、本人の合法取得・4TB HDD・全依存/ローカルSHA/復元未検証、承認/重量DL0**。以下旧R109以前は履歴。

**R109｜取得実行への移行・実測停止要因の確定（2026-11-18）**：[v46固定12モデル131ファイル・50 publisher SHA-256参照を照合、9/9テストPASS](docs/strategy/109-v46-twelve-source-download-preflight-tested.md)／[実HDD・SHA検証用の読取専用Python](scripts/verify_v46_download_preflight.py)。接続Linuxは約50.88GB容量／約29.52GB空きで200GB最低空き条件FAIL、4TB媒体は未接続。v46 198/151維持、approved0、モデル取得0。


**R108｜全体最適化（2026-11-18）**：[v46全198資産・151有効を対象に取得・交換・重複容量を統合評価](docs/strategy/108-v46-global-portfolio-optimization.md)／[151件の全件機械可読監査](catalog/decisions/2026-11-18-r108-global-portfolio-optimization.json)。旧R107初回8件は部分集合であり全体の採用判断ではない。12件のsource固定、139件は同監査で新規固定なし。実HDD・本人権利・最終SHA/復元未完了、取得承認0。


**R107｜2026-11-18・ダウンロードすべき原本の一次選定確定**：[v45有効151件すべての保存順位・取得停止と、14資産の具体的ファイル選択](docs/strategy/107-v45-download-selection-originals-uncensored-specialists-2026-11-18.md)、[151件機械可読判定](catalog/decisions/2026-11-18-r107-v45-final-source-selection-and-download-gates.json)、[無検閲27B別学習2系統＋Galvanize＋非商用画像LoRAの単一source候補](manifests/drafts/v45-2026-11-18-r107-uncensored-and-small-specialist-source.candidate.json)。原本候補14モデルのpublisher file bytes合計は**54,200,027,212byte（論理source、実増分でない）**。0bserverx RVNは配布全repo約1.645TBでなく最新版`RVN-Q4_K_M-multilingual.gguf`+任意vision projectorの選択候補17.1767GBに限定。Interpretic政治回答編集v2は別学習成果、OrcaRouter27Bは**Gated本人権限確認P0**、小型knoveleng9Bはperplexity悪化につきHOLD。**本人の権利／実HDD・ABI／local SHA／復元未検証、approved0・重量DL0。** Exaの利用枠402で追加外部検索は未完了。v45の198登録・151有効は変更せず、以下は既存調査記録。

**R107｜先に保存すべき8資産を選定（2026-11-18、未承認）**：[無検閲2系統・小型/専門6系統、候補選択ファイル計48,397,620,081byte](docs/strategy/107-v45-eight-download-targets-and-hold-decisions.md)／[選定・交換保留の非実行JSON](catalog/decisions/2026-11-18-r107-download-selection.json)。8件はいずれも既存v45の内数。完全復元に必要なLICENSE/本人許諾/実HDD/SHAは未完了、取得承認0。


**R106｜Hugging Face新モデル・規制実態の再監査（2026年11月18日、v45選定変更なし）**：[ARLoop-1.2Bを優先、Kitten Miniを次点、制限付きUnderdog/Bielik・高容量SOVは保留](docs/strategy/106-v45-hf-november-originals-and-policy.md)／[8候補の一次根拠と未解決事項](catalog/research/2026-11-18-r106-hf-originals-license-and-policy.json)。中国2026年第48号公告は意見募集段階の改訂案と既に規定された臨時の輸出前登録を区別。モデル新規正式採用0・重み取得承認0・実HDD/権限/全シャード未確認。


**現行v45／追加監査R106（2026-11-18）**：正本は[198登録／151有効](catalog/effective-portfolio-2026-11-18-v45.json)を保持。[v45の候補・依存ポインタ修復、Pruna／Drama／Maya／Whissle4原本の独立停止理由](docs/strategy/106-v45-unknown-source-and-canonical-pointer-repair.md)。[公式HF固定原本調査](catalog/research/2026-11-18-r106-four-unknown-model-static-scope.json)、[有効151件取得前停止ゲート](catalog/readiness/v45-2026-11-18-r106-all151-gates.json)。4TB計画／最低空き200GB、Gated20件／総パラメータ未確定9件は維持、取得承認0。以下旧R105等は履歴。


**現行v45・2026年11月18日**：[198登録／151有効・SELECT53＋CONDITIONAL98](catalog/effective-portfolio-2026-11-18-v45.json)。[Raon-1 nano／Simons-297Mの学習済み原本2件を研究段階CONDITIONAL追加](docs/strategy/105-v45-raon-simons-original-preservation-2026-11-18.md)。Hugging Face固定publisher原本[23候補ファイル8,371,078,617byte・6 SHA](manifests/drafts/v45-2026-11-18-raon-simons-original.candidate.json)、[全151件取得前STOP](catalog/readiness/v45-2026-11-18-r105-all151-gates.json)、[98件Gated・公開元状態](catalog/access/2026-11-18-v45-conditional-hub-gates.json)、[非実行候補151](queues/proposed-v45-2026-11-18.json)、[依存準備151](catalog/preparation/2026-11-18-insurance-bundles-v45.json)を同一正本に統合。Gated20・完全総数未確定9・本人取得承認0・実重みDL0。4TB/200GB空きの**実機測定は未完了**で仮想余白27.41GBを取得可能と混同しない。以下のv44以前は履歴。

**R106・v45第1保全トランシェ／2026-11-18**：[10既存学習済み原本の優先順位・権利・規制監査](docs/strategy/106-v45-first10-source-checksum-and-regulatory-readiness-2026-11-18.md)、[Hugging Face固定10repo・107原本候補パス・18,016,810,996byte・同一ハッシュ6群のsource台帳](manifests/drafts/v45-2026-11-18-r106-first10-publisher-source.candidate.json)、[機械可読重複/優先調査台帳](catalog/research/2026-11-18-r106-small-first10-source-and-dedup-audit.json)を追加。10repoは現在非Gated表示だが本人の利用権利や重み取得許可ではない。GatedのNVIDIA Ising Decoder 2件は正規の個別権限確認を先行。*v45の選定件数・全151取得停止・承認0は不変*。キャッシュ／HDD／最終bundleが未測定なので18.02GBを新たに仮想余白から二重控除しない。

**旧v44・2026年11月18日整合性修復（履歴）:** [196登録／149有効（SELECT53＋CONDITIONAL96）](catalog/effective-portfolio-2026-11-15-v44.json)、[v44正本ポインタ修正とSOV新ASR不採用理由](docs/strategy/102-v44-canonical-ledger-repair-sov-asr-hold-2026-11-18.md)。[研究キュー149](queues/proposed-v44-2026-11-18.json)／[依存準備149](catalog/preparation/2026-11-18-insurance-bundles-v44.json)／[アクセス条件96](catalog/access/2026-11-18-v44-conditional-hub-gates.json)の参照先を同一v44に修復。IFM/PAN2は既存CONDITIONALを維持、新規SOV-Transcribe-1 53.316GB・別学習DFlashは既存ASRへの増分品質/容量と権利の未確定から研究HOLD、正式追加なし。物理保存／権限／コード実行／承認0。以下のv43以前の説明は履歴。


**旧v43（2026-11-15、履歴）**：[195登録／148有効の正本](catalog/effective-portfolio-2026-11-15-v43.json)。[GR00T N1.6固定原本LICENSE §3.3の非商用研究・評価制限を正式台帳へ訂正](docs/strategy/100-gr00t-n16-n17-license-and-replacement-audit-2026-11-15.md)（[v43差分](catalog/revisions/v43-2026-11-15.json)）。N1.7はCosmos-Reason2系の別学習済みVLAだが、修正版LICENSE・NOTICEの同一commit、Gatedな外部依存、実機比較が未確定につき研究HOLDであり、削除・重み取得はしない。正規の取得許諾、実HDD、ローカルSHA・完全オフライン復元と**承認済みDL0件**は変更なし。


**R98・v42独立生成アーキテクチャ候補比較（2026-11-15）**：[DiffusionGemma 26Bのブロック拡散原本P1／Arete 27B・Ripple 65Bを容量・重複でP2保留](docs/strategy/98-v42-discrete-diffusion-and-november-originals.md)／[3候補一次情報＋DiffusionGemma固定22ファイル候補JSON](catalog/proposals/2026-11-15-r98-diffusiongemma-arete-ripple-original-selection.json)。DiffusionGemma公式BF16は約51.7GB、11 shard・固定repo commit・publisher SHA取得1件で残り未固定、本人HDD・実行ABI・権利未認可。**Ripple NVFP4のHub表示39.6Bは原本65Bの真の学習済み総数ではない**ため量子化モデルの全総数判定を必ずsource modelで検証。正式v42の195/148、取得承認0、重量DL0は変更なし。

**旧v42・2026年11月15日**：[195登録／148有効](catalog/effective-portfolio-2026-11-15-v42.json)（SELECT53＋CONDITIONAL95）。[R94 LTX2.5のGated親・ライセンス必須依存、中国の現行輸出前登録と草案の区別](docs/strategy/94-v42-ltx-parent-gates-interim-export-policy.md)を3既存モデルの取得前ゲートへ反映。新規資産・選定変化0。[148件停止](catalog/readiness/v42-2026-11-15-r94-all148-gates.json)。本人HDD/権限/local SHA/復元・取得承認0。以下過去版。


**R96／Hugging Face実配布再監査（2026年11月15日）**：既存v41の[20件Gated全数＋総数未確認9件＋SELECT対照10件＝重複除去38件](docs/strategy/96-v41-huggingface-live-gates-and-regulation.md)をHubモデル／データセット種別に従って再照会。**Gated 20/20一致・ライセンスタグ直接矛盾0件**。個別の本人許諾・実ファイル取得・リポジトリ固定SHA・完全依存・ローカル復元は未検証。[観測JSON](catalog/access/2026-11-15-r96-v41-live-hf38-sample.json)／[静的回帰テスト](tests/test_r96_v41_hf_access_snapshot.py)。**モデル入替0・取得承認0**。


**R93・v41全148資産のHugging Face現行照合（2026-11-15）**：[配布元ライブメタデータ148/148・Gated20・原著者のライセンス原文と採否判断](docs/strategy/93-v41-hf-148-live-metadata-and-rights-decisions-2026-11-15.md)／[機械可読148行・ライセンス一次裁定4件](catalog/research/2026-11-15-r93-v41-hf148-live-repo-metadata.json)。旧Gated20と現在Gated20は一致、3件のタグ表記差異と1件のLICENSE表示欠損を確認。**NVIDIA GR00T-N1.6-3Bの個別LICENSE §3.3は非商用研究・評価のみ**でありOpenMDW採用発表はこれを遡及変更しない。総数不明9、本人の取得承認0、原本・権利・実HDD・復元未完了、v41選定変更なし。

**現行v41・2026年11月15日**：[195登録／148有効](catalog/effective-portfolio-2026-11-15-v41.json)、[原本・権利2件の訂正](docs/strategy/92-v41-source-and-license-corrections.md)。Qwen LoRAのstep1500一原本とPrunaの地理的ライセンス・依存未閉包を確定。新規採用0、承認/取得0。[全148件停止ゲート](catalog/readiness/v41-2026-11-15-r92-all148-gates.json)。以下は履歴。


**R91・2026年11月15日／現行v40の実行可能性監査**：[全148有効資産の規制事実・選定維持/交換保留判断](docs/strategy/91-v40-148-regulation-evidence-and-first-gates-2026-11-15.md)と[全148件の停止要因・優先調査台帳](catalog/research/2026-11-15-v40-148-regulatory-source-triage.json)。米国2026年6月のFable/Mythos一時停止は**7月1日に復旧済み**であり、一律オープンウェイト禁止ではない。歴史的Gated20、モデル総数未確定9、全148資産で本人権利・SHA・実HDD／offline復元の取得前確認は未完了。**本体取得・承認0、新規追加0、v40正本変更なし**。

**R91・v40整合性と実容量の訂正（2026年11月15日）**：[全148有効ID・95件の条件付きアクセス台帳と容量の正本整合](docs/strategy/91-v40-deep-research-factual-correction-and-budget.md)を再検査し、[R91一次証拠](catalog/research/2026-11-15-r91-v40-budget-and-publisher-evidence-correction.json)を追加。旧R88のGroundingPI公開状態に矛盾があるため、現行publisher固定記録の`gated:false`と本人権限未確認を区別。v40暫定計画枠では4TB・200GB空き床後の**仮想余白129.41GB**だが、実HDD・全依存・一時stage未計測。取得承認・重量DL0、新規モデル採否変更0。最新`catalog/readiness/CURRENT.json`と`catalog/estimates/CURRENT.json`をv40へ統一。

**R91｜v40の規制一次資料と148件の非実行監査（2026-11-15）**：[調査報告](docs/strategy/91-v40-regulation-primary-source-and-148-blocker-audit.md)／[全件JSON](catalog/research/2026-11-15-r91-v40-148-policy-and-insurance-triage.json)／[回帰テスト](tests/test_r91_v40_policy_provenance.py)。初回停止要因は不変source118・Gated本人権限19・学習済み総数9・本人HDD2。旧GroundingPI研究のGated誤記を訂正。EU/中国/米国の政策事実と将来仮説を分離し、150B超の**現行量子化例外条件**を維持。**選定v40の195/148件は変更せず、ダウンロード承認0件**。


**旧v40・2026年11月15日（履歴）**：[195登録（169モデル＋26データ）／有効148件](catalog/effective-portfolio-2026-11-15-v40.json)。[独立学習済みGroundingPI原本1件をCONDITIONAL追加、Thinker-WM研究HOLD](docs/strategy/90-v40-groundingpi-original-decision.md)。[候補148件](queues/proposed-v40-2026-11-15.json)／[取得前停止148件](catalog/readiness/v40-2026-11-15-r90-all148-gates.json)。最終選定byte、権利本人確認、全依存、物理HDD実測、実重みSHA、復元は未完了で**取得承認・本体DL0**。以下v39以前は履歴。


**R90／v39原本保全の前進（2026-11-15）**：[Xiaomi UNIS-4B＋必須VisionTokenizerの固定18ファイル非実行allowlist](docs/strategy/90-v39-unis4b-source-allowlist-runtime-gates.md)を作成。[candidate manifest](manifests/drafts/v39-unis4b-and-vq-source.candidate.json)で2repo・11,991,440,188byteのpublisher参照sourceを固定し、[静的整合チェック](scripts/verify_v39_unis_source_draft.py)と[負例テスト](tests/test_verify_v39_unis_source_draft.py)を追加。作者VQロード経路にはtorch.loadとtrust_remote_code=Trueがあり、**保存ファイル固定≠実行安全・ライセンス適合・所有者HDD実測**。ダウンロード・取得承認0件。


**R90・v39の保存余白と権限監査（2026年11月15日）**：[全147有効資産の優先調査・モデル採否・容量台帳](catalog/research/2026-11-15-r90-v39-147-access-and-capacity-triage.json)。CONDITIONAL94件でGated20、SELECT53件は専用アクセス台帳で未確認。新たにXiaomi U0＋BAAI Emu3.5 VQ 18原本ファイル約11.99GBの公開元参照を追加。4TB上限と200GB空き床の**仮説的な予約余白約143.41GB**。完全依存・キャッシュ・実HDDは未測定。追加取得承認0。

**旧v39・2026年11月15日（履歴）：** [194資産（168モデル・26データ）／有効147件](catalog/effective-portfolio-2026-11-15-v39.json)、[Xiaomi UNIS-4B原本＋学習済みVisionTokenizerの独立保存理由](docs/strategy/89-v39-xiaomi-unis-original-and-safety.md)、[固定2repo・18ファイルの一次SHA/byte台帳](catalog/research/2026-11-15-r89-xiaomi-u0-4b-immutable-selected-source.json)、[有効147件の取得前ゲート](catalog/readiness/v39-2026-11-15-r89-all147-gates.json)。v38以前の193件採否は維持。形式違いVQ ckptや34B/38Bを多重保存せず、完全なライセンス・実機・コード安全確認は未完了。**ダウンロード／実行／取得承認0**。


**R88（2026年11月15日）・v38の内容監査を更新**：[全146有効資産の規制・アクセス・容量再判定](docs/strategy/88-v38-146-model-access-decision-and-capacity-2026-11-15.md)／[機械可読146件](catalog/research/2026-11-15-r88-v38-146-access-risk-and-capacity-triage.json)／[CONDITIONAL93件の本人アクセス確認台帳（Gated20件）](catalog/access/2026-11-15-v38-conditional-hub-gates.json)。旧v37の91件アクセス参照を修正し、選定変更なし。Underdog Saluki／Nemotron-Parse／超150B GLMの新規追加は根拠不足で不採用。v38を含む4TB仮説予約余白は**約159.41GB**だが実HDD・全runtime・staging未測定、重み取得/承認0。以下のv38モデル選定は維持。

**現行v38・2026年11月15日**：正式正本 [193資産（167モデル・26データ）／有効146件](catalog/effective-portfolio-2026-11-15-v38.json)、[v38のHaru全二重音声＋Runway Praxis DROID Gatedロボット動画行動の独立学習原本追加](docs/strategy/86-v38-risk-aware-original-model-selection-2026-11-15.md)、[43原本・外部テキストencoderファイルを固定](manifests/drafts/v38-haru-praxis-original-selected-source.candidate.json)、[有効146件の取得前ゲート](catalog/readiness/v38-2026-11-15-r86-all146-selection-gates.json)。同族Base／YAM／NVFP4の重複採用なし。既存Wan2.2 VAEは配布元SHA一致で重複source計上せず。**Gated20件、総数未確定9件、重量取得・実HDD検証・承認0件**。以下v37以前の記述は履歴。

**R86・現行v37の保存目的監査（2026-11-15）**：[全144有効資産を実Gated状態・権利・構成未確定により再優先付け](docs/strategy/86-v37-regulation-access-first-144-and-budget.md)（[144件機械可読台帳](catalog/research/2026-11-15-r86-v37-144-access-regulation-first-triage.json)）。Gated19件、過去privateフラグ不整合1件、最終原本revision/byte未確定142件を優先。NVIDIA Kumo-Relationalの分類/回帰2重みは[固定コードから合計6,188万以下の保守上限を検証](docs/strategy/84-kumo-relational-published-upper-bound-and-retention.md)したが**正本の全tensor確定ゲートは未解除**。4TB・実空き200GB基準で新規計画枠を足した仮想余白は約239.4GB（**物理実測ではない**）。新規採用/削除0・取得承認0。

**v37・11月15日（新規追加なし）**：[Kumo Tabular Largeを配布元40桁revision・6ファイル・正確なSHA/byteで固定し、Small/Medium4ファイル約720MBを選択から除外](docs/strategy/85-v37-original-weight-source-lock-and-regulation-facts.md)。[正本191件／有効144](catalog/effective-portfolio-2026-11-15-v37.json)、取得承認0。Perplexity公開元Hub APIのprivate/gated=falseを旧内部manifestと分離。EU/米国/中国/日本の実際の規制と将来予測を区別。[証拠JSON](catalog/research/2026-11-15-r85-v37-kumo-tabular-source-and-policy-facts.json)。


**旧版v36（2026-11-15）**：[191資産・有効144件](catalog/effective-portfolio-2026-11-15-v36.json)。[Ising ColorCode／SurfaceCodeという異なる量子誤り訂正の学習済み原本2件](docs/strategy/83-v36-original-ising-qec-source-selection-2026-11-15.md)をCONDITIONAL研究追加、[非実行144件キュー](queues/proposed-v36-2026-11-15.json)。v35 Muse/Glimmer原本＋別学習済みDFlash、v34 Kumo-Tabular/Anomaly、v33 Granite LLMON／PPLX Decider／Kumo-Relationalは保持。新規Ising2件はGated、実モデル本文への匿名アクセス不可、本人権限未検証。**重みDL・取得承認・オフライン復元0件**。以下は歴史的な版情報。

**旧v35（2026年11月15日）**：公式config・safetensors索引・SHA・利用規約を調査し、[Muse Glimmer原本と別学習5層DFlashの2成果をCONDITIONAL追加](docs/strategy/82-v35-muse-original-and-dflash-formal-selection-2026-11-15.md)。[全189資産（モデル163・データ26）](catalog/effective-portfolio-2026-11-15-v35.json)／[有効142件キュー](queues/proposed-v35-2026-11-15.json)／[全142件の取得前ゲート](catalog/readiness/v35-2026-11-15-r82-all142-gates.json)。同じ重みのGGUF複製は不採用。**重みダウンロード0、実機検証0、承認0**。4TBと200GB空きの実物理適合は未確定。

**旧版v34（2026年11月15日）** [Kumo-Tabular／Kumo-Anomalyを別学習済み原本として2件CONDITIONAL追加](docs/strategy/79-v34-kumo-trained-state-selection-2026-11-15.md)。[正本187件／有効140件](catalog/effective-portfolio-2026-11-15-v34.json)／[非実行140件キュー](queues/proposed-v34-2026-11-15.json)。既存v33の185件は変更せず、Kumo-Relationalは重複登録しない。**重みDL0・承認0**。


**旧版v33（11月15日・正式選定）**：[185資産（モデル159・データ26）、有効138件・新規3専門モデル](catalog/effective-portfolio-2026-11-15-v33.json)／[選定の重み・能力比較](docs/strategy/77-v33-weight-content-selection-and-alternatives-2026-11-15.md)／[新3モデルの固定44ファイル・SHA・配布元フラグの矛盾](docs/strategy/79-v33-three-model-original-files-and-readiness-2026-11-15.md)／[全138件の保存準備台帳](catalog/readiness/v33-2026-11-15-r79-all138-selection-gates.json)。IBM LLMON3B、Perplexity Decider Flash、NVIDIA Kumoの独立学習成果だけ追加。大型同族や通常量子化の二重採用なし。**重み取得・実機復元・承認0件**。以下v32以下の件数と容量は履歴。

**R76 Qwen固定原本照合（11月15日）**：[Qwen-Image-2.1の公式API 28ファイルと選択27ファイルをGit blob SHA/byteで照合](docs/strategy/76-qwen-image-2.1-fixed-source-scope-and-rights-2026-11-15.md)（[一次証拠JSON](catalog/research/2026-11-15-r76-qwen-image-2.1-fixed-source-overfetch-resolution.json)）。R75未説明の3,333,149 byteは**除外済みWeChat QR画像3,332,800 byte＋過去集計差349 byte**と分離。Qwen Research Licenseは研究・評価に限定、商用別契約。**実HDD・全依存・取得承認未完了**。

**R75 allowlist検証（11月15日）**：[全66配布元・1,425ファイルのSHA種別/固定revision/容量/権限フラグをR73と機械照合](docs/strategy/75-v32-overfetch-allowlist-verification-2026-11-15.md)（[読取専用検証スクリプト](scripts/verify_r74_overfetch_allowlists.py)／[回帰テスト](tests/test_verify_r74_overfetch_allowlists.py)）。メタデータ整合性はPASS、Qwen Image 2.1の観測差3,333,149byteはファイル数で説明できず再調査。**実HDD・本人権限・復元・取得承認は未完了**。

**R74保存容量安全策（11月15日）**：v27原本全59,938ファイルを再検査し、[全135資産の公開元revision・SHAカバレッジ（R73）](docs/strategy/73-v32-135-publisher-file-identity-audit.md)を確定。Gated17資産・762ペイロードファイル・約785GBは配布元SHA未確定。さらに[66配布元・1,425ファイルの完全選択allowlist（R74）](manifests/drafts/r74-66-source-overfetch-allowlists.candidate.json)を作り、不要なrepo全量取得につながる観測差分約2.986TBを分離（[判断と容量比較](docs/strategy/74-v32-66-overfetch-prevention-2026-11-15.md)）。**研究・非実行であり、権利/依存/実機/取得承認は未完了**。

**R69固定runtime監査（11月15日）**：[IBM TTM R3の公式モデルSHA一致・公式granite-tsfmコードcommit・Python/PyTorch依存の具体的な範囲・不足しているimport経路](docs/strategy/69-ibm-ttm-r3-offline-runtime-evidence.md)／[機械可読証拠](catalog/research/2026-11-15-r69-ibm-ttm-r3-publisher-runtime-pin.json)。R68で有効135件の先頭調査ゲートを一意に整理（[監査結果](docs/strategy/68-v32-135-next-gate-triage-2026-11-15.md)／[全件JSON](catalog/readiness/v32-2026-11-15-r68-135-actionable-triage.json)）。**保存・実行・承認は未実施**。

**R64完成準備（11月15日）**：[全135件の取得ゲート台帳](catalog/readiness/v32-2026-11-15-r64-all-active.json)／[8資産91ファイルの取得前マニフェスト](manifests/drafts/r64-eight-source-scopes.candidate.json)／[実HDD読み取り専用監査手順](docs/strategy/65-v32-owner-offline-preflight.md)。保存完了を示すものではなく、承認済みダウンロード0件。

将来もAIをローカルで利用・比較・解析・追加学習できるよう、モデル、データ、実行環境を選び、保存するためのポートフォリオです。

**目的は、リポジトリをHDDに配置し、エージェントが承認済みの取得指示に従って保存・検証できる状態を作ることです。** 人気ランキングでも、重みをGitHubへ再配布する場所でもありません。

**運用の正本は `main` の `catalog/CURRENT.json`。新たな調査ブランチは作らずmain一本で更新します。**

**R61（11月14日）**：[Pruna P-H3高精度原本44ファイルとComfy圧縮カーブ形式・正確な容量比較](docs/strategy/61-pruna-original-vs-curve-and-precise-capacity.md)。原本の公開ソース部分 99,840,428,064 byte、完全同一SHAのmetadata重複を除いた固有部分 99,828,998,036 byte。ComfyのBF16/INT8/W4A8は別学習モデルと数えず、権利・実機・runtimeは未検証。取得承認0。


**R60（11月14日）**：[Pruna P-H3／MiniMax H3 Image原本のLICENSE比較・SHA重複・容量監査](docs/strategy/60-pruna-minimax-h3-licensing-and-format-audit.md)。Pruna15重み約99.8GB、MiniMax Image一形式約135.3GB。MiniMax H3動画とImageでText Encoder14ファイル約66.7GBを共有するが、両者は現行v32選定外。Pruna条件付き維持、原本HOLD、取得承認0。


**R57固定ファイル監査（11月14日）**：[3専門モデルの正確なソース部分23ファイル・6,191,586,316バイト](docs/strategy/57-v32-source-identity-and-packaging-audit.md)／[機械可読の公開元SHA・容量](catalog/research/2026-11-14-r57-v32-frozen-source-scopes.json)／[非実行の取得前候補](manifests/drafts/r57-v32-three-source-scopes.candidate.json)。外部依存・権利・実機容量は未確定、取得承認0。

**現行の正本**：[v32／182資産（モデル156・データ26）](catalog/effective-portfolio-2026-11-14-v32.json)。SELECT53・CONDITIONAL82・HOLD28・DEFERRED13・EXCLUDED6、[有効135件の取得前キュー](queues/proposed-v32-2026-11-14.json)と[同135件の依存準備](catalog/preparation/2026-11-14-insurance-bundles-v32.json)が対応。[今回のDSpine/Nemotron/RFD4選定](docs/strategy/56-v32-small-specialist-selection-2026-11-14.md)。**すべて未承認で、本体DLは未実施。**

**歴史資料v31の選定構成**：[v31の179資産](catalog/effective-portfolio-2026-11-13-v31.json)（SELECT53・CONDITIONAL79・HOLD28・DEFERRED13・EXCLUDED6）／[132件の承認前キュー](queues/proposed-v31-2026-11-13.json)／[132件の依存準備](catalog/preparation/2026-11-13-insurance-bundles-v31.json)。[Gated監査](catalog/access/2026-11-13-v31-conditional-hub-gates.json)は条件付き79件のみ対象。正式取得承認は0件。**


## 旧版v31（2026-11-13・履歴）：楽曲生成能力の空白を補うACE-Step 1.5 XL Turbo

[CURRENT](catalog/CURRENT.json)は**179資産／有効132件**。現行178件にMERT音楽解析はあるがopen music generatorが欠けていたため、[ACE-Step/acestep-v15-xl-turbo](https://huggingface.co/ACE-Step/acestep-v15-xl-turbo)を独立8-step蒸留DiTとして**CONDITIONAL研究1件**追加。HF F32原本約20GBと音楽LM1.7B/Qwen Embedding/VAEの外部学習済み依存を分離。XL Baseは全タスク機能の別学習状態だが過剰収集回避のためHOLD。提供リンクのACE Music v1はサービス提供中、重み公開は確認できず、ACE Music公式は**v1 Flashの2026年末公開計画**だけを明記。購入/Cloud利用/取得承認を自動開始しない。4TB・200GB実空き床、未知20・150B超例外2、承認0は維持。[R53選定根拠](docs/strategy/53-ace-music-promise-and-ace-step-gap-v31.md)。以下v30以前は履歴。

## 旧版v30（2026-11-12）：Alpamayo 2 Edgeの独立運転VLA原本を条件付き追加

[CURRENT](catalog/CURRENT.json)は**178資産／有効131件**。新規条件付き研究`nvidia/Alpamayo2-Edge`は2,651,163,378総学習済みパラメータ、公開BF16二シャードの計約5.302GBを含む12ファイルの別後学習成果。既存Cosmos Sim-Autoの動画・LiDARシミュレーションでは生成できない64姿勢の運転軌道とChain-of-Causation説明を出す。原重み・ライセンス全文・固定runtimeコードが公開され、重み2シャードの旧/新revision SHA一致を監査。日本国内を含む用途での権利・別Gatedデータ、実機のLinux/H100以外での性能・自動運転安全性は未確認。モデル本体取得/実行・承認0、177旧資産・除外6・4TBと空き200GBを維持。[R50と採否](docs/strategy/50-alpamayo-edge-distinct-driving-policy.md)。以下v29以前は履歴。

## 旧版v29（2026-11-12）：ZONOS3-MiniとLingBot-Touch-Tinyの独立能力2件

[CURRENT](catalog/CURRENT.json)は**177資産／有効130件**（旧175件維持、研究用CONDITIONAL2件追加）。Zyphra ZONOS3-Miniの公開標準TTS・ZAC-1音声Codecと、Robbyant LingBot-Touch-Tinyの磁気／圧抵抗／視触覚JEPAの原本。ZONOS3公開repoには別形式が多いためPyTorch原本一構成に絞り、非公開の音声編集LoRAを取得対象としない。LingBot Smallは実ロボット評価根拠が不足して別HOLD。Alpamayo2 Edge／Praxis DROID／Simons297M／PAN2は研究HOLD。4TB・200GB物理空き・150B以上同等RAM実測・総数不明20モデルの取得STOP・承認0を維持。[原論文・取得ゲート](docs/strategy/47-nov12-distinct-modality-selection.md)。以下はv28以前の履歴。

## 旧版v28（2026-11-12）：小型独立学習BotPsyとIBM TTM R3

[CURRENT](catalog/CURRENT.json)は**175資産／有効128件**。新たに`qvac/BotPsy-0.8B`と`ibm-granite/granite-timeseries-ttm-r3`を独立学習成果としてCONDITIONAL研究採用。従来173件、6件EXCLUDED、HOLD28、4TB上限、200GB最低空き、150B超の同条件RAM例外とゼロ取得承認は維持。以前のv28-r1大型3モデル提案は未採用の研究候補。[評価と停止条件](docs/strategy/46-botpsy-ttm-v28-selection.md)。以下は履歴。

## 旧版v27：Kakao Kanana非生成型判断モデルとMOSS必須音声Codec

[CURRENT](catalog/CURRENT.json)は173資産・有効126件。Kanana 3.665Bの型付き確率判断（choice/noul/score）をBF16原本一式として条件付き研究選定。Kanana Open LicenseのNOTICE/利用条件・別途商用API/SI/端末組込権利が未確認で取得承認不可。MOSS-TTS v1.5の外部必須v1音声Codecを容量に計上、v2は混同しない。Ricursive Ripple 65Bの事前学習原本・後学習版は研究HOLD。4TB上限・最低空き200GB・150B以上量子化同等RAM・承認0を維持。[評価](docs/strategy/37-kanana-moss-archive-v27.md)・[容量](catalog/capacity/2026-11-07/v27/capacity-summary.json)。以下は履歴。

## 旧版v26：Cosmos Sim-AutoとPhononの独立学習成果3件

[CURRENT](catalog/CURRENT.json)は172資産・有効125件。車載WSM+LiDARのCosmos3 Nano Sim-Autoと音声Phononの英語31M・多言語40M原本を条件付き選定。40Mは現在Gated＋CC BY-NC4.0なので本人権限確認まで研究専用で取得不可。Phononの話者コーデック自体は未公開であり、既存の潜在話者のみ記録。BaIDU ERNIE5.5 Flash Base 280Bは総150B超の同等RAM未実測で研究HOLD。v25の旧169資産不変、外部依存に声の潜在とCosmos共通VAEを記録。4TB・200GB空き・同等RAM・取得承認0を維持。[詳細](docs/strategy/33-phonon-cosmos-ernie-risk-v26.md)・[容量](catalog/capacity/2026-11-06/v26/capacity-summary.json)。以下の版は履歴。

## 旧版v25：地域制限付き画像モデルの学習成果を条件付き研究選定

[CURRENT](catalog/CURRENT.json)は169資産・有効122件。PrunaAI/P-H3-Imageの8-step DMD蒸留・テキスト蒸留・専用VAE・学習済みプロンプト補完を別学習成果として1件conditional研究選定。MiniMax H3 Community License地域制限と総パラメータ未確定のため**最終取得ロック不可**。同一能力のComfy 4bitは二重採用せず。Maya2用Mimi/ECAPAの固定容量は別依存調査記録に記載。旧168資産を保持、v24の121件一次ファイル範囲は確定済み。4TB上限・実空き200GB・量子化後の同等RAM条件・取得承認0は維持。[根拠](docs/strategy/32-restricted-image-and-maya-dependencies-v25.md)・[容量](catalog/capacity/2026-11-06/v25/capacity-summary.json)。下のv24以前の数値は履歴。

## 旧版v24：2026年11月5日公開の独立学習成果3件

[CURRENT](catalog/CURRENT.json)は168資産・有効121件。PFN PLaMo3 Translate 31B教師と0.8B蒸留生徒、NVIDIA Cosmos3 Nano Sim-Bimanual行動条件付き世界モデルを3件追加。旧165資産不変。v23の118一次ファイル容量は監査済み、v24の新3件は別途容量再検証。4TB上限、実空き200GB、150B超量子化同等RAM審査、ダウンロード承認0は不変。[今回の選定根拠](docs/strategy/31-new-translation-and-robotics-selection-v24.md)・[容量台帳](catalog/capacity/2026-11-06/v24/capacity-summary.json)。下の記録は履歴。

## v23容量・公開状態の再照合（2026-11-06）

[118件の容量台帳](catalog/capacity/2026-11-06/v23/capacity-summary.json)・[最新公開状態](catalog/research/2026-11-06-latest-v23/freshness-summary.json)・[判断と限界](docs/strategy/30-v23-capacity-latest-check.md)。原本の固定選定と上流の現在版を区別。完全復元依存・保存先実空き・取得承認は別工程。

## 旧版v23：容量監査に基づく独自学習成果2件の追加

[CURRENT](catalog/CURRENT.json)は165資産・有効118件。v22の116件の一次ファイル範囲が確定した後、Hcompany/Holotron4-30B-A3BのNemotron後学習原本とLiquidAI/LFM2.5-24B-A2B-DSparkの学習済み投機ドラフターを条件付き選定。既存163件は不変。新2件の配布元全repo公称バイトは66,707,531,084であり最終採用ファイルや実ディスク必要量ではない。4TB上限、200GB実空き床、150B以上の量子化同等RAM条件、取得承認0件を維持。[選定根拠](docs/strategy/29-bounded-specialized-selection-v23.md)・[v22容量監査](catalog/capacity/2026-11-06/capacity-summary.json)。下のv22以前は履歴。

## 容量監査（2026-11-06）：全116件の固定ファイル一覧

[容量集計](catalog/capacity/2026-11-06/capacity-summary.json)・[全件表](catalog/capacity/2026-11-06/capacity-report.md)・[ファイル別証拠](catalog/capacity/2026-11-06/selected-file-capacity.json)。配布庫全量と選択形式を分離し、共有依存の繰り返しを除く。確定小計は配布元metadataの計算であり実ディスク使用量ではない。完全復元に必要な依存・実行環境、Granaryの許可subset、実機空き容量は未確定。v22の163管理／116有効、取得承認0を維持。

## 旧版v22：学習成果を失わないための保険

[CURRENT](catalog/CURRENT.json)は163資産・有効116件。規制予測は先に確保する順番であり、保全対象をそこだけに限定しない。[保険方針](policies/archival-insurance.json)・[116件の段階別準備表](catalog/preparation/2026-11-06-insurance-bundles-v22.json)・[採用理由](docs/strategy/27-insurance-first-selection-v22.md)。Drama3公開元原本、DavidAU独自後学習、GroundGUI定位、Consistency LoRA差分を4件conditionalとして追加。全159旧レコード、4TB枠、200GB空き、150B超の量子化同等RAM条件を維持。追加計画枠156GBは実測容量ではない。取得承認0。以下v21以前の件数は履歴。

## 旧版v21：配布制限の証拠と独自能力による追加選定

[CURRENT](catalog/CURRENT.json)・[159資産](catalog/effective-portfolio-2026-11-06-v21.json)・[112件の非実行キュー](queues/proposed-v21-2026-11-06.json)。Holo4-27B、SteerTTS、Maya2 Native、Hcompany公開評価軌跡を4件conditionalに追加。StyleStreamは一部非公開・総数未確定のためHOLD。追加計画枠92GBは実測容量ではない。4TB上限、実空き200GB、150B超の量子化同等RAM規則、取得承認0は維持。[判断と一次出典](docs/strategy/26-risk-evidence-selection-v21.md)。以下のv20以前の件数は履歴。

将来もAIをローカルで利用・比較・解析・追加学習できるよう、モデル、データ、実行環境を選び、保存するためのポートフォリオです。

**目的は、リポジトリをHDDに配置し、エージェントが承認済みの取得指示に従って保存・検証できる状態を作ることです。** 人気ランキングでも、重みをGitHubへ再配布する場所でもありません。

## 2026-11-06追補：150B超も量子化後に同等RAMなら選定対象

**150Bは絶対除外ではない。** 同条件で測定した150B未満の固定比較モデルに対して、量子化版の実行ピークRAMが同等以下であれば、総150B以上でも選定可能とする。MoEは全expert・PLE・MTP・外部学習済み部品の総数を記録。両者ピーク512GB未満、品質・速度・4TB選定予算・実空き200GB・固定SHA・正規権利・承認は独立ゲートであり、重量ファイルの大きさをピークRAMとみなさない。

[同等RAMの検証規則](docs/strategy/25-quantized-equivalent-memory-2026-11-06.md)・[大型量子化4候補の非実行調査](catalog/research/2026-11-06-over150b-memory-equivalence.json)。**既存154資産／有効108件は不変**。現行の超150B原本2件はHOLD、重み取得／クラウド課金／実行の許可は0。

## 旧版選定 v20（2026-11-06：4TB枠・Cascade2を正式選定）

- [CURRENT](catalog/CURRENT.json)・[154資産の全件ビュー](catalog/effective-portfolio-2026-11-06-v20.json)・[108件の非実行キュー](queues/proposed-v20-2026-11-06.json)。
- Cascade2原本、RLデータ、SFTの数学証明＋agentic SWE部分を3件conditionalとして正式追加。Orca27B FP8は重複のためdeferred。
- 保存予算は十進4TB。追加3件に計165GBの計画上限を割当。約134.5GBという表示容量の合算は概算であり最終lockではない。SFT全593GBは選ばない。
- [採用理由・負の根拠・容量管理](docs/strategy/24-selected-cascade-4tb-v20.md)。実空き・全依存・権利・固定SHA未確定、ダウンロード承認0。過去節の3.8TBは旧方針で、現在の数値はpolicies/limits.jsonが正本。

## 旧版選定 v19（2026-11-06：規制シナリオ下の超高効率小型モデル）

- **[CURRENT](catalog/CURRENT.json)**・[v19全150資産](catalog/effective-portfolio-2026-11-06-v19.json)・[取得未許可の105件キュー](queues/proposed-v19-2026-11-06.json)。
- **新規6件CONDITIONAL**：IFM K2-Horizon 0.9B（公開総数約1.078B、名称と相違）、Liquid LFM3-1.7B（既存Baseとは別のagent後学習）、Liquid LFM2.5-VL-3B＋DSparkドラフター、Udgam Labs Lilavati＋Checker 95M×2（sandbox付きプログラム推論）。
- **主重み6個の元LFSファイルSHAとbyteを確認**：合計12,799,213,698 byte（約12.799GB）。**全ファイルの固定コミット・tokenizer/LICENSE/補助コード・ハード・取得後のハッシュ・容量は未完了**。ダウンロード許可は0件。
- **[R26調査と中国規制の一次資料](docs/strategy/23-small-frontier-regulation-2026-11-06.md)**、[代替案込み台帳](catalog/research/2026-11-06-small-model-r26.json)、[超小型高性能の判定基準](policies/small-model-advancement-evidence.md)。
- 「人間を超えたら一律にモデル重みを禁止する」正式閾値は未確認。2026-04-30 CACは危険な公開モデル/データの管理不備を取締り対象と明記。2026-10-16商務部・科技部は技術輸出管理の改訂案と暫定登録を公表、**既に公知・オープンソースの技術を管理対象から除く方針**も示した。**規制の事実と将来予測を区別**。

## R25 保存準備の完成度と実機事前診断（2026-11-05）

- **[完成度チェックリスト](catalog/preparation/2026-11-05-completion-readiness.json)**：重点2構成の16確認項目中8件に証拠あり（項目数50%。作業量・HDD保存完了率ではない）。実機の保存率は**不明**。
- **[読み取り専用のHDD検査ツール](scripts/archive_preflight.py)**：R21固定版の47ファイルを対象に、HDD空き、既存ファイルのSHA256/Git blob、重複容量をチェック。ユーザーが実機パスを指定し、`--hash`で全ファイル同一性を確認するまで基盤を「保存済み」としない。
- **[検証手順と限界](docs/strategy/21-archive-readiness-r25.md)**：stagingと既存容量を与えない場合は`UNCERTAIN`。PASSでもダウンロード承認とは別。Remote Desktop Commanderに接続PCがないため今回の実機状態は未測定。
- 正式カタログv18の144資産／有効99件、Nanbeige維持、指定除外6件は**変更なし**。approvedキュー0。

## 旧版選定 v18（2026-11-05：R21/R22固定保存証拠から2件を条件付き採用）

- 正本：[CURRENT](catalog/CURRENT.json)／[v18全144資産](catalog/effective-portfolio-2026-11-05-v18.json)／[非実行選定キュー99件](queues/proposed-v18-2026-11-05.json)。
- **新規条件付き2資産**：ChatR LabsのQwen-Image-2.1専用rank128 LoRA（基盤重複取得禁止）、Interpretic Qwen3.8-27B Uncensored v2 Q4＋vision projector（元BF16重みの重複取得禁止）。どちらもR21/R22で完全保存構成のtensor数・固定byte・選択SHAを監査済み。独立の生成品質とユーザー実機ランタイムは未検証。
- R21固定候補構成は2パッケージ計**51,541,147,139バイト**。ChatRの基盤を既存と同一と実機ハッシュ検証できた場合だけLoRA関連約0.671GBに増分削減できる。
- [新規選定・誤差・中止条件](docs/strategy/20-promote-pinned-packages-v18.md)を参照。**最終取得承認0・実機操作0・Torrent0**。

## 旧版v17の履歴（2026-11-04：個人非商用研究のライセンス判断改訂）

[CURRENT v17](catalog/CURRENT.json)／[142資産のv17ビュー](catalog/effective-portfolio-2026-11-04-v17.json)／[研究候補97件](queues/proposed-v17-2026-11-04.json)。`license:unknown`は研究候補の自動除外理由ではない。LTX2.5のChrisColeTechとStuubsを研究専用conditionalに変更。取得許可0、全学習済み総数不明のままfinal lock不可。[新しい行為別権利ルール](policies/personal-research-rights-v17.json)／[監査報告](docs/strategy/13-personal-research-license-screening.md)。

## 旧版v16の履歴（2026-11-04：無検閲SFT・成人向け動画と採否判定規則）

- **[現在の正本](catalog/CURRENT.json)**／[全142資産のv16ビュー](catalog/effective-portfolio-2026-11-04-v16.json)／[有効95件の非実行候補キュー](queues/proposed-v16-2026-11-04.json)。
- **[採否判定規則](policies/selection-decision-v16.json)**／[判断手順と一次資料](docs/strategy/12-v16-model-judgment-research.md)／[5件の調査判定台帳](catalog/research/2026-11-04-v16-candidate-decisions.json)。厳格な権利・品質・独自性・総数・容量・実機RAMの独立ゲートで評価。低拒否だけでは採用しない。
- **3モデル追加**：Gemma4 MoEベースのPantheon RP/SFTを**conditional**（RP第三者評価に強み、一般文章は弱い）。LTX2.5成人向け派生のChrisColeTech・Stuubsは**HOLD**（権利・全依存・比較品質不足）。Civitai CyberRealistic v10とJonathanColetti無検閲27Bは比較台帳のみ。
- **承認済みダウンロード0**。HDD、旧キュー、Torrent、本人Gated認証を変更していない。

## 旧版v15の履歴（2026-11-04：モデル5件追加・Pirate Face調査）

- **正本**：[CURRENT](catalog/CURRENT.json)・[v15 全139資産](catalog/effective-portfolio-2026-11-04-v15.json)・[提案キュー94件](queues/proposed-v15-2026-11-04.json)。有効94、HOLD27、除外6。
- **新規**：Galvanize-3（select）、Audio8 Air・LTX2.5・Kandinsky6 Lite（conditional）、Opus Moderation4 Neo（HOLD）。旧Audio8とLTX2.3を重複評価のためHOLDへ。
- **代替配布**：[Pirate Face/Civitai一次調査](docs/strategy/11-additions-pirateface-civitai.md)。Pirate Faceに2原本revisionを確認したがSeeder0、Civitai画像v10は有料アクセスや配布権利未確認。torrentは自動利用しない。
- **承認**：現時点0件。HDD・実機・量子化品質・ライセンス/本人Gated許可・版固定の独立ゲートは維持。

## 旧版v14の履歴（2026-11-04：Nanbeige維持・6件除外）

- **正本**：[CURRENT v12](catalog/CURRENT.json)／[全134資産のv12ビュー](catalog/effective-portfolio-2026-11-04-v14.json)／[量子化例外調査キュー](queues/proposed-v14-2026-11-04.json)。有効選定は92件、150B超の量子化候補2件は**HOLD**、総数不明12件は取得準備停止。
- **150Bは絶対上限ではない**：総パラメータ数の原則目安。1.05T Mistral Large 4／180B OrcaRouter Flash Nextは公式/量子化配布元を確認したが、ユーザー環境のRAMと品質・速度・権利の実証がないため未採用。MoEは全expertの総数を使用。
- **上限**：OS・KV・依存込み実行ピーク<512GB（十進）、400GB超は個別審査。完全manifest・固定revision・ライセンス本文・本人Gated許可・選択byte・実機測定・明示承認がない限りダウンロードは不可。
- **検証資料**：[v12レポート](docs/strategy/08-quantized-over150-exceptions.md)／[標準ライブラリの静的チェック](scripts/check_parameter_cutoff.py)。旧v8-v11の「150B以上を必ず除外」は**歴史的な方針であり失効**した。README以下の旧版見出しは履歴として残す。

- **[v13最新性能調査](docs/strategy/09-current-hf-uncensored-performance.md)**：2026年Qwen3.8-27Bの別編集方式で、実在公開GGUFをconditional追加。別途Gated再現可能NVFP4をHOLD追加。性能の負の証拠も記載し、旧GGUFに自動回帰しない。

- **[v14選定変更](docs/strategy/10-user-pruning-nanbeige.md)**：Nanbeige4.3-33Bをselectへ昇格、直前の低優先6件をexcludedに変更。実ファイルは削除せず、選定候補キューから除外。

## 旧版v9の履歴（現行版はv14）

- **[未確認25モデルの一次資料監査](docs/parameter-audit-v9-2026-11-03.md)**：13件で配布者が示す名前付きモデル/主要構成部品の規模を確認、12件は総数の根拠不足として引き続き保留（うち有効選定7件）。現在の109モデルは **95件がパラメータゲート通過・2件が150B以上で除外・12件が未確認**。
- **[CURRENT v9](catalog/CURRENT.json)**／[132件の現在ビュー](catalog/effective-portfolio-2026-11-03-v9.json)／[25件の新規証拠](catalog/revisions/v9-2026-11-03.json)／[非実行の提案キュー](queues/proposed-v9-2026-11-03.json)。
- **[読み取り専用の150B検査](scripts/check_parameter_cutoff.py)**と[単体テスト](tests/test_parameter_cutoff.py)、[CIワークフロー](.github/workflows/audit-parameter-cap.yml)を追加・更新。予測S1→S2→S3、HDD3.8TB上限/空き200GB、推論RAM<512GBは変更なし。
- **主モデルのパラメータ数が150B未満でも、補助Encoder・VAE・Codecの権利/容量・最終ファイルと実機実行条件は別ゲート**。未確認の主モデル総数は0扱いせず、最終lock停止。**ダウンロード承認は0件です**。

## 旧版v8（2026-11-03、履歴）

- **[Exa深掘り調査と109モデルの150B判定](docs/parameter-cutoff-v8-2026-11-03.md)**：総150B未満82件、150B以上2件、総数未確認25件。以前HOLDだったOrcaRouter Qwen3.8 Flash Next Uncensored（約180B）を新規EXCLUDEDに変更。Mistral Large 4（約1.05T）の除外を維持。
- **[CURRENT v8](catalog/CURRENT.json)**／[現行132件の確定選定ビュー](catalog/effective-portfolio-2026-11-03-v8.json)／[v8総数監査](catalog/revisions/v8-2026-11-03.json)／[承認前v8キュー](queues/proposed-v8-2026-11-03.json)。
- **[読み取り専用の総数ゲート検査](scripts/check_parameter_cutoff.py)と[境界値・MoEの単体テスト](tests/test_parameter_cutoff.py)** を150Bに更新。GPU 8GBで実験的に動くかどうかは150Bを超える除外規則の例外にならない。ユーザー実機でのテスト・モデル実行は未実施。
- 3.8TB保存予算と200GB空き安全余白、512GB未満の推論RAM上限、規制予測S1→S2→S3は維持。**本体ダウンロード承認0件・モデル実行0件。**

## 旧版v7（2026-11-03、履歴）

- **[総パラメータ250B上限の復活と109モデル監査](docs/parameter-cutoff-v7-2026-11-03.md)**。83件は250B未満、25件は総数未確認で最終取得lock不可、Mistral Large 4（約1.05T）1件は厳格除外。**総パラメータは活性MoE数ではなく全expertを含む**。
- **[旧版v7](catalog/revisions/v7-2026-11-03.json)**／[132件の旧ビュー](catalog/effective-portfolio-2026-11-03-v7.json)／[v7全モデルパラメータゲート](catalog/revisions/v7-2026-11-03.json)／[v7の承認前作業キュー](queues/proposed-v7-2026-11-03.json)。
- 当時は250Bゲートを新設。現在の[検査スクリプト](scripts/check_parameter_cutoff.py)と[単体テスト](tests/test_parameter_cutoff.py)はv8の150B基準に更新済み（実機実行は未確認）。
- 規制のS1→S2→S3シナリオ、実行コスパ、HDD3.8TB上限、推論RAM512GB未満の追加条件は維持。ただし**250Bの除外条件が先**。ダウンロード承認0件、実機モデル実行0件。

## 旧版v6（2026-11-03、履歴）

- **[132件の全件コスパ監査](docs/resource-cost-screen-v6-2026-11-03.md)**。5GB未満38件、5〜15GB 18件、15〜50GB 17件、50GB以上31件、容量未確定28件（全て上流repoの値）。有効105件のうち100GB以上が9件・計約1.559TB。
- **[CURRENT v6](catalog/CURRENT.json)**／[全132件の予測順位とリソース判定](catalog/effective-portfolio-2026-11-03-v6.json)／[v6資源評価の差分](catalog/revisions/v6-2026-11-03.json)／[保存と実行を分けたv6作業キュー](queues/proposed-v6-2026-11-03.json)。
- **Qwen3-Coder-Next 8GB VRAM検証は、RTX3070Ti laptop + RAM32GB + SSDからFP8 expert streaming（約1.8 token/s）の第三者単独報告**。元重み約159GBが8GBに収まることや高速な実用性を保証するものではない。モデル実行コードのインストール・改変はしない。
- S1→S2→S3の規制予測順位は維持し、大型でも希少な原本はアーカイブ候補に残す。小型でも依存やRAMが未知なら実機実行可能としない。**モデル取得承認0件。**

## 旧版 v5（2026-11-03、履歴）

- **[v5の保存判断と規制連鎖シナリオ](docs/selected-portfolio-v5-2026-11-03.md)**：132件をS1（先行的な悪用/合成/権利リスクの制限）→S2（高性能AI一般）→S3（オープンウェイト全体）の仮説に従って優先順位付け。**S1に45件**（有効27・保留/延期18）。予測上の段階は法律の施行予定や確率ではない。
- **[CURRENT v5](catalog/CURRENT.json)**／[全132件・順位付きビュー](catalog/effective-portfolio-2026-11-03-v5.json)／[v5差分](catalog/revisions/v5-2026-11-03.json)／[S1→S2→S3調査提案キュー](queues/proposed-v5-2026-11-03.json)。
- **[規制予測と権利確認を区別する判定規約](policies/capability-access-risk.md)**：予測リスクが保存優先度の主軸。現在のGated・許諾・同意・法令は独立した必須取得ゲート。
- **旧初回3件の小容量マニフェスト案はダウンローダー安全試験用**。規制予測上の優先保存対象とは別。すべて未承認。

**モデル・データ本体のダウンロード承認は0件です。** 予測だけでアクセス制限を回避したり、権利不明の重みを取得しない。

## 旧版v4（2026-11-03、履歴）

- **[v4当時の選定：132件、うち有効105件](docs/selected-portfolio-v4-2026-11-03.md)**（select 54 / conditional 51、延期12、保留15）。旧v3の130件に、[Idol単一画像→3DGSモデル](https://huggingface.co/speridlabs/idol)と必要な[手動GatedのDINOv3 ViT-H+](https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m)を条件付きで追加。
- **[現行ポインタ](catalog/CURRENT.json)**／[132件の機械可読ビュー](catalog/effective-portfolio-2026-11-03.json)／[v4の追加差分](catalog/revisions/v4-2026-11-03.json)。
- **[高性能・悪用・将来の配布制限の検証規範](policies/capability-access-risk.md)**：確認済みのGated等と、将来の規制に関する仮説を明確に分ける。高性能だけでは規制予定としない。
- **[Idolの固定コミット・コア7ファイル（約3.079GB）の承認前取得案](manifests/drafts/idol-core-2026-11-03.candidate.json)**。DINOv3とFLUX.2 VAEは別依存として権利/固定版を検証するまで取得しない。

**全資産のダウンロード承認は引き続き0件です。** 所有・研究・実行・再配布の承認を混同しません。

## 旧版 v3 の選定（2026-11-02／履歴）

- **[v3当時の130件の選定・延期・保留の判断](docs/selected-portfolio-v3-2026-11-02.md)**：有効103件（select 54 / conditional 49）、延期12件、保留15件。11件の特化モデルを有効選定し、既存の重複懸念2件を延期。
- **[CURRENT.json：v4正本への参照](catalog/CURRENT.json)**／[確定した選定130件の機械可読ビュー](catalog/effective-portfolio-2026-11-02.json)／[v3差分](catalog/revisions/v3-2026-11-02.json)。この選定は**ダウンロード承認ではない**。
- **[取得前固定案3件・5,130,218,354バイト](manifests/drafts/README.md)**：Qwen3.5-0.8B、LightOnOCR-3-0.8B、Whisper-large-v3-turbo。完全な40文字コミットとファイルごとの整数バイト/取得元SHA-256（存在する場合）を記録。権利・実機RAM・依存・HDD確認が終わるまで利用不可。
- **[Pirate Face等の代替配布元の扱いと追加20候補の評価](docs/specialized-candidate-triage-2026-11-02.md)**。合法性、同意、元の完全ファイルSHA-256照合、seeding禁止を取得と独立して審査。

- **[4TB HDDの3.8TB利用方針と残余枠の再選定](docs/storage-budget-policy-2026-11-02.md)**：3.8TBは選定上の上限。ユーザー申告の実用容量は約3.8TBだが、総容量・空き容量・TB/TiB単位は未確認。仮に実容量が十進3.8TBなら200GBの安全空きを残すため保存上限は約3.6TB以下。v3計画との差518GBを物理的な空き容量として扱わず、実機計測と依存・作業領域を確認してから追加選定する。

**現段階ではダウンローダー未実装・取得承認キュー0件・本体取得0件です。** 未承認の保存やモデル実行を開始しない。

## 旧版の採用ポートフォリオ（2026-10-30／履歴）

- **[初稿：97件の採用・条件付き・保留判断と、各モデル/データのリンク・選定理由](docs/selected-portfolio-current.md)**
- **[機械可読の初稿選定台帳（97件）](catalog/selected-portfolio-2026-10-30.json)**
- **[小型・高効率モデル25件の上流ファイル容量・SHA監査](catalog/snapshots/2026-10-30-disruptive-compact-1.json)**（続きは [2](catalog/snapshots/2026-10-30-disruptive-compact-2.json)、[3](catalog/snapshots/2026-10-30-disruptive-compact-3.json)、[4](catalog/snapshots/2026-10-30-disruptive-compact-4.json)）

**優先対象は、規制・配布条件変更による再取得困難性だけではありません。** 小型で既存のOCR・ASR・画像制作・3Dアセット・ロボット・時系列・検索サービスの一部を代替し得る独自モデル、専門ファインチューニング重み、貴重なデータも選定対象です。実際の産業への影響や規制の予測は仮説として区別します。

## 過去の採用候補レビュー（72件の時点／履歴）

- **[採用候補72件を優先順に整理した一覧（理由・リンク付き）](docs/selected-portfolio-2026-10-30.md)**
- **[機械可読の採用判断・リスク区分・確認事項](catalog/selected-portfolio-2026-10-30.json)**
- **[最優先Gated・最新公開モデルの改訂IDとバイト単位ファイル台帳](catalog/snapshots/2026-10-30-r0-gated-1.json)**（残りの台帳は [その2](catalog/snapshots/2026-10-30-r0-gated-2.json)・[参照モデルとデータ](catalog/snapshots/2026-10-30-reference-and-datasets.json)・[最新公開モデル](catalog/snapshots/2026-10-30-new-releases.json)・[最新データ](catalog/snapshots/2026-10-30-new-datasets.json)）

R0は現在Gatedなどの制限が確認され、まず取得条件を調べるもの（13件）。R1は専門学習などの復元困難性を重視したもの（30件）。R2は比較原本・構造多様性・データ基盤（20件）。HOLDは権利・個人情報・ライセンス矛盾・実行容量の未解決（9件）。**採用選定とダウンロード許可は別**であり、正確なファイル合計容量・完全コミット・必要な権利条件がそろうまで取得キューは空のままです。

**2026年10月30日の更新：最優先13件の上流全ファイル容量は合計851,771,058,386バイト。** 全13件に40文字の改訂IDと各ファイルの上流サイズを記録しました。これは選択後の取得容量ではありません。また10月29日公開のMistral Large 4など7件を調査対象に加えています。現時点のダウンロード承認は0件です。

## 最新の一括選定レビュー（2026-10-30）

- [分類別の採否・根拠・暫定3.8TB予算（119資産）](docs/portfolio-decisions-2026-10-30.md)
- [機械可読の全件レビュー（モデル96・データセット14・ソフト9）](catalog/review-2026-10-30.json)
- [消失・アクセス制限リスクの継続調査（監視29件・うち既存119件外18件）](docs/risk-watch-2026-10-30.md)
- [リスク監視の機械可読データ](catalog/risk-watch-2026-10-30.json)

このレビューは保存優先度の**一括判定**であり、取得ファイルの完全なバイト数、モデルの動作保証、ライセンス許諾、実行承認を示すものではありません。取得キューは空のままで、ダウンロードは未開始です。

## 現在地

**整理用の構成・記録形式・作業手順を用意した段階です。ダウンローダーは未実装、確定した取得マニフェストは0件、取得承認キューは空です。** クローンだけではモデルは取得されません。

以前の会話・表にある概算容量や「採用」は、固定したファイル一覧へのダウンロード承認と区別します。モデル本体の取得、HDDへの配置、実機検証はこの変更では行っていません。

## 役割を分ける

| 場所 | 記録するもの |
| --- | --- |
| [policies/selection.md](policies/selection.md) | なぜ保存するか、採用・除外の基準 |
| [policies/limits.json](policies/limits.json) | 4TBの選定計画上限、最低実空き200GB、推論RAMの条件 |
| [catalog/](catalog/README.md) | 資産ごとの用途、構造、由来、選定理由、未確認事項 |
| [manifests/](manifests/README.md) | 確定した取得元・コミット・ファイル名・バイト数 |
| [queues/approved.json](queues/approved.json) | ユーザーが取得を承認したマニフェストと処理順 |
| [AGENTS.md](AGENTS.md) | エージェントの作業範囲・停止条件 |
| [docs/workflow.md](docs/workflow.md) | HDD配置、承認、取得、検証の手順 |
| [config/local.example.json](config/local.example.json) | 公開しない実機設定のひな形 |

実データと進捗はGitの外の `AI_VAULT/store/` と `AI_VAULT/state/` に置きます。

## 固定する条件

- 現行の選定計画上限は **4,000,000,000,000バイト**。実際のHDDは **200,000,000,000バイト以上の空き**を維持し、既存ファイル・cache/staging・フォーマット後容量を別に検査する。既存ファイル・一時領域も考慮します。
- **現行ポリシーでは150Bを原則目安とし、超過モデルは高品質な量子化版のピークRAM<512GB実測・権利・速度を満たした場合だけ個別審査**し、150B未満の候補についても3〜4ビット量子化を前提とした**推定ピークRAMが512GB以上のモデルを除外**。400GB以下を推奨、400GB超512GB未満は要個別審査とします。未知・未検証は取得承認しません。推定には重みだけでなくOS・推論エンジン・KVキャッシュ・作業領域を含め、バックエンド・コンテキスト長・バッチ等を固定します。
- 将来の規制を断定せず、再取得困難性・研究価値・用途の多様性を優先します。保存の判断に「将来削除される確証」は要求しません。
- **保存の承認と実行の承認を分離**します。疑わしいモデルは研究資料として保管できても、自動ロードしません。
- 1件ずつ確認し、元重み・派生版・量子化版を区別します。未知の容量やハッシュを埋め合わせません。

## 最初に検討した1件（履歴）

[現行のv31選定台帳](catalog/effective-portfolio-2026-11-13-v31.json)にはQwen3.8-27B公式原本が登録されています。会話での選定は引き継ぎますが、現在の配布元、ファイル一覧、利用条件、依存関係の再確認が済むまで取得キューには入れません。

LFM3、BERT、T5、画像、OCR、音声・TTS、動画、ワールドモデル等は、同じ記録形式で順次追加します。モデル名を分類の大項目にはしません。
