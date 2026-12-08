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

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/
Collected 2026-12-07T23:43:03 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: See it

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/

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
- img alt="City of Guelph" src=https://guelph.ca/wp-content/uploads/cog_logo.png size=250x75 — inside <a> href=/ link text=""
- svg title=null `<svg class="search-icon" viewBox="0 0 24 24" width="24" height="24"> <path d="M13 5c-3.3 0-6 2.7-6 6 0 1.4.5 2.7 1.3 3.7l-3.8 3.8 1.1 1.1 3.8-3.8c1 .8 2.3 1.3 …` — inside <button> href= link text=""
- img alt="en" src=https://guelph.ca/wp-content/plugins/gtranslate/flags/24/en-ca.png size=24x24 — inside <a> href=# link text="English"
- [hidden] img alt="en" src= size=0x0 — inside <a> href=# link text="English"
- [hidden] img alt="fr" src= size=0x0 — inside <a> href=# link text="French"
- [hidden] img alt="ar" src= size=0x0 — inside <a> href=# link text="Arabic"
- [hidden] img alt="zh-CN" src= size=0x0 — inside <a> href=# link text="Chinese (Simplified)"
- [hidden] img alt="tl" src= size=0x0 — inside <a> href=# link text="Filipino"
- [hidden] img alt="de" src= size=0x0 — inside <a> href=# link text="German"
- [hidden] img alt="gu" src= size=0x0 — inside <a> href=# link text="Gujarati"
- [hidden] img alt="it" src= size=0x0 — inside <a> href=# link text="Italian"
- [hidden] img alt="ne" src= size=0x0 — inside <a> href=# link text="Nepali"
- [hidden] img alt="pa" src= size=0x0 — inside <a> href=# link text="Punjabi"
- [hidden] img alt="es" src= size=0x0 — inside <a> href=# link text="Spanish"
- [hidden] img alt="uk" src= size=0x0 — inside <a> href=# link text="Ukrainian"
- [hidden] img alt="vi" src= size=0x0 — inside <a> href=# link text="Vietnamese"
- [hidden] img alt="Translate" src=https://recollect-images.global.ssl.fastly.net/api/image/widget.google_translate.svg size=0x0 — inside <a> href=# link text="Ti\u1ebfng Vi\u1ec7t"
- [hidden] img alt="Translate" src=https://recollect-images.global.ssl.fastly.net/api/image/widget.google_translate.svg size=0x0 — inside <a> href=# link text="Deutsch"
- img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/60x60/51,51,51/calendar.svg size=35x35 — inside <a> href=# link text="Calendar"
- img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/60x60/51,51,51/waste_wizard.svg size=35x35 — inside <a> href=# link text="Wizard"
- img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/60x60/0,0,0/info.svg size=35x35 — inside <a> href=# link text="Waste Facility"
- img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/60x60/51,51,51/info.svg size=35x35 — inside <a> href=# link text="Need help?"
- [hidden] img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/fa-chevron-right.svg size=0x0 aria-hidden
- [hidden] img alt="" src=https://recollect-images.global.ssl.fastly.net/api/image/fa-chevron-left.svg size=0x0 aria-hidden
- [hidden] img alt="Loading" src=https://recollect-us.global.ssl.fastly.net/0.11.1796411662/images/loading.gif size=0x0
- [hidden] iframe `<iframe name="recollect" title="Collection Schedules and Reminders" id="recollect-frame" noresize="noresize" frameborder="0" cellspacing="0" marginwidth="0" marginheight="0" allowtransparency="true" …`
- img alt="ReCollect" src=https://recollect-images.global.ssl.fastly.net/api/image/widget.recollect_green.svg size=60x12 — inside <a> href=https://routeware.com/solutions/customer-operations/customer-education-outreach/ link text=""
- img alt="Download the Guelph Waste app for Android from the Google Play Store" src=https://web.archive.org/web/20230715002923im_/https://recollect-images.global.ssl.fastly.… size=150x50 — inside <a> href=https://play.google.com/store/apps/details?id=ca.guelph.recollect.waste&utm_sou… link text=""
- img alt="Download the Guelph Waste app for iOS from the Apple App Store" src=https://web.archive.org/web/20230715002923im_/https://recollect-images.global.ssl.fastly.… size=150x50 — inside <a> href=https://itunes.apple.com/app/id1354015207?utm_source=guelphca link text=""
- img alt="City of Guelph" src=https://guelph.ca/wp-content/uploads/cog_logo.png size=250x75
- img alt="Bluesky" src=https://guelph.ca/wp-content/uploads/bluesky-1.png size=45x35 — inside <a> href=https://bsky.app/profile/guelph.ca link text=""
- img alt="Facebook" src=https://guelph.ca/wp-content/uploads/facebook.png size=45x35 — inside <a> href=https://facebook.com/cityofguelph link text=""
- img alt="Instagram" src=https://guelph.ca/wp-content/uploads/instagram.png size=45x35 — inside <a> href=https://www.instagram.com/cityofguelph/ link text=""
- img alt="LinkedIn" src=https://guelph.ca/wp-content/uploads/linkedin-1.png size=45x35 — inside <a> href=https://www.linkedin.com/company/city-of-guelph link text=""
- img alt="X" src=https://guelph.ca/wp-content/uploads/x.png size=45x35 — inside <a> href=https://x.com/cityofguelph link text=""
- img alt="YouTube" src=https://guelph.ca/wp-content/uploads/youtube-1.png size=45x35 — inside <a> href=https://youtube.com/user/cityofguelph link text=""
- img alt="Have Your Say" src=https://guelph.ca/wp-content/uploads/haveyoursay.png size=45x35 — inside <a> href=https://haveyoursay.guelph.ca/en/ link text=""
- [hidden] img alt="" src=https://api.recollect.net/api/widget.gif?area=GuelphON&service=waste&action=impression&ty… size=0x0

