# R225 / v113 — 指示済み採否と保全候補の正式反映

2026-12-09 JST。調査基点 main: `497309de7ce55660dc0344439af75d61cc9a0101`。統合基点: `e0dc1241fe057b3493d669535239471dd01d56f1`。並行main更新は取得台帳のgenerated_atだけであり、これを保持して統合した。

## 修正結果

**8件の新規登録、6件の選定除外、1件の条件付き復帰、1件の親モデル保全profileを、CURRENTが参照する正式カタログ・キュー・依存準備・アクセス・readinessへ同じrevisionで反映した。** 登録312件、有効239件（SELECT 51、CONDITIONAL 188）、HOLD 36、EXCLUDED 24、BACKLOG 13。有効内訳はモデル221件・データセット18件。Majoranaは別モデル数に加えない。

| 操作 | 対象 | 決定根拠・取り扱い |
|---|---|---|
| 新規CONDITIONAL | `Qwen/Qwen4-35B-A3B` | 未反映だった公式原本。PLE/n-gram、MTP、visionを含む完全な原本範囲を固定。FP8を別の学習モデルとして増やさない |
| 新規CONDITIONAL | `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` | 公式原本とは異なるroot編集状態。正確な旧親とcompact deltaを区別して登録 |
| 新規CONDITIONAL | `google/timesfm-3.0-pytorch` | 11月29日指示の汎用予測代表。Cisco 1.5も維持 |
| 新規CONDITIONAL | `Qwen/Qwen3-Reranker-4B` | 後の11月29日指示が以前のdo_not_addを更新。除外済み0.6Bを復活させない |
| 新規CONDITIONAL | `datalab-to/indra-ocr` | 11月29日followupの条件付き選定。原記録の賛意解釈という留保も保存 |
| 新規CONDITIONAL | `Ceva-IP/DPDFNet` | 指定された `dpdfnet2_48khz_hr` だけ。他の学習variantを混ぜない |
| 新規CONDITIONAL | `apple/DepthPro2-S` | 指定されたSのみ。B/L/H+は追加しない |
| 依存として新規CONDITIONAL | `apple/DepthPro2-focal` | DepthPro2-Sで焦点情報が不明な入力を扱う保存構成の学習済み依存。単独選定ではない |
| HOLDからCONDITIONALへ復帰 | `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` | 11月29日のkeepを反映。古い総数未確認HOLDと、所有者の保持判断を混同しない。総数などの取得ゲートは未解決のまま |
| 親の保全profile追加 | `SyzygyResearch/Majorana-1` | 既存 `thinkingmachines/Inkling-2-Mini` に登録。原本は保持 |
| 依存用途へ限定 | `facebook/dinov3-vith16plus-pretrain-lvd1689m` | 単独のH+選定は外す。IDOLが要求するencoderとしてのみ維持。7Bへの互換置換は主張しない |

以下6件は11月29日の予測系列削減指示を適用し、EXCLUDEDへ変更した。

- `autogluon/chronos-2`
- `abel-lab/Simons-297M`
- `mistralai/Timestral-28M`
- `mistralai/Timestral-5M`
- `Datadog/Toto-2.0-4m`
- `raws-labs/tinycast`

v112の全active行・候補キュー・準備表を照合した範囲で、これらを必要とする実行依存は見つからなかった。Chronosを挙げる比較欄は実行依存ではない。これは未記録の外部依存が存在しないという証明ではない。既存の18除外、取得台帳、専門モデルの保持方針を維持した。Horizon 308Mの正確なID `Horizon-Labs/multilingual-reranker-base` は未登録なので、追加禁止の拘束に明記した。

## 原因と是正

**確認した事実:** 11月29日・12月1日のowner記録は採否を確定しつつ `canonical_integration: false` 等を残していた。一方、12月7日のR221はChronos/Totoの維持、TimesFM3のカタログ外HOLDを再推奨した。先行する所有者の採否に反する推奨であり、R225はこの採否部分を明示的に失効させる。過去のruntime・ライセンス資料は証拠として保持する。

