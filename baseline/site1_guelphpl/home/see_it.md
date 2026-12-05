# Accessibility Checklist: See it

Page URL: https://www.guelphpl.ca/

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
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** All images have alt. Logo is correct; hero image matches its heading. Card, banner and app-promo images are decorative and use `alt=""`.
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
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** Body text, links, headings, alert bar and app-promo row pass. One fail: newsletter banner description, 16px white on `#508072` (4.495:1).
- **Fix:** Darken the banner background `#508072` slightly (e.g. `#4d7c6f`) or set the description to 24px, so white text reaches at least 4.5:1.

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
- **Evidence:** Landmarks, one `<h1>`, real lists and tabs are fine. Issues: ~15 menu headings (incl. "Programs and events DRAFT") come before the `<h1>`, unlabelled `<nav>`, and the "New Email Sign Up" heading text is doubled.
- **Fix:** Remove the draft/duplicate headings from the header mega-menu or give menu groups non-heading markup (for example `<p>` or `<strong>`) so the h1 is the first heading; add `aria-label="Main"` to the `<nav>` at ~773 and remove or label the empty `<nav class="col-xs-12">` at ~788; render only one of the two duplicate sr-only h3 slides; optionally wrap card collections in `<ul>/<li>`.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S2 (Partial, High, weight 3): Darken the newsletter banner background (`#508072`) so its 16px white description text reaches 4.5:1 (now 4.495:1).
2. S3 (Partial, High, weight 3): Fix heading order and landmarks. The header mega-menu `<h2>/<h3>` and `header_search_title` come before the `<h1>`. Remove the "Programs and events DRAFT" heading, label the `<nav>` elements, and drop the empty second `<nav>`.
