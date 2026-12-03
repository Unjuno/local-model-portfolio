# R200 / v104 — 音声真正性検証の独立学習成果（2026-12-04 JST）

## 結論
VeriSpoof-Plus 1件を研究限定 CONDITIONAL/R2 として追加。並行反映されたv103のCrocoSignを含む既存298行を保持、299登録・243有効（SELECT 56、CONDITIONAL 187）。Base、MAFDNet、CamTrace は調査上 HOLD（正式追加なし）。MLX 8-bit は同一学習成果の変換で独立採用なし。交換・削除なし。全243取得STOP、承認0。本体・コード実行・物理削除なし。

## 規制と公開制限
EU GPAI義務（2025-08-02）、執行（2026-08-02）、2026-12-02の合成コンテンツ識別措置の経過期間満了と特定禁止行為の適用を確認。公開重みの一律禁止ではない。HFのgatedアクセス取消可能性はプラットフォーム方針であり、個別新規停止の確認ではない。根拠: https://ai-act-service-desk.ec.europa.eu/en/faq ; https://www.consilium.europa.eu/en/press/press-releases/2026/06/29/artificial-intelligence-council-gives-final-green-light-to-simplify-and-streamline-rules/ ; https://huggingface.co/docs/hub/en/models-gated .

## 独立技術価値と比較
Publisher-reported speech deepfake EER (%) on Speech-DF-Arena: Plus 2.14, Base 4.43, DF Arena 1B 9.52; SpoofRadar v1.0: Plus 4.04, Base 4.23, DF Arena 500M V1 9.96. Multi-task audio authenticity, temporal localization, source attribution, recording condition and explanation. Not independently replicated or owner-runtime measurements.
Not uniformly superior to Base across conditions; open-set and shifted-domain errors and calibration remain; language and recording conditions affect generalization. Explanations and source labels are not forensic proof. No claim of owner speed or deployable runtime.
ASR、話者認識、音源分離、TTS、ダイアリゼーションは真正性判定の代替でない。防御的研究評価を目的とし、音声の同意・権利を確認し、真偽を断定しない。著者数値は所有者環境実測ではない。原論文 https://arxiv.org/abs/2611.04634 、公式カード https://huggingface.co/AustinXiao/VeriSpoof-Plus、実装 https://github.com/swagshaw/verispoof 。

## 原本・容量・実行条件
固定tree https://huggingface.co/AustinXiao/VeriSpoof-Plus/tree/ef5b12112da17e0949b5e19fe0f9f198c9570fd9 のrootと2個の配布元SHA256参照を確認。Hub API 429、完全再帰一覧、正確なバイト、全学習済みパラメータ、依存関係、権利・具体的行為、実機ABI・独立評価は未閉鎖。6.41GBは表示repo容量、確定増分ではない。CC BY-NC 4.0 と上流 NOTICE は別審査。親SHA一致未確認につき再利用節約なし。取得台帳181 VERIFIED/4 HOLD、3203ファイル、2,676,616,027,626 B は履歴報告。最低観測空き202,869,846,016 B は200GB床を2,869,846,016 B上回るが現在空きではない。4TB枠、200GB床、既存275GB予約上限不変。予約・取得・削除0、確定物理増分不明。取得停止保持。

## 検証
コミット前のメタデータ整合性検査 16/16 PASS。旧行、ID集合、版、取得停止、空承認、台帳数値、予算不変、並行変更維持を照合。既存Python全回帰、モデル推論、所有者HDD再ハッシュ、実行依存復元は未実施。詳細: [監査](../../catalog/audits/2026-12-04-r200-v104-selection-invariants.json) / [調査](../../catalog/research/2026-12-04-r200-audio-authenticity-evidence.json) / [不完全原本参照](../../manifests/drafts/r200-2026-12-04-verispoof-partial-source.candidate.json)。
