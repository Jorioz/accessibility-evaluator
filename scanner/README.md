## Scanner
Build the code that runs the agent lifecycle here.

### Scoring and report: `report.py`
Merges the three filled checklists for each page, checks they follow the framework rules, totals the scores and writes a report. Python 3.10+, standard library only.

    python3 scanner/report.py <site_dir> [-o OUT_DIR]

`<site_dir>` has one folder per page with `see_it.md`, `use_it.md` and `understand_it.md` (the layout of `baseline/<site>/` and `runs/<run>/`). It writes `report.md` (summary table, problems ordered High-impact Fails first, per-page details) and `scores.json` (everything parsed, for comparing a run against the baseline) to `OUT_DIR`, default `<site_dir>`.

Exit code 1 if any checklist breaks the rules (missing or double tick, leftover TODO, edited check text, a Score that doesn't match Result × weight, missing file). Weights always come from `framework/`, and N/A checks are left out of the maximum.
