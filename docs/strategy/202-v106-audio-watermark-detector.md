# R202 / v106 — 音声電子透かし検証（研究限定）

2026-12-04 JST / base 8f7eb12bad238df70d1f818487eef36018d191eb

EU Article 50（2026-08-02適用）と2026-12-01更新の透明性指針は生成コンテンツ識別の重要性を示すが、重み保有の一律禁止ではない。一次資料: https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act / https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations。日本の事業者指針第1.2版: https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/20260331_report.html。配布者によるGated権限取消し: https://huggingface.co/docs/hub/models-gated。本候補固有の公開停止予告は未確認。

## 選定
- CONDITIONAL追加: https://huggingface.co/facebook/audioseal の base detectorのみ。ICML 2024原論文 https://proceedings.mlr.press/v235/san-roman24a.html、実装 https://github.com/facebookresearch/audioseal。既知方式の局所的電子透かし検出であり、VeriSpoof-Plusの偽造音声分類やECAPAの話者埋め込みとは異なる。作者は高速検出を報告したが同一HW/クロック/バッチの再現なし。未検出は真正性を証明しない。
- 固定配布元 https://huggingface.co/facebook/audioseal/blob/3c19eba53390776cf2cc9ed5f6c9ac67ce72ecba/detector_base.pth、publisher SHA-256 8a78e8a83584113523e161fc599fcab10fd0e94c04d2eb9d2fa1e9ec91ab69d9、34667641 B。PTH未ロード、ローカルハッシュ未確認、コード・依存・全テンソル数・ライセンス行為・ABI未解決。MITは配布者宣言。生成器、透かし除去、偽造、回避は選定外。
- KEEP VeriSpoof-Plus、ECAPA、Smaug。HOLD streaming detector（別チェックポイント、需要と比較未確認）、WavMark（別方式、https://huggingface.co/M4869/WavMark、追加互換性需要未確認）。交換・除外・集約なし。

## 容量とゲート
302登録、246有効（56 SELECT/190 CONDITIONAL）、全246 STOP。旧301行不変。core pointer 34,667,641 B は依存込み確定容量や実機増分ではない。予約増分0、承認0、取得0、実行0、削除0。4TB/200GB/150B/512GBの既存制約維持。181 VERIFIED/4 HOLDは12月1日取得台帳の報告のみ、実機再検証なし。旧v105 estimates CURRENTのv104参照を現行v106へ訂正。Python全回帰・実機検証未実行。固定ファイル・権利・依存・容量が閉じるまで取得禁止。
