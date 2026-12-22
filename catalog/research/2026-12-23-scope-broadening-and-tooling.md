# 検索範囲の拡大・概念検索・weight-xray（2026-12-23）

## 1. 発見ハブの拡張（HF 限定をやめる）
| ハブ | 疎通 | 用途 |
|---|---|---|
| Hugging Face API | OK | 既存の主軸（257 org スイープ＋グローバル人気軸） |
| **Civitai API** | **HTTP 200** | 画像/LoRA/NSFW 系の配布元（ポートフォリオも Civitai を別ID体系として参照） |
| **arXiv API** | **HTTP 200** | 一次論文からのモデル発見・技術系譜の把握 |
| **OpenAlex API** | **HTTP 200** | 学術文献の横断検索 |
| ModelScope API | 404（パス要修正） | 中国系モデルの別ハブ候補 |

## 2. 概念検索（「自分の持っている概念を疑う」）
HF 上で22の技術概念を検索し、未登録の学習成果が見つかった系統:
- 拡散言語モデル / 線形注意 / Mamba・状態空間 / ハイブリッド Mamba / RWKV / Liquid Neural ODE
- Test-Time Training（TTT-MLP/linear, 350M–1.3B）/ BitNet 1.58bit / Ternary（Ternary-Bonsai）
- ワールドモデル（JEPA, seoul-world-model, commaai worldmodel-4B）/ プロセス報酬 / Medusa / EAGLE 投機
- 疎オートエンコーダ（SAE）/ 音声コーデック / 音声トークナイザ / 継続学習 / RAG /  embodied agent / interleaved reasoning

→ これらは私の既存ポートフォリオに系統として欠けており、次回の取得候補になる（容量が要る）。
結果は `state/research/2026-12-23-concept-search.json`（ローカル）に保存。

## 3. weight-xray（aktor-lab/weight-xray v0.3.1）
「重みを落とさずに検査・無駄な重み検出・ロスレス枝刈り」を行うツール。
- GitHub `aktor-lab/weight-xray` を取得し、隔離 venv（`D:\_tools\wx-venv`）にインストール
- `weight-xray doctor` → 0.3.1, python 3.13.15, numpy OK, safetensors/torch は任意
- 対応形式: safetensors（BF16/F16/F32/FP8/MXFP4/NVFP4）、GGUF v2/v3、EXL3、FITQ
- サブコマンド: `scan`（HFレポジトリ/ローカル）, `health`（7スキャン）, `audit`（レポート生成）, `prune`（ローカル圧縮, `--dry-run` 対応）, `verify`, `ui`
- `prune qvac/BotPsy-0.8B --mode exact --dry-run` → 層ごとの alive 数がすべて原数と一致（死んだ重み 0、節約 0 GiB）＝健全なモデルでは削減なし、が正しく示された

## 4. 次のアクション
1. 概念系統の代表モデルを容量が許す範囲で取得（まず小型: TTT-350M, RWKV-4-World, Mamba-130M, BitNet-2B 等）
2. Civitai/arXiv の検索を本格化（無検閲 LoRA・新アーキテクチャ論文）
3. 容量確保時、weight-xray の `audit`/`prune --dry-run` を新規取得モデルに適用し、死んだ重みの有無を検証


## 5. Civitai / arXiv ?????2026-12-23 ???
- **Civitai ??**: `query=uncensored&types=LORA` ?6?????: "Master Krea2 Unlock" nsfw:true / "uncensored ai - female character flux lora"?
- ???????2????????????SHA256?DL URL?:
  - PornMaster Krea2 Uncensored V3: 0.213GB, SHA256 2A1FAB8C...
  - uncensored flux LoRA v1.1: 0.017GB, SHA256 A6CC255C...
- **??????? HTTP 401** ?????: Civitai ????????? API ???????????????????????????????
- **arXiv**: 1??? HTTP 429????????????????????


## 6. arXiv ????????????
`cat:cs.LG AND abs:"open-weight"` ? submittedDate ???5???:
- "LLM Agents Can Beat Commercial EDA Tool from Scratch"
- "Intellect-4"???????? `PrimeIntellect/INTELLECT-4` ??????????????
- "Hydra: Scaling Multi-Agent Reinforcement Learning for Research"
- "Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents"
- "LiveGeneBench: Evaluating Autonomous AI Agents on Prospective Human Genetic Discovery"
