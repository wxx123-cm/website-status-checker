"""网站状态检查工具。

批量检查一组网址是否能正常访问，输出状态码和响应时间。
只使用 Python 标准库。
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class CheckResult:
    url: str
    ok: bool
    status: int | None
    elapsed_ms: int
    error: str | None = None


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url:
        raise ValueError("网址不能为空")
    if "://" not in url:
        url = "https://" + url
    return url


def check_url(url: str, timeout: float = 10.0) -> CheckResult:
    url = normalize_url(url)
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "website-status-checker/1.0"},
        method="GET",
    )
    start = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
        return CheckResult(
            url=url,
            ok=200 <= status < 400,
            status=status,
            elapsed_ms=round((time.monotonic() - start) * 1000),
        )
    except urllib.error.HTTPError as exc:
        return CheckResult(
            url=url,
            ok=False,
            status=exc.code,
            elapsed_ms=round((time.monotonic() - start) * 1000),
            error=str(exc.reason),
        )
    except Exception as exc:  # 网络错误、超时、证书问题等
        return CheckResult(
            url=url,
            ok=False,
            status=None,
            elapsed_ms=round((time.monotonic() - start) * 1000),
            error=str(exc),
        )


def load_urls(args: argparse.Namespace) -> list[str]:
    urls = list(args.urls)
    if args.file:
        for line in Path(args.file).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)
    return urls


def format_result(result: CheckResult) -> str:
    mark = "OK  " if result.ok else "FAIL"
    status = result.status if result.status is not None else "-"
    line = f"[{mark}] {status}  {result.elapsed_ms:>5} ms  {result.url}"
    if result.error and not result.ok:
        line += f"  ({result.error})"
    return line


def main() -> int:
    parser = argparse.ArgumentParser(description="批量检查网站访问状态")
    parser.add_argument("urls", nargs="*", help="要检查的网址，可填多个")
    parser.add_argument("--file", help="网址列表文件，一行一个，# 开头为注释")
    parser.add_argument("--timeout", type=float, default=10.0, help="超时秒数，默认 10")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    args = parser.parse_args()

    urls = load_urls(args)
    if not urls:
        parser.error("请至少提供一个网址，或用 --file 指定列表文件")

    results = [check_url(url, timeout=args.timeout) for url in urls]
    if args.json:
        print(json.dumps([asdict(r) for r in results], ensure_ascii=False, indent=2))
    else:
        for result in results:
            print(format_result(result))
        ok_count = sum(1 for r in results if r.ok)
        print(f"\n共 {len(results)} 个，正常 {ok_count} 个，异常 {len(results) - ok_count} 个")
    return 0 if all(r.ok for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
