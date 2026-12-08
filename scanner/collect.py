#!/usr/bin/env python3
"""Collect the evidence the three agents use for one page.

Usage:
    python scanner/collect.py <url> <out_dir> [--tab-stops 30] [--timeout 45] [--headed]

Writes into <out_dir>:

    page.html              rendered DOM (after JavaScript and lazy loading)
    probe.json             images, headings, landmarks, links, forms, focusable
                           elements, outline:none CSS rules ... (page_probe.js)
    a11y_tree.yaml         Playwright accessibility (ARIA) snapshot
    axe.json               axe-core violations, incomplete and passes
    tab_log.json           Tab-order log: one entry per Tab press
    form_test.json         empty-submit test per form + select/radio change test
    screens/               desktop_*.jpg, w320_*.jpg, zoom200_*.jpg (page tiles),
                           tab_NN.jpg (each focused element), form_N.jpg
    collect.json           summary: url, time, browser, timings, warnings

Safety: during the form tests every non-GET request is aborted, so nothing is
ever posted to the site.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import Error as PWError
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PWTimeout
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
AXE_JS = HERE / "vendor" / "axe.min.js"
PROBE_JS = (HERE / "page_probe.js").read_text(encoding="utf-8")

DESKTOP = {"width": 1280, "height": 900}
TILE_H = {"desktop": 1600, "w320": 1600, "zoom200": 1600}  # CSS px per tile
MAX_TILES = 6
UA_NOTE = "accessibility-evaluator (CIS 3000 student project)"

AXE_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]

SCROLL_JS = """
async () => {
  const delay = ms => new Promise(r => setTimeout(r, ms));
  let last = -1;
  for (let i = 0; i < 40 && document.body && document.body.scrollHeight !== last; i++) {
    last = document.body.scrollHeight;
    window.scrollTo(0, last);
    await delay(300);
  }
  window.scrollTo(0, 0);
}
"""

# Read the focused element at each Tab stop and compare its styles with the
# unfocused styles recorded before tabbing started.
FOCUS_JS = """
(before) => {
  let el = document.activeElement;
  let frame = null;
  while (el && el.tagName === 'IFRAME') {
    try { frame = el; el = el.contentDocument.activeElement; } catch (e) { break; }
  }
  if (!el || el === document.body || el === document.documentElement) return {tag: 'body'};
  const r = el.getBoundingClientRect();
  const s = getComputedStyle(el);
  const props = ['outline-style','outline-width','outline-color','outline-offset','box-shadow',
                 'border-color','border-width','background-color','color','text-decoration-line'];
  const now = {};
  for (const p of props) now[p] = s.getPropertyValue(p);
  const ix = el.getAttribute('data-a11y-ix');
  const prev = ix !== null ? before[ix] : null;
  const changed = prev ? props.filter(p => prev[p] !== now[p]) : null;
  const visible = r.width > 1 && r.height > 1 && s.visibility !== 'hidden' &&
                  r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth;
  const t = (el.innerText || el.value || '').replace(/\\s+/g, ' ').trim();
  let name = el.getAttribute('aria-label') || t || el.getAttribute('title') || el.getAttribute('alt') || '';
  if (!name) { const i = el.querySelector('img[alt]'); if (i) name = i.alt; }
  const c = el.cloneNode(false); c.removeAttribute('style'); c.removeAttribute('srcset');
  let tag = c.outerHTML; tag = tag.slice(0, tag.indexOf('>') + 1).slice(0, 300);
  return {
    tag: el.tagName.toLowerCase(), role: el.getAttribute('role'), name: name.slice(0, 120),
    href: el.getAttribute('href'), ix: ix === null ? null : +ix, in_iframe: !!frame,
    html: tag, viewport_box: {x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height)},
    on_screen: visible, focus_visible_match: el.matches(':focus-visible'),
    focused_style: now, style_changed_on_focus: changed,
  };
}
"""

SNAPSHOT_STYLES_JS = """
() => {
  const props = ['outline-style','outline-width','outline-color','outline-offset','box-shadow',
                 'border-color','border-width','background-color','color','text-decoration-line'];
  const out = {};
  for (const el of document.querySelectorAll('[data-a11y-ix]')) {
    const s = getComputedStyle(el); const o = {};
    for (const p of props) o[p] = s.getPropertyValue(p);
    out[el.getAttribute('data-a11y-ix')] = o;
  }
  return out;
}
"""


DIALOGS_JS = """() => [...document.querySelectorAll('dialog[open], [role=dialog], [aria-modal=true]')]
    .filter(e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden').length"""


def log(msg: str) -> None:
    print(f"  [collect] {msg}", file=sys.stderr, flush=True)


def load(page: Page, url: str, timeout_s: int, warnings: list[str]) -> None:
    page.goto(url, wait_until="domcontentloaded", timeout=timeout_s * 1000)
    try:
        page.wait_for_load_state("networkidle", timeout=15000)
    except PWTimeout:
        warnings.append("network never went idle; used what had rendered")
    try:
        page.evaluate(SCROLL_JS)
        page.wait_for_load_state("networkidle", timeout=5000)
    except (PWTimeout, PWError):
        pass
    page.wait_for_timeout(500)


def tiles(page: Page, prefix: str, out: Path, tile_h: int) -> list[str]:
    """Full-page screenshot cut into tiles so the model sees them at readable size."""
    height = page.evaluate("() => document.documentElement.scrollHeight")
    width = page.viewport_size["width"]
    files = []
    y, n = 0, 0
    while y < height and n < MAX_TILES:
        h = min(tile_h, height - y)
        name = f"{prefix}_{n + 1}.jpg"
        page.screenshot(path=str(out / name), full_page=True, type="jpeg", quality=75,
                        clip={"x": 0, "y": y, "width": width, "height": h})
        files.append(name)
        y += tile_h
        n += 1
    if y < height:
        files.append(f"(page continues: only the first {y}px of {height}px were captured)")
    return files


def run_axe(page: Page) -> dict:
    page.add_script_tag(path=str(AXE_JS))
    raw = page.evaluate(
        """async (tags) => {
            const r = await axe.run(document, {runOnly: {type: 'tag', values: tags},
                                               resultTypes: ['violations', 'incomplete']});
            const node = n => ({target: n.target.join(' '), html: n.html.slice(0, 300),
                                summary: (n.failureSummary || '').slice(0, 400),
                                data: (n.any.concat(n.all, n.none).find(c => c.data) || {}).data || null});
            const rule = (x, keepNodes) => ({id: x.id, impact: x.impact, help: x.help, tags: x.tags,
                                   count: x.nodes.length, nodes: keepNodes ? x.nodes.slice(0, 25).map(node) : []});
            return {version: axe.version,
                    violations: r.violations.map(x => rule(x, true)),
                    incomplete: r.incomplete.map(x => rule(x, true)),
                    passes: r.passes.map(x => rule(x, false)),
                    inapplicable: r.inapplicable.map(x => x.id)};
        }""",
        AXE_TAGS,
    )
    return raw


def tab_log(page: Page, stops: int, out: Path) -> dict:
    before = page.evaluate(SNAPSHOT_STYLES_JS)
    # Start from the top of the document with nothing focused, like a fresh page load.
    page.evaluate("() => { window.scrollTo(0, 0); if (document.activeElement) document.activeElement.blur(); }")
    entries, seen = [], {}
    vw, vh = DESKTOP["width"], DESKTOP["height"]
    url0 = page.url
    for i in range(1, stops + 1):
        page.keyboard.press("Tab")
        page.wait_for_timeout(250)
        if page.url != url0:
            entries.append({"stop": i, "note": f"pressing Tab changed the page URL to {page.url}"})
            break
        try:
            info = page.evaluate(FOCUS_JS, before)
        except PWError as e:
            entries.append({"stop": i, "note": f"page navigated or reloaded while tabbing: {str(e).splitlines()[0][:120]}"})
            break
        info["stop"] = i
        key = (info.get("ix"), info.get("html"))
        if info["tag"] != "body" and key in seen:
            info["repeat_of_stop"] = seen[key]
        else:
            seen[key] = i
        b = info.get("viewport_box")
        name = f"tab_{i:02d}.jpg"
        if b and info.get("on_screen"):
            pad = 50
            x0, y0 = max(0, b["x"] - pad), max(0, b["y"] - pad)
            x1, y1 = min(vw, b["x"] + b["w"] + pad), min(vh, b["y"] + b["h"] + pad)
            if x1 - x0 > 4 and y1 - y0 > 4:
                page.screenshot(path=str(out / name), type="jpeg", quality=80,
                                clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})
                info["screenshot"] = name
        if "screenshot" not in info:
            page.screenshot(path=str(out / name), type="jpeg", quality=60)
            info["screenshot"] = name
            info["screenshot_note"] = "focused element not on screen; full viewport shown"
        entries.append(info)
    return {"stops_requested": stops, "entries": entries}


