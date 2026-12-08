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
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Logo has alt="Guelph Public Library"; the Holiday Programs banner, Spotlight photos, staff-pick placeholders, email envelope and app graphics use alt="" (and aria-hidden) next to link/heading text that carries the same meaning (e.g. banner link text "Holiday programs at the Library"); book covers use alt="" inside links whose text gives title and author; all visible SVG icons are aria-hidden; axe image-alt passes.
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
- **Evidence:** axe color-contrast violation on 1 element: the email sign-up description `.c-banner__description--email` ("Sign up to get the latest updates on what's happening at Guelph Public Library!") is #ffffff on #508072 at 16px normal = 4.49:1 (needs 4.5:1). The two axe "incomplete" header search `<select>`s (Catalogue / Keyword) show dark grey text on white in the screenshot and look fine; other body text (grey card descriptions, nav, footer, banners) looks sufficient in the screenshots.
- **Fix:** Darken the email banner background (e.g. change #508072 to #4a776a or darker) or otherwise raise `.c-banner__description--email` contrast to at least 4.5:1.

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
- **Evidence:** Structure is mostly sound (one h1 "Guelph Public Library Homepage", h2 sections, footer lists, header/nav/main/footer landmarks, axe heading-order/list/landmark rules pass), but: (1) leftover heading "Programs and events DRAFT" plus a duplicated "By Audience / By Interest / Featured Programs" sub-menu (16 mega-menu h2/h3 headings all come before the h1); (2) duplicated heading text: h2 "Newly added" twice (second visually hidden) and h3 "Contact the Library" twice; (3) the 4 Spotlight cards and 4 "Curated for you" staff-pick cards are visual groups of cards not coded as a list; (4) two `role=search` landmarks with no label, and 3 empty `<ul>` elements (0 items).
- **Fix:** Remove the "Programs and events DRAFT" heading and its duplicate sub-menu; remove the duplicate visually-hidden h2 "Newly added" and hidden h3 "Contact the Library"; wrap the Spotlight and staff-pick cards in `<ul>`/`<li>`; give each search landmark an aria-label (e.g. aria-label="Catalogue search") and remove the empty `<ul>`s.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3 (Partial, High): remove the "Programs and events DRAFT" heading and duplicate menu block, remove duplicate "Newly added"/"Contact the Library" headings, and code the Spotlight and staff-pick card grids as `<ul>`/`<li>`.
2. S2 (Partial, High): raise the email sign-up banner text contrast (white on #508072, 4.49:1) to at least 4.5:1 by darkening the background.
