# R201 / v105 — 生成画像検出・個人情報保護

2026-12-04 JST / parent 8eb3f9baeb2fcbc5e0d46cd2d55884e451b3f80d

## 規制・公開条件
- EU AI Act GPAI and transparency obligations; not a universal local model-weight ban. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- Open-source exemptions limited; systemic-risk obligations remain. https://digital-strategy.ec.europa.eu/en/policies/general-purpose-ai-models
- Authors may revoke access; no specific withdrawal forecast. https://huggingface.co/docs/hub/models-gated

## 選定
### abacusai/Smaug-AI-Image-Detector: CONDITIONAL (research only)
- https://huggingface.co/abacusai/Smaug-AI-Image-Detector / https://huggingface.co/abacusai/Smaug-AI-Image-Detector/tree/main
- Independent fine-tuned visual encoder and learned dense head for synthetic-image detection, distinct from generation, generic visual encoding and moderation.
- Publisher mean AUROC 0.9816 on 26,070 images across three benchmarks, vs 0.9622 OpenFake-SwinV2; not independently reproduced.
- Generator shift, partial edits, false positives, calibration and leakage unresolved. No matched owner hardware/clock/batch; detector scores do not prove origin.
- KEEP generic visual encoders and moderation; HOLD SimLBR with distinct head and exact ViT-L/16 dependency and rights.
- 配布元全体概算 910000000 B、固定全ファイル一覧・完全依存・所有者増分未確認。

### Horizon-Labs/pii-redactor-small: CONDITIONAL (research only)
- https://huggingface.co/Horizon-Labs/pii-redactor-small / https://huggingface.co/Horizon-Labs/pii-redactor-small/tree/main
- Independent mmBERT token classifier for local PII detection including advertised Japanese; distinct from generic ModernBERT and moderation.
- Publisher F1 RedactionBench .351 vs OpenAI Privacy Filter .186; Privacy-Bench .846 vs .865; TAB .700 vs .544; Russian .816 vs .709; four-language average .883 vs .787.
- RedactionBench recall .23. Japanese matched evidence, independent held-out checks and owner runtime absent. Not a sole anonymization control.
- KEEP generic models. HOLD OpenAI Privacy Filter and larger Horizon sibling as distinct states pending matched benefit; no extra ONNX/int8 copies of same checkpoint.
- 配布元全体概算 1430000000 B、固定全ファイル一覧・完全依存・所有者増分未確認。

- HOLD MVRL/SimLBR: Distinct head, exact ViT-L/16 parent not in inventory, rights and dependency closure unresolved. https://arxiv.org/abs/2602.20412 https://huggingface.co/MVRL/SimLBR https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- HOLD openai/privacy-filter: Distinct ~1.4B architecture, better Privacy-Bench; Japanese/multilingual recall and incremental benefit unresolved. https://huggingface.co/openai/privacy-filter
- HOLD Horizon-Labs/pii-redactor-base: Larger independent state with higher TAB and four-language mean; matched benefit not verified. 

## 容量・取得
301登録/245有効（56 SELECT, 189 CONDITIONAL）、全245 STOP。並行更新で採用されたCrocoSign手話翻訳・VeriSpoof-Plus音声真正性検証は画像検出/テキストPIIと異なるため維持。既存299行維持。配布元全体概算2.34 GB、完全依存未確認。取得予約・承認・実取得・削除0。12月1日台帳181 VERIFIED報告/4 HOLD、3,203ファイル、2,676,616,027,626 B、歴史的最小空き202,869,846,016 B。200 GB下限との差は現在の空きではない。台帳・承認キューは変更しない。

完全Python回帰、実機検証未実行。旧R198テストの台帳133件固定は現行報告と不整合。正式発効はCURRENT.json参照更新後のみ。