def form_tests(browser, url: str, timeout_s: int, n_forms: int, out: Path, warnings: list[str]) -> dict:
    """Submit each form empty, and change each <select>/radio group, on a fresh page each time."""
    result = {"forms": [], "changes": []}

    def fresh() -> Page:
        ctx = browser.new_context(viewport=DESKTOP)
        p = ctx.new_page()
        # Never send anything to the server: block every non-GET request.
        p.route("**/*", lambda r: r.abort() if r.request.method != "GET" else r.continue_())
        load(p, url, timeout_s, [])
        return p

    STATE_JS = """() => ({
        invalid: [...document.querySelectorAll(':invalid, [aria-invalid=true]')].filter(e => e.tagName !== 'FORM')
                 .slice(0, 15).map(e => ({html: e.outerHTML.slice(0, 200), message: e.validationMessage || null,
                                         aria_invalid: e.getAttribute('aria-invalid'),
                                         describedby: e.getAttribute('aria-describedby') ?
                                           e.getAttribute('aria-describedby').split(' ').map(i => (document.getElementById(i)||{}).innerText || '').join(' ').slice(0, 200) : null})),
        alerts: [...document.querySelectorAll('[role=alert], [aria-live], .error, .errors, .invalid-feedback, .field-validation-error')]
                 .map(e => (e.innerText || '').trim()).filter(Boolean).slice(0, 10).map(t => t.slice(0, 200)),
        dialogs: [...document.querySelectorAll('dialog[open], [role=dialog], [aria-modal=true]')].filter(e => e.getClientRects().length).length,
    })"""

    for i in range(n_forms):
        rec = {"form_index": i}
        try:
            p = fresh()
            form = p.locator("form").nth(i)
            if not form.is_visible():
                rec["skipped"] = "form is not visible"
                result["forms"].append(rec)
                p.context.close()
                continue
            # Only requests to the form's own destination count as a blocked submission,
            # not analytics beacons that fire when the button is clicked.
            action_host = urlparse(form.evaluate("f => f.action") or p.url).netloc
            posts = []
            p.on("request", lambda r: posts.append(f"{r.method} {r.url[:150]}")
                 if r.method != "GET" and urlparse(r.url).netloc == action_host else None)
            rec["before"] = p.evaluate(STATE_JS)
            url_before = p.url
            submit = form.locator("[type=submit], button:not([type]), input[type=image]").first
            try:
                if submit.count() and submit.is_visible():
                    rec["submitted_with"] = (submit.inner_text(timeout=2000) or submit.get_attribute("value") or "").strip()[:80]
                    submit.click(timeout=5000)
                else:
                    rec["submitted_with"] = "form.requestSubmit() (no visible submit button)"
                    form.evaluate("f => f.requestSubmit ? f.requestSubmit() : f.submit()")
            except (PWTimeout, PWError) as e:
                rec["submit_error"] = str(e).splitlines()[0][:200]
            p.wait_for_timeout(2000)
            rec["url_changed"] = p.url != url_before
            rec["url_after"] = p.url if rec["url_changed"] else None
            rec["blocked_requests"] = posts[:5]
            if posts:
                rec["note"] = ("the scanner blocked this submission (non-GET request), so the form never "
                               "reached the server; judge client-side validation only")
            rec["after"] = p.evaluate(STATE_JS)
            try:
                form = p.locator("form").nth(i)
                if not rec["url_changed"] and form.count() and form.is_visible():
                    form.scroll_into_view_if_needed(timeout=3000)
                    form.screenshot(path=str(out / f"form_{i}.jpg"), type="jpeg", quality=75, timeout=5000)
                else:
                    p.screenshot(path=str(out / f"form_{i}.jpg"), type="jpeg", quality=60)
                rec["screenshot"] = f"form_{i}.jpg"
            except (PWTimeout, PWError):
                pass
            p.context.close()
        except (PWTimeout, PWError) as e:
            rec["error"] = str(e).splitlines()[0][:200]
        result["forms"].append(rec)

    # Does changing a <select> or radio button do something unexpected (WCAG 3.2.2)?
    try:
        p = fresh()
        n_sel = min(p.locator("select:visible").count(), 4)
        n_rad = min(p.locator("input[type=radio]:visible").count(), 3)
        p.context.close()
    except (PWTimeout, PWError) as e:
        warnings.append(f"select/radio test skipped: {str(e).splitlines()[0][:150]}")
        n_sel = n_rad = 0
    for kind, sel, n in (("select", "select:visible", n_sel), ("radio", "input[type=radio]:visible", n_rad)):
        for i in range(n):
            rec = {"control": kind, "index": i}
            try:
                p = fresh()
                el = p.locator(sel).nth(i)
                rec["html"] = el.evaluate("e => e.outerHTML.slice(0, 200)")
                before = p.url
                dialogs_before = p.evaluate(DIALOGS_JS)
                if kind == "select":
                    vals = el.evaluate("e => [...e.options].map(o => o.value)")
                    cur = el.input_value()
                    other = next((v for v in vals if v != cur), None)
                    if other is None:
                        rec["skipped"] = "only one option"
                    else:
                        el.select_option(other, timeout=3000)
                else:
                    el.check(timeout=3000, force=True)
                p.wait_for_timeout(1500)
                rec["url_changed"] = p.url != before
                rec["dialog_opened"] = (not rec["url_changed"]) and p.evaluate(DIALOGS_JS) > dialogs_before
                p.context.close()
            except (PWTimeout, PWError) as e:
                rec["error"] = str(e).splitlines()[0][:200]
            result["changes"].append(rec)
    return result


