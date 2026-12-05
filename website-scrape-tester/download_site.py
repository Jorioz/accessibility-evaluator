#!/usr/bin/env python3
"""Render a page with Playwright (JS executed) and save the resulting HTML.

Usage:
    python download_site.py https://example.com [-o out.html] [--timeout 30]
                            [--no-scroll] [--no-base] [--headed]

By default the page is scrolled to the bottom to trigger lazy-loaded content,
and a <base href> tag is inserted so relative links/assets still resolve when
the saved file is opened locally.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import Error as PWError
from playwright.sync_api import TimeoutError as PWTimeout
from playwright.sync_api import sync_playwright

SCROLL_JS = """
async () => {
  const delay = ms => new Promise(r => setTimeout(r, ms));
  let last = -1;
  for (let i = 0; i < 50 && document.body.scrollHeight !== last; i++) {
    last = document.body.scrollHeight;
    window.scrollTo(0, last);
    await delay(400);
  }
  window.scrollTo(0, 0);
}
"""


def default_output(url: str) -> Path:
    p = urlparse(url)
    name = (p.netloc + p.path).strip("/") or "page"
    return Path("downloads") / (re.sub(r"[^A-Za-z0-9._-]+", "_", name) + ".html")


def render(url: str, timeout_s: int, scroll: bool, add_base: bool, headed: bool) -> tuple[str, str]:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not headed)
        page = browser.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=timeout_s * 1000)
            try:
                page.wait_for_load_state("networkidle", timeout=15000)
            except PWTimeout:
                print("warning: network never went idle; saving what has rendered", file=sys.stderr)
            if scroll:
                page.evaluate(SCROLL_JS)
                try:
                    page.wait_for_load_state("networkidle", timeout=5000)
                except PWTimeout:
                    pass
            if add_base:
                page.evaluate(
                    """(href) => {
                        if (!document.querySelector('base')) {
                          const b = document.createElement('base');
                          b.href = href;
                          document.head.prepend(b);
                        }
                    }""",
                    page.url,
                )
            return page.content(), page.url
        finally:
            browser.close()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("-o", "--output", type=Path, help="output file (default: downloads/<host_path>.html)")
    ap.add_argument("--timeout", type=int, default=30, help="navigation timeout in seconds")
    ap.add_argument("--no-scroll", action="store_true", help="don't scroll to trigger lazy loading")
    ap.add_argument("--no-base", action="store_true", help="don't insert a <base href> tag")
    ap.add_argument("--headed", action="store_true", help="show the browser")
    a = ap.parse_args()
    url = a.url if "://" in a.url else "https://" + a.url

    try:
        html, final_url = render(url, a.timeout, not a.no_scroll, not a.no_base, a.headed)
    except (PWTimeout, PWError) as e:
        print(f"error: failed to render {url}: {str(e).splitlines()[0]}", file=sys.stderr)
        return 1

    out = a.output or default_output(final_url)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Saved {len(html):,} bytes from {final_url} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
