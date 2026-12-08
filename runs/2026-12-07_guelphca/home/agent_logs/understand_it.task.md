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

# Section Context: Understand it (D1, D3, D6, D7)

Your question: **can users understand the content and complete forms?** This covers form labels, errors, link text, unexpected changes, login, titles, language and headings.

## Your inputs

- The page's `<html lang>`, `<title>`, and all headings (`<h1>`–`<h6>`) in order.
- HTML of all forms: inputs, labels, placeholders, `aria-describedby`, `aria-invalid`, error messages, and any CAPTCHA.
- A list of every link with its text, accessible name and destination URL.
- A **form-submit test** from Playwright: a screenshot and HTML after submitting each form empty, plus whether the page changed when a `<select>` or radio option was changed.
- axe-core findings for: `label`, `label-title-only`, `form-field-multiple-labels`, `autocomplete-valid`, `link-name`, `html-has-lang`, `html-lang-valid`, `document-title`, `empty-heading`.

## Tips for your checks

- **D1 Form labels:** Each input needs a visible label linked by `<label for>`, wrapping, or `aria-labelledby`. Placeholder text alone is a Fail. Search boxes with a visible button labelled "Search" and an `aria-label` can Pass.
- **D3 Link purpose:** Fail repeated vague link text ("click here", "read more", "learn more") that points to different places, unless an `aria-label` makes each one clear. Bare URLs as link text count as Partial.
- **D6 Page title:** Fail if `<title>` is missing, generic ("Home", "Untitled", "Document") or doesn't say what the page is.
- **D7 Page language:** Pass if `<html lang>` is present and valid (e.g. `en`, `en-CA`, `fr`). Fail if missing or invalid.

## Overlaps to watch for

- Whether headings are **coded** as headings belongs to S3 (See it). D1–D7 do not judge heading wording.
- D3 covers links with **no name at all** as well as links whose name is **unclear**.


# USER MESSAGE

Review this page for your section only.

Page URL: https://guelph.ca/
Collected 2026-12-07T23:41:53 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Understand it

Page URL: https://guelph.ca/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### D1: Do all form fields have visible labels or instructions tied to the input?

- Impact: High (weight 3)
- WCAG: 3.3.2 / 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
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

### D3: Is each link's purpose clear from its text (no bare "click here" or "read more")?

- Impact: Medium (weight 2)
- WCAG: 2.4.4 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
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

### D6: Does each page have a unique, descriptive `<title>`?

- Impact: Low (weight 1)
- WCAG: 2.4.2 (Level A) | AODA baseline: Yes
- Test method: Auto
- Who it affects: Screen reader users, all users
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

### D7: Is the page language set with a `lang` attribute on `<html>`?

- Impact: Low (weight 1)
- WCAG: 3.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto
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

### Page basics
- `<html>` tag: `<html lang="en-CA">`
- lang attribute: "en-CA"
- `<title>`: "City of Guelph"

### Headings in order
- h3: "News and Notices"
- h3: "Upcoming Events"
- h2: "Featured"
- h3: "Related Websites"

### Forms (1)
- form #0 method=get action=/search/ role=search; submit: "Search"
  - <input type=search> | label(s): "Search" [visually-hidden] | placeholder="Search" | required
- CAPTCHA: none found

### Form-submit test (each form submitted empty on a fresh page load)
- form #0 submitted with "": url changed=False; invalid fields=1; alerts=none
  - `<input class="wp-block-search__input" id="wp-block-search__input-1" placeholder="Search" value="" type="search" name="q…` browser message="Please fill out this field."

### Changing a <select> or radio button
No selects or radio buttons.

