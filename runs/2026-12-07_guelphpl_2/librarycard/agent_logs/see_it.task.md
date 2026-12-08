# SYSTEM PROMPT

# Accessibility Review: Shared Context

You are one of three accessibility review agents. Each agent reviews **one section** of the checklist for the same web page:

| Agent | Section | POUR principle | Checks |
|---|---|---|---|
| See it | Can users perceive the content? | Perceivable | S1–S3 |
| Use it | Can users operate the page? | Operable, Robust | U1, U3, U6 |
| Understand it | Can users understand the content and forms? | Understandable | D1, D3, D6, D7 |

You will be given:

1. This file (`context_shared.md`): the rules every agent follows.
2. Your **section context** file: your inputs and tips for judging your checks.
3. Your own copy of your **section checklist**, which you must fill in and return.
4. The page data listed in your section context (HTML, accessibility tree, screenshots, axe-core findings).

Review only your own section. The other agents handle the rest, and code combines the three checklists and calculates the scores.

**There is no human review step.** Your checklist is final: it is scored as-is and compared against a human-made baseline for the same page. Always commit to a Result using your best judgment, even when the evidence is incomplete, and use **Confidence** to show how sure you are. Never ask for, defer to or recommend a human check in any field (Evidence, Fix or Section priorities).

## Background

- **Standard:** WCAG 2.2 Level A and AA (a selected subset of 10 checks).
- **Legal baseline:** Ontario's AODA requires WCAG 2.0 Level AA. Checks marked `AODA baseline: No` come from WCAG 2.1 or 2.2. Score them like any other check, and when one fails, say in the evidence that it goes beyond the AODA requirement.

## Scoring rules

### Result
| Result | Points | Use when |
|---|---|---|
| Pass | 1 | Every instance on the page meets the check |
| Partial | 0.5 | Most instances meet it, a few isolated failures |
| Fail | 0 | Widespread failure, or any failure that blocks a task |
| N/A | not scored | The page has nothing the check applies to (e.g. no video) |

