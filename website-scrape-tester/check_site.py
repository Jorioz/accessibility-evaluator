#!/usr/bin/env python3
"""Check whether a site is friendly to evaluate with Playwright.

Usage:
    python check_site.py https://example.com [--json] [--timeout 30] [--headed]

Exit code: 0 = EASY, 1 = MODERATE, 2 = HARD (or failed to load).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from urllib.parse import urlparse

from playwright.sync_api import Error as PWError
from playwright.sync_api import TimeoutError as PWTimeout
from playwright.sync_api import sync_playwright

BOT_MARKERS = [
    r"cf-browser-verification", r"challenge-platform", r"cf_chl_", r"Just a moment\.\.\.",
    r"Attention Required! \| Cloudflare", r"g-recaptcha", r"h-captcha|hcaptcha\.com",
    r"perimeterx|px-captcha", r"datadome", r"Access Denied", r"distil_r_captcha",
    r"Pardon Our Interruption", r"verify you are (a )?human", r"_Incapsula_Resource",
    r"akamai.*bot", r"turnstile",
]

SHADOW_DOM_JS = """
() => {
  let open = 0;
  const walk = (root) => {
    for (const el of root.querySelectorAll('*')) {
      if (el.shadowRoot) { open++; walk(el.shadowRoot); }
    }
  };
  walk(document);
  return open;
}
"""


def check(url: str, timeout_s: int = 30, headed: bool = False) -> dict:
    r: dict = {"url": url, "checks": {}, "issues": [], "score": 100}
    c = r["checks"]

    def penalize(points: int, msg: str) -> None:
        r["score"] -= points
        r["issues"].append(msg)

    console_errors: list[str] = []
    failed_requests: list[str] = []
    origin = urlparse(url).netloc

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not headed)
        ctx = browser.new_context()
        page = ctx.new_page()
        page.on("console", lambda m: m.type == "error" and console_errors.append(m.text[:200]))
        page.on("pageerror", lambda e: console_errors.append(f"pageerror: {str(e)[:200]}"))
        page.on("requestfailed", lambda req: failed_requests.append(req.url[:200]))

        # 1. Raw HTML (no JS) via the request API.
        try:
            raw = ctx.request.get(url, timeout=timeout_s * 1000)
            raw_html = raw.text()
            c["raw_status"] = raw.status
        except PWError as e:
            raw_html = ""
            c["raw_status"] = None
            penalize(10, f"Raw HTTP fetch failed: {str(e).splitlines()[0]}")

        # 2. Full browser load.
        t0 = time.monotonic()
        try:
            resp = page.goto(url, wait_until="domcontentloaded", timeout=timeout_s * 1000)
        except (PWTimeout, PWError) as e:
            browser.close()
            r["score"] = 0
            r["issues"].append(f"Page failed to load: {str(e).splitlines()[0]}")
            r["verdict"] = "HARD"
            return r
        c["dom_content_loaded_s"] = round(time.monotonic() - t0, 2)
        c["status"] = resp.status if resp else None

        try:
            page.wait_for_load_state("networkidle", timeout=15000)
            c["network_idle"] = True
        except PWTimeout:
            c["network_idle"] = False
            penalize(10, "Network never went idle within 15s (long-polling/streaming/ads)")
        c["total_load_s"] = round(time.monotonic() - t0, 2)

        c["final_url"] = page.url
        c["redirected_off_origin"] = urlparse(page.url).netloc != origin
        rendered_html = page.content()
        title = page.title()
        c["title"] = title
        text_len = len(page.inner_text("body") or "") if page.query_selector("body") else 0
        c["visible_text_chars"] = text_len
        c["raw_html_bytes"] = len(raw_html)
        c["rendered_html_bytes"] = len(rendered_html)
        c["iframes"] = len(page.frames) - 1
        c["cross_origin_iframes"] = sum(
            1 for f in page.frames[1:] if f.url and urlparse(f.url).netloc not in ("", origin)
        )
        c["shadow_roots"] = page.evaluate(SHADOW_DOM_JS)
        c["console_errors"] = len(console_errors)
        c["failed_requests"] = len(failed_requests)
        browser.close()

    # ---- Scoring ----
    status = c["status"]
    if status is None or status >= 400:
        penalize(50, f"Browser got HTTP {status}")
    if c["raw_status"] and c["raw_status"] >= 400 and (status or 0) < 400:
        penalize(5, f"Plain HTTP request got {c['raw_status']} (UA/bot filtering likely)")

    haystack = rendered_html + " " + title
    hits = [m for m in BOT_MARKERS if re.search(m, haystack, re.I)]
    c["bot_protection_markers"] = hits
    if hits and text_len < 2000:
        penalize(50, f"Bot challenge/CAPTCHA detected: {hits}")
    elif hits:
        penalize(10, f"Bot-protection scripts present: {hits}")

    if c["redirected_off_origin"]:
        penalize(10, f"Redirected off origin to {c['final_url']}")
    if c["total_load_s"] > 15:
        penalize(15, f"Slow load ({c['total_load_s']}s)")
    elif c["total_load_s"] > 7:
        penalize(5, f"Somewhat slow load ({c['total_load_s']}s)")
    if text_len < 200:
        penalize(20, f"Very little visible text ({text_len} chars)")

    # JS dependence: raw HTML much smaller than rendered DOM => client-side rendered.
    if raw_html:
        ratio = len(rendered_html) / max(len(raw_html), 1)
        c["render_ratio"] = round(ratio, 2)
        if ratio > 5:
            penalize(10, f"Heavily client-side rendered (rendered DOM {ratio:.1f}x raw HTML)")
    if c["cross_origin_iframes"]:
        penalize(min(15, 5 * c["cross_origin_iframes"]),
                 f"{c['cross_origin_iframes']} cross-origin iframe(s) (content not in main DOM)")
    if c["shadow_roots"]:
        penalize(min(10, c["shadow_roots"]), f"{c['shadow_roots']} shadow root(s) (content hidden from page.content())")
    if c["console_errors"] > 5:
        penalize(5, f"{c['console_errors']} console/JS errors")
    if c["failed_requests"] > 5:
        penalize(5, f"{c['failed_requests']} failed network requests")

    r["score"] = max(0, r["score"])
    r["verdict"] = "EASY" if r["score"] >= 80 else "MODERATE" if r["score"] >= 50 else "HARD"
    return r


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--timeout", type=int, default=30, help="navigation timeout in seconds")
    ap.add_argument("--json", action="store_true", help="output JSON")
    ap.add_argument("--headed", action="store_true", help="show the browser")
    a = ap.parse_args()
    url = a.url if "://" in a.url else "https://" + a.url

    r = check(url, a.timeout, a.headed)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print(f"\n{r['url']}\n  Verdict: {r['verdict']}  (score {r['score']}/100)\n")
        for k, v in r["checks"].items():
            print(f"  {k:24} {v}")
        print("\n  Issues:" if r["issues"] else "\n  No issues found.")
        for i in r["issues"]:
            print(f"   - {i}")
    return {"EASY": 0, "MODERATE": 1}.get(r["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
