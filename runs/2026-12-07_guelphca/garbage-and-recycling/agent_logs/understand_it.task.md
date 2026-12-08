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

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/
Collected 2026-12-07T23:43:03 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Understand it

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/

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
- `<html>` tag: `<html lang="en-CA" class=" canvas history formvalidation postmessage svg inlinesvg promises mutationobserver">`
- lang attribute: "en-CA"
- `<title>`: "Garbage and Recycling - City of Guelph"

### Headings in order
- h1: "Garbage and Recycling"
- h2: "Calendar"
- h2: "Latest Updates"
- h2: "What\u2019s My Collection Day?"
- h2: "Sign up for Reminders!"
- h2: "Yes, We Look Through Your Garbage"
- h3: "What Are We Looking for?"
- h2: "For More Information"

### Forms (1)
- form #0 method=get action=/search/ role=search; submit: "Search"
  - <input type=search> | label(s): "Search" [visually-hidden] | placeholder="Search" | required
- fields outside any <form>:
  - <input type=search> | label(s): "Please type your home address:" | autocomplete="off"
- CAPTCHA: none found

### Form-submit test (each form submitted empty on a fresh page load)
- form #0 submitted with "": url changed=False; invalid fields=1; alerts=none
  - `<input class="wp-block-search__input" id="wp-block-search__input-1" placeholder="Search" value="" type="search" name="q…` browser message="Please fill out this field."

### Changing a <select> or radio button
No selects or radio buttons.

