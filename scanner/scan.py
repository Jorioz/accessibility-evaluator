#!/usr/bin/env python3
"""Scan a website: collect evidence, run the three agents, score and report.

Usage:
    python scanner/scan.py --site guelphpl \\
        https://www.guelphpl.ca/ https://www.guelphpl.ca/librarycard/ https://www.guelphpl.ca/digital-library/

    # name pages yourself with name=url (names must match the baseline folders to compare)
    python scanner/scan.py --site guelphpl home=https://www.guelphpl.ca/ ...

    # refinement run: reuse the evidence of an earlier run, only rerun the agents
    python scanner/scan.py --site guelphpl --evidence-from runs/2026-12-07_guelphpl --note "run 2: ..."

Creates runs/<date>_<site>[_N]/ with one folder per page:

    <page>/evidence/         everything collect.py gathered
    <page>/see_it.md ...     the three filled checklists
    <page>/agent_logs/       prompts, raw replies, tokens, validation errors
    report.md, scores.json   from report.py
    run.json                 settings, model, timings, token totals, note
    compare.md/.json         if --baseline is given (compare.py)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import agents  # noqa: E402
import report  # noqa: E402


def page_name(url: str) -> str:
    path = urlparse(url).path.strip("/")
    last = path.split("/")[-1] if path else "home"
    last = re.sub(r"\.(html?|php|aspx?)$", "", last)
    return re.sub(r"[^A-Za-z0-9_-]+", "-", last) or "home"


def parse_pages(items: list[str]) -> list[tuple[str, str]]:
    out = []
    for it in items:
        if "=" in it and not it.split("=", 1)[0].startswith("http") and "://" not in it.split("=", 1)[0]:
            name, url = it.split("=", 1)
        else:
            name, url = None, it
        url = url if "://" in url else "https://" + url
        out.append((name or page_name(url), url))
    names = [n for n, _ in out]
    if len(set(names)) != len(names):
        raise SystemExit(f"error: two pages got the same folder name {names}; use name=url")
    return out


def new_run_dir(site: str) -> Path:
    base = ROOT / "runs" / f"{date.today().isoformat()}_{site}"
    d, n = base, 1
    while d.exists():
        n += 1
        d = base.with_name(f"{base.name}_{n}")
    return d


def git_commit() -> str | None:
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, timeout=5).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="*", help="page URLs, optionally as name=url")
    ap.add_argument("--site", required=True, help="short site name for the run folder, e.g. guelphpl")
    ap.add_argument("--evidence-from", type=Path, help="reuse evidence from an earlier run instead of collecting")
    ap.add_argument("--baseline", type=Path, help="baseline folder to compare against, e.g. baseline/site1_guelphpl")
    ap.add_argument("--model", default=os.environ.get("SCANNER_MODEL", agents.DEFAULT_MODEL))
    ap.add_argument("--tab-stops", type=int, default=30)
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--note", default="", help="what changed in this run (goes in run.json and the refinement log)")
    ap.add_argument("--out", type=Path, help="run folder (default runs/<date>_<site>)")
    ap.add_argument("--dry-run", action="store_true", help="collect and write prompts, but don't call the AI")
    a = ap.parse_args()

    if not a.dry_run and not os.environ.get("ANTHROPIC_API_KEY"):
        print("error: set ANTHROPIC_API_KEY first (or use --dry-run)", file=sys.stderr)
        return 1

    run = a.out or new_run_dir(a.site)
    run.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    print(f"Run folder: {run}", file=sys.stderr)

    # 1. Evidence
    if a.evidence_from:
        src = a.evidence_from
        page_dirs = []
        for d in sorted(p for p in src.iterdir() if (p / "evidence" / "collect.json").exists()):
            dst = run / d.name
            dst.mkdir(exist_ok=True)
            if not (dst / "evidence").exists():
                shutil.copytree(d / "evidence", dst / "evidence")
            page_dirs.append(dst)
        if not page_dirs:
            print(f"error: no page evidence found in {src}", file=sys.stderr)
            return 1
        print(f"Reusing evidence for {len(page_dirs)} page(s) from {src}", file=sys.stderr)
    else:
        if not a.pages:
            print("error: give page URLs, or --evidence-from", file=sys.stderr)
            return 1
        from collect import collect  # Playwright only needed here
        page_dirs = []
        for name, url in parse_pages(a.pages):
            print(f"Collecting {name}: {url}", file=sys.stderr, flush=True)
            s = collect(url, run / name / "evidence", tab_stops=a.tab_stops)
            print(f"  done in {s['total_s']}s" + (f", warnings: {s['warnings']}" if s["warnings"] else ""), file=sys.stderr)
            page_dirs.append(run / name)

    # 2. Agents
    print(f"Running agents ({'dry run' if a.dry_run else a.model})", file=sys.stderr, flush=True)
    results = agents.run_pages(page_dirs, a.model, a.retries, a.workers, a.dry_run)

    tokens_in = sum(t["input_tokens"] for r in results for t in r.get("attempts", []))
    tokens_out = sum(t["output_tokens"] for r in results for t in r.get("attempts", []))
    info = {
        "site": a.site, "created": datetime.now().isoformat(timespec="seconds"), "note": a.note,
        "model": None if a.dry_run else a.model, "dry_run": a.dry_run, "git_commit": git_commit(),
        "evidence_from": str(a.evidence_from) if a.evidence_from else None, "tab_stops": a.tab_stops,
        "pages": {d.name: json.loads((d / "evidence" / "collect.json").read_text())["final_url"] for d in page_dirs},
        "agents": [{k: r.get(k) for k in ("page", "section", "valid", "error")}
                   | {"attempts": len(r.get("attempts", []))} for r in sorted(results, key=lambda r: (r["page"], r["section"]))],
        "tokens": {"input": tokens_in, "output": tokens_out},
        "seconds": round(time.time() - t0, 1),
    }
    (run / "run.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    if a.dry_run:
        print(f"Dry run done. Prompts are in {run}/<page>/agent_logs/*.prompt.md", file=sys.stderr)
        return 0

    # 3. Score and report (Evan's report.py)
    data = report.score_site(run, report.DEFAULT_FRAMEWORK)
    (run / "report.md").write_text(report.build_report(data), encoding="utf-8")
    (run / "scores.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    bad = [e for p in data["pages"] for e in p["errors"]]

    # 4. Compare with the human baseline
    if a.baseline:
        import compare
        compare.write(compare.compare(a.baseline, run), run)

    print(f"Done in {info['seconds']}s, {tokens_in:,} input + {tokens_out:,} output tokens.", file=sys.stderr)
    for p in data["pages"]:
        print(f"  {p['page']}: {report.fmt(p['earned'])}/{report.fmt(p['max'])}", file=sys.stderr)
    print(f"Report: {run / 'report.md'}", file=sys.stderr)
    if bad:
        print(f"{len(bad)} checklist problem(s) remain, see report.md", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
