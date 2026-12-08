# Accessibility Checklist: See it

Page URL: https://guelph.ca/contact/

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
- **Evidence:** All visible informative images have meaningful alt: header and footer logos alt="City of Guelph" (header one links to home), and all 7 footer social icon links have alt naming the destination ("Bluesky", "Facebook", "Instagram", "LinkedIn", "X", "YouTube", "Have Your Say"); axe image-alt passed. Minor best-practice note only: the language flag images use language codes as alt (e.g. alt="en" next to the visible text "English"), which is redundant rather than missing alt.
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
- **Evidence:** axe color-contrast passed with no violations; the one incomplete item (`a[data-a11y-ix="87"]` "English" language switcher) is white text on the near-black nav bar in the screenshot, clearly well above 4.5:1. Body text is black on white or light grey table rows, links are dark blue, and the footer is white on dark grey.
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
- **Evidence:** Overall structure is sound: one h1 "Contact Us", logical h2/h3 order with no menu headings before the h1, all 13 contact tables use `<th>` in `<thead>`, and main/header/footer/aside landmarks exist. Isolated issues: (1) the sidebar box title "Contact Us" is styled as a heading (19.32px bold) but coded as `<div class="custom-page-title">`, so the aside's link list has no heading; (2) the 7 footer social icon links (Bluesky to Have Your Say) form a visual group but are not in a `<ul>` (only 2 non-menu lists exist on the page); (3) the "Home » Contact Us" breadcrumb is not in a `<nav>` (the only `<nav>` is the header menu); (4) axe `region` flags 1 block of content outside any landmark (`.wp-block-column:nth-child(1) > .wp-block-group`).
- **Fix:** Change `<div class="custom-page-title">Contact Us</div>` in the aside to `<h2 class="custom-page-title">`; wrap the footer social links in `<ul>`/`<li>`; wrap the breadcrumb in `<nav aria-label="Breadcrumb">`; move the flagged `.wp-block-group` inside the `<footer>` or `<main>` landmark.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3 (Partial, High): Code the sidebar title `div.custom-page-title` as an `<h2>`, put the footer social links in a `<ul>`, wrap the breadcrumb in `<nav aria-label="Breadcrumb">`, and move the content block flagged by axe `region` inside a landmark.
