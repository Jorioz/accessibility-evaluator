# Agent vs. baseline

Baseline `baseline\site1_guelphpl` vs run `runs\2026-12-07_guelphpl_2`.

## Summary

| Metric | Value |
|---|---|
| Matches (out of 30) | 28 |
| Misses (agent rated higher than human) | 0 |
| False positives (agent rated lower) | 2 |
| N/A disagreements | 0 |
| Avg. score difference per page (absolute, /24) | 1.0 |

## Score per page

| Page | Human | Agent | Difference |
|---|---|---|---|
| digital-library | 17/24 | 17/24 | +0 |
| home | 17/24 | 17/24 | +0 |
| librarycard | 21/24 | 18/24 | -3 |

## Per check (across pages)

| Check | Match | Miss | False positive | N/A disagreement |
|---|---|---|---|---|
| S1 | 3 | 0 | 0 | 0 |
| S2 | 2 | 0 | 1 | 0 |
| S3 | 2 | 0 | 1 | 0 |
| U1 | 3 | 0 | 0 | 0 |
| U3 | 3 | 0 | 0 | 0 |
| U6 | 3 | 0 | 0 | 0 |
| D1 | 3 | 0 | 0 | 0 |
| D3 | 3 | 0 | 0 | 0 |
| D6 | 3 | 0 | 0 | 0 |
| D7 | 3 | 0 | 0 | 0 |

## Was the agent's confidence meaningful?

| Agent confidence | Right | Wrong | % right |
|---|---|---|---|
| High | 10 | 0 | 100% |
| Medium | 18 | 2 | 90% |

## Disagreements

| Page | Check | Human | Agent (confidence) | Type | Human evidence | Agent evidence |
|---|---|---|---|---|---|---|
| librarycard | S2 | Pass | Partial (Medium) | false positive | All visible text passes. Lowest is the alert bar at 4.83:1. | Body text (dark grey on white), headings, white-on-purple nav/Contact band and white-on-grey alert bar (about 4.9:1) all pass, and axe `color-contrast` has no violations; the 2 axe "incomplete" items are the header search `<select>`s ("Catalogue", "Keyword"), which render as dark grey on white in the screenshot and pass. One isolated failure: the fixed "Ask a Question" side tab shows white text on light green (sampled about #87BE64), roughly 2.2:1, below even the 3:1 large-text minimum. |
| librarycard | S3 | Partial | Fail (Medium) | false positive | Main content outline, lists and landmarks are good. Issues: both tables (l.995, l.1037) use `<td><strong>` instead of `<th>`, empty `<h4>` (l.1086), ~16 header menu headings before the `<h1>`, unlabelled `<nav>`s. Tables are small and still readable, so Partial. | Both data tables on the page (2 of 2) have no `<th>` or caption: the "Borrowing" loan-period table and the "Delivery schedule of notices" table code their header rows as `<td><strong>Item Borrowed</strong></td>` / `<td><strong>Notice type</strong></td>`, so cells are not associated with headers. Also: 16 hidden mega-menu headings (h2 "Search", "Browse the library", etc.) come before the `<h1>` "Get a Library card"; leftover heading text h2 "Programs and events DRAFT" duplicates the "Programs and events" menu headings; an empty visually-hidden `<h4>` sits after "Delivery schedule of notices"; the header `<nav>` has no `aria-label` while three other `<nav>`s share the same label "Your Library top nav". Body headings, lists and the main/header/footer landmarks are otherwise coded correctly. |
