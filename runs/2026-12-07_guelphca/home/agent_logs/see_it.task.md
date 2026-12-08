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

Page URL: https://guelph.ca/
Collected 2026-12-07T23:41:53 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: See it

Page URL: https://guelph.ca/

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
- img alt="City of Guelph" src=https://guelph.ca/wp-content/uploads/guelph-homepage-2-1536x309.jpg size=1280x258
- img alt="City Icon" src=https://guelph.ca/wp-content/uploads/icons8-city-100.png size=50x50 — inside <a> href=https://guelph.ca/living/recreation/facility-rentals/ link text="Book a Facility"
- img alt="Briefcase Icon" src=https://guelph.ca/wp-content/uploads/icons8-briefcase-100.png size=50x50 — inside <a> href=https://guelph.ca/employment-careers/careers-jobs/ link text="Careers / Jobs"
- img alt="Construction Icon" src=https://guelph.ca/wp-content/uploads/icons8-constructing-100.png size=50x50 — inside <a> href=https://guelph.ca/construction link text="Construction Projects"
- img alt="Gavel Icon" src=https://guelph.ca/wp-content/uploads/icons8-law-100.png size=50x50 — inside <a> href=https://guelph.ca/city-government/mayor-and-council/city-council/agendas-and-mi… link text="Council Meetings"
- img alt="Card Icon" src=https://guelph.ca/wp-content/uploads/icons8-card-payment-1-100.png size=50x50 — inside <a> href=https://guelph.ca/living/getting-around/bus/fares-and-passes/ link text="Fares & Passes"
- img alt="Garbage Truck Icon" src=https://guelph.ca/wp-content/uploads/icons8-garbage-truck-1-100.png size=50x50 — inside <a> href=https://guelph.ca/living/environment/garbage-and-recycling/ link text="Garbage & Recycling"
- img alt="Car Icon" src=https://guelph.ca/wp-content/uploads/icons8-car-100.png size=50x50 — inside <a> href=https://guelph.ca/living/getting-around/drive/parking/ link text="Parking"
- img alt="Ticket Icon" src=https://guelph.ca/wp-content/uploads/icons8-financial-tasks-100.png size=50x50 — inside <a> href=https://guelph.ca/living/provincial-offences-court/ link text="Pay Fine or Ticket"
- img alt="Inspection Icon" src=https://guelph.ca/wp-content/uploads/icons8-architect-100.png size=50x50 — inside <a> href=https://guelph.ca/city-government/building-permits-inspections/ link text="Permits & Inspections"
- img alt="House Icon" src=https://guelph.ca/wp-content/uploads/icons8-house-100.png size=50x50 — inside <a> href=https://guelph.ca/city-government/budget-and-finance/property-taxes/ link text="Property Taxes"
- img alt="Artist Icon" src=https://guelph.ca/wp-content/uploads/icons8-paint-palette-100.png size=50x50 — inside <a> href=https://guelph.ca/living/recreation/recreation-programs/ link text="Recreation Programs"
- img alt="Map Icon" src=https://guelph.ca/wp-content/uploads/icons8-map-1-100.png size=50x50 — inside <a> href=https://experience.arcgis.com/experience/aa79df9526ab4c99914adc950eca9141 link text="Report a Problem"
- img alt="Swimming Icon" src=https://guelph.ca/wp-content/uploads/icons8-swimming-1-100.png size=50x50 — inside <a> href=https://guelph.ca/living/recreation/recreation-programs/swimming/ link text="Swimming & Splashing"
- img alt="Bus Icon" src=https://guelph.ca/wp-content/uploads/icons8-bus-1-100.png size=50x50 — inside <a> href=https://guelph.ca/living/getting-around/bus/schedules/ link text="Transit Schedules & Maps"
- img alt="Helping Icon" src=https://guelph.ca/wp-content/uploads/icons8-volunteering-100.png size=50x50 — inside <a> href=https://guelph.ca/living/volunteer-opportunities/ link text="Volunteer Opportunities"
- img alt="Water Icon" src=https://guelph.ca/wp-content/uploads/icons8-water-1-100.png size=50x50 — inside <a> href=https://guelph.ca/waterbill/ link text="Water Bill"
- img alt="Front of south end community centre" src=https://guelph.ca/wp-content/uploads/Dudek-Photography-002-2-768x512.jpg size=346x231
- img alt="Downtown Infrastructure Renewal Program" src=https://guelph.ca/wp-content/uploads/downtown-infrastructure.png size=346x230 — inside <a> href=https://haveyoursay.guelph.ca/en/folders/downtown-renewal link text="Downtown Infrastructure Renewal Program"
- img alt="apartment building being constructed" src=https://guelph.ca/wp-content/uploads/funding-and-incentives.jpg size=346x230 — inside <a> href=/living/house-and-home/housing-in-guelph/ link text="Housing in Guelph"
- img alt="Strategic Plan" src=https://guelph.ca/wp-content/uploads/SP_WebHead-home2-768x206.jpg size=346x230 — inside <a> href=/plans-and-strategies/strategic-plan/ link text="Guelph\u2019s Strategic Plan"
- img alt="Guelph Museums - Your stories live here." src=https://guelph.ca/wp-content/uploads/guelph-museums-logo-300x104.png size=234x82 — inside <a> href=https://guelphmuseums.ca/ link text=""
- img alt="Guelph Police Service" src=https://guelph.ca/wp-content/uploads/guelph-police-service-logo-300x100.png size=234x78 — inside <a> href=https://www.guelphpolice.ca/ link text=""
- img alt="Guelph Public Library" src=https://guelph.ca/wp-content/uploads/guelph-public-library-logo-300x101.png size=234x79 — inside <a> href=https://www.guelphpl.ca/ link text=""
- img alt="River Run Centre" src=https://guelph.ca/wp-content/uploads/river-run-centre-logo-300x100.png size=234x78 — inside <a> href=https://riverrun.ca/ link text=""
- img alt="Sleeman Centre" src=https://guelph.ca/wp-content/uploads/sleeman-centre-logo-1.png size=82x65 — inside <a> href=https://thesleemancentre.com/ link text=""
- img alt="City of Guelph" src=https://guelph.ca/wp-content/uploads/cog_logo.png size=250x75
- img alt="Bluesky" src=https://guelph.ca/wp-content/uploads/bluesky-1.png size=45x35 — inside <a> href=https://bsky.app/profile/guelph.ca link text=""
- img alt="Facebook" src=https://guelph.ca/wp-content/uploads/facebook.png size=45x35 — inside <a> href=https://facebook.com/cityofguelph link text=""
- img alt="Instagram" src=https://guelph.ca/wp-content/uploads/instagram.png size=45x35 — inside <a> href=https://www.instagram.com/cityofguelph/ link text=""
- img alt="LinkedIn" src=https://guelph.ca/wp-content/uploads/linkedin-1.png size=45x35 — inside <a> href=https://www.linkedin.com/company/city-of-guelph link text=""
- img alt="X" src=https://guelph.ca/wp-content/uploads/x.png size=45x35 — inside <a> href=https://x.com/cityofguelph link text=""
- img alt="YouTube" src=https://guelph.ca/wp-content/uploads/youtube-1.png size=45x35 — inside <a> href=https://youtube.com/user/cityofguelph link text=""
- img alt="Have Your Say" src=https://guelph.ca/wp-content/uploads/haveyoursay.png size=45x35 — inside <a> href=https://haveyoursay.guelph.ca/en/ link text=""

