# AGENTS.md

このリポジトリは主要 SaaS の OAuth 連携解除・API キー／トークン無効化の公式手順リンク集です。

## 編集ルール

- **正データは `services.yaml`**: `README.md` は `scripts/generate_readme.py` による自動生成のため、直接編集せず `services.yaml` を編集する（`main` へのマージ後、日次の GitHub Actions により `README.md` 更新 PR が自動作成されます）。
- **スキーマ**: 各エントリは `name`・`url` と、`oauth`・`api` の少なくとも一方を持つ。
  - `url`: ログイン画面ではなく、サービスの**公式トップページ URL** を記載する。
  - `oauth` / `api`: `{ label, url }` のリスト。公式手順は**日本語ページを優先**し、閲覧にログインが必要な場合はラベルに `（要ログイン）` を付ける（英語ページでも `（英語）` 表記は不要）。
- **URL の実在確認必須**: 検索結果だけで URL を推測せず、公開記事は 404・トップページへの意図しないリダイレクト・別記事でないことを確認する。公式ヘルプ自体がログイン必須やボット対策で未ログイン閲覧できない場合は突破しない。
  - 個別記事の URL まで特定できているが本文閲覧のみ要ログインの場合（例: SmartHR）は、その URL を記載しラベルに `（要ログイン）` を付ける。
  - 個別記事の URL が特定できずサポートトップしか分からない場合は、トップページを貼らず `url` を省略して `label: URL 不明（要ログイン・PR 歓迎）` のように記載する。
- **管理画面パスや詳細手順は書かない**: UI 変更による陳腐化を防ぐため、公式ドキュメントへのリンク集に徹する。

## 検証（PR 作成前に必須）

`services.yaml` 編集後、**PR を作成・push する前に必ず**以下 2 つを実行し、スキーマエラー・リンク切れ・HTTP/2 エラーがないことを確認する（PR に `README.md` を含めない場合は生成後に `git checkout -- README.md` で戻す）。

```bash
python3 scripts/generate_readme.py
python3 scripts/check_links.py --changed
```

※ 全 URL をチェックしたい場合は `python3 scripts/check_links.py` を実行する。`.github/workflows/check-links.yml` の `--exclude` 設定を自動で参照する。
