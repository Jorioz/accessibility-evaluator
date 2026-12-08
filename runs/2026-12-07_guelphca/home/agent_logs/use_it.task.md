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

# Section Context: Use it (U1, U3, U6)

Your question: **can users operate the page with a keyboard and assistive tech?** This covers keyboard access, focus, custom controls, skip links and target size.

## Your inputs

- The **accessibility tree** (roles, names, states, focusable elements).
- HTML of all interactive elements: `<a>`, `<button>`, `<input>`, `<select>`, `<textarea>`, elements with `tabindex`, `onclick`, or ARIA roles, plus any modals, menus and sticky headers.
- A **Tab-order log** from Playwright: each element focused in order as Tab is pressed, with a screenshot of each focused state (up to the first 30 stops).
- Element bounding boxes for target size.
- axe-core findings for: `button-name`, `link-name`, `aria-*`, `nested-interactive`, `tabindex`, `bypass`, `scrollable-region-focusable`, `target-size`.

## Tips for your checks

- **U1 Keyboard access:** Compare clickable things on the page with the Tab-order log. Fail if a clickable `<div>` or `<span>` (with `onclick` but no `tabindex` or role) never receives focus. Dropdown menus that only open on hover are a common fail.
  - Reaching a control with Tab is not the same as being able to use it. The Tab log only shows focus; it cannot show what Enter, Space or Esc do.
  - Custom controls built from an `<a>`, `<div>` or `<span>` with `role="button"` (often with `aria-expanded`) must open with both Enter and Space. A link only gets Enter from the browser and a `<div>` gets neither, so Space has to be added by script and is often missing. Menus and pop-ups that open should also close with Esc.
  - If the page has such custom controls and nothing in the evidence shows they work with Space and Esc, rate U1 **Partial**, quote the controls, and say in the Evidence what could not be confirmed. Only give Pass when every interactive control is a native `<button>`, `<a href>` used as a link, or form field, or the evidence shows the custom ones work.
  - The log only covers the first stops. When the page has many more focusable elements than were logged, keep Confidence at Medium or Low.
- **U3 Visible focus:** In each focus screenshot, check that a visible outline, underline or change appears. CSS with `outline: none` or `outline: 0` and no replacement style is strong evidence of a Fail.
  - Use the `changed on focus` and `outline` values in the Tab log together with the screenshots. A focus ring that is hard to see in a small crop, or cut off at the edge of an image, is not proof that it is missing. Only count a stop as having no indicator when the log also shows nothing changed on focus, or `outline: none` with no replacement.
- **U6 Bypass blocks:** Pass if the first Tab stop is a working "skip to content" link, or the page has a `<main>` landmark plus `<nav>`. Fail if neither.

## Overlaps to watch for

- **Form field labels** belong to D1 (Understand it).
- **Link names**, missing or unclear, belong to D3 (Understand it).


# USER MESSAGE

Review this page for your section only.

Page URL: https://guelph.ca/
Collected 2026-12-07T23:41:53 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Use it

Page URL: https://guelph.ca/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### U1: Can every link, button and control be reached and operated with the keyboard alone?

- Impact: High (weight 3)
- WCAG: 2.1.1 (Level A) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard, switch and screen reader users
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

### U3: Is a visible focus indicator shown on every focused element?

- Impact: High (weight 3)
- WCAG: 2.4.7 (Level AA) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard users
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

### U6: Is there a skip link or landmarks to bypass repeated navigation?

- Impact: Medium (weight 2)
- WCAG: 2.4.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Keyboard, screen reader users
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

### First links/buttons in the HTML (skip link check)
- [visually-hidden] "Skip to content" href=#wp--skip-link--target target exists: True
- "" href=/
- "" href=None
- "Living" href=/living/
- [hidden] "Arts and Culture" href=/living/arts-and-culture/
- [hidden] "Guelph Museums" href=//guelphmuseums.ca/
- [hidden] "Guelph Library" href=https://www.guelphpl.ca/
- [hidden] "Market Square" href=/living/arts-and-culture/market-square/

### Landmarks
- <header> role=None label=null
- <form> role=search label=null
- <nav> role=None label=null
- <main> role=None label=null
- <main> role=None label=null
- <footer> role=None label=null

