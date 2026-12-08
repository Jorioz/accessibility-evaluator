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

Page URL: https://guelph.ca/contact/
Collected 2026-12-07T23:42:23 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Use it

Page URL: https://guelph.ca/contact/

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
- <aside> role=None label=null
- <footer> role=None label=null

### Tab-order log (30 Tab presses from the top of the page; the page has about 119 focusable elements, so this covers the first part only)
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
- stop 11: <a> "Home" href=https://guelph.ca/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 12: <a> "info@guelph.ca" href=mailto:info@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 13: <a> "Report a Problem" href=https://experience.arcgis.com/experience/aa79df9526ab4c9991… | changed on focus: outline-offset, border-color | outline none 3px | box-shadow none
- stop 14: <a> "info@guelph.ca" href=mailto:info@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 15: <a> "mail slot at the front of City Hall" href=/wp-content/uploads/mail-slot-city-hall.jpg | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 16: <a> "guelph.ca" href=https://guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 17: <a> "ServiceGuelph" href=/city-government/city-hall/services/serviceguelph/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 18: <a> "info@guelph.ca" href=mailto:info@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 19: <a> "clerks@guelph.ca" href=mailto:clerks@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 20: <a> "Centennial Park Arena" href=/living/recreation/rec-facilities/centennial-park-arena/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 21: <a> "recreation@guelph.ca" href=mailto:recreation@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 22: <a> "Evergreen Seniors Centre" href=/living/recreation/rec-facilities/evergreen-seniors-communi… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 23: <a> "recreation@guelph.ca" href=mailto:recreation@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 24: <a> "Exhibition Park Arena" href=/living/recreation/rec-facilities/exhibition-park-arena/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 25: <a> "recreation@guelph.ca" href=mailto:recreation@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 26: <a> "Victoria Road Community Centre" href=/living/recreation/rec-facilities/victoria-road-recreationc… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 27: <a> "recreation@guelph.ca" href=mailto:recreation@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 28: <a> "West End Community Centre" href=/living/recreation/rec-facilities/west-end-community-centre/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 29: <a> "recreation@guelph.ca" href=mailto:recreation@guelph.ca | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 30: <a> "Guelph Transit" href=/living/getting-around/bus/ | changed on focus: outline-offset | outline none 3px | box-shadow none

### Clickable-looking elements that cannot get keyboard focus (onclick or cursor:pointer, no tabindex)
- cursor:pointer: "English" `<div class="gt_switcher notranslate">`