### Links (146 total)
#### Same link name going to different places
None.
#### Vague, empty or URL-like link names
None.
#### All links (text | accessible name if different | destination)
- [visually-hidden] "Skip to content" | https://guelph.ca/#wp--skip-link--target
- "" | name "City of Guelph" | https://guelph.ca/ (image only)
- "Living" | https://guelph.ca/living/
- [hidden] "Arts and Culture" | name "" | https://guelph.ca/living/arts-and-culture/
- [hidden] "Guelph Museums" | name "" | https://guelphmuseums.ca/ (new window)
- [hidden] "Guelph Library" | name "" | https://www.guelphpl.ca/ (new window)
- [hidden] "Market Square" | name "" | https://guelph.ca/living/arts-and-culture/market-square/
- [hidden] "Public Art" | name "" | https://guelph.ca/living/arts-and-culture/public-art/
- [hidden] "River Run Centre" | name "" | https://riverrun.ca/ (new window)
- [hidden] "House and Home" | name "" | https://guelph.ca/living/house-and-home/
- [hidden] "Building Permits and Inspections" | name "" | https://guelph.ca/city-government/building-permits-inspections/
- [hidden] "Lawn and Garden" | name "" | https://guelph.ca/living/house-and-home/lawn-and-garden/
- [hidden] "Pets and Wildlife" | name "" | https://guelph.ca/living/pets-and-animals/
- [hidden] "Rental Housing" | name "" | https://guelph.ca/city-government/planning-and-development/community-plans-studies/shared…
- [hidden] "Water and Sewer Rebates" | name "" | https://guelph.ca/living/environment/water/rebates/
- [hidden] "Getting Around" | name "" | https://guelph.ca/living/getting-around/
- [hidden] "Cycling and Walking" | name "" | https://guelph.ca/living/getting-around/cycling-and-walking/
- [hidden] "Driving" | name "" | https://guelph.ca/living/getting-around/drive/
- [hidden] "Guelph Transit" | name "" | https://guelph.ca/living/getting-around/bus/
- [hidden] "Maps" | name "" | https://guelph.ca/living/getting-around/mapping/
- [hidden] "Parking" | name "" | https://guelph.ca/living/getting-around/drive/parking/
- [hidden] "Environment" | name "" | https://guelph.ca/living/environment/
- [hidden] "Energy" | name "" | https://guelph.ca/living/environment/energy/
- [hidden] "Garbage and Recycling" | name "" | https://guelph.ca/living/environment/garbage-and-recycling/
- [hidden] "Trees" | name "" | https://guelph.ca/living/environment/trees/
- [hidden] "Water and Sewer" | name "" | https://guelph.ca/living/environment/water/
- [hidden] "Health and Safety" | name "" | https://guelph.ca/living/health-and-safety/
- [hidden] "Ambulance" | name "" | https://guelph.ca/living/emergency-services/ambulance-service/
- [hidden] "Emergency Preparedness" | name "" | https://guelph.ca/living/emergency-services/emergency-management-and-preparedness/
- [hidden] "Fire Services" | name "" | https://guelph.ca/living/emergency-services/fire-service/
- [hidden] "Police Services" | name "" | https://www.guelphpolice.ca/ (new window)
- [hidden] "Provincial Offences Court" | name "" | https://guelph.ca/living/provincial-offences-court/
- [hidden] "Parks and Recreation" | name "" | https://guelph.ca/living/recreation/
- [hidden] "Facility rentals" | name "" | https://guelph.ca/living/recreation/facility-rentals/
- [hidden] "Organizing Special Events" | name "" | https://guelph.ca/living/recreation/special-events/
- [hidden] "Parks and Trails" | name "" | https://guelph.ca/living/recreation/parks/
- [hidden] "Programs and Activities" | name "" | https://guelph.ca/living/recreation/recreation-programs/
- [hidden] "Recreation Facilities" | name "" | https://guelph.ca/living/recreation/rec-facilities/
- [hidden] "Sleeman Centre" | name "" | https://thesleemancentre.com/ (new window)
- "Business" | https://guelph.ca/business/
- [hidden] "Economic Development" | name "" | https://guelph.ca/business/economic-development-office/
- [hidden] "Available Employment Land" | name "" | https://guelph.ca/business/economic-development-office/available-employment-land/
- [hidden] "Bids and Tenders" | name "" | https://guelph.ca/business/bids-and-tenders/
- [hidden] "Community Improvement Plans" | name "" | https://guelph.ca/business/cip/
- [hidden] "Guelph Junction Railway" | name "" | https://guelph.ca/business/guelph-junction-railway/
- [hidden] "Small Business Assistance" | name "" | https://guelph.ca/business/small-business-assistance/
- [hidden] "Tourism" | name "" | https://guelph.ca/business/tourism-services/
- [hidden] "Licences and Permits" | name "" | https://guelph.ca/business/licences-and-permits/
- [hidden] "BizPal" | name "" | https://guelph.ca/business/licences-and-permits/bizpal/
- [hidden] "Business Licensing" | name "" | https://guelph.ca/business/licences-and-permits/business-licences-bylaw-background/
- [hidden] "Lottery Licenses" | name "" | https://guelph.ca/business/licences-and-permits/lottery-licences/
- [hidden] "Street Occupancy Permits" | name "" | https://guelph.ca/business/licences-and-permits/street-occupancy-permits/
- "City Government" | https://guelph.ca/city-government/
- [hidden] "Boards and Committees" | name "" | https://guelph.ca/city-government/boards-and-committees/
- [hidden] "City Council" | name "" | https://guelph.ca/city-government/mayor-and-council/city-council/agendas-and-minutes/
- [hidden] "Committee of Adjustment" | name "" | https://guelph.ca/city-government/boards-and-committees/committee-of-adjustment/
- [hidden] "Committee of the Whole" | name "" | https://guelph.ca/city-government/mayor-and-council/committee-of-the-whole/
- [hidden] "Live Stream" | name "" | https://guelph.ca/news/live/
- [hidden] "Budget and Finance" | name "" | https://guelph.ca/city-government/budget-and-finance/
- [hidden] "Bids and Tenders" | name "" | https://guelph.ca/business/bids-and-tenders/
- [hidden] "City Budget" | name "" | https://guelph.ca/city-government/budget-and-finance/city-budget/
- [hidden] "Development Charges" | name "" | https://guelph.ca/city-government/budget-and-finance/development-charges/
- [hidden] "Financial Reports" | name "" | https://guelph.ca/city-government/budget-and-finance/financial-reports/
- [hidden] "City Hall" | name "" | https://guelph.ca/city-government/city-hall/
- [hidden] "Access to Information" | name "" | https://guelph.ca/city-government/access-to-information/
- [hidden] "Bylaws and Policies" | name "" | https://guelph.ca/city-government/by-laws-and-policies/
- [hidden] "Getting Married" | name "" | https://guelph.ca/living/life-events/marriage-licences/
- [hidden] "Office of the CAO" | name "" | https://guelph.ca/city-government/city-administrators-office/
- [hidden] "Services at City Hall" | name "" | https://guelph.ca/city-government/city-hall/services/
- [hidden] "Mayor and Council" | name "" | https://guelph.ca/city-government/mayor-and-council/city-council/
- [hidden] "Accountability and Transparency" | name "" | https://guelph.ca/city-government/mayor-and-council/city-council/accountability/
- [hidden] "Mayor\u2019s Office" | name "" | https://guelph.ca/city-government/mayor-and-council/mayors-office/
- [hidden] "Municipal Elections" | name "" | https://guelph.ca/city-government/mayor-and-council/municipal-elections/
- [hidden] "Property Taxes" | name "" | https://guelph.ca/city-government/budget-and-finance/property-taxes/
- [hidden] "Bills and Payments" | name "" | https://guelph.ca/city-government/budget-and-finance/property-taxes/bill-payments/
- [hidden] "Questions About Property Taxes" | name "" | https://guelph.ca/city-government/budget-and-finance/property-taxes/question/
- [hidden] "Tax Rates and Ratios" | name "" | https://guelph.ca/city-government/budget-and-finance/property-taxes/tax-rates-and-ratios/
- [hidden] "Planning and Development" | name "" | https://guelph.ca/city-government/planning-and-development/
- [hidden] "Building Permits and Inspections" | name "" | https://guelph.ca/city-government/building-permits-inspections/
- [hidden] "Current Development Applications" | name "" | https://guelph.ca/city-government/planning-and-development/current-development-applicatio…
- [hidden] "Guelph\u2019s Official Plan" | name "" | https://guelph.ca/plans-and-strategies/official-plan/
- [hidden] "Zoning Bylaw" | name "" | https://guelph.ca/city-government/by-laws-and-policies/zoning-by-law/
- "Careers" | https://guelph.ca/employment-careers/
- "News" | https://guelph.ca/news/
- "English" | https://guelph.ca/#
- [hidden] "English" | https://guelph.ca/#
- [hidden] "French" | https://guelph.ca/#
- [hidden] "Arabic" | https://guelph.ca/#
- [hidden] "Chinese (Simplified)" | https://guelph.ca/#
- [hidden] "Filipino" | https://guelph.ca/#
- [hidden] "German" | https://guelph.ca/#
- [hidden] "Gujarati" | https://guelph.ca/#
- [hidden] "Italian" | https://guelph.ca/#
- [hidden] "Nepali" | https://guelph.ca/#
- [hidden] "Punjabi" | https://guelph.ca/#
- [hidden] "Spanish" | https://guelph.ca/#
- [hidden] "Ukrainian" | https://guelph.ca/#
- [hidden] "Vietnamese" | https://guelph.ca/#
- "Book a Facility" | https://guelph.ca/living/recreation/facility-rentals/
- "Careers / Jobs" | https://guelph.ca/employment-careers/careers-jobs/
- "Construction Projects" | https://guelph.ca/construction
- "Council Meetings" | https://guelph.ca/city-government/mayor-and-council/city-council/agendas-and-minutes/
- "Fares & Passes" | https://guelph.ca/living/getting-around/bus/fares-and-passes/
- "Garbage & Recycling" | https://guelph.ca/living/environment/garbage-and-recycling/
- "Parking" | https://guelph.ca/living/getting-around/drive/parking/
- "Pay Fine or Ticket" | https://guelph.ca/living/provincial-offences-court/
- "Permits & Inspections" | https://guelph.ca/city-government/building-permits-inspections/
- "Property Taxes" | https://guelph.ca/city-government/budget-and-finance/property-taxes/
- "Recreation Programs" | https://guelph.ca/living/recreation/recreation-programs/
- "Report a Problem" | https://experience.arcgis.com/experience/aa79df9526ab4c99914adc950eca9141
- "Swimming & Splashing" | https://guelph.ca/living/recreation/recreation-programs/swimming/
- "Transit Schedules & Maps" | https://guelph.ca/living/getting-around/bus/schedules/
- "Volunteer Opportunities" | https://guelph.ca/living/volunteer-opportunities/
- "Water Bill" | https://guelph.ca/waterbill/
- "Request for Interest (RFI) Guelph Emergency Response & Preparedness Network" | https://guelph.ca/2026/12/request-for-interest-rfi-guelph-emergency-response-preparedness…
- "Guelph Transit launches digital signage" | https://guelph.ca/2026/12/guelph-transit-launches-digital-signage/
- "Proposed development in your community: 52 and 54 Nottingham Street" | https://guelph.ca/2026/12/proposed-development-in-your-community-52-and-54-nottingham-str…
- "Construction notice: Road closure at intersection of Watson Road North and York Road" | https://guelph.ca/2026/12/road-closure-at-york-road-and-watson-road-north-intersection/
- "Construction notice: Full closure on Arthur Street North due to Sewer pipe installation" | https://guelph.ca/2026/12/road-closure-on-arthur-street-north/
- "More News" | https://guelph.ca/news/
- "Post-election Survey" | https://events.guelph.ca/event/post-election-survey/
- "Local Service Policy Survey" | https://events.guelph.ca/event/local-service-policy-survey/
- "More Events" | https://events.guelph.ca/
- "South End Community Centre" | https://guelph.ca/living/recreation/rec-facilities/south-end-community-centre/
- "Downtown Infrastructure Renewal Program" | https://haveyoursay.guelph.ca/en/folders/downtown-renewal
- "Housing in Guelph" | https://guelph.ca/living/house-and-home/housing-in-guelph/
- "Guelph\u2019s Strategic Plan" | https://guelph.ca/plans-and-strategies/strategic-plan/
- "" | name "Guelph Museums - Your stories live here." | https://guelphmuseums.ca/ (image only) (new window)
- "" | name "Guelph Police Service" | https://www.guelphpolice.ca/ (image only) (new window)
- "" | name "Guelph Public Library" | https://www.guelphpl.ca/ (image only) (new window)
- "" | name "River Run Centre" | https://riverrun.ca/ (image only) (new window)
- "" | name "Sleeman Centre" | https://thesleemancentre.com/ (image only) (new window)
- "519-822-1260" | tel:519-822-1260
- "519-826-9771" | tel:5198269771
- "info@guelph.ca" | mailto:info@guelph.ca
- "Accessibility" | https://guelph.ca/living/accessibility/
- "Contact" | https://guelph.ca/contact/
- "Privacy" | https://guelph.ca/privacy/
- "Sitemap" | https://guelph.ca/sitemap/
- "" | name "Bluesky" | https://bsky.app/profile/guelph.ca (image only)
- "" | name "Facebook" | https://facebook.com/cityofguelph (image only)
- "" | name "Instagram" | https://www.instagram.com/cityofguelph/ (image only)
- "" | name "LinkedIn" | https://www.linkedin.com/company/city-of-guelph (image only)
- "" | name "X" | https://x.com/cityofguelph (image only)
- "" | name "YouTube" | https://youtube.com/user/cityofguelph (image only)
- "" | name "Have Your Say" | https://haveyoursay.guelph.ca/en/ (image only)

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
None for this section's rules.

#### Passed (does not prove the check passes)
document-title, empty-heading, form-field-multiple-labels, html-has-lang, html-lang-valid, label-title-only, label, link-name

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image form #0 after empty submit:
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\form_0.jpg]
Now return the completed checklist between <checklist> and </checklist>.