**是正した規則:** ユーザーの採否は報告だけで終えず、CURRENTに結び付いた現行表へ一括適用する。後日のアシスタント推奨だけで逆転させない。目的は将来の配布制約等に備えた合法的な技術保全と復元・実行能力の確保であり、通常品質比較や防御用途だけに対象を狭めない。予測シナリオは根拠と不確実性を明示する。重みの取得・実行・物理削除は別の具体的な権限と条件に従う。

原記録5件に統合先と最新契約への参照を付し、当時のpending理由は履歴フィールドへ保存した。[採否拘束](../../catalog/decisions/2026-12-09-owner-selection-contract.json) は生成済みsidecarとは独立して、必須追加・除外・依存限定・必須profileを検証する。件数や全sidecarを同時に誤って書き換えても、所有者の指示との食い違いを検出する。

## 固定版と保存範囲

| 対象 | 固定revision | 公開元の選定source参照bytes |
|---|---|---:|
| Qwen4原本 | `c93e56b88723044caa5fb44d752795e41f7a0cc8` | 113,675,734,170 / 55ファイル |
| Atomic root delta | `95e7771c7eddf10c46201b6f425bf03d353b175c` | 107,321,805 / 5ファイル |
| Atomicに必要な旧Qwen親差分 | `849378c8db0d4537b7c6731738147378729d8920` | 9,750,081,338 / 現行Qwenと異なる4ファイル |
| Majorana-1 | `286650951c520d657809d1893a1bcf5b47047413` | 5,617,936,399 / 43ファイル |
| TimesFM3 | `297aa8f81ab7e152fa70c00de64e2da596d50572` | 1,322,910,491 / 5ファイル |
| Qwen3-Reranker-4B | `22e683669bc0f0bd69640a1354a6d0aebcfeede5` | 8,059,548,421 / 17ファイル |
| Indra OCR | `a04fa100e778192aa54d040a983983c6d3ee4ce5` | 128,831,021 / 41ファイル |
| DPDFNet2 HR | `dd6818d00f50c836fed43a6243ebe49116de5964` | 10,744,787 / 3モデルsourceファイル |
| DepthPro2-S | `903a1c1ade918831d138adcc4aedbcc8f4da0078` | 97,276,281 / 5ファイル |
| DepthPro2-focal | `622659d44a2002cf9ae4333f2569afa938290d9a` | 93,851,803 / 5ファイル |

これは配布元metadataによる参照容量であり、現在のHDD増分、完全依存込み容量、実行メモリを示さない。TimesFM3・Indra・DepthPro2-S/focalには既に取得台帳のVERIFIED報告があり、再転送前に既存ファイルと対象scopeを照合する。今回新たな現物検証を行った値ではない。

### Qwen4 / Atomicの取り違えを防ぐ

公式の35Bという名前は完全な総数ではない。固定APIのBF16 tensor要素は56,823,261,808、整数buffer要素は35。inactive experts、n-gram/PLE、MTP、visionを含めた配布tensor範囲として記録し、独立したtrainable-parameter実測とは区別する。

Atomicの正確な親は現行QwenのHEADと異なる。55ファイル中51ファイルは公開hashが同一だが、READMEと末尾3重みshardは異なる。compact deltaと旧親差分の公開元参照合計は9,857,403,143 bytes。107MBのLoRAだけで保存が完結するという計上はしない。root Q4_K_Mの全2shard＋mmproj、merged BF16、別recompute編集は代替表現・未選定scopeとして記録した。

12月8日の配布者READMEには容量上限による旧GGUF等の削除記述がある一方、固定treeには分割GGUFやBF16等が残る。「全重みが消失」とは断定しない。root編集とrecompute編集の説明不一致、参照validation JSON等の欠落を残し、完全復元済みとは扱わない。Qwenの開発版Transformers設定、tiktokenと付属tokenizerコード、Atomicが参照するllama.cpp固定版はruntime依存として記録した。

### Majoranaの正式な位置付け

