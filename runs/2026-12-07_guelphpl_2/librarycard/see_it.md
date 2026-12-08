# Accessibility Checklist: See it

Page URL: https://www.guelphpl.ca/librarycard/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### S1: Do all informative images have meaningful alt text, and decorative images an empty alt (`alt=""`)?

- Impact: High (weight 3)
- WCAG: 1.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Blind / screen reader users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 3
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Both visible `<img>` elements have meaningful alt: the linked logo `alt="Guelph Public Library"` (link to the home page) and `alt="Google Translate"`; all icon SVGs (chevrons, close, footer Facebook/Instagram/YouTube icons) are `aria-hidden="true"`, the only empty-alt image is a hidden Translate logo, and the library-card hero photo is not an `<img>` (decorative CSS background); axe `image-alt` passes.
- **Fix:** None

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
- **Result** (tick one):
  - [ ] Pass
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1.5
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Body text (dark grey on white), headings, white-on-purple nav/Contact band and white-on-grey alert bar (about 4.9:1) all pass, and axe `color-contrast` has no violations; the 2 axe "incomplete" items are the header search `<select>`s ("Catalogue", "Keyword"), which render as dark grey on white in the screenshot and pass. One isolated failure: the fixed "Ask a Question" side tab shows white text on light green (sampled about #87BE64), roughly 2.2:1, below even the 3:1 large-text minimum.
- **Fix:** Darken the "Ask a Question" tab background to at least #3B7A2A (or similar green giving 4.5:1 with white text), or switch its text to a dark colour such as #1A1A1A.

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [x] Fail
  - [ ] N/A
- **Score:** 0
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Both data tables on the page (2 of 2) have no `<th>` or caption: the "Borrowing" loan-period table and the "Delivery schedule of notices" table code their header rows as `<td><strong>Item Borrowed</strong></td>` / `<td><strong>Notice type</strong></td>`, so cells are not associated with headers. Also: 16 hidden mega-menu headings (h2 "Search", "Browse the library", etc.) come before the `<h1>` "Get a Library card"; leftover heading text h2 "Programs and events DRAFT" duplicates the "Programs and events" menu headings; an empty visually-hidden `<h4>` sits after "Delivery schedule of notices"; the header `<nav>` has no `aria-label` while three other `<nav>`s share the same label "Your Library top nav". Body headings, lists and the main/header/footer landmarks are otherwise coded correctly.
- **Fix:** Change the first row of each table to `<th scope="col">` cells (e.g. `<th scope="col">Item Borrowed</th>`, `<th scope="col">Notice type</th>`) inside a `<thead>`, and add a `<caption>`; remove the "Programs and events DRAFT" menu block and the empty `<h4>`; add `aria-label="Main"` to the header `<nav>` and give the duplicate "Your Library top nav" navs distinct labels or remove the duplicate copies.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3: Recode the header rows of the "Borrowing" and "Delivery schedule of notices" tables as `<th scope="col">` in a `<thead>`, and clean up the "DRAFT" menu heading, empty `<h4>` and unlabelled/duplicate-label `<nav>`s.
2. S2: Darken the "Ask a Question" tab background (or use dark text) so its text reaches at least 4.5:1.

