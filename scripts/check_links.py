#!/usr/bin/env python3
"""检查仓库 Markdown 中的链接。

用法：
    python scripts/check_links.py            # 检查外链 + 本地文件链接
    python scripts/check_links.py --offline  # 只检查本地文件链接（无网络时）

规则：
- 404/410 → 失败；403/405/429 → 警告（站点可能拦截脚本，人工确认）。
- 3xx 视为可达（部分站点会重定向到登录页）。
- 本地相对链接必须指向存在的文件。
- 退出码：有失败为 1，否则 0。
"""

from __future__ import annotations

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
TIMEOUT = 12
USER_AGENT = "Mozilla/5.0 (compatible; ai-learning-link-check/1.0)"

# markdown 链接 [text](target) 与裸 URL
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BARE_URL = re.compile(r"(?<![(\[<])(https?://[^\s)\]>]+)")
SKIP_PREFIX = ("mailto:", "tel:", "javascript:", "#")


def iter_markdown() -> list[Path]:
    files = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def extract(text: str) -> list[str]:
    found = []
    for match in MD_LINK.finditer(text):
        found.append(match.group(1))
    for match in BARE_URL.finditer(text):
        url = match.group(1)
        if url not in found:
            found.append(url)
    return found


def check_local(link: str, source: Path) -> str | None:
    """返回错误信息；None 表示没问题。"""
    target = link.split("#", 1)[0]
    if not target:
        return None
    if target.startswith(("/", "http://", "https://")):
        return None
    path = (source.parent / target).resolve()
    if not path.exists():
        return f"本地链接不存在: {target}"
    return None


def check_http(url: str) -> tuple[str, int | str]:
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return "ok", response.status
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 405, 429):
            # 有些站点不允许 HEAD 或拦截脚本，换 GET 再试一次
            try:
                request = urllib.request.Request(
                    url, method="GET", headers={"User-Agent": USER_AGENT}
                )
                with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                    return "ok", response.status
            except urllib.error.HTTPError as exc2:
                if exc2.code in (403, 405, 429):
                    return "warn", exc2.code
                return "fail", exc2.code
            except Exception as exc2:  # noqa: BLE001
                return "fail", str(exc2)
        if exc.code in (404, 410):
            return "fail", exc.code
        return "warn", exc.code
    except Exception as exc:  # noqa: BLE001
        return "fail", str(exc)[:80]


def main() -> int:
    global TIMEOUT
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="只检查本地链接")
    parser.add_argument("--timeout", type=int, default=TIMEOUT)
    args = parser.parse_args()
    TIMEOUT = args.timeout

    failures: list[tuple[Path, str, str]] = []
    warnings: list[tuple[Path, str, str]] = []
    checked_http: dict[str, str] = {}
    total = 0

    for source in iter_markdown():
        text = source.read_text(encoding="utf-8", errors="ignore")
        for link in extract(text):
            if link.startswith(SKIP_PREFIX):
                continue
            total += 1
            local_error = check_local(link, source)
            if local_error:
                failures.append((source, link, local_error))
                continue
            if args.offline or not link.startswith(("http://", "https://")):
                continue
            if link in checked_http:
                status = checked_http[link]
                if status == "fail":
                    failures.append((source, link, "HTTP 失败"))
                elif status == "warn":
                    warnings.append((source, link, "HTTP 警告（可能被拦截）"))
                continue
            status, detail = check_http(link)
            checked_http[link] = status
            if status == "fail":
                failures.append((source, link, str(detail)))
            elif status == "warn":
                warnings.append((source, link, str(detail)))
            time.sleep(0.2)

    for source, link, detail in failures:
        print(f"[FAIL] {source.relative_to(ROOT)} -> {link} ({detail})")
    for source, link, detail in warnings:
        print(f"[WARN] {source.relative_to(ROOT)} -> {link} ({detail})")

    print(f"\n检查 {total} 条链接：失败 {len(failures)}，警告 {len(warnings)}。")
    return 1 if failures else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())