MajoranaはInkling-2-Miniの圧縮表現である。43ファイルの候補範囲にpacked text、codebook、decoder、tokenizer、config、LICENSEを含め、広告画像3件を除いた。視覚422tensorとMTPは同梱されず、固定親 `ed40e7da625f594fc9c4990f5f66be24873c22d7` が別途必要。親主重みとMTPの公開SHAは既存原本manifestと一致するが、所有HDDでの一致は未検証である。

decoderはexpertをMXFP8、他のtext部分をBF16へ展開する。5.6GBは圧縮保存容量であり、VRAM/RAMではない。親原本への可逆復元、CPU/CUDA間bit一致、完全なwheelhouse・image digest・ABI、実機ピークメモリは確認していない。decoderの既定動作による親の追加取得にも注意が必要だが、今回コードは実行していない。原本を消してよいという判断はしていない。

### 専門モデルの前提

DPDFNetは48kHz/monoのHR原本1状態と固定公式コード36ファイル495,813 bytes。ONNX/TFLiteは同一状態の未選定exportであり、追加モデル数に数えない。2.58Mは配布者の丸め表示で、厳密censusではない。Indraの1,250,566はLatin readerだけの値であり、複合pipeline全体の総数へ誤転用しない。TimesFM3のNon-Commercial License、DepthPro2のApple AMLR、Indraのmodel/code別ライセンスをApache-2.0へまとめない。

## 検証と残る範囲

検証はmetadataの整合性、固定source参照、指示反映を対象とする。overlayをv112へ再適用した行集合がv113と完全一致し、無関係な既存行の変更がないことを検査する。CURRENT・候補・準備・readinessの有効集合、conditionalアクセス集合、採否、件数、取得ゲートを照合する。取得台帳・approved queue・容量上限のSHAは修正前と比較する。

`audit_owner_selection.py` は意図的な欠落・復活・profile削除などを拒否する回帰テストを備える。`audit_portfolio_integrity.py` から呼び出し、mainの対象変更時に読み取り専用CIを実行する。重み取得、モデル実行、所有者HDD再ハッシュ、物理削除は今回0。現物保存の達成はこのコミットだけでは証明しない。

### ERROR CHECK

- 標準ライブラリ回帰テスト **55/55 PASS**：採否拘束24、R225具体差分7、既存選定protocol6、パラメータ制限11、既存除外実行guard7。
- CURRENT結合・owner契約・選定protocol・パラメータ監査はいずれもerror 0。
- overlay再適用は全312行で完全一致。元の304行のうち変更したのは指定操作9行のみ。
- 変更JSON構文と `git diff --check` はPASS。取得台帳・approved queue・容量上限ファイルのSHAは不変。
- テストのPASSはmetadataと採否の検証であり、モデル品質・オフライン復元・所有HDDの実証ではない。

## 根拠

- [11/29 初期採否](../../catalog/decisions/2026-11-29-owner-voice-portfolio-selection.json)、[followup](../../catalog/decisions/2026-11-29-owner-voice-followup-selection.json)、[専門モデル・重複判断](../../catalog/decisions/2026-11-29-owner-voice-specialist-and-overlap-selection.json)
- [12/1 Nandi/DINO](../../catalog/decisions/2026-12-01-owner-voice-nandibert-dinov3-performance-selection.json)、[Kitten](../../catalog/decisions/2026-12-01-owner-voice-kitten-tts-lightweight-selection.json)
- [Qwen/Atomic固定ファイル一覧・旧親対応](../../manifests/drafts/r225-2026-12-09-qwen4-original-and-atomic-edit.candidate.json)
- [Majorana固定ファイル一覧・依存・runtime](../../manifests/drafts/r225-2026-12-09-majorana-inkling-profile.candidate.json)
- [専門モデル固定ファイル一覧・一次URL](../../manifests/drafts/r225-2026-12-09-owner-specialist-sources.candidate.json)
- [修正の機械可読記録](../../catalog/decisions/2026-12-09-r225-owner-selection-correction.json)