### Tab-order log (30 Tab presses from the top of the page; the page has about 58 focusable elements, so this covers the first part only)
`changed on focus` lists the CSS properties that differ from the element's unfocused style. Each stop has a screenshot crop of the focused element (shown below as tab_NN).
`[off-screen]` means focus went to an element that is not visible in the viewport.
- stop 1: <a> "Skip to content" href=#wp--skip-link--target | changed on focus: outline-color, outline-offset, border-color, background-color, color, text-decoration-line | outline none 3px | box-shadow none
- stop 2: <a> "City of Guelph" href=/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 3: <input> "" | changed on focus: outline-style, outline-width, outline-color | outline solid 2px | box-shadow none
- stop 4: <button> "Search" | changed on focus: outline-style, outline-width, outline-color, outline-offset, border-color | outline solid 2px | box-shadow none
- stop 5: <a> "Living" href=/living/ | changed on focus: outline-offset, box-shadow | outline none 3px | box-shadow rgb(44, 196, 255) 0px 0px 5px 0px
- stop 6: <a> "Business" href=/business/ | changed on focus: outline-offset, box-shadow | outline none 3px | box-shadow rgb(44, 196, 255) 0px 0px 5px 0px
- stop 7: <a> "City Government" href=/city-government/ | changed on focus: outline-offset, box-shadow | outline none 3px | box-shadow rgb(44, 196, 255) 0px 0px 5px 0px
- stop 8: <a> "Careers" href=/employment-careers/ | changed on focus: outline-offset, box-shadow | outline none 3px | box-shadow rgb(44, 196, 255) 0px 0px 5px 0px
- stop 9: <a> "News" href=https://guelph.ca/news/ | changed on focus: outline-offset, box-shadow | outline none 3px | box-shadow rgb(44, 196, 255) 0px 0px 5px 0px
- stop 10: <a> "English" href=# | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 11: <a> "Book a Facility" href=https://guelph.ca/living/recreation/facility-rentals/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 12: <a> "Careers / Jobs" href=https://guelph.ca/employment-careers/careers-jobs/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 13: <a> "Construction Projects" href=https://guelph.ca/construction | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 14: <a> "Council Meetings" href=https://guelph.ca/city-government/mayor-and-council/city-co… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 15: <a> "Fares & Passes" href=https://guelph.ca/living/getting-around/bus/fares-and-passe… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 16: <a> "Garbage & Recycling" href=https://guelph.ca/living/environment/garbage-and-recycling/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 17: <a> "Parking" href=https://guelph.ca/living/getting-around/drive/parking/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 18: <a> "Pay Fine or Ticket" href=https://guelph.ca/living/provincial-offences-court/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 19: <a> "Permits & Inspections" href=https://guelph.ca/city-government/building-permits-inspecti… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 20: <a> "Property Taxes" href=https://guelph.ca/city-government/budget-and-finance/proper… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 21: <a> "Recreation Programs" href=https://guelph.ca/living/recreation/recreation-programs/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 22: <a> "Report a Problem" href=https://experience.arcgis.com/experience/aa79df9526ab4c9991… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 23: <a> "Swimming & Splashing" href=https://guelph.ca/living/recreation/recreation-programs/swi… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 24: <a> "Transit Schedules & Maps" href=https://guelph.ca/living/getting-around/bus/schedules/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 25: <a> "Volunteer Opportunities" href=https://guelph.ca/living/volunteer-opportunities/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 26: <a> "Water Bill" href=https://guelph.ca/waterbill/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 27: <a> "Request for Interest (RFI) Guelph Emergency Response & Preparedness N\u2026" href=https://guelph.ca/2026/12/request-for-interest-rfi-guelph-e… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 28: <a> "Guelph Transit launches digital signage" href=https://guelph.ca/2026/12/guelph-transit-launches-digital-s… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 29: <a> "Proposed development in your community: 52 and 54 Nottingham Street" href=https://guelph.ca/2026/12/proposed-development-in-your-comm… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 30: <a> "Construction notice: Road closure at intersection of Watson Road Nort\u2026" href=https://guelph.ca/2026/12/road-closure-at-york-road-and-wat… | changed on focus: outline-offset | outline none 3px | box-shadow none