def collect(url: str, out: Path, tab_stops: int = 30, timeout_s: int = 45, headed: bool = False) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    screens = out / "screens"
    screens.mkdir(exist_ok=True)
    warnings: list[str] = []
    timings: dict[str, float] = {}
    t0 = time.time()

    def lap(name: str, start: float) -> None:
        timings[name] = round(time.time() - start, 1)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not headed)
        try:
            ctx = browser.new_context(viewport=DESKTOP)
            page = ctx.new_page()
            s = time.time()
            load(page, url, timeout_s, warnings)
            final_url = page.url
            (out / "page.html").write_text(page.content(), encoding="utf-8")
            lap("load", s)

            s = time.time()
            probe = page.evaluate(PROBE_JS)
            (out / "probe.json").write_text(json.dumps(probe, indent=1), encoding="utf-8")
            try:
                tree = page.locator("body").aria_snapshot(timeout=30000)
            except (PWTimeout, PWError) as e:
                tree = f"(accessibility snapshot failed: {str(e).splitlines()[0]})"
                warnings.append("accessibility snapshot failed")
            (out / "a11y_tree.yaml").write_text(tree, encoding="utf-8")
            lap("probe", s)

            s = time.time()
            try:
                axe = run_axe(page)
            except PWError as e:
                axe = {"error": str(e).splitlines()[0]}
                warnings.append("axe-core failed to run (page may block injected scripts)")
            (out / "axe.json").write_text(json.dumps(axe, indent=1), encoding="utf-8")
            lap("axe", s)

            s = time.time()
            shots = {"desktop": tiles(page, "desktop", screens, TILE_H["desktop"])}
            lap("screens_desktop", s)

            s = time.time()
            tabs = tab_log(page, tab_stops, screens)
            tabs["focusable_on_page"] = probe["use_it"]["focusable_count"]
            (out / "tab_log.json").write_text(json.dumps(tabs, indent=1), encoding="utf-8")
            lap("tab_log", s)
            ctx.close()

            # 320px wide (reflow) and 200% zoom (1280px window at 2x = 640 CSS px).
            s = time.time()
            for key, vp, scale in (("w320", {"width": 320, "height": 800}, 1), ("zoom200", {"width": 640, "height": 450}, 2)):
                c = browser.new_context(viewport=vp, device_scale_factor=scale)
                p = c.new_page()
                try:
                    load(p, final_url, timeout_s, [])
                    shots[key] = tiles(p, key, screens, TILE_H[key] // scale)
                    shots[key + "_horizontal_scroll"] = p.evaluate(
                        "() => document.documentElement.scrollWidth > window.innerWidth + 1")
                except (PWTimeout, PWError) as e:
                    warnings.append(f"{key} screenshots failed: {str(e).splitlines()[0][:150]}")
                    shots[key] = []
                c.close()
            lap("screens_responsive", s)

            s = time.time()
            n_forms = min(len(probe["understand_it"]["forms"]), 5)
            forms = form_tests(browser, final_url, timeout_s, n_forms, screens, warnings)
            (out / "form_test.json").write_text(json.dumps(forms, indent=1), encoding="utf-8")
            lap("form_test", s)
        finally:
            browser.close()

    summary = {
        "url": url,
        "final_url": final_url,
        "collected": datetime.now().isoformat(timespec="seconds"),
        "browser": "chromium (Playwright)",
        "axe_version": axe.get("version"),
        "tab_stops": tab_stops,
        "screenshots": shots,
        "warnings": warnings,
        "timings_s": timings,
        "total_s": round(time.time() - t0, 1),
    }
    (out / "collect.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    return summary


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--tab-stops", type=int, default=30, help="how many times to press Tab (default 30)")
    ap.add_argument("--timeout", type=int, default=45, help="page load timeout in seconds")
    ap.add_argument("--headed", action="store_true", help="show the browser")
    a = ap.parse_args()
    url = a.url if "://" in a.url else "https://" + a.url
    try:
        s = collect(url, a.out_dir, a.tab_stops, a.timeout, a.headed)
    except (PWTimeout, PWError) as e:
        print(f"error: could not load {url}: {str(e).splitlines()[0]}", file=sys.stderr)
        return 1
    print(json.dumps(s, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