### CSS rules that set outline to none/0 (0 cross-origin stylesheets could not be read)
- `.mejs-container:focus` {outline: none;} (targets :focus)
- `.mejs-container-keyboard-inactive [role="slider"], .mejs-container-keyboard-inactive [role="slider"]:focus, .mejs-container-keyboard-inactive a, .mejs-container-keyboard-inactive a:focus, .mejs-conta…` {outline: 0px;} (targets :focus)
- `.wp-playlist .mejs-controls .mejs-button button` {outline: 0px;}
- `.wpv-range-slider-wrapper .ui-slider .ui-slider-handle, body.wp-admin .wpv-range-slider-wrapper .ui-slider .ui-slider-handle` {position: absolute; z-index: 2; width: 1em; height: 1em; background-color: rgb(68, 68, 68); border-radius: 1em; cursor: ew-resize; outline: none; top: -0.3em; margin-left: -0.5em;} (has a replacement style)
- `summary:focus` {outline: none;} (targets :focus)
- `a:active, a:focus, img:active, img:focus` {outline: none !important; border-width: medium !important; border-style: none !important; border-color: currentcolor !important; border-image: none !important;} (targets :focus) (has a replacement style)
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
- <a> "Home" 47x20px
- <a> "info@guelph.ca" 147x20px
- <a> "Report a Problem" 741x45px
- <a> "info@guelph.ca" 147x20px
- <a> "mail slot at the front of City Hall" 251x20px
- <a> "guelph.ca" 77x20px
- <a> "ServiceGuelph" 116x20px
- <a> "info@guelph.ca" 147x20px
- <a> "clerks@guelph.ca" 164x20px
- <a> "Centennial Park Arena" 125x46px
- <a> "recreation@guelph.ca" 164x46px
- <a> "Evergreen Seniors Centre" 144x46px
- <a> "recreation@guelph.ca" 164x46px
- <a> "Exhibition Park Arena" 118x46px
- <a> "recreation@guelph.ca" 164x46px
- <a> "Victoria Road Community Centre" 149x46px
- <a> "recreation@guelph.ca" 164x46px
- <a> "West End Community Centre" 149x46px
- <a> "recreation@guelph.ca" 164x46px
- <a> "Guelph Transit" 115x20px
- <a> "transit@guelph.ca" 144x46px
- <a> "On Your Way" 102x20px
- <a> "onyourway@guelph.ca" 161x46px
- <a> "Mobility Transit" 122x20px
- <a> "mobility.transit@guelph.ca" 166x46px
- <a> "OnDemand Transit" 148x20px
- <a> "ondemand@guelph.ca" 159x46px
- <a> "Main/Administration" 149x46px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "Bullfrog Mall branch" 98x46px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "Scottsdale Centre branch" 143x46px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "West End branch" 155x20px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "Westminster Square branch" 160x46px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "East Side branch" 154x20px
- <a> "askus@guelphpl.ca" 153x46px
- <a> "Guelph Civic Museum" 100x46px
- <a> "museum@guelph.ca" 160x46px
- <a> "McCrae House" 137x20px
- <a> "museum@guelph.ca" 160x46px
- <a> "River Run Centre" 153x20px
- <a> "info@riverrun.ca" 154x20px
- <a> "Sleeman Centre" 147x20px
- <a> "fanexperience@guelph.ca" 162x46px
- <a> "Tourism" 83x20px
- <a> "visit@guelph.ca" 149x20px
- <a> "cao@guelph.ca" 146x20px
- <a> "legal@guelph.ca" tabindex=0 131x20px
- <a> "hr@guelph.ca" 133x20px
- <a> "careers@guelph.ca" 152x46px
- <a> "communications@guelph.ca" 165x46px
- <a> "courtservices@guelph.ca" 158x46px
- <a> "prosecutions@guelph.ca" 162x46px
- <a> "Mayor\u2019s Office" 113x20px
- <a> "mayor@guelph.ca" 166x20px
- <a> "City Council" 96x20px
- <a> "Building Services" 136x20px
- <a> "building@guelph.ca" 156x46px
- <a> "bizinfo@guelph.ca" 146x46px
- <a> "Economic Development" 105x46px
- <a> "bizinfo@guelph.ca" 146x46px
- <a> "engineering@guelph.ca" 163x46px
- <a> "Planning Services" 141x20px
- <a> "planning@guelph.ca" 160x46px
- <a> "traffic@guelph.ca" 164x20px
- <a> "Wastewater Services" 167x20px
- <a> "wastewater@guelph.ca" 167x46px
- <a> "Water Services" 120x20px
- <a> "waterservices@guelph.ca" 161x46px
- <a> "licensing@guelph.ca" 163x46px
- <a> "Report a problem online" 138x46px
- <a> "info@guelph.ca" 147x20px
- <a> "Report a problem online" 138x46px
- <a> "Solid Waste Resources" 93x46px
- <a> "waste@guelph.ca" 165x20px
- <a> "accountspayable@guelph.ca" 161x46px
- <a> "accountsreceivable@guelph.ca" 154x46px
- <a> "finance@guelph.ca" 151x46px
- <a> "purchasing@guelph.ca" 162x46px
- <a> "tax@guelph.ca" 142x20px
- <a> "Community Energy" 150x20px
- <a> "energy@guelph.ca" 148x46px
- <a> "downtown@guelph.ca" 166x46px
- <a> "Fire Services" 103x20px
- <a> "fire@guelph.ca" 143x20px
- <a> "Paramedic Administration" 115x46px
- <a> "PS-ES-Incomingemsemails@guelph.ca" 156x72px
- <a> "Police Administration" 135x46px
- <a> "Email list" 90x20px
- <a> "After-Hours Contact Numbers" 239x20px
- <a> "Holiday Hours" 111x20px
- <a> "Organizational Chart" 163x20px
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
- link "Home":
  - /url: https://guelph.ca/