### Clickable-looking elements that cannot get keyboard focus (onclick or cursor:pointer, no tabindex)
- cursor:pointer: "English" `<div class="gt_switcher notranslate">`

### CSS rules that set outline to none/0 (0 cross-origin stylesheets could not be read)
- `summary:focus` {outline: none;} (targets :focus)
- `a:active, a:focus, img:active, img:focus` {outline: none !important; border-width: medium !important; border-style: none !important; border-color: currentcolor !important; border-image: none !important;} (targets :focus) (has a replacement style)
- `.mejs-container:focus` {outline: none;} (targets :focus)
- `.mejs-container-keyboard-inactive [role="slider"], .mejs-container-keyboard-inactive [role="slider"]:focus, .mejs-container-keyboard-inactive a, .mejs-container-keyboard-inactive a:focus, .mejs-conta…` {outline: 0px;} (targets :focus)
- `.wp-playlist .mejs-controls .mejs-button button` {outline: 0px;}
- `.wpv-range-slider-wrapper .ui-slider .ui-slider-handle, body.wp-admin .wpv-range-slider-wrapper .ui-slider .ui-slider-handle` {position: absolute; z-index: 2; width: 1em; height: 1em; background-color: rgb(68, 68, 68); border-radius: 1em; cursor: ew-resize; outline: none; top: -0.3em; margin-left: -0.5em;} (has a replacement style)
- `.ubermenu-accessible .ubermenu-target` {outline: 0px;}
- `.tb-repeating-field .glide__arrow:focus` {outline: none; box-shadow: rgb(102, 102, 102) 0px 0px 5px; background: rgba(255, 255, 255, 0.7); opacity: 1;} (targets :focus) (has a replacement style)
- `.tb-image-slider .glide__arrow:focus` {outline: none; box-shadow: rgb(102, 102, 102) 0px 0px 5px; background: rgba(255, 255, 255, 0.7); opacity: 1;} (targets :focus) (has a replacement style)

### Interactive elements (HTML order). `focusable=no` = removed from Tab order or not natively focusable
- [visually-hidden] <a> "Skip to content" 1x1px
- <a> "City of Guelph" 250x82px
- <input> "Search" 273x40px
- <button> "Search" 40x40px
- <a> "Living" 90x51px
- <a> "Business" 112x51px
- <a> "City Government" 172x51px
- <a> "Careers" 99x51px
- <a> "News" 83x51px
- <a> "English" 171x30px
- <a> "Book a Facility" 115x46px
- <a> "Careers / Jobs" 116x46px
- <a> "Construction Projects" 102x72px
- <a> "Council Meetings" 73x72px
- <a> "Fares & Passes" 120x46px
- <a> "Garbage & Recycling" 84x72px
- <a> "Parking" 60x46px
- <a> "Pay Fine or Ticket" 88x72px
- <a> "Permits & Inspections" 91x72px
- <a> "Property Taxes" 120x46px
- <a> "Recreation Programs" 85x72px
- <a> "Report a Problem" 68x72px
- <a> "Swimming & Splashing" 97x72px
- <a> "Transit Schedules & Maps" 98x98px
- <a> "Volunteer Opportunities" 108x72px
- <a> "Water Bill" 74x46px
- <a> "Request for Interest (RFI) Guelph Emergency Response & Prep\u2026" 638x20px
- <a> "Guelph Transit launches digital signage" 311x20px
- <a> "Proposed development in your community: 52 and 54 Nottingha\u2026" 575x20px
- <a> "Construction notice: Road closure at intersection of Watson\u2026" 642x46px
- <a> "Construction notice: Full closure on Arthur Street North du\u2026" 587x46px
- <a> "More News" 90x20px
- <a> "Post-election Survey" 185x20px
- <a> "Local Service Policy Survey" 238x20px
- <a> "More Events" 119x20px
- <a> "South End Community Centre" 235x20px
- <a> "Downtown Infrastructure Renewal Program" 346x72px
- <a> "Housing in Guelph" 346x46px
- <a> "Guelph\u2019s Strategic Plan" 346x46px
- <a> "Guelph Museums - Your stories live here." 254x82px
- <a> "Guelph Police Service" 254x78px
- <a> "Guelph Public Library" 254x79px
- <a> "River Run Centre" 254x78px
- <a> "Sleeman Centre" 102x65px
- <a> "519-822-1260" 114x20px
- <a> "519-826-9771" 112x20px
- <a> "info@guelph.ca" 123x20px
- <a> "Accessibility" 99x20px
- <a> "Contact" 63x20px
- <a> "Privacy" 58x20px
- <a> "Sitemap" 65x20px
- <a> "Bluesky" 45x20px
- <a> "Facebook" 45x20px
- <a> "Instagram" 45x20px
- <a> "LinkedIn" 45x20px
- <a> "X" 45x20px
- <a> "YouTube" 45x20px
- <a> "Have Your Say" 45x20px
(91 more are hidden with display:none/visibility:hidden, e.g. closed menus or mobile-only copies)