### Headings in order
- h3: "News and Notices" (inside <main>)
- h3: "Upcoming Events" (inside <main>)
- h2: "Featured" (inside <main>)
- h3: "Related Websites" (inside <main>)

### Text styled like a heading but not coded as one (large or bold, short)
None found.

### Lists (27 total, 0 <li> outside a list)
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
- <ul> 5 items: "Request for Interest (RFI) Guelph Emerg\u2026"; "Guelph Transit launches digital signage\u2026"; "Proposed development in your community:\u2026"
- <ul> 2 items: "Post-election Survey December 1, 2026"; "Local Service Policy Survey November 17\u2026"
- <ul> 4 items: "Accessibility"; "Contact"; "Privacy"

### Tables
No tables.

### Landmarks
- <header> role=None label=null
- <form> role=search label=null nested in <header>
- <nav> role=None label=null nested in <header>
- <main> role=None label=null
- <main> role=None label=null nested in <main>
- <footer> role=None label=null

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
- **image-redundant-alt** (minor), 1 element(s): Alternative text of images should not be repeated as text
  - `.wp-image-199819` `<img loading="lazy" decoding="async" width="600" height="450" src="/wp-content/uploads/..." alt="Downtown Infrastruct..." class="wp-image-199819" style="border-top-left-radi..." srcset="https://guelp…`
