# R235 / v117 — typed receipt and revision reconciliation (2026-12-13 JST)

基準main `3934f52c82a046f062f2c1a92de471d7ca142f16`、台帳blob `e8926bb405882220eb6427329443597baf0bf7c6`。R234のmodel-only joinを全資産型に拡張。185 VERIFIED報告のうちactive model 160・active dataset 12・excluded model 9・unregistered 4。12データセット 33216111249 Bを未対応から訂正。正確な名前一致のみ、台帳自体のrepo typeは未記録。選定外13件 160216753697 Bは精査対象であり削除・物理節約を意味しない。245有効・318登録・承認0不変。

有効172報告のうちrevision比較未解決35（model 33、dataset 2）。保存済み比較ソース11件＋カタログ直接のhash evidenceでpath/SHA照合。結果 {"MATCHED_SHA_SUBSET":16,"NO_ARCHIVED_COMPARISON_SOURCE":17,"DIFFERING_SHA_AT_SAME_PATH":1,"NO_RECEIPT_SHA_REFERENCES":1}。異なるrevisionで同一path/SHAが一致する部分のみを、固定reference revisionとbytesが判明し差異SHAが検出されない範囲に限定し、11 scope / 64 file / 188584710955 Bのread-only候補にした。これは再DL指示でも完全モデル同一性でもない。名称未登録4件に採否変更なし。model/dataset種別・全ファイル・依存・権利・実機検証は別。

[監査データ](../../catalog/audits/2026-12-13-r235-typed-receipt-and-revision-review.json)／[現物再検査の候補](../../manifests/drafts/r235-2026-12-13-receipt-reference-rehash.candidate.json)／[ローカル読取り専用ツール](../../scripts/verify_r235_local_receipt_subset.py)。Windows owner D: 未接続（オンライン端末はLinux）。現在free不明、最終台帳値68,341,252,096 Bと200GB床との差は履歴。まずownerが正しいarchive rootを指定して容量を計測。 `python -B scripts/verify_r235_local_receipt_subset.py --archive-root "D:/AI_VAULT"`。任意のscope検証には `--scope <id> --source-root <exact-directory>` を追加。scopeを明示しない場合は容量のみ。絶対パスやユーザー名を結果に出さず、リンク/reparseを拒否、実行・削除・ネットワーク・重みロードなし。実際のowner rootは未確認。既存R207検証器を再使用、wrapperは実機未実行。

V8同一関数で合成11件＋実snapshot1件 PASS。standalone Node / full CI / local Windows verifier未実行。取得台帳・正式選定・承認queue不変。新規DL/削除/復元認定0。次は容量実測、明示scopeごとの現物SHA、全依存・非LFS差分の確認。