### Accessibility tree (Playwright ARIA snapshot)
```yaml
- link "Skip to content":
  - /url: "#wp--skip-link--target"
- banner:
  - link "City of Guelph":
    - /url: /
    - img "City of Guelph"
  - search:
    - text: Search
    - searchbox "Search"
    - button "Search":
      - img
  - navigation:
    - list:
      - listitem:
        - link "Living ":
          - /url: /living/
      - listitem:
        - link "Business ":
          - /url: /business/
      - listitem:
        - link "City Government ":
          - /url: /city-government/
      - listitem:
        - link "Careers":
          - /url: /employment-careers/
      - listitem:
        - link "News":
          - /url: https://guelph.ca/news/
      - listitem:
        - link "en English":
          - /url: "#"
          - img "en"
          - text: English
- main:
  - figure:
    - img "City of Guelph"
  - paragraph:
    - link "City Icon Book a Facility":
      - /url: https://guelph.ca/living/recreation/facility-rentals/
      - img "City Icon"
      - text: Book a Facility
  - paragraph:
    - link "Briefcase Icon Careers / Jobs":
      - /url: https://guelph.ca/employment-careers/careers-jobs/
      - img "Briefcase Icon"
      - text: Careers / Jobs
  - paragraph:
    - link "Construction Icon Construction Projects":
      - /url: https://guelph.ca/construction
      - img "Construction Icon"
      - text: Construction Projects
  - paragraph:
    - link "Gavel Icon Council Meetings":
      - /url: https://guelph.ca/city-government/mayor-and-council/city-council/agendas-and-minutes/
      - img "Gavel Icon"
      - text: Council Meetings
  - paragraph:
    - link "Card Icon Fares & Passes":
      - /url: https://guelph.ca/living/getting-around/bus/fares-and-passes/
      - img "Card Icon"
      - text: Fares & Passes
  - paragraph:
    - link "Garbage Truck Icon Garbage & Recycling":
      - /url: https://guelph.ca/living/environment/garbage-and-recycling/
      - img "Garbage Truck Icon"
      - text: Garbage & Recycling
  - paragraph:
    - link "Car Icon Parking":
      - /url: https://guelph.ca/living/getting-around/drive/parking/
      - img "Car Icon"
      - text: Parking
  - paragraph:
    - link "Ticket Icon Pay Fine or Ticket":
      - /url: https://guelph.ca/living/provincial-offences-court/
      - img "Ticket Icon"
      - text: Pay Fine or Ticket
  - paragraph:
    - link "Inspection Icon Permits & Inspections":
      - /url: https://guelph.ca/city-government/building-permits-inspections/
      - img "Inspection Icon"
      - text: Permits & Inspections
  - paragraph:
    - link "House Icon Property Taxes":
      - /url: https://guelph.ca/city-government/budget-and-finance/property-taxes/
      - img "House Icon"
      - text: Property Taxes
  - paragraph:
    - link "Artist Icon Recreation Programs":
      - /url: https://guelph.ca/living/recreation/recreation-programs/
      - img "Artist Icon"
      - text: Recreation Programs
  - paragraph:
    - link "Map Icon Report a Problem":
      - /url: https://experience.arcgis.com/experience/aa79df9526ab4c99914adc950eca9141
      - img "Map Icon"
      - text: Report a Problem
  - paragraph:
    - link "Swimming Icon Swimming & Splashing":
      - /url: https://guelph.ca/living/recreation/recreation-programs/swimming/
      - img "Swimming Icon"
      - text: Swimming & Splashing
  - paragraph:
    - link "Bus Icon Transit Schedules & Maps":
      - /url: https://guelph.ca/living/getting-around/bus/schedules/
      - img "Bus Icon"
      - text: Transit Schedules & Maps
  - paragraph:
    - link "Helping Icon Volunteer Opportunities":
      - /url: https://guelph.ca/living/volunteer-opportunities/
      - img "Helping Icon"
      - text: Volunteer Opportunities
  - paragraph:
    - link "Water Icon Water Bill":
      - /url: https://guelph.ca/waterbill/
      - img "Water Icon"
      - text: Water Bill
  - heading "News and Notices" [level=3]
  - separator
  - list:
    - listitem:
      - link "Request for Interest (RFI) Guelph Emergency Response & Preparedness Network":
        - /url: https://guelph.ca/2026/12/request-for-interest-rfi-guelph-emergency-response-preparedness-network/
      - time: December 7, 2026
    - listitem:
      - link "Guelph Transit launches digital signage":
        - /url: https://guelph.ca/2026/12/guelph-transit-launches-digital-signage/
      - time: December 7, 2026
    - listitem:
      - 'link "Proposed development in your community: 52 and 54 Nottingham Street"':
        - /url: https://guelph.ca/2026/12/proposed-development-in-your-community-52-and-54-nottingham-street/
      - time: December 3, 2026
    - listitem:
      - 'link "Construction notice: Road closure at intersection of Watson Road North and York Road"':
        - /url: https://guelph.ca/2026/12/road-closure-at-york-road-and-watson-road-north-intersection/
      - time: December 2, 2026
    - listitem:
      - 'link "Construction notice: Full closure on Arthur Street North due to Sewer pipe installation"':
        - /url: https://guelph.ca/2026/12/road-closure-on-arthur-street-north/
      - time: December 2, 2026
  - paragraph:
    - link "More News":
      - /url: /news/
  - heading "Upcoming Events" [level=3]
  - separator
  - list:
    - listitem:
      - link "Post-election Survey":
        - /url: https://events.guelph.ca/event/post-election-survey/
      - time: December 1, 2026
    - listitem:
      - link "Local Service Policy Survey":
        - /url: https://events.guelph.ca/event/local-service-policy-survey/
      - time: November 17, 2026
  - paragraph
  - paragraph:
    - link "More Events":
      - /url: https://events.guelph.ca/
  - main:
    - heading "Featured" [level=2]
    - separator
    - figure:
      - img "Front of south end community centre"
    - paragraph:
      - link "South End Community Centre":
        - /url: https://guelph.ca/living/recreation/rec-facilities/south-end-community-centre/
    - paragraph:
      - link "Downtown Infrastructure Renewal Program Downtown Infrastructure Renewal Program":
        - /url: https://haveyoursay.guelph.ca/en/folders/downtown-renewal
        - img "Downtown Infrastructure Renewal Program"
        - text: Downtown Infrastructure Renewal Program
    - paragraph:
      - link "apartment building being constructed Housing in Guelph":
        - /url: /living/house-and-home/housing-in-guelph/
        - img "apartment building being constructed"
        - text: Housing in Guelph
    - paragraph:
      - link "Strategic Plan Guelph’s Strategic Plan":
        - /url: /plans-and-strategies/strategic-plan/
        - img "Strategic Plan"
        - text: Guelph’s Strategic Plan
  - heading "Related Websites" [level=3]
  - figure:
    - link "Guelph Museums - Your stories live here.":
      - /url: https://guelphmuseums.ca/
      - img "Guelph Museums - Your stories live here."
  - figure:
    - link "Guelph Police Service":
      - /url: https://www.guelphpolice.ca/
      - img "Guelph Police Service"
  - figure:
    - link "Guelph Public Library":
      - /url: https://www.guelphpl.ca/
      - img "Guelph Public Library"
  - figure:
    - link "River Run Centre":
      - /url: https://riverrun.ca/
      - img "River Run Centre"
  - figure:
    - link "Sleeman Centre":
      - /url: https://thesleemancentre.com/
      - img "Sleeman Centre"
- contentinfo:
  - figure:
    - img "City of Guelph"
  - paragraph:
    - strong: City of Guelph
    - text: 1 Carden Street Guelph, Ontario N1H 3A1
    - link "519-822-1260":
      - /url: tel:519-822-1260
    - text: TTY
    - link "519-826-9771":
      - /url: tel:5198269771
    - link "info@guelph.ca":
      - /url: mailto:info@guelph.ca
  - list:
    - listitem:
      - link "Accessibility":
        - /url: https://guelph.ca/living/accessibility/
    - listitem:
      - link "Contact":
        - /url: /contact/
    - listitem:
      - link "Privacy":
        - /url: /privacy/
    - listitem:
      - link "Sitemap":
        - /url: /sitemap/
  - link "Bluesky":
    - /url: https://bsky.app/profile/guelph.ca
    - img "Bluesky"
  - link "Facebook":
    - /url: https://facebook.com/cityofguelph
    - img "Facebook"
  - link "Instagram":
    - /url: https://www.instagram.com/cityofguelph/
    - img "Instagram"
  - link "LinkedIn":
    - /url: https://www.linkedin.com/company/city-of-guelph
    - img "LinkedIn"
  - link "X":
    - /url: https://x.com/cityofguelph
    - img "X"
  - link "YouTube":
    - /url: https://youtube.com/user/cityofguelph
    - img "YouTube"
  - link "Have Your Say":
    - /url: https://haveyoursay.guelph.ca/en/
    - img "Have Your Say"
```

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
None for this section's rules.

