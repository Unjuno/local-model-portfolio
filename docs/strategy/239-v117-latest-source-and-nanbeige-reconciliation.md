# R239 / v117 — 最新版調査とNanbeigeの配布元・取得報告の統合

- 調査基準日：2026-12-15 JST。
- 基点main：`487c57689afdf024d651b9441655898c6579b6ce`（R238）。
- 正式選定版：`v117-20261210`を維持。318登録、245有効（SELECT 51、CONDITIONAL 194）。
- 今回の結果：**リポジトリのソース参照更新を実施。現物保全の完成は未実証。**

## 1. 目的、範囲、結果

目的は、所有者が選定した技術を後から復元できる状態へ近づけること。最新版を検索し、公式配布元のモデル・コード・依存関係の変化を既存カタログへ照合した。重点期間は前回報告の12月13日から12月15日までの2日間。既存選定の未反映情報を解消するため、期間前の一次資料も確認した。

主要7リポジトリと追加4候補の調査範囲では、12月13日以降の新しい重み版を裏づける証拠は得られなかった。全318資産や世界中の公開モデルを網羅した結論ではない。Exa Agentの12検索と、追加のExa検索・公式Hub API・GitHub APIで出典を照合した。Exa Agentは反復上限に到達して完了しており、出力を網羅的調査や検証済み事実として採用していない。検索結果スロット数と実際に精読した独立資料数も同一視しない。

実質的な変更は次の2点である。

1. **Nanbeige4.3-3Bの未固定ソースと取得報告の不整合を解消。** 現行配布元のrevisionは既取得台帳の報告revisionと同じだった。固定ファイル一覧と容量、公開元ハッシュを記録し、カタログの `historical_acquisition_reported_verified=false` を報告の存在に即して訂正した。
2. **TimesFM3のコード差分を現在の復元作業表へ反映。** 重みの固定参照は現行配布元と一致する一方、コードmasterは選択済みコードより121コミット先だった。ソースversion 3.0.2の要審査状態をカタログ・候補キュー・依存準備・readinessに記録し、未検証のコードへ既存lockを置換しなかった。

正式採否と所有者の版指定は維持した。Unbound v2.1維持・v3除外などの確定判断を「最新版」の一般的な要求から逆転させていない。重量ファイル取得、モデル実行、HDD操作、物理削除、取得承認の追加はない。

## 2. 最新版の一次照合

全SHA、UTC日付、一次資料URLと判断は[調査台帳](../../catalog/research/2026-12-15-r239-upstream-review.json)に収録した。下表のSHAは表示用短縮である。

