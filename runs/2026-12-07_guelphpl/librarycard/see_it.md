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
- **Evidence:** Both visible `<img>` elements have meaningful alt (logo link `alt="Guelph Public Library"`, `alt="Google Translate"`); all visible icon SVGs are `aria-hidden="true"` inside named buttons/links; the hero photo of a library card is a decorative banner not exposed as an `<img>`; axe `image-alt` passed.
- **Fix:** None

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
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
- **Evidence:** axe `color-contrast` passed with no violations; the 2 incomplete items (header search `<select>`s "Catalogue"/"Keyword") show dark grey text on white in the screenshot, and body text, white-on-purple nav/footer and white-on-dark-grey sidebar text all read clearly.
- **Fix:** None

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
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
- **Evidence:** Headings (single h1 "Get a Library card", logical h2/h3/h4), lists and landmarks (header, nav, main, aside, footer) are coded correctly, but both data tables (2 of 2) have 0 `<th>`: the "Borrowing" table uses `<td><strong>Item Borrowed</strong></td><td><strong>Loan Period</strong></td><td><strong>Renewals</strong></td>` and the "Delivery schedule of notices" table uses `<td><strong>Notice type</strong></td>...` as fake header rows, so cells are not associated with headers. Minor: an empty visually-hidden `<h4>` ("") in main.
- **Fix:** In both tables, change the first-row `<td><strong>…</strong></td>` cells to `<th scope="col">…</th>` (inside a `<thead>`), and add a `<caption>` (e.g. "Loan periods and renewals", "Delivery schedule of notices"); remove the empty `<h4>` in main or give it text.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3 (Partial, High): Convert the header rows of the "Borrowing" and "Delivery schedule of notices" tables from `<td><strong>` to `<th scope="col">` and add captions; remove the empty `<h4>` in main.

