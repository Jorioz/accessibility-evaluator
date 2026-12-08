# Accessibility Checklist: See it

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/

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
- **Evidence:** All visible informative images have meaningful alt: header logo link "City of Guelph", app badges ("Download the Guelph Waste app for Android from the Google Play Store" / "...for iOS from the Apple App Store"), 7 footer social icon links ("Bluesky", "Facebook", "Instagram", "LinkedIn", "X", "YouTube", "Have Your Say"); the 4 ReCollect tab icons next to visible text correctly use `alt=""`; axe `image-alt` passes. Only nit: the flag `img alt="en"` duplicates the adjacent "English" link text.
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
- **Evidence:** No axe color-contrast violations. The 6 incomplete items (the "English" language link, the two favicon-background external links, `#locale-menubutton`, `#social-menubutton`, `#rCw-title` "Calendar") could not be computed because of background images, but in the screenshots they are white text on the dark nav bar or dark green widget bar, or dark blue link text on white, and all appear to meet 4.5:1. Grey post dates and body text on white also look sufficient.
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
- **Evidence:** Main structure is sound: one h1 "Garbage and Recycling", logical h2/h3 order, news items and the 22 section links are coded as `<ul>`, no tables. Issues: (1) the sidebar title "Garbage and Recycling" (`<div class="custom-page-title">`, 19.32px bold, shown as a dark header bar) looks like a heading but is a `<div>`; (2) that sidebar menu of 22 links is not inside a `<nav>` or `<aside>` landmark. The only `<nav>` is the header menu, so the breadcrumb trail ("Home » Living in Guelph » Climate Change and the Environment » Garbage and Recycling") is also outside any navigation landmark and is not coded as a list.
- **Fix:** Change `div.custom-page-title` to `<h2>`. Wrap the sidebar link list in `<nav aria-label="Garbage and Recycling section">`. Wrap the breadcrumb in `<nav aria-label="Breadcrumb">` with an `<ol>`, and add `aria-label="Main"` to the header `<nav>`.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3: Recode `div.custom-page-title` as `<h2>`, wrap the sidebar menu in `<nav aria-label="Garbage and Recycling section">`, and mark up the breadcrumb as `<nav aria-label="Breadcrumb"><ol>…</ol></nav>`.
