#!/usr/bin/env python3
"""Generate README.md from services.yaml (zero external dependencies)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
YAML_PATH = ROOT / "services.yaml"
README_PATH = ROOT / "README.md"
VALID_DOC_SECTIONS = {"oauth", "api"}
MAX_URL_DISPLAY_LEN = 30


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        inner = value[1:-1]
        if value[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner
    return value


def parse_services_yaml(text: str) -> list[dict[str, Any]]:
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(text)
        if not isinstance(data, list):
            raise ValueError("services.yaml must be a YAML list")
        return data
    except ModuleNotFoundError:
        pass

    services: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    section: str | None = None
    current_doc: dict[str, str] | None = None

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))

        if indent == 0 and stripped.startswith("- "):
            if current is not None:
                services.append(current)
            current = {}
            section = None
            current_doc = None
            key, _, val = stripped[2:].partition(":")
            current[key.strip()] = _unquote(val)
        elif indent == 2 and current is not None:
            current_doc = None
            key, _, val = stripped.partition(":")
            key = key.strip()
            val = val.strip()
            if val == "":
                current[key] = []
                section = key
            else:
                current[key] = _unquote(val)
                section = None
        elif indent == 4 and current is not None and section in VALID_DOC_SECTIONS and stripped.startswith("- "):
            current_doc = {}
            current[section].append(current_doc)
            key, _, val = stripped[2:].partition(":")
            current_doc[key.strip()] = _unquote(val)
        elif indent == 6 and current_doc is not None:
            key, _, val = stripped.partition(":")
            current_doc[key.strip()] = _unquote(val)
        else:
            raise ValueError(f"Unsupported YAML syntax at line {lineno}: {raw_line}")

    if current is not None:
        services.append(current)
    return services


def validate_services(services: list[dict[str, Any]]) -> None:
    seen_names: set[str] = set()
    allowed_keys = {"name", "url", "oauth", "api"}

    for idx, svc in enumerate(services, start=1):
        if not isinstance(svc, dict):
            raise ValueError(f"Entry #{idx}: must be a mapping")

        unknown = set(svc.keys()) - allowed_keys
        if unknown:
            raise ValueError(f"Entry #{idx}: unknown keys {sorted(unknown)}")

        name = svc.get("name")
        url = svc.get("url")
        oauth_docs = svc.get("oauth")
        api_docs = svc.get("api")

        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Entry #{idx}: 'name' must be a non-empty string")
        if name.lower() in seen_names:
            raise ValueError(f"Duplicate service name: {name}")
        seen_names.add(name.lower())

        if not isinstance(url, str) or not url.startswith(("https://", "http://")):
            raise ValueError(f"{name}: 'url' must start with https:// or http://")

        if not oauth_docs and not api_docs:
            raise ValueError(f"{name}: at least one of 'oauth' or 'api' is required")

        for section_name, docs in (("oauth", oauth_docs), ("api", api_docs)):
            if docs is None:
                continue
            if not isinstance(docs, list) or not docs:
                raise ValueError(f"{name}: '{section_name}' must be a non-empty list")
            for doc in docs:
                if not isinstance(doc, dict) or not doc.get("label"):
                    raise ValueError(
                        f"{name}: each entry in '{section_name}' must have 'label'"
                    )
                doc_url = doc.get("url")
                if doc_url is not None and not str(doc_url).startswith(("https://", "http://")):
                    raise ValueError(
                        f"{name}: '{section_name}' url must start with https:// or http://"
                    )


def sort_key(service: dict[str, Any]) -> tuple[int, str]:
    name = service["name"]
    is_non_ascii = 1 if ord(name[0]) > 127 else 0
    return (is_non_ascii, name.casefold())


def format_name(name: str) -> str:
    match = re.match(r"^(.+?)\s*(\([^)]+\))$", name)
    if match:
        return f"**{match.group(1)}** {match.group(2)}"
    return f"**{name}**"


def format_url(url: str, max_len: int = MAX_URL_DISPLAY_LEN) -> str:
    label = re.sub(r"^https?://", "", url)
    if label.startswith("www.") and label.count(".") >= 2:
        label = label[4:]
    label = label.rstrip("/")
    if len(label) > max_len:
        label = label[: max_len - 1] + "…"
    return f"[{label}]({url})"


def format_docs(docs: list[dict[str, str]] | None) -> str:
    if not docs:
        return "-"
    parts: list[str] = []
    for d in docs:
        if d.get("url"):
            parts.append(f"[{d['label']}]({d['url']})")
        else:
            parts.append(d["label"])
    return " / ".join(parts)


def render_readme(services: list[dict[str, Any]]) -> str:
    ordered = sorted(services, key=sort_key)
    rows: list[str] = []
    for svc in ordered:
        name_cell = format_name(svc["name"])
        url_cell = format_url(svc["url"])
        oauth_cell = format_docs(svc.get("oauth"))
        api_cell = format_docs(svc.get("api"))
        rows.append(f"| {name_cell} | {url_cell} | {oauth_cell} | {api_cell} |")

    table = "\n".join(rows)
    return f"""<!-- This file is auto-generated from services.yaml. Do not edit directly. -->
