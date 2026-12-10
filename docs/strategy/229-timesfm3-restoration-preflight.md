# R229-timesfm3 / v117: TimesFM 3.0 保全準備の前進（2026-12-10 JST）

**部分完了。** Owner指定の TimesFM 3.0 CONDITIONAL を維持。全318件・有効245件、全取得STOP、承認0。採否・予約・取得台帳・物理ファイルは変更しない。並行更新を保持して最新main 217e1b05dc42465e6d93fb12527e638b9af1ac0e を親にした。

## 進捗
- モデル5ファイル 1,322,910,491 B は R225 の固定原本・既存取得報告を引き継ぐ。現在のHDDを再ハッシュしていないので再取得前に照合する。
- [公式v3.0.0コード](https://github.com/google-research/timesfm/tree/331c6d33cb1ac2611de3056d0ac7164aab6301eb) の src/timesfm3 全16ファイルと LICENSE, README, pyproject 計19ファイル 158,898 B を固定Git blobで記録。全リポジトリや完全なビルド環境ではない。
- [PyPI 3.0.0](https://pypi.org/project/timesfm/3.0.0/) wheel/sdistのSHA256を記録。正確な配布バイト数・build provenance attestation未確認。別ペイロードとして採用しない。
- R222 CTSM Windows x64 / CPython3.11.9 profileから直接依存4種 140,188,214 B の参照再利用候補を記録。配布元の個別wheel再検証、推移依存閉包、ABI、実機SHA未検証。共有環境の成立や物理削減を主張しない。
- 既存モデル関連と固定コード 1,323,069,389 B、直接wheel参照込み 1,463,257,603 B。依存込み実容量・実機増分・削減・stagingピークは null。予約増分0。
- コードはApache-2.0、重みは非商用・非本番研究限定の別ライセンス。公開配布と個別利用許諾を分離。再配布不可として扱い、個別権利未確定のまま承認しない。
- ローカルdirectory loaderと local_files_only の引数を固定ソースで確認。実行や復元は未実施。L2維持/L3部分進展、L4未達。

## 代替
[TiRex-2 原論文改訂版](https://arxiv.org/abs/2607.01204v2)・[公式モデル](https://huggingface.co/NX-AI/TiRex-2) はxLSTM系再帰型多変量予測・ストリーミング・Apache-2.0。既存モデルに対する追加価値、同条件での品質・速度・復元容量が未確定なので比較のみ。TinyCast、Timestral-5M/28Mの既存除外判断は維持。採否変更なし。

[EU AI Act実施日程](https://ai-act-service-desk.ec.europa.eu/en/ai-act/eu-ai-act-implementation-timeline) の2026-12-02経過措置期限と2027/2028年高リスク日程を確認。公開重みの全面禁止やモデル別公開停止を示すものではない。

## 実装と検証
- manifests/drafts/r229-2026-12-10-timesfm3-source-runtime.candidate.json
- scripts/verify_r229_timesfm3_local.py
- tests/test_r229_timesfm3_local.py
- Python 3.13.5 / Linux x86_64: python -m unittest discover -s tests -p test_r229_timesfm3_local.py -v : 8/8 PASS (合成ファイルのみ)。コード実行・モデル実行・HDD現物検証とは区別。
- canonical membership checks: 全318件; all 245 active IDs joined across prep/readiness/queue; zero ready/approved. 実行環境にネットワークDNS接続がなく既存全リポジトリのテストは未実施。
- 4TB計画上限、200GB物理空き、権利、承認、安全ゲートを維持。

次工程: owner receipt hash確認、推移依存wheel閉包、固定バイナリ/OS ABI、権利確認、容量実測後に完全マニフェスト審査。承認なしに取得・実行・削除しない。