- text: » Contact Us
- main:
  - heading "Contact Us" [level=1]
  - heading "Need to Contact the City but Not Sure Where to Start?" [level=2]
  - paragraph:
    - text: ServiceGuelph | 519-822-1260 |
    - link "info@guelph.ca":
      - /url: mailto:info@guelph.ca
  - link "Report a Problem":
    - /url: https://experience.arcgis.com/experience/aa79df9526ab4c99914adc950eca9141
  - heading "Guelph City Hall" [level=2]
  - paragraph: 1 Carden Street Guelph, Ontario N1H 3A1
  - paragraph:
    - text: 519-822-1260 TTY 519-826-9771
    - link "info@guelph.ca":
      - /url: mailto:info@guelph.ca
  - paragraph: Emergency after-hours contact number for City services 519-822-1260 extension 9
  - heading "Hours of Operation" [level=3]
  - paragraph:
    - strong: Phone (general customer service)
    - text: Monday to Friday 8:30 a.m. to 4:30 p.m.
  - paragraph:
    - strong: In person (ServiceGuelph)
    - text: Monday to Friday 8:30 a.m. to 4 p.m.
  - paragraph: General inquiries are best directed to departments whose contact info is listed below.
  - paragraph:
    - text: Please consider using the
    - link "mail slot at the front of City Hall":
      - /url: /wp-content/uploads/mail-slot-city-hall.jpg
    - text: (please include the name of the department you are looking to contact) or online services at
    - link "guelph.ca":
      - /url: https://guelph.ca
    - text: .
  - paragraph: Offices are closed on all statutory holidays, Easter Monday, John Galt Day (Civic Holiday), and Remembrance Day.
  - heading "City Hall Contacts" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Department/Facility Location Phone E-mail":
          - columnheader "Department/Facility"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "ServiceGuelph City Hall, 1 Carden Street 519-822-1260 info@guelph.ca":
          - cell "ServiceGuelph":
            - link "ServiceGuelph":
              - /url: /city-government/city-hall/services/serviceguelph/
          - cell "City Hall, 1 Carden Street"
          - cell "519-822-1260"
          - cell "info@guelph.ca":
            - link "info@guelph.ca":
              - /url: mailto:info@guelph.ca
        - row "Clerk’s Office City Hall, 1 Carden Street 519-837-5603 clerks@guelph.ca":
          - cell "Clerk’s Office"
          - cell "City Hall, 1 Carden Street"
          - cell "519-837-5603"
          - cell "clerks@guelph.ca":
            - link "clerks@guelph.ca":
              - /url: mailto:clerks@guelph.ca
  - heading "Recreation" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Facility Location Phone E-mail":
          - columnheader "Facility"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Centennial Park Arena 373-377 College Avenue West 519-837-5699 recreation@guelph.ca":
          - cell "Centennial Park Arena":
            - link "Centennial Park Arena":
              - /url: /living/recreation/rec-facilities/centennial-park-arena/
          - cell "373-377 College Avenue West"
          - cell "519-837-5699"
          - cell "recreation@guelph.ca":
            - link "recreation@guelph.ca":
              - /url: mailto:recreation@guelph.ca
        - row "Evergreen Seniors Centre 683 Woolwich Street 519-823-1291 recreation@guelph.ca":
          - cell "Evergreen Seniors Centre":
            - link "Evergreen Seniors Centre":
              - /url: /living/recreation/rec-facilities/evergreen-seniors-community-centre/
          - cell "683 Woolwich Street"
          - cell "519-823-1291"
          - cell "recreation@guelph.ca":
            - link "recreation@guelph.ca":
              - /url: mailto:recreation@guelph.ca
        - row "Exhibition Park Arena 70 Division Street 519-837-5699 recreation@guelph.ca":
          - cell "Exhibition Park Arena":
            - link "Exhibition Park Arena":
              - /url: /living/recreation/rec-facilities/exhibition-park-arena/
          - cell "70 Division Street"
          - cell "519-837-5699"
          - cell "recreation@guelph.ca":
            - link "recreation@guelph.ca":
              - /url: mailto:recreation@guelph.ca
        - row "Victoria Road Community Centre 151 Victoria Road North 519-837-5699 recreation@guelph.ca":
          - cell "Victoria Road Community Centre":
            - link "Victoria Road Community Centre":
              - /url: /living/recreation/rec-facilities/victoria-road-recreationcentre/
          - cell "151 Victoria Road North"
          - cell "519-837-5699"
          - cell "recreation@guelph.ca":
            - link "recreation@guelph.ca":
              - /url: mailto:recreation@guelph.ca
        - row "West End Community Centre 21 Imperial Road South 519-837-5699 recreation@guelph.ca":
          - cell "West End Community Centre":
            - link "West End Community Centre":
              - /url: /living/recreation/rec-facilities/west-end-community-centre/
          - cell "21 Imperial Road South"
          - cell "519-837-5699"
          - cell "recreation@guelph.ca":
            - link "recreation@guelph.ca":
              - /url: mailto:recreation@guelph.ca
  - heading "Guelph Transit" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Department/Program Location Phone E-mail":
          - columnheader "Department/Program"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Guelph Transit (general) 170 Watson Road South 519-822-1811 Option 0 transit@guelph.ca":
          - cell "Guelph Transit (general)":
            - link "Guelph Transit":
              - /url: /living/getting-around/bus/
            - text: (general)
          - cell "170 Watson Road South"
          - cell "519-822-1811 Option 0"
          - cell "transit@guelph.ca":
            - link "transit@guelph.ca":
              - /url: mailto:transit@guelph.ca
        - row "On Your Way 170 Watson Road South 519-822-1811 Option 3 onyourway@guelph.ca":
          - cell "On Your Way":
            - link "On Your Way":
              - /url: /living/getting-around/bus/fares-and-passes/onyourway-fare-card/
          - cell "170 Watson Road South"
          - cell "519-822-1811 Option 3"
          - cell "onyourway@guelph.ca":
            - link "onyourway@guelph.ca":
              - /url: mailto:onyourway@guelph.ca
        - row "Mobility Transit 170 Watson Road South 519-822-1811 Option 1 mobility.transit@guelph.ca":
          - cell "Mobility Transit":
            - link "Mobility Transit":
              - /url: /living/getting-around/bus/mobility-service/
          - cell "170 Watson Road South"
          - cell "519-822-1811 Option 1"
          - cell "mobility.transit@guelph.ca":
            - link "mobility.transit@guelph.ca":
              - /url: mailto:mobility.transit@guelph.ca
        - row "OnDemand Transit 170 Watson Road South 519-822-1811 Option 5 ondemand@guelph.ca":
          - cell "OnDemand Transit":
            - link "OnDemand Transit":
              - /url: /living/getting-around/bus/schedules/on-demand-bus-service/
          - cell "170 Watson Road South"
          - cell "519-822-1811 Option 5"
          - cell "ondemand@guelph.ca":
            - link "ondemand@guelph.ca":
              - /url: mailto:ondemand@guelph.ca
  - heading "Guelph Public Library" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Facility Location Phone E-mail":
          - columnheader "Facility"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Main/Administration 100 NorfolkStreet 519-824-6220 askus@guelphpl.ca":
          - cell "Main/Administration":
            - link "Main/Administration":
              - /url: https://www.guelphpl.ca/
          - cell "100 NorfolkStreet"
          - cell "519-824-6220"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
        - row "Bullfrog Mall branch 380 Eramosa Road 519-829-4401 askus@guelphpl.ca":
          - cell "Bullfrog Mall branch":
            - link "Bullfrog Mall branch":
              - /url: https://www.guelphpl.ca/locations/5/
          - cell "380 Eramosa Road"
          - cell "519-829-4401"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
        - row "Scottsdale Centre branch 650 Scottsdale Drive 519-829-4402 askus@guelphpl.ca":
          - cell "Scottsdale Centre branch":
            - link "Scottsdale Centre branch":
              - /url: https://www.guelphpl.ca/locations/6/
          - cell "650 Scottsdale Drive"
          - cell "519-829-4402"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
        - row "West End branch 21 Imperial Road South 519-829-4403 askus@guelphpl.ca":
          - cell "West End branch":
            - link "West End branch":
              - /url: https://www.guelphpl.ca/locations/7/
          - cell "21 Imperial Road South"
          - cell "519-829-4403"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
        - row "Westminster Square branch 100-31 Farley Drive 519-829-4404 askus@guelphpl.ca":
          - cell "Westminster Square branch":
            - link "Westminster Square branch":
              - /url: https://www.guelphpl.ca/locations/8/
          - cell "100-31 Farley Drive"
          - cell "519-829-4404"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
        - row "East Side branch 1 Starwood Drive. 519-829-4405 askus@guelphpl.ca":
          - cell "East Side branch":
            - link "East Side branch":
              - /url: https://www.guelphpl.ca/locations/9/
          - cell "1 Starwood Drive."
          - cell "519-829-4405"
          - cell "askus@guelphpl.ca":
            - link "askus@guelphpl.ca":
              - /url: mailto:askus@guelphpl.ca
  - heading "Arts and Culture" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Facility Location Phone E-mail":
          - columnheader "Facility"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Guelph Civic Museum 52 Norfolk Street 519-836-1221 museum@guelph.ca":
          - cell "Guelph Civic Museum":
            - link "Guelph Civic Museum":
              - /url: https://guelphmuseums.ca/
          - cell "52 Norfolk Street"
          - cell "519-836-1221"
          - cell "museum@guelph.ca":
            - link "museum@guelph.ca":
              - /url: mailto:museum@guelph.ca
        - row "McCrae House 108 Water Street 519-836-1482 museum@guelph.ca":
          - cell "McCrae House":
            - link "McCrae House":
              - /url: https://guelphmuseums.ca/venue/mccrae-house/
          - cell "108 Water Street"
          - cell "519-836-1482"
          - cell "museum@guelph.ca":
            - link "museum@guelph.ca":
              - /url: mailto:museum@guelph.ca
        - row "River Run Centre 35 Woolwich Street 519-837-5662 519-763-3000 (Box Office) info@riverrun.ca":
          - cell "River Run Centre":
            - link "River Run Centre":
              - /url: https://riverrun.ca/
          - cell "35 Woolwich Street"
          - cell "519-837-5662 519-763-3000 (Box Office)"
          - cell "info@riverrun.ca":
            - link "info@riverrun.ca":
              - /url: mailto:info@riverrun.ca
        - row "Sleeman Centre 50 Woolwich Street 519-822-4900 fanexperience@guelph.ca":
          - cell "Sleeman Centre":
            - link "Sleeman Centre":
              - /url: https://thesleemancentre.com/
          - cell "50 Woolwich Street"
          - cell "519-822-4900"
          - cell "fanexperience@guelph.ca":
            - link "fanexperience@guelph.ca":
              - /url: mailto:fanexperience@guelph.ca
        - row "Tourism City Hall 519-837-1335 visit@guelph.ca":
          - cell "Tourism":
            - link "Tourism":
              - /url: https://visitguelphwellington.ca/
          - cell "City Hall"
          - cell "519-837-1335"
          - cell "visit@guelph.ca":
            - link "visit@guelph.ca":
              - /url: mailto:visit@guelph.ca
  - heading "Corporate Administration" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Department Location Phone E-mail":
          - columnheader "Department"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "CAO’s Office City Hall 519-837-5602 cao@guelph.ca":
          - cell "CAO’s Office"
          - cell "City Hall"
          - cell "519-837-5602"
          - cell "cao@guelph.ca":
            - link "cao@guelph.ca":
              - /url: mailto:cao@guelph.ca
        - row "Legal and Realty Services City Hall 519-837-5637 legal@guelph.ca":
          - cell "Legal and Realty Services"
          - cell "City Hall"
          - cell "519-837-5637"
          - cell "legal@guelph.ca"
  - heading "Corporate Services" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Service/Department Location Phone E-mail":
          - columnheader "Service/Department"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Human Resources City Hall 519-837-5601 hr@guelph.ca":
          - cell "Human Resources"
          - cell "City Hall"
          - cell "519-837-5601"
          - cell "hr@guelph.ca":
            - link "hr@guelph.ca":
              - /url: mailto:hr@guelph.ca
        - row "Job applications City Hall 519-837-5601 careers@guelph.ca":
          - cell "Job applications"
          - cell "City Hall"
          - cell "519-837-5601"
          - cell "careers@guelph.ca":
            - link "careers@guelph.ca":
              - /url: mailto:careers@guelph.ca
        - row "Corporate Communications City Hall 519-822-1260 communications@guelph.ca":
          - cell "Corporate Communications"
          - cell "City Hall"
          - cell "519-822-1260"
          - cell "communications@guelph.ca":
            - link "communications@guelph.ca":
              - /url: mailto:communications@guelph.ca
        - row "Court Services 59 Carden Street 519-826-0762 courtservices@guelph.ca prosecutions@guelph.ca":
          - cell "Court Services"
          - cell "59 Carden Street"
          - cell "519-826-0762"
          - cell "courtservices@guelph.ca prosecutions@guelph.ca":
            - link "courtservices@guelph.ca":
              - /url: mailto:courtservices@guelph.ca
            - link "prosecutions@guelph.ca":
              - /url: mailto:prosecutions@guelph.ca
        - row "Information Technology City Hall 519-822-1260 extension 2499":
          - cell "Information Technology"
          - cell "City Hall"
          - cell "519-822-1260 extension 2499"
          - cell
  - heading "Mayor’s Office" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Department Location Phone E-mail":
          - columnheader "Department"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Mayor’s Office City Hall 519-837-5643 mayor@guelph.ca":
          - cell "Mayor’s Office":
            - link "Mayor’s Office":
              - /url: /city-government/mayor-and-council/mayors-office/
          - cell "City Hall"
          - cell "519-837-5643"
          - cell "mayor@guelph.ca":
            - link "mayor@guelph.ca":
              - /url: mailto:mayor@guelph.ca
  - heading "Councillors" [level=2]
  - paragraph:
    - text: Visit the
    - link "City Council":
      - /url: /city-government/mayor-and-council/city-council/
    - text: section for contact information
  - heading "Infrastructure, Development and Environment" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Service/Department Location Phone E-mail":
          - columnheader "Service/Department"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Building Services City Hall 519-837-5615 building@guelph.ca":
          - cell "Building Services":
            - link "Building Services":
              - /url: /city-government/building-permits-inspections/
          - cell "City Hall"
          - cell "519-837-5615"
          - cell "building@guelph.ca":
            - link "building@guelph.ca":
              - /url: mailto:building@guelph.ca
        - row "Business Development and Enterprise City Hall 519-837-5600 bizinfo@guelph.ca":
          - cell "Business Development and Enterprise"
          - cell "City Hall"
          - cell "519-837-5600"
          - cell "bizinfo@guelph.ca":
            - link "bizinfo@guelph.ca":
              - /url: mailto:bizinfo@guelph.ca
        - row "Economic Development City Hall 519-837-5600 bizinfo@guelph.ca":
          - cell "Economic Development":
            - link "Economic Development":
              - /url: /business/economic-development-office/
          - cell "City Hall"
          - cell "519-837-5600"
          - cell "bizinfo@guelph.ca":
            - link "bizinfo@guelph.ca":
              - /url: mailto:bizinfo@guelph.ca
        - row "Engineering Services City Hall 519-837-5604 engineering@guelph.ca":
          - cell "Engineering Services"
          - cell "City Hall"
          - cell "519-837-5604"
          - cell "engineering@guelph.ca":
            - link "engineering@guelph.ca":
              - /url: mailto:engineering@guelph.ca
        - row "Planning Services City Hall 519-837-5616 planning@guelph.ca":
          - cell "Planning Services":
            - link "Planning Services":
              - /url: /city-government/planning-and-development/
          - cell "City Hall"
          - cell "519-837-5616"
          - cell "planning@guelph.ca":
            - link "planning@guelph.ca":
              - /url: mailto:planning@guelph.ca
        - row "Traffic Investigations City Hall 519-837-5604 traffic@guelph.ca":
          - cell "Traffic Investigations"
          - cell "City Hall"
          - cell "519-837-5604"
          - cell "traffic@guelph.ca":
            - link "traffic@guelph.ca":
              - /url: mailto:traffic@guelph.ca
        - row "Wastewater Services 530 Wellington Street 519-837-5629 wastewater@guelph.ca":
          - cell "Wastewater Services":
            - link "Wastewater Services":
              - /url: /living/environment/water/groundwater/wastewater/
          - cell "530 Wellington Street"
          - cell "519-837-5629"
          - cell "wastewater@guelph.ca":
            - link "wastewater@guelph.ca":
              - /url: mailto:wastewater@guelph.ca
        - row "Water Services 29 Waterworks Place Monday to Friday 8 a.m.-4 p.m. 519-837-5627 waterservices@guelph.ca":
          - cell "Water Services":
            - link "Water Services":
              - /url: /living/environment/water/
          - cell "29 Waterworks Place"
          - cell "Monday to Friday 8 a.m.-4 p.m. 519-837-5627"
          - cell "waterservices@guelph.ca":
            - link "waterservices@guelph.ca":
              - /url: mailto:waterservices@guelph.ca
  - heading "Operations" [level=2]
  - figure:
    - table:
      - rowgroup:
        - row "Service/Department Location Phone E-mail":
          - columnheader "Service/Department"
          - columnheader "Location"
          - columnheader "Phone"
          - columnheader "E-mail"
      - rowgroup:
        - row "Business licensing, apply for a business licence City Hall 519-822-1260 extension 2551 licensing@guelph.ca":
          - cell "Business licensing, apply for a business licence"
          - cell "City Hall"
          - cell "519-822-1260 extension 2551"
          - cell "licensing@guelph.ca":
            - link "licensing@guelph.ca":
              - /url: mailto:licensing@guelph.ca
        - row "Corporate and Community Safety (parking violations, bylaw enforcement etc,) City Hall 519-837-2529 Report a problem online":
          - cell "Corporate and Community Safety (parking violations, bylaw enforcement etc,)"
          - cell "City Hall"
          - cell "519-837-2529"
          - cell "Report a problem online":
            - link "Report a problem online":
              - /url: https://experience.arcgis.com/experience/aa79df9526ab4c99914adc950eca9141
        - row "Parking permits City Hall 519-822-1260 press 0 info@guelph.ca":
          - cell "Parking permits"
          - cell "City Hall"
          - cell "519-822-1260 press 0"
          - cell "info@guelph.ca":
            - link "info@guelph.ca":