### Headings in order
- h1: "Garbage and Recycling" (inside <main>)
- h2: "Calendar" (inside <main>)
- h2: "Latest Updates" (inside <main>)
- h2: "What\u2019s My Collection Day?" (inside <main>)
- h2: "Sign up for Reminders!" (inside <main>)
- h2: "Yes, We Look Through Your Garbage" (inside <main>)
- h3: "What Are We Looking for?" (inside <main>)
- h2: "For More Information" (inside <main>)

### Text styled like a heading but not coded as one (large or bold, short)
- "Garbage and Recycling" 19.32px weight 700 `<div class="custom-page-title">`

### Lists (30 total, 0 <li> outside a list)
- <ul> 6 items (in nav): "Living"; "Business"; "City Government"
- <ul> 3 items (in nav): "Close"; "Arts and CultureGuelph MuseumsGuelph Li\u2026"; "Close"
- <ul> 3 items (in nav): "Arts and CultureGuelph MuseumsGuelph Li\u2026"; "House and HomeBuilding Permits and Insp\u2026"; "Getting AroundCycling and WalkingDrivin\u2026"
- <ul> 5 items (in nav): "Guelph Museums"; "Guelph Library"; "Market Square"
- <ul> 5 items (in nav): "Building Permits and Inspections"; "Lawn and Garden"; "Pets and Wildlife"
- <ul> 5 items (in nav): "Cycling and Walking"; "Driving"; "Guelph Transit"
- <ul> 3 items (in nav): "EnvironmentEnergyGarbage and RecyclingT\u2026"; "Health and SafetyAmbulanceEmergency Pre\u2026"; "Parks and RecreationFacility rentalsOrg\u2026"
- <ul> 4 items (in nav): "Energy"; "Garbage and Recycling"; "Trees"
- <ul> 5 items (in nav): "Ambulance"; "Emergency Preparedness"; "Fire Services"
- <ul> 6 items (in nav): "Facility rentals"; "Organizing Special Events"; "Parks and Trails"
- <ul> 4 items (in nav): "Close"; "Economic DevelopmentAvailable Employmen\u2026"; "Licences and PermitsBizPalBusiness Lice\u2026"
- <ul> 1 items (in nav): "Economic DevelopmentAvailable Employmen\u2026"
- <ul> 6 items (in nav): "Available Employment Land"; "Bids and Tenders"; "Community Improvement Plans"
- <ul> 1 items (in nav): "Licences and PermitsBizPalBusiness Lice\u2026"
- <ul> 4 items (in nav): "BizPal"; "Business Licensing"; "Lottery Licenses"
- <ul> 3 items (in nav): "Close"; "Boards and CommitteesCity CouncilCommit\u2026"; "Close"
- <ul> 3 items (in nav): "Boards and CommitteesCity CouncilCommit\u2026"; "Budget and FinanceBids and TendersCity \u2026"; "City HallAccess to InformationBylaws an\u2026"
- <ul> 4 items (in nav): "City Council"; "Committee of Adjustment"; "Committee of the Whole"
- <ul> 4 items (in nav): "Bids and Tenders"; "City Budget"; "Development Charges"
- <ul> 5 items (in nav): "Access to Information"; "Bylaws and Policies"; "Getting Married"
- <ul> 3 items (in nav): "Mayor and CouncilAccountability and Tra\u2026"; "Property TaxesBills and PaymentsQuestio\u2026"; "Planning and DevelopmentBuilding Permit\u2026"
- <ul> 3 items (in nav): "Accountability and Transparency"; "Mayor\u2019s Office"; "Municipal Elections"
- <ul> 3 items (in nav): "Bills and Payments"; "Questions About Property Taxes"; "Tax Rates and Ratios"
- <ul> 4 items (in nav): "Building Permits and Inspections"; "Current Development Applications"; "Guelph\u2019s Official Plan"
- <ul> 7 items: "English"; "Fran\u00e7ais"; "Ti\u1ebfng Vi\u1ec7t"
- <ul> 1 items: "This Tool"
- <ul> 4 items: "Calendar"; "Wizard"; "Waste Facility"
- <ul> 3 items: "Some City rates and fees changing Janua\u2026"; "Guelph residents can recycle all packag\u2026"; "Keep Mattresses out of The Landfill Mar\u2026"
- <ul> 22 items: "Blue Box Changes"; "Circular Economy"; "Clothing Donation Locations"
- <ul> 4 items: "Accessibility"; "Contact"; "Privacy"

