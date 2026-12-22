# 系統樹の現状と設計提案（2026-12-22）

## 1. 今ある系統樹

### A. 名前正規化インデックス（2026-12-22-lineage-index.json）
- 系統キー = 発行元 + 正規化名（量子化サフィックス・スケール表記・末尾バージョンを除去）
- 各メンバーをスコア化: 保存済み +3 / 原本 +2 / 非Gated +1 / 許容ライセンス +1 / 版数
- 2,321 系統、そのうち代表を保存済みなのは 257

**限界**: 「名前が似ている」だけの判定で、`Mistral-Small-4-119B` と `Mistral-7B-v0.2` のような
別物を同じ系統に入れてしまう。名前は系統の証拠にならない。

### B. 宣言 base_model グラフ（2026-12-22-lineage-graph.json）
- HF API の `cardData.base_model` と `base_model:` タグを取得し、union-find で結合
- 307 リポジトリ照会 → 405 エッジ → 83 系統、そのうち保存メンバーを持つのは 13

**限界**: 派生関係は分かるが「何のために作られた別状態か」は分からない。
量子化・adapter・draft・無検閲編集・蒸留の区別が無く、代替可能性の判断ができない。
また publisher の自己申告であり、未申告の派生は見えない。

## 2. 何のために系統樹を使うのか

系統樹は飾りではなく、次の判断に使う:
1. **代替可能か**（同じ系統で同じ用途・同じ学習状態なら1つで足りる）
2. **どの1つを残すか**（系統×用途×状態の中で最良の代表）
3. **何が欠けているか**（系統はあるが保存が無い／依存が欠けている）
4. **何を取りに行くか**（未保存系統の一番該当するモデル）

つまり必要な軸は「名前」ではなく **出自・用途・状態・表現・依存** の5つ。

## 3. 提案する設計（多次元の系統ノード）

```
lineage_node = {
  repo_id,
  origin:   { root_id, declared_parents[], generation },      # 出自: base_model グラフ
  usage:    { modality_in[], modality_out[], task_family },    # 用途: pipeline_tag / architecture / tags
  state:    { post_training_stage,                              # 状態: base|midtrain|sft|rl|dpo|distill|ablation|edit
              weights_sha256 (known?),
              scale_class, params },
  representation: original | quant_profile | adapter | draft | projector | dependency,
  dependencies: [repo_id],                                     # 必須依存（VAE/codec/tokenizer/draft target）
  storage:  { stored, verified, bytes, revision }
}
```

### 抽出方法（名前を手で整えない）
- **出自**: `cardData.base_model` / `base_model:` タグ（既存グラフ）
- **用途**: `pipeline_tag`（text-generation, image-text-to-text, automatic-speech-recognition,
  text-to-speech, image-segmentation, robotics, tabular, embedding …）、`architectures`（config.json）、
  `library_name`
- **状態**: 説明カードの stage 語彙（base/instruct/reasoning/abliterated/heretic/distilled）+ 系統内の位置
  （親から何段後学習か）で推定し、不確実なら unknown と明記
- **表現**: ファイル構成（adapter_config.json → adapter、draft 名 → draft、mmproj → projector、
  GGUF/FP8/NVFP4 → quant_profile、それ以外 → original）
- **依存**: index.json の参照、config の VAE/codec/tokenizer 参照

### 代表選定ルール（代替可能性の粒度）
- 同一 (origin, usage.task_family, state.post_training_stage, scale_class) では1件のみ。
  優先: original > quant_profile、非Gated、許容ライセンス、保存済み、最新版。
- 例外: draft は target に同伴、adapter は base に同伴、無検閲/特殊編集は state が異なるので別保持（G3）。
- 中間スケールはスケール帯（log2 単位）で丸め、下限と上限のみ保持（G2）。
- プレビュー/中間段階は最終版があれば落とす（G7）。

## 4. 最初の実装手順
1. 保存済みリポジトリ（約270）と上位未保存系統（約40）について `pipeline_tag` と `architectures` を取得
2. 既存の宣言エッジと結合してノードを作る
3. (origin × task_family × stage) でグループ化し、各グループの代表と欠落を出力
4. 欠落グループの代表を取得キューへ

この設計なら、名前を手で整えずに「用途」で切り、「同じ用途・同じ状態は1つ」という
効率的な運用ができる。