# SaaS 認証情報・OAuth 連携解除クイックガイド

インシデント発生時や定期棚卸しの際に、SaaS の **OAuth 連携解除・API キー／トークン無効化** に関する公式ドキュメントへ素早く辿り着くためのリンク集です（現在 {len(ordered)} サービス掲載、アルファベット順 → 五十音順）。

* `Cmd + F` / `Ctrl + F` でサービス名を検索してご利用ください。
* 正データは [`services.yaml`](services.yaml) で管理しています（そのまま CSV 化・社内ツール取り込み等にも利用できます）。
* **ラベル表記の見方**: `（関連）` は連携解除・削除の専用記事が確認できず、設定ガイドや認証仕様などの関連公式ドキュメントを掲載していることを示します（`（API）` は API 経由の取り消し手順、`（要ログイン）` は閲覧にログインが必要な公式ヘルプです）。
* **免責事項**: SaaS の管理画面 UI や仕様は予告なく変更されることがあります。実際の操作前には必ず各サービスの公式ドキュメントおよび業務影響をご確認ください。
* **情報提供・修正歓迎**: 対象 SaaS の追加、リンク切れや仕様変更の修正は Issue / Pull Request でお気軽にご連絡ください。

---

| サービス | サービス URL | OAuth 公式ドキュメント | API 公式ドキュメント |
| --- | --- | --- | --- |
{table}

---

## コントリビューション（情報追加・修正）

[`services.yaml`](services.yaml) に以下の形式で追記して Pull Request をお送りください（`oauth` / `api` は該当する方のみで構いません。`main` へのマージ後、日次の GitHub Actions により `README.md` 更新用の PR が自動作成されます）。

```yaml
- name: サービス名
  url: https://example.com/
  oauth:
    - label: OAuth 連携解除手順
      url: https://docs.example.com/oauth
  api:
    - label: API キー無効化手順
      url: https://docs.example.com/api
```

---

## ライセンス

[CC0 1.0 Universal](LICENSE)（パブリックドメイン相当）で公開しています。社内マニュアルやチェックリストへの転載・改変もご自由にどうぞ。
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate README.md from services.yaml")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of date")
    args = parser.parse_args()

    services = parse_services_yaml(YAML_PATH.read_text(encoding="utf-8"))
    validate_services(services)
    expected = render_readme(services)

    if args.check:
        current = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
        if current != expected:
            print("ERROR: README.md is out of date. Run `python3 scripts/generate_readme.py`.", file=sys.stderr)
            return 1
        print(f"OK: README.md is up to date ({len(services)} services).")
        return 0

    README_PATH.write_text(expected, encoding="utf-8")
    print(f"Generated README.md ({len(services)} services).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