| 対象 | 現在観測したrevision・日付 | 判断 |
|---|---|---|
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | `c93e56b…`、12月8日UTC | 既存R225参照と一致。維持。 |
| [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | `5703cc2…`、12月11日UTC | 最新コミットはBaseモデル関連づけ。元版から現在までの全重み同一性は別検証であり、原本参照を維持。 |
| [Inkling DFlash2](https://huggingface.co/incoai/Inkling-2-Mini-DFlash2) | `4f9088e…`、11月24日UTC | 既存参照と一致。対象モデルと対応backendが必要なdrafter。 |
| [Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | `2840e39…`、12月11日UTC | コード修正を含む配布元スナップショットが既取得報告と一致。ソース参照・取得報告を統合。 |
| [Universal Brain Base](https://huggingface.co/facebook/universal-brain-base) | `dacd78f…`、12月9日UTC | モデルとmainコードは既存参照と一致。v0.1.1タグとmainのSHAは別。予告中の大型チェックポイントを公開済みにしない。 |
| [TimesFM3 PyTorch](https://huggingface.co/google/timesfm-3.0-pytorch) | `297aa8f…`、11月27日UTC | 重み維持。コードは次節の差分審査対象。 |
| [RASR-94M-S](https://huggingface.co/davidotte/RASR-94M-S) | `c5cea10…`、10月14日UTC | 引用更新による既知のソース観測差。取得報告は現行SHA、コードは既存参照と一致。新しい学習状態の証拠なし。 |

TimesFMの選択済みコードは `331c6d33cb1ac2611de3056d0ac7164aab6301eb`。現行master観測は `918df02c9d366b2145bc5876135fa2131d3ed2a6`。[公式比較](https://github.com/google-research/timesfm/compare/331c6d33cb1ac2611de3056d0ac7164aab6301eb...918df02c9d366b2145bc5876135fa2131d3ed2a6)は121コミット先を示す。[固定pyproject](https://github.com/google-research/timesfm/blob/918df02c9d366b2145bc5876135fa2131d3ed2a6/pyproject.toml)のversionは3.0.2であり、PyTorch/MLXの構成と任意依存群に変更がある。一方、`/releases/tags/v3.0.2` は調査時404だった。**ソース内の版番号とGitHub公開リリースの存在は別の事実**である。旧コード向けの依存関係表を新コードの復元証明に転用しない。

## 3. Nanbeige：固定参照と差分

一次資料は[現行固定ツリー](https://huggingface.co/api/models/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12?recursive=true&expand=false)、[比較元固定ツリー](https://huggingface.co/api/models/Nanbeige/Nanbeige4.3-3B/tree/963be8dceaa1c122bf76d50bbc56c5eaff3c0e23?recursive=true&expand=false)、[固定モデルAPI](https://huggingface.co/api/models/Nanbeige/Nanbeige4.3-3B/revision/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12?blobs=true)。[保存した証拠](../../catalog/research/2026-12-15-r239-nanbeige-publisher-evidence.json)には両ツリー、APIの関連項目、インデックス、設定、取得した小型テキストのハッシュを含めた。

| 項目 | 配布元参照値 |
|---|---:|
| 全公開ファイル | 19ファイル |
| 全公開ファイル容量 | 8,362,019,582 B |
| BF16重み | 2シャード、8,339,624,728 B |
| runtime関連とREADMEの参考部分集合 | 13ファイル、8,361,012,957 B |
| 配布元のBF16格納要素数 | 4,169,800,704 |
| safetensors indexのtensorデータ容量 | 8,339,601,408 B |
| 変更ファイル | `config.json`、`modeling_nanbeige.py` |
| 変更ファイルの現行参照容量 | 91,192 B |
| 同じ2ファイルの旧参照容量 | 86,905 B |
| 参照容量差 | +4,287 B |

**単位確認：** 容量はすべてbyteで集計し、GB/GiBの概数を混ぜていない。BF16の格納要素数と1要素2 byteから得るtensorデータ容量はindexの値に一致する。ファイルのヘッダーを含む実ファイル参照容量はtensorデータ容量と区別した。これらは所有者HDDの使用量増減ではない。

同名・同サイズだけでなく、2つの重みシャードの配布元SHA-256が両revisionで一致する。tokenizerのファイル同定も一致する。変わったのは上記の設定・コード2ファイルで、KVキャッシュ、Transformers 5系互換性、RoPE初期化、`logits_to_keep`の修正が含まれる。速度や出力同一性に関する公開元の主張は、この作業では測定していない。

### 3.1 取得報告との照合

既存の[取得台帳](../../catalog/execution/2026-11-19-acquisition-ledger.json)には、同じ `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12` の18ファイル・8,362,019,582 BがVERIFIEDとして報告されている。台帳の7件のLFS SHA-256を配布元と照合し、全7件が一致した。そのうち重みは2件であり、残りにはtokenizer、図、論文が含まれる。台帳のフィールド名 `weight_files_sha256` だけを根拠に7件すべてを重みとして数えていない。

**未解決：配布元19ファイルと台帳18ファイルの差。** 配布元には0 byteの `.conversion_complete` があるため、これを除いた報告の可能性はある。しかし台帳には通常Gitファイル全件のパス別同定記録がなく、件数の差だけでは省略パスを特定できない。`entire_receipt_file_set_proven=false` を保持し、取得台帳は変更していない。

同revision・総参照容量・記録された7ハッシュの一致は、不要な重複取得を避ける判断材料になる。所有者HDD上の現在のファイル存在、全件ハッシュ、破損の有無、完全オフライン復元の証拠にはならない。今回の新規取得予約容量は0 B、実際の物理増減は未測定。

### 3.2 実装前提と残る条件

対象はBF16 safetensors原本。量子化版の追加やzero-point方式の選択は行っていない。Transformers/PyTorchのカスタムモデルコード、tokenizer、chat template、利用するagent harnessの整合が必要である。configの `transformers_version=4.51.1` は作成時メタデータであり、検証済み実行環境のlockではない。5系への対応修正の存在だけでは、任意の5系版・Torch版・CPU/GPU ABIでの動作は証明できない。

格納要素数は配布元の明示値として追加した。全学習済み依存、重み共有、実行構成の完全な集計と所有者側検証は未完了のため、`parameter_gate.total_parameters=null`、`UNVERIFIED_BLOCK_FINAL_LOCK`、`allow_final_lock=false` を維持した。ソースファイル集合はL2の参照として確定したが、全依存込みマニフェストの完成ではない。

Hub APIはpublic・ungatedと観測した。Apache-2.0は公開元表記であり、このスナップショット内に独立したLICENSEファイルはない。行為別の利用権利、必要notice、依存コードの条件を取得承認済みと扱わない。

## 4. 追加候補と検索結果の訂正

| 候補 | 確認した内容 | 今回の扱い |
|---|---|---|
| [Cohere Transcribe 2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 公開重み、14言語、日本語、時刻推定・forced alignmentを持つ独立ASR。公式公開は12月7日。12月14日UTCの最新コミットはREADMEのみ。 | 比較候補。既存音声モデルとの増分価値と全依存を未評価のため正式追加しない。 |
| [Flash-ANSR v25.0-T8-3M](https://huggingface.co/psaegert/flash-ansr-v25.0-T8-3M) | 小型の独立数式回帰モデル。最新ライブラリv0.20.2と既存チェックポイントの互換性に注意。 | 互換性条件を研究台帳へ記録。RASRとの差分価値は未実測。 |
| [Vernier](https://huggingface.co/allenai/vernier) | 6チェックポイントの気象ダウンスケーリング。HRRRの地域範囲、地形・地表埋め込み等が必要。 | 依存込み保存範囲と権利の確認が必要。パラメータ数だけで小容量扱いしない。 |
| [LightOnOCR-2](https://huggingface.co/blog/lightonai/lightonocr-2) | 2026年1月の旧世代。既存カタログにはLightOnOCR-3-0.8BがSELECT済み。 | 最新版の追加候補から除外。 |

Flash-ANSRの[公式v0.20.2リリース](https://github.com/psaegert/flash-ansr/releases/tag/v0.20.2)は、公開済みv25.0-T8には `flash-ansr==0.19.1` と `simplipy==0.14.8` が必要と説明している。0.20系のSimpliPy 0.15に合わせてengineを差し替えると回答が変わる。これは「ライブラリを最新版にすれば保全状態が改善する」という仮定への具体的な反証である。この互換性条件をRASRへ無検証に流用もしない。

Exaの自動調査出力には、TimesFMの版番号を公開リリースと扱う、Cohereの公開重みを未確認とする、DFlash2の日付を12月頃とする、旧LightOnOCRを新規性のある候補として扱う問題があった。一次資料で訂正した結果だけを現行判断へ採用した。

## 5. 統合した状態と残る作業

| 指標 | 更新前 | 更新後 |
|---|---:|---:|
| 登録 / 有効資産 | 318 / 245 | 318 / 245 |
| 公開元参照容量不明：全登録 | 90 | 89 |
| 公開元参照容量不明：有効資産 | 64 | 63 |
| ソース集合未固定が最初の障害の資産 | 121 | 120 |
| 同障害をどこかに含む資産 | 179 | 178 |
| アクセス状態不明のCONDITIONAL資産 | 9 | 8 |
| 全学習済み依存の総数未確定：有効モデル | 46 | 46 |
| 取得承認可能 / 承認キュー | 0 / 0 | 0 / 0 |
| 完全オフライン復元の検証済み件数 | 0 | 0 |

カタログ、提案キュー、依存準備、アクセス、readinessの5表をR239の新しいスナップショットとして作成し、3つのCURRENT入口を更新した。旧R238以下の証拠、取得台帳、所有者契約、全資産の採否、4 TB計画と200 GB最低空き条件を保持した。ソースを確定できたNanbeigeでも、最初の障害は最終選択ファイル・容量・SHAの確認へ移っただけであり、実物保存完了を増やしたことにはならない。

目的から逆算した次の作業は、Nanbeigeの台帳18件の内訳と現物の対応確認、固定コードを含む実行環境・権利・ABIの確定、所有者HDDの現在容量確認、ネットワークを遮断した復元・推論検証である。TimesFM3.0.2は旧コード用wheel表とは別に依存関係を審査する必要がある。

## 6. H / T / D / C / U

| 区分 | 今回の検証設計 |
|---|---|
| H：反証可能仮説 | 固定した2revisionの重みシャード同定は一致し、変更は設定・コード2パスに限定される。現在配布元は既取得報告と同revisionである。 |
| T：最小検証 | 2つの全ツリー、19パス、2重み、7台帳LFSハッシュを全数照合。標本抽出は行わず、差異が出た時点で同一性主張を停止する。Linux上の標準ライブラリによるメタデータ検証。 |
| D：合否条件 | PASSは固定ソース同定・容量集計・限定した台帳ハッシュ照合・正本統合のみ。重み差、未知パス、重複パス、不整合な集計、暗黙承認があればFAIL。全台帳ファイル集合、実機、権利、性能、復元はUNCERTAIN。 |
| C：破れ方 | 同revision参照でもローカル破損、未記録の通常Gitファイル、ABI差、実行時追加取得で復元できない可能性がある。次の検証でこれらを分ける。 |
| U：不確かさ | 配布元メタデータの完全性、台帳の通常Gitファイル未収録、HDD未接続、未固定実行環境が主要因。確率標本や反復性能測定ではないため、合成標準不確かさ・包含係数を数値化しない。整数集計の一致と未観測条件を分離する。 |

## 7. ERROR CHECK

新しい検証器はネットワーク・重量ファイル・カスタムモデルコードを実行せず、固定されたソースと正本の関係を確認する。

```bash
python3 scripts/verify_r239_nanbeige_source.py
python3 -m unittest discover -s tests -p 'test_r239_nanbeige_source.py' -v
python3 scripts/check_parameter_cutoff.py
python3 scripts/audit_selection_decisions.py
python3 scripts/audit_portfolio_integrity.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

更新前の未変更mainで、3本の静的監査はPASS。全Pythonテストは996件、11 failure・20 error・1 skipであり、既存の失敗がある。主因は古い取得台帳件数・revision・固定ハッシュの前提で、歴史的Kitten receiptの変更検知も含まれる。更新後は1,022件、同じ11 failure・20 error・1 skipで、失敗・エラー31件の識別子集合は更新前と完全一致した。追加した26テストは全件PASS、新しい回帰は0件。3本の静的監査とR239検証器もPASSした。実行条件と失敗一覧を[検証記録](../../catalog/audits/2026-12-15-r239-validation.json)へ保存した。全体CIが成功したという報告は行わない。GitHubの関連workflowは手動実行型であり、main更新だけでCI実行済みにはならない。

## 8. 応用・転用例

- **再現可能な機械学習：** 重み・設定・実行コードを別の固定識別子で管理すると、同じ重みでもコード修正が必要な事例を追跡できる。
- **ソフトウェア構成管理：** リリースタグ、ソース版、依存lock、ABIを分け、最新版への更新で既存成果を再現できなくなる事態を検出する。
- **デジタル保存・ストレージ管理：** 配布元のSHA、取得報告、現在の実物ハッシュを段階的に照合し、重複転送と根拠のない保存完了宣言を防ぐ。

## 9. 次に考える問い

次の1件を新規に追加する前に、既に取得報告があるモデルを、元の配布サイトへ接続せず、どの固定環境で復元できると証明するか。
