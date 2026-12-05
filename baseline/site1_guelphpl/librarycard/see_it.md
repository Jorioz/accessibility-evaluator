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
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** Only content image is the logo, with correct alt. Icons are `aria-hidden` inside named links/buttons.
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
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** All visible text passes. Lowest is the alert bar at 4.83:1.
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
- **Evidence:** Main content outline, lists and landmarks are good. Issues: both tables (l.995, l.1037) use `<td><strong>` instead of `<th>`, empty `<h4>` (l.1086), ~16 header menu headings before the `<h1>`, unlabelled `<nav>`s. Tables are small and still readable, so Partial.
- **Fix:** Change the first row of each table at l.995 and l.1037 to `<th scope="col">` cells (drop the `<strong>`) and add a `<caption>`; delete the empty `<h4></h4>` at l.1086; remove the "Programs and events DRAFT" menu block and turn mega-menu group titles into non-heading markup so the h1 is the first heading; add `aria-label="Main"` to the `<nav>` at l.742 and label or remove the `<nav>` at l.757.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3 (Partial, High, weight 3): Code the header rows of the loan-period and notices tables as `<th scope="col">`, remove the empty `<h4>`, drop the "Programs and events DRAFT" menu heading so the `<h1>` is the first heading, and label the `<nav>` elements.
