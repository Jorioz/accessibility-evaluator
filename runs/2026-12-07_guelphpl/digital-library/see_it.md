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
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Logo link img has alt="Guelph Public Library" and the Google Translate logo has alt="Google Translate"; the 12 category icons (e.g. Automotive-and-En…), the library card photo and the Tech Help photo are decorative next to visible text labels and correctly use alt="" (most also aria-hidden); all visible SVG icons are aria-hidden inside buttons/links with text; axe image-alt passes.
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
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** axe color-contrast flags 15 elements: all 13 green link buttons (`.s-link-button-text-*`, e.g. "A to Z resources", "Automotive and engine repair", "Research and reference") are white #ffffff on #508072 at 16px = 4.49:1; the "Get a Library card" banner description `div[data-key="banner-description"]` is white on #008bb4 at 14px = 3.92:1; and the banner "Learn more" link (`a.d-md-inline-block`) is #008bb4 on #ffffff at 16px = 3.92:1. These cover the page's main category navigation and the library-card call to action. The two header search `<select>`s marked incomplete look like dark grey on white in the screenshot and pass.
- **Fix:** Darken the button background in `.s-link-button-*` from #508072 to #4d7b6e or darker (≥4.5:1 with white), and darken the banner colour #008bb4 to #00759a or darker for both the banner background behind `div[data-key="banner-description"]` and the "Learn more" link text.

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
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
- **Evidence:** Single h1 "Digital library", followed by h2 sections ("Get a Library card", "eBooks and eAudiobooks", "Contact us") with h3 FAQ items and footer h3s under a visually-hidden h2, so no levels are skipped. Lists use `<ul>`/`<li>` (0 stray `<li>`), there are no data tables, and header/nav/main/footer landmarks are present. axe heading-order, list, listitem and landmark rules pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S2 (High, Fail): Darken the `.s-link-button-*` background from #508072 to #4d7b6e or darker, and darken #008bb4 to #00759a or darker for the library-card banner background and its "Learn more" link text.

