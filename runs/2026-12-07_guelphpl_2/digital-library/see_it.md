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
- **Evidence:** Logo link img has alt="Guelph Public Library" and the Google Translate img has alt="Google Translate". The 12 category icons, the "Get a Library card" photo and the Tech Help card photo all use alt="" (most with aria-hidden) because the visible text next to them already gives the same information. All visible SVG icons are aria-hidden. axe image-alt passes.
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
- **Evidence:** axe color-contrast flags 15 elements. 13 of them are the green link buttons (white #ffffff on #508072, 4.49:1, 16px normal text): "A to Z resources" plus all 12 category buttons such as "Automotive and engine repair" and "Research and reference". These buttons are the page's main content. The "Get a Library card" banner text `div[data-key="banner-description"]` ("Your Guelph Public Library card gives you access to our online resources.") is white on #008bb4 at 3.92:1 (14px). The banner callout link `a.d-md-inline-block` ("Learn more") is #008bb4 on white at 3.92:1. The two header search `<select>`s that axe marked incomplete show dark grey text on white in the screenshot, so they look fine.
- **Fix:** Darken the button background in `.s-link-button` from #508072 to #4e7d70 or darker (for example #467266) so white text reaches 4.5:1 or more. Darken the banner colour #008bb4 to #007599 or darker, both for the `.c-banner__description` background and for the "Learn more" callout text.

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
- **Evidence:** The core structure is sound: one h1 "Digital library" inside `<main>`, a logical h2/h3 order, header, nav, main and footer landmarks, no tables, and axe heading-order, list and landmark rules pass. Problems found:
  - The 12-card category grid ("Automotive and engine repair" … "Research and reference") is not coded as a list. None of the 29 `<ul>`s holds these items.
  - The mega-menu `<nav>` has a leftover heading "Programs and events DRAFT" and repeats the "By Audience", "By Interest" and "Featured Programs" h3s. It also holds 11 headings that come before the h1.
  - Three empty `<ul>` elements have 0 items.
  - The footer h3 "Contact the Library" appears twice.
- **Fix:** Wrap the 12 category cards in `<ul>`/`<li>`. Remove the duplicate "Programs and events DRAFT" menu block and its repeated h3s. Remove the empty `<ul>` elements. Keep only one "Contact the Library" h3 in the footer.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S2 (Fail, High): Darken the #508072 button background (13 link buttons) and the #008bb4 banner colour (banner text and the "Learn more" link) so all text reaches at least 4.5:1.
2. S3 (Partial, High): Mark up the 12 category cards as a `<ul>` list, remove the leftover "Programs and events DRAFT" menu heading block and the empty `<ul>`s, and remove the duplicate "Contact the Library" heading.
