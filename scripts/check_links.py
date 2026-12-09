#!/usr/bin/env python3
"""检查仓库 Markdown 中的链接。

用法：
    python scripts/check_links.py            # 检查外链 + 本地文件链接
    python scripts/check_links.py --offline  # 只检查本地文件链接（无网络时）

规则：
- 先发 HEAD，失败（含 404）再发一次 GET：不少站点对 HEAD 直接返回 404，但 GET 正常。
- 代码块与行内代码里的 URL 不检查（它们是示例文字，不是链接）。
- 404/410 → 失败；403/429/5xx → 警告（站点拦截脚本或限流，人工确认）。
- 反爬站点（如 Kaggle）在 CI 的 IP 上常返回 404，改判警告，避免长期误报。
- 3xx 视为可达（urllib 会自动跟随跳转）。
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
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
TIMEOUT = 12
RETRIES = 1
# 用浏览器 UA：部分站点（如 Kaggle）对脚本 UA 直接返回 404。
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)
ACCEPT = "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"

# markdown 链接 [text](target) 与裸 URL
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BARE_URL = re.compile(r"(?<![(\[<`])(https?://[^\s)\]>`]+)")
SKIP_PREFIX = ("mailto:", "tel:", "javascript:", "#")
# 有的站点对数据中心 IP 直接返回 404（反爬），HEAD 与 GET 都拿不到真状态。
# 命中这些域名时降级为警告，人工用浏览器确认；否则 CI 会长期误报。
BOT_BLOCKED_HOSTS = {"www.kaggle.com", "kaggle.com"}
FENCED = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")


def strip_code(text: str) -> str:
    """去掉围栏代码块与行内代码，避免把示例 URL 当链接检查。"""
    return INLINE_CODE.sub(" ", FENCED.sub(" ", text))


def iter_markdown() -> list[Path]:
    files = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def extract(text: str) -> list[str]:
    text = strip_code(text)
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


def request(url: str, method: str) -> int:
    req = urllib.request.Request(
        url, method=method, headers={"User-Agent": USER_AGENT, "Accept": ACCEPT}
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        return response.status


def check_http(url: str) -> tuple[str, int | str]:
    """返回 (verdict, detail)，verdict 为 ok / warn / fail。"""
    last_code: int | str = "unknown"
    for attempt in range(RETRIES + 1):
        try:
            return "ok", request(url, "HEAD")
        except urllib.error.HTTPError as exc:
            last_code = exc.code
            if exc.code in (404, 405, 403, 429):
                # HEAD 不可靠：换 GET 再试（Kaggle 等站点 HEAD 给 404、GET 给 200）
                try:
                    return "ok", request(url, "GET")
                except urllib.error.HTTPError as exc2:
                    last_code = exc2.code
            elif exc.code < 500:
                return "warn", exc.code
        except Exception as exc:  # noqa: BLE001  超时、DNS、TLS 等
            last_code = str(exc)[:80]
        if attempt < RETRIES:
            time.sleep(2 * (attempt + 1))  # 429/网络抖动时退避重试一次

    if isinstance(last_code, int):
        if last_code in (404, 410):
            return "fail", last_code
        return "warn", last_code
    return "fail", last_code


def main() -> int:
    global TIMEOUT, RETRIES
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="只检查本地链接")
    parser.add_argument("--timeout", type=int, default=TIMEOUT)
    parser.add_argument("--retries", type=int, default=RETRIES, help="失败后重试次数")
    args = parser.parse_args()
    TIMEOUT = args.timeout
    RETRIES = max(0, args.retries)

    failures: list[tuple[Path, str, str]] = []
    warnings: list[tuple[Path, str, str]] = []
    checked_http: dict[str, tuple[str, str]] = {}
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
                status, detail = checked_http[link]
            else:
                status, detail = check_http(link)
                checked_http[link] = (status, str(detail))
                time.sleep(0.2)
            if status == "fail" and urlparse(link).hostname in BOT_BLOCKED_HOSTS:
                # 反爬站点在 CI 的 IP 上可能永远拿不到 200，降级为警告并写明原因
                status, detail = "warn", "站点反爬，HEAD/GET 均非 200（需人工确认）"
            if status == "fail":
                failures.append((source, link, detail))
            elif status == "warn":
                warnings.append((source, link, detail))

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