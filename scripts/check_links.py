#!/usr/bin/env python3
"""Local pre-PR link checker for services.yaml (matches check-links.yml rules)."""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW_PATH = ROOT / ".github/workflows/check-links.yml"
YAML_PATH = ROOT / "services.yaml"

sys.path.insert(0, str(ROOT / "scripts"))
from generate_readme import parse_services_yaml, validate_services  # noqa: E402

ACCEPTED_CODES = {200, 204, 206, 401, 403, 429}
ERROR_REDIRECT_RE = re.compile(r"/(?:error|404|not[-_]?found)(?:/|$|\?)", re.IGNORECASE)


def load_excludes() -> list[re.Pattern[str]]:
    if not WORKFLOW_PATH.exists():
        return []
    text = WORKFLOW_PATH.read_text(encoding="utf-8")
    patterns = re.findall(r'--exclude\s+"([^"]+)"', text)
    return [re.compile(p) for p in patterns]


def collect_urls(yaml_text: str) -> list[tuple[str, str]]:
    services = parse_services_yaml(yaml_text)
    validate_services(services)
    items: list[tuple[str, str]] = []
    seen: set[str] = set()
    for svc in services:
        name = svc["name"]
        for url in [svc["url"]] + [
            d["url"]
            for sec in ("oauth", "api")
            for d in svc.get(sec, [])
            if d.get("url")
        ]:
            if url not in seen:
                seen.add(url)
                items.append((name, url))
    return items


def collect_changed_urls(base_ref: str) -> list[tuple[str, str]]:
    current = collect_urls(YAML_PATH.read_text(encoding="utf-8"))
    res = subprocess.run(
        ["git", "show", f"{base_ref}:services.yaml"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return current
    old_urls = {url for _, url in collect_urls(res.stdout)}
    return [(name, url) for name, url in current if url not in old_urls]


def check_one(name: str, url: str, timeout: int) -> tuple[str, str, bool, str]:
    cmd = [
        "curl",
        "-sSL",
        "--max-time",
        str(timeout),
        "-A",
        "lychee/0.24.2",
        "-o",
        "/dev/null",
        "-w",
        "%{http_code}\t%{url_effective}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        err = proc.stderr.strip() or f"curl exit {proc.returncode}"
        return (name, url, False, err)

    parts = proc.stdout.strip().split("\t", 1)
    if len(parts) != 2 or not parts[0].isdigit():
        return (name, url, False, f"unexpected curl output: {proc.stdout!r}")

    code = int(parts[0])
    final_url = parts[1]
    if code not in ACCEPTED_CODES:
        return (name, url, False, f"HTTP {code} (-> {final_url})")
    if final_url != url and ERROR_REDIRECT_RE.search(final_url):
        return (name, url, False, f"redirected to error page: {final_url}")
    return (name, url, True, f"HTTP {code}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check URLs in services.yaml locally before opening a PR")
    parser.add_argument("--changed", action="store_true", help="Only check URLs added/changed compared to base ref")
    parser.add_argument("--base", default="main", help="Base git ref for --changed (default: main)")
    parser.add_argument("--workers", type=int, default=16, help="Concurrent workers (default: 16)")
    parser.add_argument("--timeout", type=int, default=20, help="Per-URL timeout seconds (default: 20)")
    args = parser.parse_args()

    excludes = load_excludes()
    targets = collect_changed_urls(args.base) if args.changed else collect_urls(YAML_PATH.read_text(encoding="utf-8"))

    to_check = [(n, u) for n, u in targets if not any(rx.search(u) for rx in excludes)]
    skipped = len(targets) - len(to_check)

    if not to_check:
        print(f"No URLs to check (excluded: {skipped}).")
        return 0

    print(f"Checking {len(to_check)} URLs (excluded: {skipped})...")
    failures: list[tuple[str, str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(check_one, name, url, args.timeout) for name, url in to_check]
        for fut in concurrent.futures.as_completed(futs):
            name, url, ok, detail = fut.result()
            if not ok:
                failures.append((name, url, detail))

    if failures:
        print(f"\nFAILED ({len(failures)} / {len(to_check)}):", file=sys.stderr)
        for name, url, detail in sorted(failures):
            print(f"  - [{name}] {url} | {detail}", file=sys.stderr)
        return 1

    print(f"OK: all {len(to_check)} URLs passed (excluded: {skipped}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