- **landmark-main-is-top-level** (moderate), 1 element(s): Main landmark should not be contained in another landmark
  - `.entry-content > main` `<main class="wp-block-group has-global-padding is-layout-constrained wp-block-group-is-layout-constrained" style="margin-top:0;margin-bottom:0;padding-top:var(--wp--preset--spacing--20);padding-botto…`
- **landmark-no-duplicate-main** (moderate), 1 element(s): Document should not have more than one main landmark
  - `#wp--skip-link--target` `<main id="wp--skip-link--target" class="wp-block-group is-layout-flow wp-block-group-is-layout-flow" style="margin-top:0px;margin-bottom:0px;padding-right:0;padding-left:0">`
- **landmark-unique** (moderate), 1 element(s): Landmarks should have a unique role or role/label/title (i.e. accessible name) combination
  - `#wp--skip-link--target` `<main id="wp--skip-link--target" class="wp-block-group is-layout-flow wp-block-group-is-layout-flow" style="margin-top:0px;margin-bottom:0px;padding-right:0;padding-left:0">`
- **page-has-heading-one** (moderate), 1 element(s): Page should contain a level-one heading
  - `html` `<html lang="en-CA">`

#### Incomplete / needs review (yours to judge)
- **color-contrast** (serious), 5 element(s): Elements must meet minimum color contrast ratio thresholds
  - `a[data-a11y-ix="87"]` `<a href="#" data-a11y-ix="87"><img src="/wp-content/plugins/gtranslate/flags/24/en-ca.png" height="24" width="24" alt="en"> English</a>` | ratio 0:1, fg None, bg None, 12.0pt (16px) normal, needs 4.5:1
  - `a[data-a11y-ix="123"]` `<a href="https://events.guelph.ca/event/post-election-survey/" class="external-link-favicon" style="background-image: url(&quot;https://www.google.com/s2/favicons?sz=32&amp;domain=events.guelph.ca&qu…` | ratio 0:1, fg None, bg None, 12.6pt (16.8px) normal, needs 4.5:1
  - `a[data-a11y-ix="124"]` `<a href="https://events.guelph.ca/event/local-service-policy-survey/" class="external-link-favicon" style="background-image: url(&quot;https://www.google.com/s2/favicons?sz=32&amp;domain=events.guelp…` | ratio 0:1, fg None, bg None, 12.6pt (16.8px) normal, needs 4.5:1
  - `a[href$="events.guelph.ca/"]` `<a href="https://events.guelph.ca/" data-type="link" data-id="https://events.guelph.ca/" class="external-link-favicon" style="background-image: url(&quot;https://www.google.com/s2/favicons?sz=32&amp;…` | ratio 0:1, fg None, bg None, 12.6pt (16.8px) normal, needs 4.5:1
  - `a[data-a11y-ix="127"]` `<a href="https://haveyoursay.guelph.ca/en/folders/downtown-renewal" class="external-link-favicon" style="background-image: url("https://www.google.com/s2/favicons?sz=32&domain=haveyoursay.guelph.ca")…` | ratio 0:1, fg None, bg None, 12.6pt (16.8px) normal, needs 4.5:1

#### Passed (does not prove the check passes)
color-contrast, heading-order, image-alt, image-redundant-alt, landmark-banner-is-top-level, landmark-contentinfo-is-top-level, landmark-main-is-top-level, landmark-no-duplicate-banner, landmark-no-duplicate-contentinfo, landmark-one-main, landmark-unique, list, listitem, region

## Screenshots

Image desktop_1.jpg: desktop 1280px, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\desktop_1.jpg]
Image desktop_2.jpg: desktop 1280px, part 2 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\desktop_2.jpg]
Image w320_1.jpg: 320px wide (reflow), part 1 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\w320_1.jpg]
Image w320_2.jpg: 320px wide (reflow), part 2 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\w320_2.jpg]
Image w320_3.jpg: 320px wide (reflow), part 3 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\w320_3.jpg]
Image zoom200_1.jpg: 200% zoom, part 1 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\zoom200_1.jpg]
Image zoom200_2.jpg: 200% zoom, part 2 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\zoom200_2.jpg]
Image zoom200_3.jpg: 200% zoom, part 3 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\zoom200_3.jpg]
(note: zoom200 screenshots shown cover only part of the page. )
Now return the completed checklist between <checklist> and </checklist>.