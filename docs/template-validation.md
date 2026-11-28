# テンプレートの受け入れ確認

## 架空の施設情報を扱う最小フロー
1. `research/example-topic/README.md` に出典URL・確認日時・未確認状態を記録する。
2. `data/example-topic/example.yaml` に同じ状態と取得メタデータを構造化する。
3. `summaries/example-topic/README.md` でデータと根拠を参照する。
4. `python -m pip install 'PyYAML>=6.0,<7.0'` 後、`python scripts/validate.py` でYAML/JSONの構文を検証する。
5. 派生リポジトリでは対象のYAMLスキーマ・正常系/異常系の検証を追加する。

現段階の例は架空データであり、外部サイトへのアクセスは行いません。

## ガイドやマニュアルを扱う場合
`research/<topic>/` に原典・版・更新日、`summaries/<topic>/` に説明文書、必要なら `data/<topic>/` に検索用メタデータを配置します。社外秘情報や個人情報は公開範囲・保存許可を個別に確認してください。

## 重要な制約
共通validatorはYAML/JSONの構文とトップレベル型を検証するだけです。個別のテーマに応じたスキーマ検証は行いません。定期実行ワークフローは既定でジョブ停止となり、収集処理/永続保存は各派生リポジトリで実装します。