### Links (169 total)
#### Same link name going to different places
- "privacy" → 2 different URLs: https://guelph.ca/living/environment/garbage-and-recycling/#, https://guelph.ca/privacy/
#### Vague, empty or URL-like link names
None.
#### All links (text | accessible name if different | destination)
- [visually-hidden] "Skip to content" | https://guelph.ca/living/environment/garbage-and-recycling/#wp--skip-link--target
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
- "English" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "English" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "French" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Arabic" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Chinese (Simplified)" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Filipino" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "German" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Gujarati" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Italian" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Nepali" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Punjabi" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Spanish" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Ukrainian" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Vietnamese" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Home" | https://guelph.ca/
- "Living in Guelph" | https://guelph.ca/living/
- "Climate Change and the Environment" | https://guelph.ca/living/environment/
- "Guelph page of the Circular Materials website." | https://www.circularmaterials.ca/resident-communities/guelph/
- [hidden] "English" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Fran\u00e7ais" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Ti\u1ebfng Vi\u1ec7t" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Deutsch" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "\u7b80\u4f53\u4e2d\u6587" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "\u0a2a\u0a70\u0a1c\u0a3e\u0a2c\u0a40" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "Espa\u00f1ol" | https://guelph.ca/living/environment/garbage-and-recycling/#
- [hidden] "This Tool" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Calendar" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Wizard" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Waste Facility" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Need help?" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Search" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Privacy" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Terms of Service" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "Cookie Policy" | https://guelph.ca/living/environment/garbage-and-recycling/#
- "List of Materials" | https://guelph.ca/living/environment/garbage-and-recycling/#!rc-cpage=wizard_material_list
- "" | name "ReCollect" | https://routeware.com/solutions/customer-operations/customer-education-outreach/ (image only) (new window)
- "Some City rates and fees changing January 1" | https://guelph.ca/2025/12/some-city-rates-and-fees-changing-january-1-3/
- "Guelph residents can recycle all packaging starting January 1, 2026" | https://guelph.ca/2025/12/guelph-residents-can-recycle-all-packaging-starting-january-1-2…
- "Keep Mattresses out of The Landfill" | https://guelph.ca/2025/03/keep-mattresses-out-of-the-landfill/
- "More Garbage and Recycling News" | https://guelph.ca/category/environment/garbage-and-recycling/
- "" | name "Download the Guelph Waste app for Android from the Google Play Store" | https://play.google.com/store/apps/details?id=ca.guelph.recollect.waste&utm_source=guelph… (image only) (new window)
- "" | name "Download the Guelph Waste app for iOS from the Apple App Store" | https://itunes.apple.com/app/id1354015207?utm_source=guelphca (image only) (new window)
- "Solid Waste Management Master Plan" | https://guelph.ca/plans-and-strategies/solid-waste-management-master-plan/
- "How to Sort Garbage and Recycling in Guelph" | https://guelph.ca/living/environment/garbage-and-recycling/preparing-waste/
- "household hazardous waste" | https://guelph.ca/web/20230715002923/https://guelph.ca/living/environment/garbage-and-rec…
- "Waste Wizard" | https://guelph.ca/living/environment/garbage-and-recycling/curbside-collection/preparing-…
- "Updated sorting guide, effective January 2026" | https://guelph.ca/wp-content/uploads/Waste-Sorting-Guide_January-2026.pdf
- "waste@guelph.ca" | mailto:waste@guelph.ca
- "Take this survey to help us continue improving City services" | https://forms.office.com/pages/responsepage.aspx?id=yzIx95SWVke3ASKtw7OIt2q7hHR-fjlIpU-kK…
- "Blue Box Changes" | https://guelph.ca/living/environment/garbage-and-recycling/blue-box-changes-in-2025/
- "Circular Economy" | https://guelph.ca/living/environment/garbage-and-recycling/circulareconomy/
- "Clothing Donation Locations" | https://guelph.ca/living/environment/garbage-and-recycling/clothing-donation-locations/
- "Compost at Home or at Work" | https://guelph.ca/living/environment/garbage-and-recycling/home-composting/
- "Construction, Renovation and Demolition Waste Management Guidebook" | https://guelph.ca/living/environment/garbage-and-recycling/construction-renovation-and-de…
- "Donate Plastic Bags and Reusable Shopping Bags" | https://guelph.ca/living/environment/garbage-and-recycling/donate-plastic-bags-and-reusab…
- "Downtown Waste Collection" | https://guelph.ca/living/environment/garbage-and-recycling/downtown-waste-collection/
- "Goods Exchange Weekends in Guelph" | https://guelph.ca/living/environment/garbage-and-recycling/goods-exchange-weekend/
- "How to Dispose of Furniture, Appliances, Large Items" | https://guelph.ca/living/environment/garbage-and-recycling/large-item-collection/
- "How to Dispose of Household Hazardous Waste" | https://guelph.ca/living/environment/garbage-and-recycling/household-hazardous-waste/
- "How to Dispose of Restaurant Grease and Oil" | https://guelph.ca/living/environment/garbage-and-recycling/how-to-dispose-of-restaurant-g…
- "How to Sort Garbage and Recycling in Guelph" | https://guelph.ca/living/environment/garbage-and-recycling/preparing-waste/
- "Multi-Residential Waste Collection" | https://guelph.ca/living/environment/garbage-and-recycling/multi-residential/
- "Recycle Your Bike, or Get a Used Bike Free" | https://guelph.ca/living/environment/garbage-and-recycling/bike-reuse-program/
- "Single-Use Items Reduction Strategy and Ban" | https://guelph.ca/living/environment/garbage-and-recycling/single-use-items-reduction-str…
- "Waste Cart Orders and Repairs" | https://guelph.ca/living/environment/garbage-and-recycling/cart-requests-repairs-exchange…
- "Waste Collection for Businesses and Organizations" | https://guelph.ca/living/environment/garbage-and-recycling/waste-collection-for-businesse…
- "Waste Collection Schedule" | https://guelph.ca/living/environment/garbage-and-recycling/waste-collection-schedule/
- "Waste Resource Innovation Centre" | https://guelph.ca/living/environment/garbage-and-recycling/waste-resource-innovation-cent…
- "Waste Resource Innovation Centre Public Liaison Committee" | https://guelph.ca/living/environment/garbage-and-recycling/wric-plc/
- "What Happens to Guelph\u2019s Waste?" | https://guelph.ca/living/environment/garbage-and-recycling/what-happens-to-guelphs-waste/
- "Yard Waste" | https://guelph.ca/living/environment/garbage-and-recycling/yard-waste/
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
autocomplete-valid, document-title, empty-heading, form-field-multiple-labels, html-has-lang, html-lang-valid, label-title-only, label, link-name, valid-lang

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image form #0 after empty submit:
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\form_0.jpg]
Now return the completed checklist between <checklist> and </checklist>.