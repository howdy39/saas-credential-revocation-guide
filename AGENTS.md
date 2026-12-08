# AGENTS.md

このリポジトリは主要 SaaS の OAuth 連携解除・API キー／トークン無効化の公式手順リンク集です。

## 編集ルール

- **正データは `services.yaml`**: `README.md` は `scripts/generate_readme.py` による自動生成のため、直接編集せず `services.yaml` を編集する（`main` へのマージ後、日次の GitHub Actions により `README.md` 更新 PR が自動作成されます）。
- **スキーマ**: 各エントリは `name`・`url` と、`oauth`・`api` の少なくとも一方を持つ。
  - `url`: ログイン画面ではなく、サービスの**公式トップページ URL** を記載する。
  - `oauth` / `api`: `{ label, url }` のリスト。公式手順は**日本語ページを優先**し、英語のみの場合は `（英語）`、閲覧にログインが必要な場合は `（要ログイン）` をラベルに付ける。
- **URL の実在確認必須**: 検索結果だけで URL を推測せず、必ず対象ページが開けること（404・トップページへの意図しないリダイレクト・別記事でないこと）を確認する。CAPTCHA やボット対策、ログイン壁は突破しない。
- **管理画面パスや詳細手順は書かない**: UI 変更による陳腐化を防ぐため、公式ドキュメントへのリンク集に徹する。

## 検証

`services.yaml` 編集後、以下でスキーマエラーがないことを確認する（PR に `README.md` を含めない場合は生成後に `git checkout -- README.md` で戻すか、そのまま一緒にコミットする）。

```bash
python3 scripts/generate_readme.py
```
