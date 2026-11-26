# GitHub Actions

- `workflows/validate.yml`: PR、push、および手動実行で `data/` の YAML/JSON を構文検証します。業務固有の値検証は派生リポジトリ側で追加してください。
- `workflows/scheduled-research.yml`: UTCで毎日01:17に起動する **オプトインの枠組み** です。デフォルトでは `ENABLE_SCHEDULED_RESEARCH` が未設定なのでジョブを実行しません。
- 定期収集するには派生リポジトリで `scripts/collect.py` を実装し、入力・出典・失敗時動作・秘密情報・結果保存の扱いを確認してから、Repository variables の `ENABLE_SCHEDULED_RESEARCH=true` を設定してください。
- データのpushは意図的に自動化していません。PRかレビュー済みのコミット方式を個別に設計し、必要な最小権限だけ付与してください。
- GitHub Actionsの `schedule` はデフォルトブランチで実行されます。遅延・スキップの可能性もあるため、時刻どおりの厳密な実行は保証されません。
- 認証情報はGitHub Secrets等へ保存し、ログやリポジトリに書き出さないでください。
