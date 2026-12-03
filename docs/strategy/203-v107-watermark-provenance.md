# R203 / v107 — 局所画像来歴検証

2026-12-04 JST / parent 13ab5bae78272c6f9ea2fd5af5c0a6194bbc152f

## 規制・公開条件
- ENACTED: Article 50 transparency obligations applicable 2026-08-02 for covered actors; not a universal weight ban. https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content
- VOLUNTARY_CODE: 2026-06-10 voluntary Code of Practice. https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content
- GUIDANCE: 2026-07-20 guidance on marking/disclosure. https://digital-strategy.ec.europa.eu/en/news/commission-publishes-guidelines-transparency-obligations-providers-and-deployers-certain-ai-systems
- PUBLISHER_OBSERVATION: 2026-08-01 code archived read-only; weight pointer visible; neither withdrawal nor regulatory causation confirmed. https://github.com/facebookresearch/watermark-anything

## 正式選定
- facebook/watermark-anything: research-only CONDITIONAL. Independently jointly trained image marking/extraction system for authorized-media provenance with spatial localization, not generic generation, OCR or passive classification. Preserve distinct research capability, not restriction avoidance.
- ICLR 2025 reports localization and distinct 32-bit message recovery in small marked image regions (<=10% each; <1 bit error in reported 256x256 experiment). Paper uses COCO/CC-BY-NC state; selected SA-1B MIT state is separate, publisher claims similar robustness but exact numeric transfer invalid.
- Independent MIT-state matched localization IoU, false positives/negatives, bit error, owner HW/clock/batch, complete learned tensor census and offline dependency closure unverified. Mark detection cannot establish authenticity or origin by itself. Untrusted pickle checkpoint not loaded.
- KEEP Smaug passive image synthetic detection, VeriSpoof audio authenticity, OCR/SAM recognition/segmentation and PII redactor; none supplies cooperative local provenance marking/extraction. HOLD DiffNet passive document manipulation localization and VideoSeal video-specific research pending source/rights and incremental matched evidence. Do not add same-trained-state ONNX export. Official code archived 2026-08-01; weights still listed; no demonstrated withdrawal or regulatory causation. KEEP concurrently selected AudioSeal detector-only: audio rather than image, no overlap in learned input/output.
- Evidence: https://huggingface.co/facebook/watermark-anything ; https://huggingface.co/facebook/watermark-anything/tree/main ; https://huggingface.co/facebook/watermark-anything/raw/main/checkpoint.pth ; https://huggingface.co/facebook/watermark-anything/commit/88ffb2cd1079a76b01d6beda8bf2a433c25fa881 ; https://github.com/facebookresearch/watermark-anything ; https://github.com/facebookresearch/watermark-anything/blob/2c08af04d037d5667c02f6ddebbda9ff04581c3e/LICENSE ; https://arxiv.org/abs/2411.07231 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/c5ee1911dffe4886367eee7fca314235-Abstract-Conference.html
- Publisher raw/main LFS pointer 377825938 B, SHA256 90ef232384e023bd63245eb0c131abd69d2afc7b8f17a71ccedceb542bf009e2; separately observed HF head 88ffb2cd1079a76b01d6beda8bf2a433c25fa881. Fixed-revision pointer unavailable, no payload fetched. Code head 2c08af04d037d5667c02f6ddebbda9ff04581c3e; MIT code reviewed; MIT SA-1B declaration and separate COCO CC-BY-NC paper state. Full dependencies, act rights, tensor census, exact files, owner ABI/RAM and offline restore unresolved. No pickle load.

## 比較
- Mohamed-Dhouib/DiffNet: HOLD_UNSELECTED — Distinct passive document localization; paper claims improvement, but exact weight source, hash, size, rights and matched evidence unresolved. https://arxiv.org/abs/2606.22285 https://github.com/Mohamed-Dhouib/DiffNet
- facebookresearch/videoseal: HOLD_UNSELECTED — Distinct temporal video scope; incremental matched evidence and exact files unresolved. https://github.com/facebookresearch/videoseal
- neptun-org/wam-onnx: DO_NOT_ADD_SAME_STATE_EXPORT — Publisher describes MIT checkpoint ONNX export, not new learned state. https://huggingface.co/neptun-org/wam-onnx

## 容量・検証
303登録/247有効 (56 SELECT/191 CONDITIONAL)。全247 STOP。並行AudioSeal追加を含む既存302行と181 VERIFIED/4 HOLDの歴史報告を維持。4TB/200GB空き制約・予約枠不変。重み参照377,825,938 B、完全依存・実機増分未確定。取得・承認・実行・削除0。静的JS検査：既存行、ID一意性、有効集合、access集合、STOP、予算、台帳保持 PASS。Python全回帰と実機検証未実施。正式発効はmain ref更新後。
