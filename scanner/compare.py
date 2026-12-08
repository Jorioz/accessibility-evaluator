#!/usr/bin/env python3
"""Compare a scan against the human baseline.

Usage:
    python scanner/compare.py <baseline_dir> <run_dir> [-o OUT_DIR]

Pages are matched by folder name (e.g. home, librarycard). For each of the
10 checks on each page:

    match            agent Result == human Result
    miss             agent rated HIGHER than the human (e.g. Pass vs Fail):
                     a real problem the agent did not report
    false positive   agent rated LOWER than the human: a problem that isn't there
    N/A disagreement one side said N/A and the other didn't

Order used: Fail < Partial < Pass. Also reports the score difference per page
(agent total minus human total, out of 24), results per check across pages,
and how often each Confidence level was right.

Writes compare.md and compare.json to OUT_DIR (default: <run_dir>).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report  # noqa: E402

RANK = {"Fail": 0, "Partial": 1, "Pass": 2}


def outcome(human: str | None, agent: str | None) -> str:
    if human == agent:
        return "match"
    if human == "N/A" or agent == "N/A":
        return "na_disagreement"
    if human not in RANK or agent not in RANK:
        return "invalid"
    return "miss" if RANK[agent] > RANK[human] else "false_positive"


def compare(baseline: Path, run: Path) -> dict:
    fw = report.DEFAULT_FRAMEWORK
    human = {p["page"]: p for p in report.score_site(baseline, fw)["pages"]}
    agent = {p["page"]: p for p in report.score_site(run, fw)["pages"]}
    pages = [n for n in human if n in agent]
    rows, per_page = [], []
    for name in pages:
        h_checks = {c["id"]: c for c in report.all_checks(human[name])}
        a_checks = {c["id"]: c for c in report.all_checks(agent[name])}
        for cid, hc in h_checks.items():
            ac = a_checks.get(cid, {})
            rows.append({
                "page": name, "check": cid, "impact": hc["impact"],
                "human": hc["result"], "agent": ac.get("result"), "agent_confidence": ac.get("confidence"),
                "outcome": outcome(hc["result"], ac.get("result")),
                "human_evidence": hc["evidence"], "agent_evidence": ac.get("evidence", ""),
            })
        per_page.append({
            "page": name, "human": human[name]["earned"], "human_max": human[name]["max"],
            "agent": agent[name]["earned"], "agent_max": agent[name]["max"],
            "difference": agent[name]["earned"] - human[name]["earned"],
        })

    totals = Counter(r["outcome"] for r in rows)
    by_check = defaultdict(Counter)
    for r in rows:
        by_check[r["check"]][r["outcome"]] += 1
    conf = defaultdict(Counter)
    for r in rows:
        conf[r["agent_confidence"] or "?"]["right" if r["outcome"] == "match" else "wrong"] += 1

    return {
        "baseline": str(baseline), "run": str(run),
        "pages_compared": pages,
        "pages_only_in_baseline": [n for n in human if n not in agent],
        "pages_only_in_run": [n for n in agent if n not in human],
        "checks_compared": len(rows),
        "totals": {k: totals.get(k, 0) for k in ("match", "miss", "false_positive", "na_disagreement", "invalid")},
        "avg_abs_score_difference": round(sum(abs(p["difference"]) for p in per_page) / len(per_page), 2) if per_page else None,
        "per_page": per_page,
        "per_check": {k: dict(by_check[k]) for k in dict.fromkeys(r["check"] for r in rows)},
        "confidence": {k: dict(v) for k, v in conf.items()},
        "rows": rows,
    }


def build_md(c: dict) -> str:
    f = report.fmt
    t = c["totals"]
    L = [f"# Agent vs. baseline", "", f"Baseline `{c['baseline']}` vs run `{c['run']}`.", ""]
    if c["pages_only_in_baseline"] or c["pages_only_in_run"]:
        L += [f"Not compared (folder names differ): baseline only {c['pages_only_in_baseline']}, "
              f"run only {c['pages_only_in_run']}", ""]
    L += ["## Summary", "", "| Metric | Value |", "|---|---|",
          f"| Matches (out of {c['checks_compared']}) | {t['match']} |",
          f"| Misses (agent rated higher than human) | {t['miss']} |",
          f"| False positives (agent rated lower) | {t['false_positive']} |",
          f"| N/A disagreements | {t['na_disagreement']} |",
          f"| Avg. score difference per page (absolute, /24) | {c['avg_abs_score_difference']} |", ""]
    L += ["## Score per page", "", "| Page | Human | Agent | Difference |", "|---|---|---|---|"]
    L += [f"| {p['page']} | {f(p['human'])}/{f(p['human_max'])} | {f(p['agent'])}/{f(p['agent_max'])} | {p['difference']:+g} |"
          for p in c["per_page"]]
    L += ["", "## Per check (across pages)", "", "| Check | Match | Miss | False positive | N/A disagreement |", "|---|---|---|---|---|"]
    for k, v in c["per_check"].items():
        L.append(f"| {k} | {v.get('match', 0)} | {v.get('miss', 0)} | {v.get('false_positive', 0)} | {v.get('na_disagreement', 0)} |")
    L += ["", "## Was the agent's confidence meaningful?", "", "| Agent confidence | Right | Wrong | % right |", "|---|---|---|---|"]
    for k in ("High", "Medium", "Low", "?"):
        v = c["confidence"].get(k)
        if v:
            n = v.get("right", 0) + v.get("wrong", 0)
            L.append(f"| {k} | {v.get('right', 0)} | {v.get('wrong', 0)} | {round(100 * v.get('right', 0) / n)}% |")
    L += ["", "## Disagreements", "", "| Page | Check | Human | Agent (confidence) | Type | Human evidence | Agent evidence |",
          "|---|---|---|---|---|---|---|"]
    for r in c["rows"]:
        if r["outcome"] != "match":
            L.append(f"| {r['page']} | {r['check']} | {r['human']} | {r['agent']} ({r['agent_confidence']}) | "
                     f"{r['outcome'].replace('_', ' ')} | {report.md_escape(r['human_evidence'])} | {report.md_escape(r['agent_evidence'])} |")
    return "\n".join(L) + "\n"


def write(c: dict, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "compare.json").write_text(json.dumps(c, indent=1), encoding="utf-8")
    (out / "compare.md").write_text(build_md(c), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("baseline_dir", type=Path)
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("-o", "--out", type=Path)
    a = ap.parse_args()
    c = compare(a.baseline_dir, a.run_dir)
    if not c["pages_compared"]:
        print("error: no page folders with the same name in both", file=sys.stderr)
        return 1
    write(c, a.out or a.run_dir)
    print(build_md(c).split("## Score per page")[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
