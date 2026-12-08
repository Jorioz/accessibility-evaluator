# Agent vs. baseline

Baseline `baseline\site1_guelphpl` vs run `runs\2026-12-07_guelphpl`.

## Summary

| Metric | Value |
|---|---|
| Matches (out of 30) | 24 |
| Misses (agent rated higher than human) | 5 |
| False positives (agent rated lower) | 1 |
| N/A disagreements | 0 |
| Avg. score difference per page (absolute, /24) | 2.0 |

## Score per page

| Page | Human | Agent | Difference |
|---|---|---|---|
| digital-library | 17/24 | 20/24 | +3 |
| home | 17/24 | 18.5/24 | +1.5 |
| librarycard | 21/24 | 22.5/24 | +1.5 |

## Per check (across pages)

| Check | Match | Miss | False positive | N/A disagreement |
|---|---|---|---|---|
| S1 | 3 | 0 | 0 | 0 |
| S2 | 3 | 0 | 0 | 0 |
| S3 | 1 | 2 | 0 | 0 |
| U1 | 0 | 3 | 0 | 0 |
| U3 | 2 | 0 | 1 | 0 |
| U6 | 3 | 0 | 0 | 0 |
| D1 | 3 | 0 | 0 | 0 |
| D3 | 3 | 0 | 0 | 0 |
| D6 | 3 | 0 | 0 | 0 |
| D7 | 3 | 0 | 0 | 0 |

## Was the agent's confidence meaningful?

| Agent confidence | Right | Wrong | % right |
|---|---|---|---|
| High | 10 | 1 | 91% |
| Medium | 14 | 5 | 74% |

## Disagreements

| Page | Check | Human | Agent (confidence) | Type | Human evidence | Agent evidence |
|---|---|---|---|---|---|---|
| digital-library | S3 | Partial | Pass (Medium) | miss | One `<h1>`, correct landmarks, FAQ headings nested properly. Issues: ~16 header menu headings (incl. "Programs and events DRAFT") come before the `<h1>`, two unlabelled `<nav>`s, the category grid is `<div>`s instead of a list, and "Contact the Library" heading is duplicated in the footer. | Single h1 "Digital library", followed by h2 sections ("Get a Library card", "eBooks and eAudiobooks", "Contact us") with h3 FAQ items and footer h3s under a visually-hidden h2, so no levels are skipped. Lists use `<ul>`/`<li>` (0 stray `<li>`), there are no data tables, and header/nav/main/footer landmarks are present. axe heading-order, list, listitem and landmark rules pass. |
| digital-library | U1 | Partial | Pass (Medium) | miss | Tabbed the whole page (75 stops): everything reachable, no traps. "Hours & Locations", "Help" and "Log In / My GPL" are links acting as buttons; Enter opens them but Space scrolls the page. Esc doesn't close open menus. | All 30 logged Tab stops reach the expected controls in order (skip links, translate select, header menus, search form, main nav buttons, alert buttons, resource cards). No clickable elements lack keyboard focus. Dropdown menus are native `<button aria-expanded>` elements, and the "Open chat" `div[role=button]` has tabindex=0. |
| home | S3 | Partial | Pass (High) | miss | Landmarks, one `<h1>`, real lists and tabs are fine. Issues: ~15 menu headings (incl. "Programs and events DRAFT") come before the `<h1>`, unlabelled `<nav>`, and the "New Email Sign Up" heading text is doubled. | There is one h1 ("Guelph Public Library Homepage", visually hidden) with a logical h2/h3 hierarchy (axe heading-order and page-has-heading-one passed). No text is styled as a heading without being coded as one. Nav menus, events, app links, book carousel and footer links all use `<ul>`/`<li>` (axe list and listitem passed). Landmarks header, nav, search, main and footer are present (axe landmark rules passed). There are no tables. |
| home | U1 | Partial | Pass (Medium) | miss | Tabbed the whole page (113 stops): everything reachable in order, no traps. The 3 header dropdowns ("Hours & Locations", "Help", "Log In / My GPL") open on Enter but Space scrolls the page. Esc doesn't close menus once focus is inside. Chat launcher didn't open in testing. | All 30 logged Tab stops land in a logical order on native links, buttons, selects and the search input, including the header menu triggers ("Hours & Locations", "Help", "Log In / My GPL" as role=button with aria-expanded) and the main nav menu buttons ("Browse the library", "Programs and events", "Services"); no clickable elements without keyboard focus were found. The only tabindex=-1 items are duplicate image links next to focusable title links, inactive tabs in roving-tabindex tablists, and off-screen carousel items. |
| home | U3 | Pass | Partial (Medium) | false positive | Every stop shows a visible focus indicator (browser focus ring; blue glow on the search box). | 29 of 30 focus screenshots show a clear dark outline (skip links, header buttons, selects, nav buttons, alert buttons, event links). The search input (stop 12) sets `outline: none` but replaces it with a blue border and glow, which is faint but still visible. One failure: stop 23, the homepage banner link "Holiday programs at the Library" (875x22px, `outline auto 1px`), shows no visible outline in its focus screenshot. The ring is hidden at the bottom of the banner image. Only the first 30 of about 92 focusable elements were logged. |
| librarycard | U1 | Partial | Pass (Medium) | miss | Tabbed the whole page (68 stops): everything reachable, no traps. The 3 header dropdowns open on Enter but not Space. Chat launcher works with both. Esc doesn't close the mega menu. | All 30 logged Tab stops land in logical order on native links, selects, the search input and `<button>` menu toggles ("Browse the library", "Programs and events", "Services", "Read more", "Close message 1 of 1"); utility-bar toggles are `<a role="button">` that receive focus; the "Open chat" `<div role="button">` has tabindex=0; no clickable elements without keyboard focus were found and axe reports no tabindex/nested-interactive/scrollable-region violations. |