#### Passed (does not prove the check passes)
aria-allowed-attr, aria-allowed-role, aria-conditional-attr, aria-deprecated-role, aria-hidden-body, aria-prohibited-attr, aria-required-attr, aria-roles, aria-valid-attr-value, aria-valid-attr, button-name, bypass, link-name, nested-interactive, skip-link, target-size

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image tab_01: focus on "Skip to content":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_01.jpg]
Image tab_02: focus on "City of Guelph":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_02.jpg]
Image tab_03: focus on "":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_03.jpg]
Image tab_04: focus on "Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_04.jpg]
Image tab_05: focus on "Living":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_05.jpg]
Image tab_06: focus on "Business":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_06.jpg]
Image tab_07: focus on "City Government":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_07.jpg]
Image tab_08: focus on "Careers":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_08.jpg]
Image tab_09: focus on "News":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_09.jpg]
Image tab_10: focus on "English":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_10.jpg]
Image tab_11: focus on "Book a Facility":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_11.jpg]
Image tab_12: focus on "Careers / Jobs":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_12.jpg]
Image tab_13: focus on "Construction Projects":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_13.jpg]
Image tab_14: focus on "Council Meetings":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_14.jpg]
Image tab_15: focus on "Fares & Passes":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_15.jpg]
Image tab_16: focus on "Garbage & Recycling":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_16.jpg]
Image tab_17: focus on "Parking":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_17.jpg]
Image tab_18: focus on "Pay Fine or Ticket":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_18.jpg]
Image tab_19: focus on "Permits & Inspections":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_19.jpg]
Image tab_20: focus on "Property Taxes":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_20.jpg]
Image tab_21: focus on "Recreation Programs":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_21.jpg]
Image tab_22: focus on "Report a Problem":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_22.jpg]
Image tab_23: focus on "Swimming & Splashing":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_23.jpg]
Image tab_24: focus on "Transit Schedules & Maps":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_24.jpg]
Image tab_25: focus on "Volunteer Opportunities":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_25.jpg]
Image tab_26: focus on "Water Bill":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_26.jpg]
Image tab_27: focus on "Request for Interest (RFI) Guelph Emergency Respo\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_27.jpg]
Image tab_28: focus on "Guelph Transit launches digital signage":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_28.jpg]
Image tab_29: focus on "Proposed development in your community: 52 and 54\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_29.jpg]
Image tab_30: focus on "Construction notice: Road closure at intersection\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\home\evidence\screens\tab_30.jpg]
Now return the completed checklist between <checklist> and </checklist>.