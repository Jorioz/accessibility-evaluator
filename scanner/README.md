## Scanner
Collects evidence from each page, runs the three section agents, then scores and reports. Python 3.10+.

    pip install -r scanner/requirements.txt
    python -m playwright install chromium

### Running a scan: `scan.py`

    # needs ANTHROPIC_API_KEY; --dry-run collects evidence and writes the prompts without calling the AI
    python scanner/scan.py --site guelphpl --baseline baseline/site1_guelphpl \
        home=https://www.guelphpl.ca/ librarycard=https://www.guelphpl.ca/librarycard/ \
        digital-library=https://www.guelphpl.ca/digital-library/

    # refinement run: reuse an earlier run's evidence and only rerun the agents
    python scanner/scan.py --site guelphpl --baseline baseline/site1_guelphpl \
        --evidence-from runs/2026-12-07_guelphpl --note "run 2: ..."

Writes `runs/<date>_<site>/`: one folder per page (`evidence/`, the three filled checklists, `agent_logs/`), plus `report.md`, `scores.json`, `run.json` and, with `--baseline`, `compare.md`/`compare.json`. Page names must match the baseline folders to be compared. The model defaults to `claude-sonnet-5-5` (change with `--model` or `SCANNER_MODEL`).

- `collect.py <url> <out_dir>`: evidence only (rendered HTML, `page_probe.js` results, accessibility tree, axe-core, Tab-order log, empty-submit form test, screenshots). Non-GET requests are blocked during the form test, so nothing is posted to the site.
- `agents.py <page_dir> ...`: runs the agents on collected evidence. Each reply is checked with `report.py`'s rules and sent back with the errors until it is valid (`--retries`, default 2).
- `compare.py <baseline_dir> <run_dir>`: matches, misses, false positives, score differences and confidence accuracy against the human baseline.
- `vendor/axe.min.js`: axe-core 4.14.1 (MPL-2.0, see `axe-core.LICENSE`).

### Scoring and report: `report.py`
Merges the three filled checklists for each page, checks they follow the framework rules, totals the scores and writes a report. Python 3.10+, standard library only.

    python3 scanner/report.py <site_dir> [-o OUT_DIR]

`<site_dir>` has one folder per page with `see_it.md`, `use_it.md` and `understand_it.md` (the layout of `baseline/<site>/` and `runs/<run>/`). It writes `report.md` (summary table, problems ordered High-impact Fails first, per-page details) and `scores.json` (everything parsed, for comparing a run against the baseline) to `OUT_DIR`, default `<site_dir>`.

Exit code 1 if any checklist breaks the rules (missing or double tick, leftover TODO, edited check text, a Score that doesn't match Result × weight, missing file). Weights always come from `framework/`, and N/A checks are left out of the maximum.
