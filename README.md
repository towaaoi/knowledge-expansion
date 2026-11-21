# Knowledge Repository Template

AIと人間が協力して調査資料を収集・検証・構造化・要約し、GitHubで履歴管理するための汎用テンプレートです。

> 現在は初期構築中です。進捗・受け入れ条件は [Issue #1](https://github.com/e-uplink/knowledge-repository-template/issues/1) を参照してください。

## 基本原則

- **research/**: 調査ログ・根拠・未解決事項を保管する。
- **data/**: YAML/JSON/CSVなど、他システムが使用する構造化情報を保管する。
- **summaries/**: 分析結果・意思決定に使うMarkdownを保管する。
- **sources/**: 原資料（音声・画像・PDF等）を保管する。再配布の可否・機密性に注意する。
- **prompts/**: AIに依頼する調査・更新・検証の手順を定義する。
- **schemas/**: 構造化ファイルの形式・制約を定義する。
- **scripts/**: データ検証・変換処理を配置する。
- **.github/workflows/**: 自動検証などを配置する。

題材ごとの情報は原則として `<topic-slug>` にまとめます（例: `research/example-topic/`）。

## 利用の流れ

1. READMEと `AGENTS.md` を読み、調査対象・調査目的・調査項目を決める。
2. `research/<topic-slug>/` に出典URL、確認日、調査方法、確定・未確定の区別を記録する。
3. `data/<topic-slug>/` に機械可読な値を整理する。不明な値を推測で埋めない。
4. `summaries/<topic-slug>/` に根拠への参照付きで要約・分析を書く。
5. 更新はプルリクエストでレビューし、Git履歴で追跡する。

## 正本とスナップショット

機械処理する値は `data/` を正本とし、人が読む分析は `summaries/` を正本とします。`research/` はその根拠です。日付付きファイルはスナップショットとして扱い、最新版の選び方を題材ごとにREADMEへ記載してください。

## 安全な運用

GitHub Secrets、ログインパスワード、Cookie、認証トークン、非公開の個人情報をコミットしないでください。原資料の権利と共有範囲を確認し、大容量ファイルはGit LFSまたは外部保管を検討してください。

## GitHubテンプレートとして利用する

完成後、リポジトリの **Settings → General → Template repository** を有効化し、**Use this template** から新しいリポジトリを作成します。現在は構築中につき、設定の有効化は未確認です。

## 参照実装

[e-uplink/competitors](https://github.com/e-uplink/competitors) — 競合調査で実際に運用した構成。固有の競合データや判定ルールは本テンプレートには含めません。

## サンプルによる動作確認

- [架空の調査記録](research/example-topic/README.md) → [YAML例](data/example-topic/example.yaml) → [要約例](summaries/example-topic/README.md) の順で情報の保存先を確認できます。
- [最小のJSON Schema例](schemas/example-record.schema.json) は項目の設計例です。現時点の `scripts/validate.py` は構文とトップレベル型のみ検証し、Schemaとの一致は保証しません。
- [テンプレート受け入れ確認](docs/template-validation.md) を参照してください。
- `.github/workflows/validate.yml` はPR/変更pushで検証します。定期実行の `.github/workflows/scheduled-research.yml` は初期設定ではジョブを停止します。各派生リポジトリ側で収集処理と保存先を実装・検証し、明示的に有効化してください。

## 外部システムからの利用

外部のシステムでは、対象リポジトリの `data/<topic-slug>/` を取得し、スキーマ・確認日・証拠状態を確認してから利用してください。GitHub APIでの取得時はブランチやコミットSHAを固定すると、複数ファイル間の整合性を保ちやすくなります。privateリポジトリには最小権限の認証を用い、トークンを公開画面やログに出さないでください。