### Tables
No tables.

### Landmarks
- <header> role=None label=null
- <form> role=search label=null nested in <header>
- <nav> role=None label=null nested in <header>
- <main> role=None label=null
- <footer> role=None label=null

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
- **color-contrast** (serious), 6 element(s): Elements must meet minimum color contrast ratio thresholds
  - `a[data-a11y-ix="87"]` `<a href="#" data-a11y-ix="87"><img src="/wp-content/plugins/gtranslate/flags/24/en-ca.png" height="24" width="24" alt="en"> English</a>` | ratio 0:1, fg None, bg None, 12.0pt (16px) normal, needs 4.5:1
  - `a[data-a11y-ix="104"]` `<a href="https://www.circularmaterials.ca/resident-communities/guelph/" class="external-link-favicon" style="background-image: url(&quot;https://www.google.com/s2/favicons?sz=32&amp;domain=www.circul…` | ratio 0:1, fg None, bg None, 15.0pt (20px) normal, needs 4.5:1
  - `#locale-menubutton` `<button class="rClocale btn btn-xs btn-link dropdown-toggle" id="locale-menubutton" aria-label="Your current language is English, select an option to change." aria-haspopup="true" aria-controls="reco…` | ratio 0:1, fg None, bg None, 9.0pt (12px) normal, needs 4.5:1
  - `#social-menubutton` `<button class="rCsocial btn btn-xs btn-link dropdown-toggle" id="social-menubutton" aria-haspopup="true" aria-controls="recollect-social-menu" aria-label="Share" data-toggle="dropdown" data-a11y-ix="…` | ratio 0:1, fg None, bg None, 9.0pt (12px) normal, needs 4.5:1
  - `#rCw-title` `<h2 id="rCw-title" class="widget-title smaller">Calendar</h2>` | ratio 0:1, fg None, bg None, 10.5pt (14px) normal, needs 4.5:1
  - `a[data-a11y-ix="139"]` `<a href="https://forms.office.com/pages/responsepage.aspx?id=yzIx95SWVke3ASKtw7OIt2q7hHR-fjlIpU-kKvcpmopUNTUwQjVXUkdEWks0TjhJQUJFMFBBNzY3OCQlQCN0PWcu" class="external-link-favicon" style="background-…` | ratio 0:1, fg None, bg None, 12.6pt (16.8px) normal, needs 4.5:1

#### Passed (does not prove the check passes)
color-contrast, heading-order, image-alt, image-redundant-alt, landmark-banner-is-top-level, landmark-contentinfo-is-top-level, landmark-main-is-top-level, landmark-no-duplicate-banner, landmark-no-duplicate-contentinfo, landmark-no-duplicate-main, landmark-one-main, landmark-unique, list, listitem, page-has-heading-one, region

## Screenshots

Image desktop_1.jpg: desktop 1280px, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\desktop_1.jpg]
Image desktop_2.jpg: desktop 1280px, part 2 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\desktop_2.jpg]
Image w320_1.jpg: 320px wide (reflow), part 1 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\w320_1.jpg]
Image w320_2.jpg: 320px wide (reflow), part 2 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\w320_2.jpg]
Image w320_3.jpg: 320px wide (reflow), part 3 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\w320_3.jpg]
(note: w320 screenshots shown cover only part of the page. )
Image zoom200_1.jpg: 200% zoom, part 1 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\zoom200_1.jpg]
Image zoom200_2.jpg: 200% zoom, part 2 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\zoom200_2.jpg]
Image zoom200_3.jpg: 200% zoom, part 3 of 6 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\zoom200_3.jpg]
(note: zoom200 screenshots shown cover only part of the page. (page continues: only the first 4800px of 4859px were captured))
Now return the completed checklist between <checklist> and </checklist>.