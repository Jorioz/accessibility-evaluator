#!/usr/bin/env python3
"""Merge filled-in checklists, calculate scores and write a report.

Usage:
    python scanner/report.py <site_dir> [-o OUT_DIR] [--framework DIR]

<site_dir> holds one folder per page, each with the three filled checklists:

    <site_dir>/<page>/see_it.md
    <site_dir>/<page>/use_it.md
    <site_dir>/<page>/understand_it.md

This is the layout of both baseline/<site>/ and a scan in runs/<run>/, so the
same script scores the human baseline and the agent output.

Writes report.md (readable report) and scores.json (all parsed results, used
later to compare a run against the baseline) to OUT_DIR (default: <site_dir>).

Exit code: 0 if every checklist was valid, 1 if any problem was found
(missing tick, leftover TODO, changed check text, ...). The report is still
written so the problems can be inspected.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path

SECTIONS = [("see_it", "See it"), ("use_it", "Use it"), ("understand_it", "Understand it")]
RESULT_POINTS = {"Pass": 1.0, "Partial": 0.5, "Fail": 0.0, "N/A": None}
IMPACT_WEIGHT = {"High": 3, "Medium": 2, "Low": 1}
CONFIDENCES = ["High", "Medium", "Low"]

DEFAULT_FRAMEWORK = Path(__file__).resolve().parent.parent / "framework"

CHECK_HEADER = re.compile(r"^### ([A-Z]\d+): (.+)$")
FIELD = re.compile(r"^- (?:\*\*)?([A-Za-z ]+?)(?::\*\*|\*\*|:)\s*(.*)$")
BOX = re.compile(r"^\s+- \[([ xX])\] (.+?)\s*$")
PRIORITY = re.compile(r"^\d+\.\s+(.*)$")


@dataclass
class Check:
    id: str
    question: str
    section: str
    impact: str = ""
    weight: int = 0
    wcag: str = ""
    test_method: str = ""
    who: str = ""
    result: str | None = None
    confidence: str | None = None
    score_field: str = ""
    evidence: str = ""
    fix: str = ""
    points: float | None = None  # result points x weight, None for N/A or invalid


@dataclass
class Checklist:
    section: str
    url: str = ""
    checks: list[Check] = field(default_factory=list)
    priorities: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- parsing

def parse_checklist(text: str, section: str) -> Checklist:
    """Parse one checklist Markdown file (blank template or filled in)."""
    cl = Checklist(section=section)
    current: Check | None = None
    boxes: str | None = None  # "result" / "confidence" while reading a tick list
    last_field: str | None = None  # for continuation lines of Evidence/Fix
    in_priorities = False

    for raw in text.splitlines():
        line = raw.rstrip()

        if line.startswith("Page URL:"):
            cl.url = line.split(":", 1)[1].strip()
            continue
        if line.startswith("## Section priorities"):
            current, boxes, last_field, in_priorities = None, None, None, True
            continue
        if in_priorities:
            m = PRIORITY.match(line.strip())
            if m:
                cl.priorities.append(m.group(1).strip())
            continue

        m = CHECK_HEADER.match(line)
        if m:
            current = Check(id=m.group(1), question=m.group(2).strip(), section=section)
            cl.checks.append(current)
            boxes = last_field = None
            continue
        if current is None:
            continue

        m = BOX.match(line)
        if m and boxes:
            if m.group(1).lower() == "x":
                if getattr(current, boxes) is not None:
                    cl.errors.append(f"{current.id}: more than one {boxes.title()} box ticked")
                    setattr(current, boxes, "MULTIPLE")  # not scored
                else:
                    setattr(current, boxes, m.group(2))
            continue

        m = FIELD.match(line)
        if m:
            name, value = m.group(1).strip().lower(), m.group(2).strip()
            boxes = last_field = None
            if name == "impact":
                current.impact = value.split(" ")[0]
                current.weight = IMPACT_WEIGHT.get(current.impact, 0)
            elif name == "wcag":
                current.wcag = value
            elif name == "test method":
                current.test_method = value
            elif name == "who it affects":
                current.who = value
            elif name == "result":
                boxes = "result"
            elif name == "confidence":
                boxes = "confidence"
            elif name == "score":
                current.score_field = value
            elif name in ("evidence", "fix"):
                setattr(current, name, value)
                last_field = name
            continue

        # Continuation line of a multi-line Evidence or Fix.
        if last_field and line.strip() and not line.startswith("#"):
            setattr(current, last_field, getattr(current, last_field) + " " + line.strip())

    return cl


def validate(cl: Checklist, template: Checklist | None) -> None:
    """Score each check and record anything that breaks the framework rules."""
    if not cl.url or cl.url == "TODO":
        cl.errors.append("Page URL is missing")

    if template:
        want = [(c.id, c.question, c.impact, c.wcag, c.test_method) for c in template.checks]
        got = [(c.id, c.question, c.impact, c.wcag, c.test_method) for c in cl.checks]
        if [w[0] for w in want] != [g[0] for g in got]:
            cl.errors.append(
                f"check IDs {[g[0] for g in got]} do not match the framework {[w[0] for w in want]}"
            )
        else:
            for w, g in zip(want, got):
                if w != g:
                    cl.errors.append(f"{g[0]}: check text, impact, WCAG or test method was changed")
            # The framework is the source of truth for impact, so score with its weight.
            for t, c in zip(template.checks, cl.checks):
                c.impact, c.weight = t.impact, t.weight

    for c in cl.checks:
        if c.result is None:
            cl.errors.append(f"{c.id}: no Result ticked")
        elif c.result not in RESULT_POINTS and c.result != "MULTIPLE":
            cl.errors.append(f"{c.id}: unknown Result '{c.result}'")
        if c.confidence is None:
            cl.errors.append(f"{c.id}: no Confidence ticked")
        elif c.confidence not in CONFIDENCES and c.confidence != "MULTIPLE":
            cl.errors.append(f"{c.id}: unknown Confidence '{c.confidence}'")
        if not c.weight:
            cl.errors.append(f"{c.id}: unknown Impact '{c.impact}'")
        for name in ("score_field", "evidence", "fix"):
            value = getattr(c, name)
            if not value or "TODO" in value:
                cl.errors.append(f"{c.id}: {name.replace('_field', '').title()} not filled in")

        pts = RESULT_POINTS.get(c.result or "")
        if pts is not None and c.weight:
            c.points = pts * c.weight
        # The Score the reviewer wrote should match what we calculate.
        if c.result in RESULT_POINTS and c.weight and c.score_field and "TODO" not in c.score_field:
            expected = "N/A" if c.points is None else fmt(c.points)
            written = c.score_field.strip().rstrip(".")
            if written != expected and not (
                c.points is not None and _num(written) == c.points
            ):
                cl.errors.append(
                    f"{c.id}: Score field says '{c.score_field}' but {c.result} x {c.weight} = {expected}"
                )


def _num(s: str) -> float | None:
    try:
        return float(s)
    except ValueError:
        return None


def fmt(x: float) -> str:
    return str(int(x)) if float(x).is_integer() else f"{x:g}"


# ---------------------------------------------------------------- scoring

def load_templates(framework: Path) -> dict[str, Checklist]:
    out = {}
    for key, _ in SECTIONS:
        path = framework / "sections" / key / "checklist.md"
        if path.exists():
            out[key] = parse_checklist(path.read_text(encoding="utf-8"), key)
    return out


def score_page(page_dir: Path, templates: dict[str, Checklist]) -> dict:
    """Merge the three checklists for one page and total the scores."""
    page = {"page": page_dir.name, "url": "", "sections": {}, "errors": []}
    earned_total = max_total = full_total = 0.0

    for key, label in SECTIONS:
        path = page_dir / f"{key}.md"
        tpl = templates.get(key)
        if not path.exists():
            page["errors"].append(f"{key}.md is missing")
            cl = Checklist(section=key)
        else:
            cl = parse_checklist(path.read_text(encoding="utf-8"), key)
            validate(cl, tpl)
            page["errors"] += [f"{key}.md: {e}" for e in cl.errors]
        page["url"] = page["url"] or (cl.url if cl.url != "TODO" else "")

        # Full max comes from the framework so a missing file still shows /9, /8, /7.
        full = sum(c.weight * 1.0 for c in (tpl.checks if tpl else cl.checks))
        earned = sum(c.points for c in cl.checks if c.points is not None)
        applicable = sum(c.weight * 1.0 for c in cl.checks if c.result in ("Pass", "Partial", "Fail"))
        page["sections"][key] = {
            "label": label,
            "earned": earned,
            "max": applicable,  # N/A checks are left out of the max
            "full_max": full,
            "checks": [asdict(c) for c in cl.checks],
            "priorities": cl.priorities,
        }
        earned_total += earned
        max_total += applicable
        full_total += full

    page["earned"] = earned_total
    page["max"] = max_total
    page["full_max"] = full_total
    page["percent"] = round(100 * earned_total / max_total, 1) if max_total else None
    return page


def score_site(site_dir: Path, framework: Path) -> dict:
    templates = load_templates(framework)
    page_dirs = sorted(
        d for d in site_dir.iterdir()
        if d.is_dir() and any((d / f"{k}.md").exists() for k, _ in SECTIONS)
    )
    pages = [score_page(d, templates) for d in page_dirs]
    return {
        "site": site_dir.name,
        "source": str(site_dir),
        "generated": datetime.now().isoformat(timespec="seconds"),
        "pages": pages,
    }


# ---------------------------------------------------------------- report

def all_checks(page: dict) -> list[dict]:
    return [c for key, _ in SECTIONS for c in page["sections"][key]["checks"]]


def problems(data: dict) -> list[tuple[dict, dict]]:
    """Every Fail and Partial across the site, most urgent first.

    Order: Fails before Partials, then by impact weight, then by page order,
    which matches the "Section priorities" rule in context_shared.md.
    """
    out = []
    for i, page in enumerate(data["pages"]):
        for c in all_checks(page):
            if c["result"] in ("Fail", "Partial"):
                out.append((page, c, i))
    out.sort(key=lambda t: (t[1]["result"] != "Fail", -t[1]["weight"], t[2]))
    return [(p, c) for p, c, _ in out]


def cell(earned: float, mx: float, full: float) -> str:
    return f"{fmt(earned)}" if mx == full else f"{fmt(earned)} (of {fmt(mx)})"


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def build_report(data: dict) -> str:
    L: list[str] = []
    L.append(f"# Accessibility report: {data['site']}")
    L.append("")
    L.append(f"Generated {data['generated']} from `{data['source']}`.")
    L.append("")
    L.append(
        "Scores: Pass = 1, Partial = 0.5, Fail = 0, times the impact weight "
        "(High 3, Medium 2, Low 1). N/A checks are left out of the maximum."
    )
    L.append("")

    # Summary table
    if data["pages"]:
        fm = data["pages"][0]["sections"]
        head = " | ".join(f"{fm[k]['label']} (/{fmt(fm[k]['full_max'])})" for k, _ in SECTIONS)
        L.append("## Summary")
        L.append("")
        L.append(f"| Page | {head} | Total (/{fmt(data['pages'][0]['full_max'])}) | % |")
        L.append("|---|" + "---|" * (len(SECTIONS) + 2))
        for p in data["pages"]:
            secs = " | ".join(
                cell(p["sections"][k]["earned"], p["sections"][k]["max"], p["sections"][k]["full_max"])
                for k, _ in SECTIONS
            )
            pct = "—" if p["percent"] is None else f"{p['percent']}%"
            L.append(f"| {p['page']} | {secs} | {cell(p['earned'], p['max'], p['full_max'])} | {pct} |")
        L.append("")

    # Prioritized problems
    probs = problems(data)
    L.append("## Problems to fix, most urgent first")
    L.append("")
    if not probs:
        L.append("No Fail or Partial results.")
    else:
        L.append("| # | Page | Check | Result | Impact | Confidence | Fix |")
        L.append("|---|---|---|---|---|---|---|")
        for n, (p, c) in enumerate(probs, 1):
            L.append(
                f"| {n} | {p['page']} | {c['id']}: {md_escape(short(c['question']))} | "
                f"**{c['result']}** | {c['impact']} | {c['confidence']} | {md_escape(c['fix'])} |"
            )
    L.append("")

    # Per page detail
    for p in data["pages"]:
        L.append(f"## Page: {p['page']}")
        L.append("")
        if p["url"]:
            L.append(f"URL: {p['url']}")
            L.append("")
        L.append("| Check | WCAG | Impact | Result | Score | Confidence | Evidence |")
        L.append("|---|---|---|---|---|---|---|")
        for c in all_checks(p):
            score = "N/A" if c["points"] is None else f"{fmt(c['points'])}/{c['weight']}"
            L.append(
                f"| {c['id']}: {md_escape(short(c['question']))} | {md_escape(c['wcag'].split('|')[0].strip())} | "
                f"{c['impact']} | {c['result'] or '?'} | {score} | {c['confidence'] or '?'} | "
                f"{md_escape(c['evidence'])} |"
            )
        L.append("")
        if p["errors"]:
            L.append("**Checklist problems:**")
            L.append("")
            L += [f"- {e}" for e in p["errors"]]
            L.append("")

    return "\n".join(L) + "\n"


def short(q: str, n: int = 60) -> str:
    q = q.replace("`", "")
    return q if len(q) <= n else q[: n - 1].rstrip() + "…"


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site_dir", type=Path, help="folder with one sub-folder of checklists per page")
    ap.add_argument("-o", "--out", type=Path, help="where to write report.md and scores.json (default: site_dir)")
    ap.add_argument("--framework", type=Path, default=DEFAULT_FRAMEWORK,
                    help="framework folder with the blank checklists (default: ../framework)")
    a = ap.parse_args()

    if not a.site_dir.is_dir():
        print(f"error: {a.site_dir} is not a folder", file=sys.stderr)
        return 1
    data = score_site(a.site_dir, a.framework)
    if not data["pages"]:
        print(f"error: no page folders with checklists found in {a.site_dir}", file=sys.stderr)
        return 1

    out = a.out or a.site_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(build_report(data), encoding="utf-8")
    (out / "scores.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

    for p in data["pages"]:
        secs = "  ".join(
            f"{p['sections'][k]['label']} {fmt(p['sections'][k]['earned'])}/{fmt(p['sections'][k]['max'])}"
            for k, _ in SECTIONS
        )
        print(f"{p['page']:20} {secs}  Total {fmt(p['earned'])}/{fmt(p['max'])}")
        for e in p["errors"]:
            print(f"  ! {e}")
    print(f"\nWrote {out / 'report.md'} and {out / 'scores.json'}")
    return 1 if any(p["errors"] for p in data["pages"]) else 0


if __name__ == "__main__":
    sys.exit(main())
