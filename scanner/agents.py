#!/usr/bin/env python3
"""Run the three section agents (See it, Use it, Understand it) on collected evidence.

Usage:
    python scanner/agents.py <page_dir> [<page_dir> ...] [--model M] [--dry-run]

Each <page_dir> must contain evidence/ from collect.py. For every page the
three agents run in parallel. Each one gets:

    system prompt  = framework/context_shared.md + its section context.md
    user message   = its blank checklist (Page URL filled in) + only the page
                     data its section context lists + screenshots as images

The agent returns the whole checklist. Code then checks it with the same
parser and rules as report.py (one tick per list, no TODO, Score = Result x
weight, check text unchanged ...). If anything is wrong the errors are sent
back and the agent tries again (up to --retries times).

Writes <page_dir>/<section>.md and <page_dir>/agent_logs/<section>.json
(prompt text, image list, raw replies, token usage, validation errors).

The agents only ever read framework/ and the page's evidence/ folder. They
never see baseline/.

Needs ANTHROPIC_API_KEY in the environment (not needed for --dry-run).
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report  # noqa: E402  (Evan's parser and validator)

FRAMEWORK = HERE.parent / "framework"
SECTIONS = ["see_it", "use_it", "understand_it"]
DEFAULT_MODEL = "claude-sonnet-5-5"
MAX_TOKENS = 6000

# axe rules each section is told about in its context.md ("*" = prefix match).
AXE_RULES = {
    "see_it": ["image-alt", "role-img-alt", "svg-img-alt", "input-image-alt", "image-redundant-alt",
               "color-contrast", "heading-order", "page-has-heading-one", "list", "listitem",
               "definition-list", "dlitem", "td-headers-attr", "th-has-data-cells",
               "landmark-*", "region", "video-caption", "object-alt"],
    "use_it": ["button-name", "link-name", "aria-*", "nested-interactive", "tabindex", "bypass",
               "scrollable-region-focusable", "target-size", "focus-order-semantics", "frame-focusable-content",
               "skip-link"],
    "understand_it": ["label", "label-title-only", "form-field-multiple-labels", "autocomplete-valid",
                      "select-name", "input-button-name", "link-name", "html-has-lang", "html-lang-valid",
                      "valid-lang", "document-title", "empty-heading", "identical-links-same-purpose"],
}

# Phrases that break the "no human review" rule in context_shared.md.
HUMAN_REVIEW = re.compile(
    r"\b(needs?|requires?|recommend(ed)?|should be|must be)\s+(a\s+)?(manual(ly)?|human)\b"
    r"|\bmanual (check|review|verification|testing)\b|\bhuman (check|review|verification)\b",
    re.I,
)

VAGUE_LINK = re.compile(r"^(click here|here|read more|learn more|more|find out more|more info(rmation)?|"
                        r"details|view|view all|see all|see more|continue|go|link|this page)\W*$", re.I)


# ------------------------------------------------------------------ helpers

def clip(s, n: int) -> str:
    s = "" if s is None else str(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def vis(o: dict) -> str:
    v = o.get("visibility", "visible")
    return "" if v == "visible" else f"[{v}] "


def capped(lines: list[str], cap: int, what: str) -> list[str]:
    if len(lines) <= cap:
        return lines
    return lines[:cap] + [f"... {len(lines) - cap} more {what} not shown"]


def rule_match(rule_id: str, wanted: list[str]) -> bool:
    return any(rule_id == w or (w.endswith("*") and rule_id.startswith(w[:-1])) for w in wanted)


def axe_block(axe: dict, section: str) -> str:
    if "error" in axe:
        return f"axe-core could not run on this page: {axe['error']}"
    wanted = AXE_RULES[section]
    out = [f"axe-core {axe.get('version')} (WCAG 2.0/2.1/2.2 A+AA and best-practice rules)."]
    for kind in ("violations", "incomplete"):
        rules = [r for r in axe.get(kind, []) if rule_match(r["id"], wanted)]
        title = "Violations" if kind == "violations" else "Incomplete / needs review (yours to judge)"
        out.append(f"\n#### {title}")
        if not rules:
            out.append("None for this section's rules.")
        for r in rules:
            out.append(f"- **{r['id']}** ({r.get('impact')}), {r['count']} element(s): {r['help']}")
            for n in r["nodes"][:15]:
                extra = ""
                d = n.get("data")
                if isinstance(d, dict) and "contrastRatio" in d:
                    extra = (f" | ratio {d.get('contrastRatio')}:1, fg {d.get('fgColor')}, bg {d.get('bgColor')}, "
                             f"{d.get('fontSize')} {d.get('fontWeight')}, needs {d.get('expectedContrastRatio')}")
                elif isinstance(d, dict) and d.get("messageKey"):
                    extra = f" | {d['messageKey']}"
                out.append(f"  - `{clip(n['target'], 120)}` `{clip(n['html'], 200)}`{extra}")
            if r["count"] > 15:
                out.append(f"  - ... {r['count'] - 15} more")
    passed = [r["id"] for r in axe.get("passes", []) if rule_match(r["id"], wanted)]
    out.append(f"\n#### Passed (does not prove the check passes)\n{', '.join(passed) or 'none'}")
    return "\n".join(out)


def image_part(path: Path) -> dict:
    data = base64.standard_b64encode(path.read_bytes()).decode()
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}}


# ------------------------------------------------------------------ evidence per section

def build_see_it(ev: dict) -> tuple[str, list[tuple[str, Path]]]:
    p = ev["probe"]["see_it"]
    L = ["### Images and media (in page order)",
         "`alt=null` means the alt attribute is missing; `alt=\"\"` means empty (decorative)."]
    lines = []
    for im in p["images"]:
        if im["tag"] == "img":
            alt = "null" if im.get("alt") is None else json.dumps(im["alt"])
            s = f"- {vis(im)}img alt={alt} src={clip(im.get('src'), 90)} size={im['box']['w']}x{im['box']['h']}"
            if im.get("aria_hidden"):
                s += " aria-hidden"
        elif im["tag"] == "svg":
            s = f"- {vis(im)}svg title={json.dumps(im.get('title'))}{' aria-hidden' if im.get('aria_hidden') else ''} `{clip(im['html'], 160)}`"
        else:
            s = f"- {vis(im)}{im['tag']} `{clip(im['html'], 200)}`"
        if im.get("in_link"):
            ln = im["in_link"]
            s += f" — inside <{ln['tag']}> href={clip(ln.get('href'), 80)} link text={json.dumps(clip(ln.get('link_text'), 60))}"
        lines.append(s)
    L += capped(lines, 140, "images") or ["No images, SVGs or media found."]

    L += ["", "### Headings in order"]
    L += capped([f"- {vis(h)}h{h['level']}: {json.dumps(h['text'])}" + (f" (inside <{h['in_landmark']}>)" if h.get("in_landmark") else "")
                 for h in p["headings"]], 120, "headings") or ["No headings."]
    L += ["", "### Text styled like a heading but not coded as one (large or bold, short)"]
    L += [f"- {json.dumps(f['text'])} {f['font_size']} weight {f['font_weight']} `{f['html']}`" for f in p["fake_headings"]] or ["None found."]

    L += ["", f"### Lists ({len(p['lists'])} total, {p['stray_li']} <li> outside a list)"]
    bad = [x for x in p["lists"] if x["non_li_children"]]
    L += [f"- {x['tag']} with {x['non_li_children']} non-<li> children: `{x['selector']}`" for x in bad]
    L += capped([f"- <{x['tag']}> {x['items']} items{' (in nav)' if x['in_nav'] else ''}: "
                 + "; ".join(json.dumps(clip(t, 40)) for t in x["first_items"]) for x in p["lists"]], 40, "lists")

    L += ["", "### Tables"]
    L += [f"- {x['rows']} rows, {x['th']} <th>, caption={json.dumps(x['caption'])}, role={x['role']} `{clip(x['html'], 300)}`"
          for x in p["tables"]] or ["No tables."]
    L += ["", "### Landmarks"]
    L += [f"- {vis(x)}<{x['tag']}> role={x['role']} label={json.dumps(x['label'])}" + (f" nested in <{x['nested_in']}>" if x["nested_in"] else "")
          for x in p["landmarks"]] or ["No landmarks."]

    L += ["", "### axe-core findings", axe_block(ev["axe"], "see_it")]
    images = shots(ev, [("desktop", 6, "desktop 1280px"), ("w320", 3, "320px wide (reflow)"), ("zoom200", 3, "200% zoom")])
    return "\n".join(L), images


def build_use_it(ev: dict) -> tuple[str, list[tuple[str, Path]]]:
    p = ev["probe"]["use_it"]
    landmarks = ev["probe"]["see_it"]["landmarks"]
    tab = ev["tab_log"]
    L = ["### First links/buttons in the HTML (skip link check)"]
    L += [f"- {vis(x)}{json.dumps(x['text'])} href={x['href']}" + (f" target exists: {x['target_exists']}" if x["target_exists"] is not None else "")
          for x in p["first_links"]]
    L += ["", "### Landmarks"]
    L += [f"- {vis(x)}<{x['tag']}> role={x['role']} label={json.dumps(x['label'])}" for x in landmarks] or ["No landmarks."]

    n_tab = len([e for e in tab["entries"] if "tag" in e])
    L += ["", f"### Tab-order log ({n_tab} Tab presses from the top of the page; the page has about "
              f"{tab.get('focusable_on_page')} focusable elements, so this covers the first part only)",
          "`changed on focus` lists the CSS properties that differ from the element's unfocused style. "
          "Each stop has a screenshot crop of the focused element (shown below as tab_NN).",
          "`[off-screen]` means focus went to an element that is not visible in the viewport."]
    for e in tab["entries"]:
        if "note" in e:
            L.append(f"- stop {e['stop']}: {e['note']}")
            continue
        if e.get("tag") == "body":
            L.append(f"- stop {e['stop']}: focus on <body> (nothing focused)")
            continue
        s = (f"- stop {e['stop']}: <{e['tag']}>{' role=' + e['role'] if e.get('role') else ''} "
             f"{json.dumps(clip(e.get('name'), 70))}{' href=' + clip(e['href'], 60) if e.get('href') else ''}"
             f"{'' if e.get('on_screen') else ' [off-screen]'}{' [inside iframe]' if e.get('in_iframe') else ''}"
             f" | changed on focus: {', '.join(e['style_changed_on_focus']) if e.get('style_changed_on_focus') else 'nothing'}"
             f" | outline {e['focused_style'].get('outline-style')} {e['focused_style'].get('outline-width')}"
             f" | box-shadow {clip(e['focused_style'].get('box-shadow'), 50)}")
        if e.get("repeat_of_stop"):
            s += f" | same element as stop {e['repeat_of_stop']}"
        L.append(s)

    L += ["", "### Clickable-looking elements that cannot get keyboard focus (onclick or cursor:pointer, no tabindex)"]
    L += [f"- {x['reason']}: {json.dumps(x['text'])} `{x['html']}`" for x in p["clickable_not_focusable"]] or ["None found."]
    L += ["", f"### CSS rules that set outline to none/0 ({p['unreadable_stylesheets']} cross-origin stylesheets could not be read)"]
    L += [f"- `{x['selector']}` {{{x['declaration']}}}{' (targets :focus)' if x['applies_to_focus'] else ''}"
          f"{' (has a replacement style)' if x['replacement'] else ''}" for x in p["outline_none_rules"]] or ["None found in readable stylesheets."]

    L += ["", "### Interactive elements (HTML order). `focusable=no` = removed from Tab order or not natively focusable"]
    items = [x for x in p["interactive"] if x["visibility"] != "hidden"]
    hidden = len(p["interactive"]) - len(items)
    L += capped([f"- {vis(x)}<{x['tag']}>{' role=' + x['role'] if x['role'] else ''} {json.dumps(clip(x['name'], 60))}"
                 f"{' tabindex=' + x['tabindex'] if x['tabindex'] is not None else ''}"
                 f"{' aria-expanded=' + x['aria_expanded'] if x['aria_expanded'] else ''}"
                 f"{' aria-haspopup=' + x['aria_haspopup'] if x['aria_haspopup'] else ''}"
                 f"{'' if x['focusable'] else ' focusable=no'} {x['box']['w']}x{x['box']['h']}px"
                 for x in items], 160, "elements")
    L.append(f"({hidden} more are hidden with display:none/visibility:hidden, e.g. closed menus or mobile-only copies)")

    L += ["", "### Accessibility tree (Playwright ARIA snapshot)", "```yaml", clip_lines(ev["a11y_tree"], 22000), "```"]
    L += ["", "### axe-core findings", axe_block(ev["axe"], "use_it")]

    images = shots(ev, [("desktop", 1, "desktop 1280px, top of page")])
    for e in tab["entries"]:
        if e.get("screenshot"):
            note = f" ({e['screenshot_note']})" if e.get("screenshot_note") else ""
            images.append((f"tab_{e['stop']:02d}: focus on {json.dumps(clip(e.get('name'), 50))}{note}",
                           ev["dir"] / "screens" / e["screenshot"]))
    return "\n".join(L), images


def build_understand_it(ev: dict) -> tuple[str, list[tuple[str, Path]]]:
    p = ev["probe"]["understand_it"]
    meta = ev["probe"]["meta"]
    L = ["### Page basics",
         f"- `<html>` tag: `{meta['html_open_tag']}`",
         f"- lang attribute: {json.dumps(meta['html_lang'])}",
         f"- `<title>`: {json.dumps(meta['title'])}",
         "", "### Headings in order"]
    L += capped([f"- {vis(h)}h{h['level']}: {json.dumps(h['text'])}" for h in ev["probe"]["see_it"]["headings"]], 80, "headings")

    def field(f: dict) -> str:
        labels = "; ".join(f"{json.dumps(lb['text'])}{' [' + lb['visibility'] + ']' if lb['visibility'] != 'visible' else ''}"
                           f"{' (wraps input)' if lb['wraps'] else ''}" for lb in f["labels"]) or "none"
        bits = [f"<{f['tag']}{' type=' + f['type'] if f['type'] else ''}> {vis(f)}".strip(),
                f"label(s): {labels}"]
        for k in ("aria_label", "aria_labelledby", "title", "placeholder", "aria_describedby", "autocomplete"):
            if f.get(k):
                bits.append(f"{k}={json.dumps(clip(f[k], 80))}")
        if f.get("required"):
            bits.append("required")
        return "  - " + " | ".join(bits)

    L += ["", f"### Forms ({len(p['forms'])})"]
    for f in p["forms"]:
        L.append(f"- form #{f['index']} {vis(f)}method={f['method']} action={clip(f['action'], 70)}"
                 f"{' aria-label=' + json.dumps(f['aria_label']) if f['aria_label'] else ''}"
                 f"{' role=' + f['role'] if f['role'] else ''}; submit: {', '.join(json.dumps(s['name']) for s in f['submit']) or 'none'}"
                 + (f"; fieldsets: {[x['legend'] for x in f['fieldsets']]}" if f["fieldsets"] else ""))
        L += [field(x) for x in f["fields"]] or ["  - (no fields)"]
    if p["fields_outside_forms"]:
        L += ["- fields outside any <form>:"] + [field(x) for x in p["fields_outside_forms"]]
    if not p["forms"] and not p["fields_outside_forms"]:
        L.append("No forms or form fields on this page.")
    L.append(f"- CAPTCHA: {', '.join(p['captcha']) if p['captcha'] else 'none found'}")

    ft = ev["form_test"]
    L += ["", "### Form-submit test (each form submitted empty on a fresh page load)"]
    for r in ft.get("forms", []):
        if r.get("skipped") or r.get("error"):
            L.append(f"- form #{r['form_index']}: {r.get('skipped') or 'error: ' + r['error']}")
            continue
        a = r.get("after", {})
        L.append(f"- form #{r['form_index']} submitted with {json.dumps(r.get('submitted_with'))}: "
                 f"url changed={r.get('url_changed')}{' → ' + clip(r['url_after'], 80) if r.get('url_after') else ''}; "
                 f"invalid fields={len(a.get('invalid', []))}; alerts={a.get('alerts') or 'none'}"
                 + (f"; NOTE: {r['note']}" if r.get("note") else ""))
        for x in a.get("invalid", [])[:6]:
            L.append(f"  - `{clip(x['html'], 120)}` browser message={json.dumps(x['message'])}"
                     f"{' aria-invalid=' + x['aria_invalid'] if x.get('aria_invalid') else ''}"
                     f"{' describedby=' + json.dumps(x['describedby']) if x.get('describedby') else ''}")
    if not ft.get("forms"):
        L.append("No forms were tested.")
    L += ["", "### Changing a <select> or radio button"]
    L += [f"- {c['control']} #{c['index']}: " + (c.get("skipped") or c.get("error") or
          f"url changed={c.get('url_changed')}, dialog opened={c.get('dialog_opened')}") + f" `{clip(c.get('html'), 120)}`"
          for c in ft.get("changes", [])] or ["No selects or radio buttons."]

    links = p["links"]
    by_text = defaultdict(set)
    for ln in links:
        if ln["visibility"] != "hidden":
            by_text[ln["name"].strip().lower()].add(ln["href"])
    L += ["", f"### Links ({len(links)} total)", "#### Same link name going to different places"]
    dup = [(t, h) for t, h in by_text.items() if len(h) > 1]
    L += [f"- {json.dumps(t)} → {len(h)} different URLs: " + ", ".join(clip(u, 60) for u in sorted(h)[:4]) for t, h in dup] or ["None."]
    L += ["#### Vague, empty or URL-like link names"]
    weak = [ln for ln in links if ln["visibility"] != "hidden" and
            (not ln["name"].strip() or VAGUE_LINK.match(ln["name"].strip()) or re.match(r"^(https?://|www\.)", ln["name"].strip()))]
    L += [f"- {vis(ln)}text={json.dumps(ln['text'])} name={json.dumps(ln['name'])} href={clip(ln['href'], 80)}" for ln in weak] or ["None."]
    L += ["#### All links (text | accessible name if different | destination)"]
    L += capped([f"- {vis(ln)}{json.dumps(ln['text'])}"
                 + (f" | name {json.dumps(ln['name'])}" if ln["name"] != ln["text"] else "")
                 + f" | {clip(ln['href'], 90)}" + (" (image only)" if ln["only_image"] else "")
                 + (" (new window)" if ln["new_window"] else "")
                 for ln in links], 260, "links")

    L += ["", "### axe-core findings", axe_block(ev["axe"], "understand_it")]
    images = shots(ev, [("desktop", 1, "desktop 1280px, top of page")])
    for r in ft.get("forms", []):
        if r.get("screenshot"):
            images.append((f"form #{r['form_index']} after empty submit", ev["dir"] / "screens" / r["screenshot"]))
    return "\n".join(L), images


BUILDERS = {"see_it": build_see_it, "use_it": build_use_it, "understand_it": build_understand_it}


def shots(ev: dict, wanted: list[tuple[str, int, str]]) -> list[tuple[str, Path]]:
    out = []
    s = ev["collect"]["screenshots"]
    for key, n, label in wanted:
        files = [f for f in s.get(key, []) if f.endswith(".jpg")]
        for i, f in enumerate(files[:n]):
            out.append((f"{f}: {label}, part {i + 1} of {len(files)} (top to bottom)", ev["dir"] / "screens" / f))
        notes = [f for f in s.get(key, []) if not f.endswith(".jpg")]
        if notes or len(files) > n:
            out.append((f"note: {key} screenshots shown cover only part of the page. {' '.join(notes)}", None))
    return out


def clip_lines(text: str, n: int) -> str:
    if len(text) <= n:
        return text
    cut = text[:n].rsplit("\n", 1)[0]
    return cut + f"\n# ... accessibility tree cut here ({len(text) - len(cut):,} more characters)"


def load_evidence(page_dir: Path) -> dict:
    d = page_dir / "evidence"
    rd = lambda n: json.loads((d / n).read_text(encoding="utf-8"))  # noqa: E731
    return {
        "dir": d, "collect": rd("collect.json"), "probe": rd("probe.json"), "axe": rd("axe.json"),
        "tab_log": rd("tab_log.json"), "form_test": rd("form_test.json"),
        "a11y_tree": (d / "a11y_tree.yaml").read_text(encoding="utf-8"),
    }


# ------------------------------------------------------------------ prompts

def system_prompt(section: str) -> str:
    shared = (FRAMEWORK / "context_shared.md").read_text(encoding="utf-8")
    ctx = (FRAMEWORK / "sections" / section / "context.md").read_text(encoding="utf-8")
    return f"{shared}\n\n---\n\n{ctx}"


def blank_checklist(section: str, url: str) -> str:
    text = (FRAMEWORK / "sections" / section / "checklist.md").read_text(encoding="utf-8")
    return text.replace("Page URL: TODO", f"Page URL: {url}", 1)


def user_content(section: str, ev: dict) -> tuple[list[dict], str, list[str]]:
    url = ev["collect"]["final_url"]
    evidence, images = BUILDERS[section](ev)
    c = ev["collect"]
    intro = (
        f"Review this page for your section only.\n\nPage URL: {url}\n"
        f"Collected {c['collected']} with Playwright (Chromium, 1280x900 window) and axe-core {c.get('axe_version')}.\n"
        "Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the "
        "mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.\n"
        + (f"Collection warnings: {'; '.join(c['warnings'])}\n" if c.get("warnings") else "")
        + "\n## Your checklist\n\n"
        "Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. "
        "Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.\n\n"
        f"<checklist>\n{blank_checklist(section, url)}\n</checklist>\n\n"
        f"## Page data\n\n{evidence}\n\n## Screenshots\n"
    )
    parts: list[dict] = [{"type": "text", "text": intro}]
    names = []
    for label, path in images:
        if path is None:
            parts.append({"type": "text", "text": f"({label})"})
            continue
        if not path.exists():
            continue
        parts.append({"type": "text", "text": f"Image {label}:"})
        parts.append(image_part(path))
        names.append(path.name)
    parts.append({"type": "text", "text": "Now return the completed checklist between <checklist> and </checklist>."})
    text_only = "\n".join(p["text"] if p["type"] == "text" else "[image]" for p in parts)
    return parts, text_only, names


# ------------------------------------------------------------------ checking a reply

def extract(reply: str) -> str | None:
    m = re.search(r"<checklist>\s*(.*?)\s*</checklist>", reply, re.S)
    if not m:
        return None
    body = m.group(1).strip()
    body = re.sub(r"^```(?:markdown|md)?\s*\n|\n```\s*$", "", body)
    return body.strip() + "\n"


def check(text: str, section: str, url: str) -> list[str]:
    templates = report.load_templates(FRAMEWORK)
    cl = report.parse_checklist(text, section)
    report.validate(cl, templates.get(section))
    errors = list(cl.errors)
    if cl.url != url:
        errors.append(f"Page URL must be exactly {url}")
    for c in cl.checks:
        for name in ("evidence", "fix"):
            if HUMAN_REVIEW.search(getattr(c, name) or ""):
                errors.append(f"{c.id}: {name.title()} asks for a manual or human check, which the rules forbid. "
                              "Commit to your judgment and use Confidence instead")
        if c.result in ("Partial", "Fail") and c.fix.strip().lower().rstrip(".") == "none":
            errors.append(f"{c.id}: a {c.result} needs a specific Fix, not 'None'")
    # The framework says to write a bare `None` when everything passed; report.py only collects numbered lines.
    no_fixes = re.search(r"^## Section priorities\b.*?^None\s*$", text, re.M | re.S)
    if (not cl.priorities and not no_fixes) or any("TODO" in p for p in cl.priorities):
        errors.append("Section priorities not filled in")
    return errors


# ------------------------------------------------------------------ running an agent

def run_agent(client, model: str, page_dir: Path, section: str, ev: dict, retries: int, dry_run: bool) -> dict:
    url = ev["collect"]["final_url"]
    system = system_prompt(section)
    content, text_only, image_names = user_content(section, ev)
    logs = page_dir / "agent_logs"
    logs.mkdir(exist_ok=True)
    rec = {"section": section, "model": model, "url": url, "images": image_names,
           "prompt_chars": len(system) + len(text_only), "attempts": []}
    if dry_run:
        (logs / f"{section}.prompt.md").write_text(f"# SYSTEM\n\n{system}\n\n# USER\n\n{text_only}", encoding="utf-8")
        rec["dry_run"] = True
        return rec

    messages = [{"role": "user", "content": content}]
    final = None
    for attempt in range(retries + 1):
        t = time.time()
        resp = call(client, model, system, messages)
        reply = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
        filled = extract(reply)
        errors = ["no <checklist> ... </checklist> block in the reply"] if filled is None else check(filled, section, url)
        rec["attempts"].append({
            "seconds": round(time.time() - t, 1), "stop_reason": resp.stop_reason,
            "input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens,
            "errors": errors, "reply": reply,
        })
        if filled is not None:
            final = filled
        if not errors:
            break
        messages += [{"role": "assistant", "content": reply},
                     {"role": "user", "content": "Your checklist breaks these rules:\n- " + "\n- ".join(errors)
                      + "\n\nFix them and return the complete checklist again between <checklist> and </checklist>."}]

    rec["valid"] = not rec["attempts"][-1]["errors"]
    if final is not None:
        (page_dir / f"{section}.md").write_text(final, encoding="utf-8")
    (logs / f"{section}.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    return rec


def call(client, model: str, system: str, messages: list[dict]):
    import anthropic
    extra = {"temperature": 0}
    for i in range(4):
        try:
            return client.messages.create(model=model, max_tokens=MAX_TOKENS, system=system,
                                          messages=messages, **extra)
        except anthropic.BadRequestError as e:
            if "temperature" in str(e) and extra:
                extra = {}  # some models don't accept temperature; use the default
                continue
            raise
        except (anthropic.RateLimitError, anthropic.APIConnectionError, anthropic.InternalServerError) as e:
            if i == 3:
                raise
            wait = 15 * (i + 1)
            print(f"  [agents] {type(e).__name__}, retrying in {wait}s", file=sys.stderr)
            time.sleep(wait)


def run_pages(page_dirs: list[Path], model: str = DEFAULT_MODEL, retries: int = 2,
              workers: int = 3, dry_run: bool = False, sections: list[str] | None = None) -> list[dict]:
    client = None
    if not dry_run:
        import anthropic
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise SystemExit("error: set ANTHROPIC_API_KEY (or use --dry-run)")
        client = anthropic.Anthropic()
    jobs = []
    for d in page_dirs:
        ev = load_evidence(d)
        for s in sections or SECTIONS:
            jobs.append((d, s, ev))
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(run_agent, client, model, d, s, ev, retries, dry_run): (d, s) for d, s, ev in jobs}
        for f in as_completed(futs):
            d, s = futs[f]
            try:
                r = f.result()
            except Exception as e:  # keep the other agents going
                r = {"section": s, "error": f"{type(e).__name__}: {e}"}
            r["page"] = d.name
            results.append(r)
            status = ("prompt written" if r.get("dry_run") else "ERROR " + r["error"] if r.get("error")
                      else f"ok in {len(r['attempts'])} attempt(s)" if r.get("valid")
                      else f"still invalid after {len(r['attempts'])} attempts")
            print(f"  [agents] {d.name}/{s}: {status}", file=sys.stderr, flush=True)
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page_dirs", nargs="+", type=Path)
    ap.add_argument("--model", default=os.environ.get("SCANNER_MODEL", DEFAULT_MODEL))
    ap.add_argument("--retries", type=int, default=2, help="extra attempts when a checklist breaks the rules")
    ap.add_argument("--workers", type=int, default=3, help="agents running at the same time")
    ap.add_argument("--section", choices=SECTIONS, action="append", help="only run this section (repeatable)")
    ap.add_argument("--dry-run", action="store_true", help="write the prompts to agent_logs/ without calling the API")
    a = ap.parse_args()
    res = run_pages(a.page_dirs, a.model, a.retries, a.workers, a.dry_run, a.section)
    return 0 if all(r.get("dry_run") or r.get("valid") for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
