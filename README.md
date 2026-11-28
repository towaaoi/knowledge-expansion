# Knowledge-Expansion

AIと人間が協力して調査資料を収集・検証・構造化・要約し、GitHubで履歴管理するための汎用テンプレートです。

## はじめ方：自分専用の情報基盤を作る

GitHubは情報を保存する場所、ChatGPTは情報を調べ、整理し、活用するための対話相手です。ブラウザだけでも始められます。ローカルで作業したい場合は Git を使います。

### 1. GitHubに自分のリポジトリを作成する

1. [GitHub](https://github.com/) にアカウントを作成し、ログインします。
2. [Knowledge Expansion](https://github.com/towaaoi/knowledge-expansion) を開きます。
3. **Use this template → Create a new repository** を選択します（テンプレートとして公開された後に利用できます）。
4. 好きな名前（例：`my-knowledge`）を入力し、**Private** を選んで作成します。

個人の生活や仕事の情報を保存する場合は、原則として非公開にしてください。パスワードなどの機密情報はPrivateでも保存しないでください。

### 2. ChatGPTとGitHubを連携する

1. [ChatGPT](https://chatgpt.com/) にログインします。
2. 設定 → プラグイン（画面によってはアプリ・コネクタ）を開き、GitHubを選択します。
3. 接続を開始し、GitHub側でアプリのインストール・認可を行います。
4. アクセスを許可するリポジトリとして、手順1で作成した自分のリポジトリを選びます。必要なリポジトリだけに許可を与えてください。
5. ChatGPTの会話で、自分のリポジトリのURLを指定して、次のように依頼します。

```text
https://github.com/YOUR-USERNAME/my-knowledge
このリポジトリのREADME.mdとAGENTS.mdを読み、
情報の保存方法と運用ルールを説明してください。
```

`YOUR-USERNAME` と `my-knowledge` は実際のユーザー名・リポジトリ名に置き換えます。

アクセスできない場合は、GitHub側の [インストール済みアプリ設定](https://github.com/settings/installations) で対象リポジトリが許可されているか確認します。

- 公式ガイド：[GitHubをChatGPTに接続](https://help.openai.com/ja-jp/articles/11145903-connecting-github-to-chatgpt)
- 利用できる機能はプラン、接続方法、権限によって異なります。読み取り専用の場合は、ChatGPTに作成してもらったMarkdownなどをGitHubのブラウザ画面から保存するか、Codexなどの書き込み可能な環境を使って反映してください。

### 3. 最初の調査を依頼する

例えば、自分に合う働き方について調べる場合は、次のように依頼します。

```text
自分のリポジトリのREADME.mdとAGENTS.mdに従ってください。
テーマ：自分に合う働き方
目的：通勤や在宅勤務の条件を踏まえて、検討できる選択肢を増やす。
まず、調査範囲と必要な条件を一緒に整理してください。
調査結果は出典・確認日・未確認事項とともにresearch/にまとめ、
必要に応じてdata/に構造化し、summaries/に人が読みやすい要約を作ってください。
変更案を確認できるようにしてください。
```

書き込み可能な環境では、変更をブランチに保存してプルリクエストを作り、内容を確認してから取り込みます。読み取り専用の場合は、生成されたファイルを自分で保存します。

次回の調査では、同じリポジトリを指定して既存の情報を読ませ、新しい情報を追加・比較します。会話を変えても、保存済みの情報を再利用できます。

### 4. ローカル環境でも利用する（任意）

Gitをインストール済みの場合は、自分のリポジトリをPCに複製（clone）できます。Privateリポジトリでは認証が必要です。GitHub CLIを使う場合は、`gh auth login` で認証してから実行します。

```bash
git clone https://github.com/YOUR-USERNAME/my-knowledge.git
cd my-knowledge
```

ここで指定するURLはテンプレート元ではなく、手順1で作成した自分のリポジトリのURLです。HTTPS認証をGitHub CLIに任せる場合は `gh auth setup-git` を実行してください。SSHを設定済みの場合は、GitHubの **Code → SSH** のURLも使えます。

VS Codeなどでファイルを閲覧・編集したり、CodexなどのAI開発環境で作業したりできます。

GitHub側で更新した内容は、作業ツリーに未保存の変更がないことを確認してから取得します。

```bash
git pull --ff-only
```

ローカルで変更する場合も、作業ブランチを作り、差分を確認した上でプルリクエストを経由して反映することを推奨します。

公式ガイド：[テンプレートからリポジトリを作成](https://docs.github.com/ja/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) ／ [リポジトリのクローン](https://docs.github.com/ja/repositories/creating-and-managing-repositories/cloning-a-repository)


## 基本理念：知識の保存と提供の分離

**調査は整合性のために構造化し、サマリーは理解のために再構成する。**

- 調査層（`research/`、構造化情報は `data/`）：正確性・整合性・再利用性を優先し、同一の事実の重複を極力抑える。既存情報は正本への参照を用いる。ただし調査時点の証拠・経緯の保存に必要な重複は許容する。
- サマリー層（`summaries/`）：人間の理解と意思決定を優先し、目的に応じた冗長性を許容する。他のファイルを読まなくても必要な全体像を把握できる構成を目指す。
- サマリーは調査情報から再構成した派生情報であり、事実の唯一の保存先にしない。分析・判断と事実を区別し、根拠への相対リンクを保持する。
- 情報更新時は関連する調査・分析・サマリーへの直接・間接の影響を確認し、必要な文書を同じ作業内で更新する。影響がない文書は変更しない。
- 一次資料や過去時点の記録は保持する。冗長性の許容と不整合の許容を区別する。

## ディレクトリ構成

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

機械処理する値は `data/` を正本とし、調査の根拠・事実は `research/` で管理します。`summaries/` は人向けの派生情報であり、独自の分析・判断を記録する場合も根拠と区別します。日付付きファイルはスナップショットとして扱い、最新版の選び方を題材ごとにREADMEへ記載してください。

## 安全な運用

GitHub Secrets、ログインパスワード、Cookie、認証トークン、非公開の個人情報をコミットしないでください。原資料の権利と共有範囲を確認し、大容量ファイルはGit LFSまたは外部保管を検討してください。

## GitHubテンプレートとして利用する

完成後、リポジトリの **Settings → General → Template repository** を有効化し、**Use this template** から新しいリポジトリを作成します。現在は構築中につき、設定の有効化は未確認です。

## GitHub Actions

GitHub Actionsの運用詳細は [.github/ACTIONS.md](.github/ACTIONS.md) を参照してください。

## サンプルによる動作確認

- [架空の調査記録](research/example-topic/README.md) → [YAML例](data/example-topic/example.yaml) → [要約例](summaries/example-topic/README.md) の順で情報の保存先を確認できます。
- [最小のJSON Schema例](schemas/example-record.schema.json) は項目の設計例です。現時点の `scripts/validate.py` は構文とトップレベル型のみ検証し、Schemaとの一致は保証しません。
- [テンプレート受け入れ確認](docs/template-validation.md) を参照してください。
- `.github/workflows/validate.yml` はPR/変更pushで検証します。定期実行の `.github/workflows/scheduled-research.yml` は初期設定ではジョブを停止します。各派生リポジトリ側で収集処理と保存先を実装・検証し、明示的に有効化してください。

## 外部システムからの利用

外部のシステムでは、対象リポジトリの `data/<topic-slug>/` を取得し、スキーマ・確認日・証拠状態を確認してから利用してください。GitHub APIでの取得時はブランチやコミットSHAを固定すると、複数ファイル間の整合性を保ちやすくなります。privateリポジトリには最小権限の認証を用い、トークンを公開画面やログに出さないでください。