# ... accessibility tree cut here (7,752 more characters)
```

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
None for this section's rules.

#### Passed (does not prove the check passes)
aria-allowed-attr, aria-allowed-role, aria-conditional-attr, aria-deprecated-role, aria-hidden-body, aria-prohibited-attr, aria-required-attr, aria-roles, aria-valid-attr-value, aria-valid-attr, button-name, bypass, link-name, nested-interactive, skip-link, tabindex, target-size

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 5 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image tab_01: focus on "Skip to content":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_01.jpg]
Image tab_02: focus on "City of Guelph":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_02.jpg]
Image tab_03: focus on "":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_03.jpg]
Image tab_04: focus on "Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_04.jpg]
Image tab_05: focus on "Living":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_05.jpg]
Image tab_06: focus on "Business":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_06.jpg]
Image tab_07: focus on "City Government":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_07.jpg]
Image tab_08: focus on "Careers":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_08.jpg]
Image tab_09: focus on "News":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_09.jpg]
Image tab_10: focus on "English":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_10.jpg]
Image tab_11: focus on "Home":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_11.jpg]
Image tab_12: focus on "info@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_12.jpg]
Image tab_13: focus on "Report a Problem":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_13.jpg]
Image tab_14: focus on "info@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_14.jpg]
Image tab_15: focus on "mail slot at the front of City Hall":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_15.jpg]
Image tab_16: focus on "guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_16.jpg]
Image tab_17: focus on "ServiceGuelph":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_17.jpg]
Image tab_18: focus on "info@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_18.jpg]
Image tab_19: focus on "clerks@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_19.jpg]
Image tab_20: focus on "Centennial Park Arena":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_20.jpg]
Image tab_21: focus on "recreation@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_21.jpg]
Image tab_22: focus on "Evergreen Seniors Centre":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_22.jpg]
Image tab_23: focus on "recreation@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_23.jpg]
Image tab_24: focus on "Exhibition Park Arena":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_24.jpg]
Image tab_25: focus on "recreation@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_25.jpg]
Image tab_26: focus on "Victoria Road Community Centre":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_26.jpg]
Image tab_27: focus on "recreation@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_27.jpg]
Image tab_28: focus on "West End Community Centre":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_28.jpg]
Image tab_29: focus on "recreation@guelph.ca":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_29.jpg]
Image tab_30: focus on "Guelph Transit":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\contact\evidence\screens\tab_30.jpg]
Now return the completed checklist between <checklist> and </checklist>.