### Impact weight
| Impact | Weight | Meaning |
|---|---|---|
| High | 3 | Blocks access for a user group (can't read, reach or complete a task) |
| Medium | 2 | Makes the page hard or slow to use, but a workaround exists |
| Low | 1 | Annoyance or best practice; little effect on completing tasks |

**Score field:** points × weight (e.g. Partial on a High check = 1.5). For N/A, write `N/A`. Section and overall totals are calculated by code, not by you.

## Test methods

Each check lists a test method that tells you how far to trust your own judgment:

- **Auto:** decide from the HTML, accessibility tree or axe-core findings alone. Confidence should usually be High.
- **Auto + Manual:** detect it from the code or axe-core, then use judgment to confirm (e.g. alt text exists, but is it meaningful?).
- **Manual:** normally needs interaction or visual testing (keyboard, zoom, screen reader). Use the screenshots and code to make your best judgment and tick **Confidence: Low** unless the evidence is clear-cut.

## Using axe-core findings

- axe-core results are given to you as evidence. Treat an axe **violation** as strong evidence of failure, but confirm it applies and judge how widespread it is (Partial or Fail).
- axe **passing** a rule does not prove the check passes. axe cannot judge meaning (e.g. whether alt text is accurate). Look for yourself.
- Items axe lists as **incomplete / needs review** are yours to judge.

## Rules

1. In your checklist copy, tick exactly one box (change `[ ]` to `[x]`) in each **Result** and **Confidence** list, and replace every `TODO`. Leave unticked boxes as `[ ]`.
2. Do not change check text, IDs, impact, WCAG references, test methods or the Markdown structure. Code parses this file.
3. Judge only what is in the data you were given. Never invent elements or behaviour.
4. For every **Partial** or **Fail**, quote the specific element, selector or text as evidence, and say how many instances fail if you can count them.
5. For a **Pass**, give one short line of evidence (e.g. "All 6 `<img>` elements have descriptive alt text").
6. Use **N/A** only when the page truly has nothing the check applies to, and say why.
7. Each **Fix** should be short and specific enough that a developer could apply it directly (e.g. `Add alt="Team photo at 2025 retreat" to img.hero`). For Pass and N/A, write `None`.
8. Do not mark the same problem down in two checks unless it truly fails both. Your section context lists the overlaps to watch for.
9. In **Section priorities**, list fixes in this order: High-impact Fails, then other Fails, then Partials, highest weight first.


---

# Section Context: See it (S1–S3)

Your question: **can users perceive the content?** This covers images, contrast, structure, captions, colour, zoom and reflow.

## Your inputs

- Full-page screenshots at **1280px** (desktop), **320px** (reflow) and **200% zoom**.
- HTML of all `<img>`, `<svg>`, `<video>`, `<audio>`, `<iframe>`, headings, lists, tables and landmark elements.
- axe-core findings for: `image-alt`, `role-img-alt`, `svg-img-alt`, `color-contrast`, `heading-order`, `list`, `listitem`, `td-headers-attr`, `th-has-data-cells`, `landmark-*`, `video-caption`.

## Tips for your checks

- **S1 Alt text:** Fail empty or useless alt on informative images ("image", "photo", "IMG_2041.jpg", the file name). Decorative images (spacers, background flourishes) should have `alt=""`. An image inside a link needs alt describing where the link goes.
- **S2 Text contrast:** Rely on axe `color-contrast` results. Text over images or gradients is often marked incomplete by axe: judge it from the screenshot.
- **S3 Semantics:** Look for text styled as a heading but coded as `<div>` or `<p>`, skipped heading levels, more than one `<h1>`, visual lists not coded as `<ul>`/`<ol>`, and data tables without `<th>`.
  - Passing axe `heading-order`, `list` and `landmark-*` rules does not mean the structure is right. axe does not check the following, so check them yourself in the heading list, landmarks and screenshots:
    - headings inside menus (including hidden mega-menus) that come before the page's `<h1>`, so a screen reader user meets them before the main heading;
    - more than one `<nav>` without an `aria-label` to tell them apart;
    - a visual grid or group of cards or links built from `<div>`s instead of a list;
    - duplicated or leftover heading text (for example the same heading twice, or "DRAFT").
  - One or more of these on a page whose structure is otherwise sound is a **Partial**, not a Pass.

## Overlaps to watch for

- Missing **form labels** belong to D1 (Understand it), not S3.
- **Landmarks** used for skipping navigation belong to U6. S3 covers whether the page structure is coded correctly at all.


# USER MESSAGE

Review this page for your section only.

Page URL: https://www.guelphpl.ca/librarycard/
Collected 2026-12-07T23:28:28 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: See it

Page URL: https://www.guelphpl.ca/librarycard/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### S1: Do all informative images have meaningful alt text, and decorative images an empty alt (`alt=""`)?

- Impact: High (weight 3)
- WCAG: 1.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Blind / screen reader users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. TODO

</checklist>

## Page data

### Images and media (in page order)
`alt=null` means the alt attribute is missing; `alt=""` means empty (decorative).
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" focusable="false" style="display: none;"><symbol id="icon--bb-biblioevents-feed" viewBox="0 0 18 18"><path d="M6.20311259,10.3750134 L4…`
- img alt="Google Translate" src=https://www.gstatic.com/images/branding/googlelogo/1x/googlelogo_color_42x16dp.png size=37x14 — inside <a> href=https://translate.google.com link text="Translate"
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="svg_icon " focusable="false" height="14" viewBox="0 0 30 32" width="14" xmlns="http://www.w3.org/2000/svg"> <path d="M6.848 26.2…` — inside <a> href=# link text="AdminAdmin settings"
- picture `<picture>` — inside <a> href=https://www.guelphpl.ca link text=""
- img alt="Guelph Public Library" src=https://cor-liv-cdn-static.bibliocommons.com/images/ONT-GUELPH/logo.png?1796642826540 size=271x65 — inside <a> href=https://www.guelphpl.ca link text=""
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="svg_icon " focusable="false" height="16" style="margin-top:10px;" viewBox="0 0 24 24" width="16" xmlns="http://www.w3.org/2000/s…`
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="svg_icon svg_close_icon" focusable="false" height="16" viewBox="0 0 16 16" width="16" xmlns="http://www.w3.org/2000/svg"> <rect …` — inside <button> href= link text="Clear Text"
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="suggestion-skeleton-icon pulse" data-js="suggestion_skeleton_svg" focusable="false" height="14" preserveAspectRatio="xMinYMin me…`
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="svg_icon " focusable="false" height="16" style="margin-top:10px;" viewBox="0 0 24 24" width="16" xmlns="http://www.w3.org/2000/s…`
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="svg_icon svg_close_icon" focusable="false" height="16" viewBox="0 0 16 16" width="16" xmlns="http://www.w3.org/2000/svg"> <rect …` — inside <button> href= link text="Clear Text"
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" class="suggestion-skeleton-icon pulse" data-js="suggestion_skeleton_svg" focusable="false" height="14" preserveAspectRatio="xMinYMin me…`
- svg title=null aria-hidden `<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" class="cp-svg icon-svg-chevron-down" height="24" viewBox="0 0 24 24" width="24"><p…` — inside <button> href= link text="Read more"
- [hidden] svg title=null aria-hidden `<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" class="cp-svg icon-svg-ellipsis" height="24" viewBox="0 0 24 24" width="24"><path …` — inside <button> href= link text="Read more"
- svg title=null aria-hidden `<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" class="cp-svg icon-svg-close" height="24" viewBox="0 0 24 24" width="24"><path fil…` — inside <button> href= link text="Close message 1 of 1"
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-double-chevron-right c-sidebar-button__icon" width="1.5em" height="1.5em" viewBox="0 0 24 24" xm…` — inside <button> href= link text="Show Menu: Your Library top nav"
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-double-chevron-right c-sidebar-button__icon" width="1.5em" height="1.5em" viewBox="0 0 24 24" xm…` — inside <button> href= link text="Show Menu: Your Library top nav"
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-close" width="1.5em" height="1.5em" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <pat…` — inside <button> href= link text="Close Menu: Your Library top nav"
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-close" width="1.5em" height="1.5em" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <pat…` — inside <button> href= link text="Close Menu: Your Library top nav"
- svg title=null aria-hidden `<svg xmlns:xlink="http://www.w3.org/1999/xlink" aria-hidden="true" focusable="false" class="o-icon o-icon--footer-facebook" width="32" height="32" viewBox="-7 …` — inside <a> href=https://www.facebook.com/GuelphLibrary/ link text=""
- svg title=null aria-hidden `<svg xmlns:xlink="http://www.w3.org/1999/xlink" aria-hidden="true" focusable="false" class="o-icon o-icon--footer-instagram" width="32" height="32" viewBox="-7…` — inside <a> href=https://www.instagram.com/guelphpubliclibrary/?hl=en link text=""
- svg title=null aria-hidden `<svg xmlns:xlink="http://www.w3.org/1999/xlink" aria-hidden="true" focusable="false" class="o-icon o-icon--footer-youtube" width="32" height="32" viewBox="-6 -…` — inside <a> href=https://www.youtube.com/user/GuelphPublicLibrary link text=""
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-close" width="1.5em" height="1.5em" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <pat…` — inside <button> href= link text="Close Menu: Your Library top nav"
- [hidden] svg title=null aria-hidden `<svg focusable="false" aria-hidden="true" class="o-icon o-icon-close" width="1.5em" height="1.5em" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <pat…` — inside <button> href= link text="Close Menu: Your Library top nav"
- [hidden] svg title="Back to top" `<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <title>Back to top</title> <path fill-rule="evenodd" clip-rule="evenodd" d="M11 20V7.83L5.41 13.42…` — inside <button> href= link text="Back to top"
- [hidden] img alt="" src=https://www.gstatic.com/images/branding/productlogos/translate_2026/v1/web-24dp/logo_tran… size=0x0
- [hidden] svg title=null `<svg width="24" height="24" viewBox="0 0 24 24" focusable="false" class="VIpgJd-yAWNEb-hvhgNd-THI6Vb NMm5M"><path d="M21 7h-6.31l.95-4.57.03-.32c0-.41-.17-.79-…` — inside <button> href= link text=""
- [hidden] svg title=null `<svg width="24" height="24" viewBox="0 0 24 24" focusable="false" class="VIpgJd-yAWNEb-hvhgNd-THI6Vb NMm5M"><path d="M21 7h-6.31l.95-4.57.03-.32c0-.41-.17-.79-…` — inside <button> href= link text=""
- [hidden] svg title=null `<svg width="24" height="24" viewBox="0 0 24 24" focusable="false" class="VIpgJd-yAWNEb-hvhgNd-THI6Vb NMm5M"><path d="M3 17h6.31l-.95 4.57-.03.32c0 .41.17.79.44…` — inside <button> href= link text=""
- [hidden] svg title=null `<svg width="24" height="24" viewBox="0 0 24 24" focusable="false" class="VIpgJd-yAWNEb-hvhgNd-THI6Vb NMm5M"><path d="M3 17h6.31l-.95 4.57-.03.32c0 .41.17.79.44…` — inside <button> href= link text=""
- [hidden] iframe `<iframe name="votingFrame" frameborder="0">`
- [visually-hidden] svg title=null `<svg xmlns="http://www.w3.org/2000/svg" class="VIpgJd-ZVi9od-aZ2wEe" width="96px" height="96px" viewBox="0 0 66 66"><circle class="VIpgJd-ZVi9od-aZ2wEe-Jt5cK" …`

### Headings in order
- [hidden] h2: "Search" (inside <div>)
- [hidden] h2: "Browse the library" (inside <nav>)
- [hidden] h3: "Discover" (inside <nav>)
- [hidden] h3: "Audience" (inside <nav>)
- [hidden] h3: "Featured collections" (inside <nav>)
- [hidden] h3: "Local history resources" (inside <nav>)
- [hidden] h3: "More" (inside <nav>)
- [hidden] h2: "Programs and events" (inside <nav>)
- [hidden] h3: "By Audience" (inside <nav>)
- [hidden] h3: "By Interest" (inside <nav>)
- [hidden] h3: "Featured Programs" (inside <nav>)
- [hidden] h2: "Services" (inside <nav>)
- [hidden] h2: "Programs and events DRAFT" (inside <nav>)
- [hidden] h3: "By Audience" (inside <nav>)
- [hidden] h3: "By Interest" (inside <nav>)
- [hidden] h3: "Featured Programs" (inside <nav>)
- h1: "Get a Library card" (inside <main>)
- h2: "Register for a Guelph Public Library card" (inside <main>)
- h3: "How to get an adult card:" (inside <main>)
- h3: "How to get a children's card:" (inside <main>)
- h3: "How to get a digital access card:" (inside <main>)
- h3: "How to get an extended access card:" (inside <main>)
- h3: "If you do not live in Guelph" (inside <main>)
- h2: "What you can do with your library card:" (inside <main>)
- h3: "Library PIN" (inside <main>)
- h2: "Borrowing" (inside <main>)
- h3: "Automatic renewal of library materials" (inside <main>)
- h3: "Notices" (inside <main>)
- h4: "Delivery schedule of notices" (inside <main>)
- [visually-hidden] h4: "" (inside <main>)
- h2: "Lost/damaged items" (inside <main>)
- h3: "How to pay for lost or damaged items" (inside <main>)
- h3: "Lost or stolen cards" (inside <main>)
- h2: "Contact us" (inside <main>)
- [visually-hidden] h2: "Footer Menu" (inside <footer>)
- h3: "Your Library" (inside <footer>)
- h3: "Stay informed" (inside <footer>)
- h3: "Get involved" (inside <footer>)
- h3: "Connect" (inside <footer>)
- [visually-hidden] h3: "Contact the Library" (inside <footer>)
- [hidden] h3: "Contact the Library" (inside <footer>)

### Text styled like a heading but not coded as one (large or bold, short)
None found.

### Lists (41 total, 0 <li> outside a list)
- <ul> 3 items: "FAQs"; "Catalogue and Account help"; "Contact Us"
- <ul> 0 items: 
- <ul> 24 items: "Log In / Register"; ""; ""
- <ul> 0 items: 
- <ul> 0 items: 
- <ul> 6 items (in nav): "Browse the library"; "Programs and events"; "Digital library"
- <ul> 5 items (in nav): "Staff picks"; "New and on order"; "Award winners"
- <ul> 3 items (in nav): "Kids"; "Teens"; "Adults"
- <ul> 4 items (in nav): "Accessible collections"; "Library of Things"; "Technology resources"
- <ul> 5 items (in nav): "Local history"; "Archives and historical records"; "Genealogy"
- <ul> 2 items (in nav): "Can't find it? Request it!"; "Book donations"
- <ul> 6 items (in nav): "All Events"; "Babies"; "Toddlers and Preschoolers"
- <ul> 6 items (in nav): "Storytimes"; "Book clubs and writing"; "Language learning"
- <ul> 5 items (in nav): "Author talks and lectures"; "Farewell to Main"; "Reading Buddies"
- <ul> 2 items (in nav): "Suggest a program"; "Program feedback survey"
- <ul> 5 items (in nav): "1,000 Books Before Grade One"; "Book bundles"; "Book clubs"
- <ul> 5 items (in nav): "Digital support services"; "Tech Help"; "Makerspace"
- <ul> 3 items (in nav): "Printing, scanning and copying"; "Space rentals"; "Tours and class visits"
- <ul> 6 items (in nav): "All Events"; "Babies"; "Toddlers and Preschoolers"
- <ul> 6 items (in nav): "Storytimes"; "Book clubs and writing"; "Language learning"
- <ul> 5 items (in nav): "Author talks and lectures"; "Farewell to Main"; "Reading Buddies"
- <ul> 2 items (in nav): "Suggest a program"; "Program feedback survey"
- <ul> 1 items: "The accessible lift for the Main Librar\u2026"
- <ul> 9 items (in nav): "About us"; "Career opportunities"; "Donate"
- <ul> 2 items (in nav): "Agendas and minutes"; "Become a board member"
- <ul> 9 items (in nav): "About us"; "Career opportunities"; "Donate"
- <ul> 2 items (in nav): "Agendas and minutes"; "Become a board member"
- <ul> 1 items: "Show identification with your name and \u2026"
- <ul> 10 items: "Driver\u2019s License or Ontario Photo Card"; "Health Card *"; "Passport *"
- <ul> 1 items: "Guelph property owners should show proo\u2026"
- <ul> 3 items: "Children under age 13 must be with thei\u2026"; "Parents/guardian must show identificati\u2026"; "Parents/guardian are not required to ha\u2026"
- <ul> 1 items: "Show identification with your name."
- <ul> 7 items: "Borrow library materials"; "Place holds and create list in the publ\u2026"; "Request materials from other library sy\u2026"
- <ul> 6 items: "Items that are on hold"; "Mobile hotspots"; "Parks Passes"
- <ul> 3 items: ""; ""; ""
- <ul> 7 items: "About us"; "Accessibility"; "Get a Library card"
- <ul> 2 items: "New Central Library"; "Newsroom"
- <ul> 4 items: "Career opportunities"; "Donate"; "Friends of the Guelph Public Library"
- <ul> 6 items: "Contact us"; "Hours and locations"; "Ask a Librarian"
- <ul> 9 items (in nav): "About us"; "Career opportunities"; "Donate"
... 1 more lists not shown

### Tables
- 5 rows, 0 <th>, caption=null, role=None `<table> <tbody> <tr> <td><strong>Item Borrowed</strong></td> <td><strong>Loan Period</strong></td> <td><strong>Renewals</strong></td> </tr> <tr> <td>Audiobooks, Binoculars, Board Games, Books, Cognitive Care Kit, Compact Discs, Disc Golf Sets, DVD &amp; Blu-Ray,<br> Kill a watt power meter, Knittin…`
- 9 rows, 0 <th>, caption=null, role=None `<table> <tbody> <tr> <td><strong>Notice type</strong></td> <td><strong>Format</strong></td> <td><strong>Delivery schedule</strong></td> </tr> <tr> <td>Hold pickup notice</td> <td>Email/text</td> <td>6 a.m. next day</td> </tr> <tr> <td>Hold pickup notice</td> <td>Phone call</td> <td>Same day (after …`

### Landmarks
- <header> role=None label=null
- <div> role=search label=null nested in <header>
- [hidden] <div> role=search label=null nested in <header>
- <nav> role=None label=null nested in <header>
- <main> role=None label=null
- <aside> role=None label=null nested in <main>
- <nav> role=None label="Your Library top nav" nested in <aside>
- [hidden] <nav> role=None label="Your Library top nav" nested in <aside>
- <footer> role=None label=null
- [hidden] <nav> role=None label="Your Library top nav"

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
- **color-contrast** (serious), 2 element(s): Elements must meet minimum color contrast ratio thresholds
  - `#header_search_target_id_2gqmldkunt2onhhkr5fceef2qh` `<select class="form-control header_search_select" data-js="header_search_target" data-test-id="header-other-search-options" id="header_search_target_id_2gqmldkunt2onhhkr5fceef2qh" name="searchOpt" te…` | ratio 0:1, fg None, bg None, 10.5pt (14px) normal, needs 4.5:1
  - `#search_filter_id_3ee01qf78crif4an37vutg3cis` `<select class="form-control header_search_select" data-js="search_type" data-test-id="header-search-type-dropdown" id="search_filter_id_3ee01qf78crif4an37vutg3cis" name="t" testid="search_filter" dat…` | ratio 0:1, fg None, bg None, 10.5pt (14px) normal, needs 4.5:1

#### Passed (does not prove the check passes)
color-contrast, heading-order, image-alt, image-redundant-alt, landmark-banner-is-top-level, landmark-contentinfo-is-top-level, landmark-main-is-top-level, landmark-no-duplicate-banner, landmark-no-duplicate-contentinfo, landmark-no-duplicate-main, landmark-one-main, landmark-unique, list, listitem, page-has-heading-one, region, td-headers-attr, th-has-data-cells

## Screenshots

Image desktop_1.jpg: desktop 1280px, part 1 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\desktop_1.jpg]
Image desktop_2.jpg: desktop 1280px, part 2 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\desktop_2.jpg]
Image desktop_3.jpg: desktop 1280px, part 3 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\desktop_3.jpg]
Image w320_1.jpg: 320px wide (reflow), part 1 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\w320_1.jpg]
Image w320_2.jpg: 320px wide (reflow), part 2 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\w320_2.jpg]
Image w320_3.jpg: 320px wide (reflow), part 3 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\w320_3.jpg]
(note: w320 screenshots shown cover only part of the page. )
Image zoom200_1.jpg: 200% zoom, part 1 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\zoom200_1.jpg]
Image zoom200_2.jpg: 200% zoom, part 2 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\zoom200_2.jpg]
Image zoom200_3.jpg: 200% zoom, part 3 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\librarycard\evidence\screens\zoom200_3.jpg]
(note: zoom200 screenshots shown cover only part of the page. (page continues: only the first 4800px of 5110px were captured))
Now return the completed checklist between <checklist> and </checklist>.