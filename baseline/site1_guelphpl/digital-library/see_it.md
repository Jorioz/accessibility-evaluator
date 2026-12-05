# Accessibility Checklist: See it

Page URL: https://www.guelphpl.ca/digital-library/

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
- **Evidence:** All 17 images have alt. Logo alt "Guelph Public Library" is correct. The 12 category icons, banner photo and Tech Help card photo are decorative and use `alt=""`; each icon sits next to a text button with the same name.
- **Fix:** None

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [x] Fail
  - [ ] N/A
- **Score:** 0
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** Body text, headings, links and footer all pass. Fails: the 13 green buttons (white on `#508072`, 4.495:1), the "Get a Library card" banner description (white on `#008bb4`, 3.92:1) and the "Learn more" button (3.92:1). Every main call-to-action fails.
- **Fix:** Darken the banner background/`Learn more` colour from `#008bb4` to e.g. `#006f8f` (about 5.6:1 with white); darken the button green `#508072` to e.g. `#4a7869` (5.02:1).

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
- **Evidence:** One `<h1>`, correct landmarks, FAQ headings nested properly. Issues: ~16 header menu headings (incl. "Programs and events DRAFT") come before the `<h1>`, two unlabelled `<nav>`s, the category grid is `<div>`s instead of a list, and "Contact the Library" heading is duplicated in the footer.
- **Fix:** Make header mega-menu group titles non-heading text (or move them after the h1) and delete the "Programs and events DRAFT" block; add `aria-label` to each `<nav>` (or remove the empty one at l.762); mark up the category tiles as `<ul>` with one `<li>` per tile; keep only one "Contact the Library" heading.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S2 (Fail, High, weight 3): Darken the 13 green buttons (`#508072`, 4.495:1, fails) to e.g. `#4a7869`, and fix the "Get a Library card" banner (white on `#008bb4`, 3.92:1) and "Learn more" button.
2. S3 (Partial, High, weight 3): Remove/convert the header mega-menu headings before the h1 (including "Programs and events DRAFT"), label the `<nav>` elements, code the 12 category tiles as a list.
