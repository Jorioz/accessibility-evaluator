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

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/
Collected 2026-12-07T23:43:03 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Use it

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/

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
- <footer> role=None label=null

### Tab-order log (30 Tab presses from the top of the page; the page has about 72 focusable elements, so this covers the first part only)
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
- stop 12: <a> "Living in Guelph" href=https://guelph.ca/living/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 13: <a> "Climate Change and the Environment" href=https://guelph.ca/living/environment/ | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 14: <a> "Guelph page of the Circular Materials website." href=https://www.circularmaterials.ca/resident-communities/guelp… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 15: <button> "Your current language is English, select an option to change." | changed on focus: outline-width, outline-offset, text-decoration-line | outline none 0px | box-shadow none
- stop 16: <button> "Share" | changed on focus: outline-width, outline-offset, text-decoration-line | outline none 0px | box-shadow none
- stop 17: <input> role=combobox "" | changed on focus: outline-style, outline-color, outline-offset, box-shadow, border-color | outline solid 3px | box-shadow rgba(255, 255, 255, 0.95) 0px 0px 0px 1px, rgba(3…
- stop 18: <a> role=button "Search" href=# | changed on focus: outline-offset, border-color, border-width, background-color | outline none 3px | box-shadow none
- stop 19: <a> "Privacy" href=# | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 20: <a> "Terms of Service" href=# | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 21: <a> "Cookie Policy" href=# | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 22: <a> "List of Materials" href=https://guelph.ca/living/environment/garbage-and-recycling/… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 23: <a> "ReCollect" href=https://routeware.com/solutions/customer-operations/custome… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 24: <a> "Some City rates and fees changing January 1" href=https://guelph.ca/2025/12/some-city-rates-and-fees-changing… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 25: <a> "Guelph residents can recycle all packaging starting January 1, 2026" href=https://guelph.ca/2025/12/guelph-residents-can-recycle-all-… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 26: <a> "Keep Mattresses out of The Landfill" href=https://guelph.ca/2025/03/keep-mattresses-out-of-the-landfi… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 27: <a> "More Garbage and Recycling News" href=/category/environment/garbage-and-recycling/ | changed on focus: outline-offset, border-width | outline none 3px | box-shadow none
- stop 28: <a> "Download the Guelph Waste app for Android from the Google Play Store" href=https://play.google.com/store/apps/details?id=ca.guelph.rec… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 29: <a> "Download the Guelph Waste app for iOS from the Apple App Store" href=https://itunes.apple.com/app/id1354015207?utm_source=guelph… | changed on focus: outline-offset | outline none 3px | box-shadow none
- stop 30: <a> "Solid Waste Management Master Plan" href=/plans-and-strategies/solid-waste-management-master-plan/ | changed on focus: outline-offset, border-color | outline none 3px | box-shadow none

### Clickable-looking elements that cannot get keyboard focus (onclick or cursor:pointer, no tabindex)
- cursor:pointer: "English" `<div class="gt_switcher notranslate">`

### CSS rules that set outline to none/0 (1 cross-origin stylesheets could not be read)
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
- <a> "Home" 47x20px
- <a> "Living in Guelph" 126x20px
- <a> "Climate Change and the Environment" 295x20px
- <a> "Guelph page of the Circular Materials website." 457x24px
- <button> "Your current language is English, select an option to chang\u2026" aria-expanded=false aria-haspopup=true 88x37px
- <button> "Share" aria-haspopup=true 80x37px
- <a> "Calendar" tabindex=-1 focusable=no 268x99px
- <a> "Wizard" tabindex=-1 focusable=no 268x99px
- <a> "Waste Facility" tabindex=-1 focusable=no 268x99px
- <a> "Need help?" tabindex=-1 focusable=no 268x99px
- <input> role=combobox "Please type your home address:" aria-expanded=false aria-haspopup=listbox 610x34px
- <a> role=button "Search" 70x34px
- <a> "Privacy" 40x17px
- <a> "Terms of Service" 92x17px
- <a> "Cookie Policy" 73x17px
- <a> "List of Materials" 89x17px
- <a> "ReCollect" 60x17px
- <a> "Some City rates and fees changing January 1" 345x46px
- <a> "Guelph residents can recycle all packaging starting January\u2026" 338x46px
- <a> "Keep Mattresses out of The Landfill" 282x20px
- <a> "More Garbage and Recycling News" 273x42px
- <a> "Download the Guelph Waste app for Android from the Google P\u2026" 170x50px
- <a> "Download the Guelph Waste app for iOS from the Apple App St\u2026" 170x50px
- <a> "Solid Waste Management Master Plan" 360x96px
- <a> "How to Sort Garbage and Recycling in Guelph" 360x96px
- <a> "household hazardous waste" 223x20px
- <a> "Waste Wizard" 109x20px
- <a> "Updated sorting guide, effective January 2026" 395x20px
- <a> "waste@guelph.ca" 165x20px
- <a> "Take this survey to help us continue improving City services" 700x46px
- <a> "Blue Box Changes" 144x20px
- <a> "Circular Economy" 139x20px
- <a> "Clothing Donation Locations" 224x20px
- <a> "Compost at Home or at Work" 230x20px
- <a> "Construction, Renovation and Demolition Waste Management Gu\u2026" 247x72px
- <a> "Donate Plastic Bags and Reusable Shopping Bags" 270x46px
- <a> "Downtown Waste Collection" 222x20px
- <a> "Goods Exchange Weekends in Guelph" 239x46px
- <a> "How to Dispose of Furniture, Appliances, Large Items" 226x46px
- <a> "How to Dispose of Household Hazardous Waste" 236x46px
- <a> "How to Dispose of Restaurant Grease and Oil" 237x46px
- <a> "How to Sort Garbage and Recycling in Guelph" 283x46px
- <a> "Multi-Residential Waste Collection" 271x20px
- <a> "Recycle Your Bike, or Get a Used Bike Free" 260x46px
- <a> "Single-Use Items Reduction Strategy and Ban" 220x46px
- <a> "Waste Cart Orders and Repairs" 245x20px
- <a> "Waste Collection for Businesses and Organizations" 254x46px
- <a> "Waste Collection Schedule" 212x20px
- <a> "Waste Resource Innovation Centre" 273x20px
- <a> "Waste Resource Innovation Centre Public Liaison Committee" 273x46px
- <a> "What Happens to Guelph\u2019s Waste?" 271x20px
- <a> "Yard Waste" 90x20px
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
(100 more are hidden with display:none/visibility:hidden, e.g. closed menus or mobile-only copies)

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
  - link "Home":
    - /url: https://guelph.ca/
  - text: »
  - link "Living in Guelph":
    - /url: https://guelph.ca/living/
  - text: »
  - link "Climate Change and the Environment":
    - /url: https://guelph.ca/living/environment/
  - text: » Garbage and Recycling
  - heading "Garbage and Recycling" [level=1]
  - paragraph:
    - text: Recycling is now collected and managed by WM, the collection contractor for Circular Materials. For customer service regarding your blue cart, including missed pick-ups, contact WM at 1-800-561-1655 (7:30 am to 6:00 pm, Monday to Friday) or canresidential@wm.com. Service alerts related to your blue cart are posted on the
    - link "Guelph page of the Circular Materials website.":
      - /url: https://www.circularmaterials.ca/resident-communities/guelph/
  - paragraph:
    - emphasis: For concerns or questions regarding your green or grey carts, please continue to contact waste@guelph.ca or 519-767-0598.
  - button "Your current language is English, select an option to change.": English
  - button "Share"
  - heading "Calendar" [level=2]
  - list:
    - listitem:
      - link "Calendar":
        - /url: "#"
    - listitem:
      - link "Wizard":
        - /url: "#"
    - listitem:
      - link "Waste Facility":
        - /url: "#"
    - listitem:
      - link "Need help?":
        - /url: "#"
  - text: "Please type your home address:"
  - combobox "Please type your home address:"
  - status
  - button "Search"
  - link "Privacy":
    - /url: "#"
  - text: "|"
  - link "Terms of Service":
    - /url: "#"
  - text: "|"
  - link "Cookie Policy":
    - /url: "#"
  - link "List of Materials":
    - /url: https://guelph.ca/living/environment/garbage-and-recycling/#!rc-cpage=wizard_material_list
  - text: Powered by
  - link "ReCollect":
    - /url: https://routeware.com/solutions/customer-operations/customer-education-outreach/
    - img "ReCollect"
  - heading "Latest Updates" [level=2]
  - list:
    - listitem:
      - link "Some City rates and fees changing January 1":
        - /url: https://guelph.ca/2025/12/some-city-rates-and-fees-changing-january-1-3/
      - time: December 22, 2025
    - listitem:
      - link "Guelph residents can recycle all packaging starting January 1, 2026":
        - /url: https://guelph.ca/2025/12/guelph-residents-can-recycle-all-packaging-starting-january-1-2026/
      - time: December 18, 2025
    - listitem:
      - link "Keep Mattresses out of The Landfill":
        - /url: https://guelph.ca/2025/03/keep-mattresses-out-of-the-landfill/
      - time: March 19, 2025
  - link "More Garbage and Recycling News":
    - /url: /category/environment/garbage-and-recycling/
  - heading "What’s My Collection Day?" [level=2]
  - paragraph: "To print your collection calendar: enter your address, select ‘calendar’ and click ‘print calendar’."
  - heading "Sign up for Reminders!" [level=2]
  - paragraph: Use the Guelph Waste app to sign up for email or phone reminders about your waste collection schedule.
  - paragraph: Download the free mobile app for Apple or Google devices.
  - figure:
    - link "Download the Guelph Waste app for Android from the Google Play Store":
      - /url: https://play.google.com/store/apps/details?id=ca.guelph.recollect.waste&utm_source=guelphca&pcampaignid=MKT-Other-global-all-co-prtnr-py-PartBadge-Mar2515-1
      - img "Download the Guelph Waste app for Android from the Google Play Store"
  - figure:
    - link "Download the Guelph Waste app for iOS from the Apple App Store":
      - /url: https://itunes.apple.com/app/id1354015207?utm_source=guelphca
      - img "Download the Guelph Waste app for iOS from the Apple App Store"
  - link "Solid Waste Management Master Plan":
    - /url: /plans-and-strategies/solid-waste-management-master-plan/
  - link "How to Sort Garbage and Recycling in Guelph":
    - /url: https://guelph.ca/living/environment/garbage-and-recycling/preparing-waste/
  - separator
  - heading "Yes, We Look Through Your Garbage" [level=2]
  - paragraph: The City of Guelph inspects and audits residential waste carts on a random basis throughout the year. Our Waste Management by-law (2019)-20392 authorizes City staff or contractors working for the City to look through waste carts placed at the curb to see if people are sorting their waste properly. Staff or contractors will always carry identification.
  - heading "What Are We Looking for?" [level=3]
  - paragraph:
    - text: We’re looking for anything that might be in the wrong cart. That includes items that don’t belong in any of your carts like
    - link "household hazardous waste":
      - /url: /web/20230715002923/https://guelph.ca/living/environment/garbage-and-recycling/household-hazardous-waste/
    - text: . We use this information to understand how often people mis-sort items and whether there are common items that enhanced communication could address. Proper sorting keeps the people who collect and sort your garbage safe, and helps avoid high tax increases by minimizing interruptions at the sorting facility due to mis-sorted items. In some cases, after someone has checked your carts they’ll leave some information like a door hanger or brochure to let you know if something was out of place so you know the right place for it next time. And if you’re sorting right, we may just want to say we noticed and we appreciate your efforts. Thanks for being a good sort, Guelphites!
  - paragraph:
    - text: Questions about sorting? Visit the City’s
    - link "Waste Wizard":
      - /url: /living/environment/garbage-and-recycling/curbside-collection/preparing-waste/
    - text: .
  - paragraph:
    - link "Updated sorting guide, effective January 2026":
      - /url: https://guelph.ca/wp-content/uploads/Waste-Sorting-Guide_January-2026.pdf
  - heading "For More Information" [level=2]
  - paragraph:
    - text: "Solid Waste Resources 519-767-0598; TTY: 519-826-9771"
    - link "waste@guelph.ca":
      - /url: mailto:waste@guelph.ca
  - paragraph:
    - text: Please tell us about your experience.
    - link "Take this survey to help us continue improving City services":
      - /url: https://forms.office.com/pages/responsepage.aspx?id=yzIx95SWVke3ASKtw7OIt2q7hHR-fjlIpU-kKvcpmopUNTUwQjVXUkdEWks0TjhJQUJFMFBBNzY3OCQlQCN0PWcu
    - text: .
  - text: Garbage and Recycling
  - list:
    - listitem:
      - link "Blue Box Changes":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/blue-box-changes-in-2025/
    - listitem:
      - link "Circular Economy":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/circulareconomy/
    - listitem:
      - link "Clothing Donation Locations":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/clothing-donation-locations/
    - listitem:
      - link "Compost at Home or at Work":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/home-composting/
    - listitem:
      - link "Construction, Renovation and Demolition Waste Management Guidebook":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/construction-renovation-and-demolition-waste-management-guidebook/
    - listitem:
      - link "Donate Plastic Bags and Reusable Shopping Bags":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/donate-plastic-bags-and-reusable-shopping-bags/
    - listitem:
      - link "Downtown Waste Collection":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/downtown-waste-collection/
    - listitem:
      - link "Goods Exchange Weekends in Guelph":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/goods-exchange-weekend/
    - listitem:
      - link "How to Dispose of Furniture, Appliances, Large Items":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/large-item-collection/
    - listitem:
      - link "How to Dispose of Household Hazardous Waste":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/household-hazardous-waste/
    - listitem:
      - link "How to Dispose of Restaurant Grease and Oil":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/how-to-dispose-of-restaurant-grease-and-oil/
    - listitem:
      - link "How to Sort Garbage and Recycling in Guelph":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/preparing-waste/
    - listitem:
      - link "Multi-Residential Waste Collection":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/multi-residential/
    - listitem:
      - link "Recycle Your Bike, or Get a Used Bike Free":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/bike-reuse-program/
    - listitem:
      - link "Single-Use Items Reduction Strategy and Ban":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/single-use-items-reduction-strategy-and-ban/
    - listitem:
      - link "Waste Cart Orders and Repairs":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/cart-requests-repairs-exchanges/
    - listitem:
      - link "Waste Collection for Businesses and Organizations":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/waste-collection-for-businesses/
    - listitem:
      - link "Waste Collection Schedule":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/waste-collection-schedule/
    - listitem:
      - link "Waste Resource Innovation Centre":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/waste-resource-innovation-centre/
    - listitem:
      - link "Waste Resource Innovation Centre Public Liaison Committee":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/wric-plc/
    - listitem:
      - link "What Happens to Guelph’s Waste?":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/what-happens-to-guelphs-waste/
    - listitem:
      - link "Yard Waste":
        - /url: https://guelph.ca/living/environment/garbage-and-recycling/yard-waste/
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
- **aria-valid-attr-value** (critical), 1 element(s): ARIA attributes must conform to valid values
  - `#row-input-0` `<input type="search" style="font-weight: 400;" id="row-input-0" class="form-control" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="place-input-list" aria-autocomplete="both"…` | controlsWithinPopup

#### Passed (does not prove the check passes)
aria-allowed-attr, aria-allowed-role, aria-conditional-attr, aria-deprecated-role, aria-hidden-body, aria-hidden-focus, aria-prohibited-attr, aria-required-attr, aria-roles, aria-valid-attr-value, aria-valid-attr, button-name, bypass, link-name, nested-interactive, skip-link, tabindex, target-size

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 2 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image tab_01: focus on "Skip to content":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_01.jpg]
Image tab_02: focus on "City of Guelph":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_02.jpg]
Image tab_03: focus on "":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_03.jpg]
Image tab_04: focus on "Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_04.jpg]
Image tab_05: focus on "Living":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_05.jpg]
Image tab_06: focus on "Business":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_06.jpg]
Image tab_07: focus on "City Government":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_07.jpg]
Image tab_08: focus on "Careers":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_08.jpg]
Image tab_09: focus on "News":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_09.jpg]
Image tab_10: focus on "English":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_10.jpg]
Image tab_11: focus on "Home":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_11.jpg]
Image tab_12: focus on "Living in Guelph":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_12.jpg]
Image tab_13: focus on "Climate Change and the Environment":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_13.jpg]
Image tab_14: focus on "Guelph page of the Circular Materials website.":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_14.jpg]
Image tab_15: focus on "Your current language is English, select an optio\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_15.jpg]
Image tab_16: focus on "Share":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_16.jpg]
Image tab_17: focus on "":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_17.jpg]
Image tab_18: focus on "Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_18.jpg]
Image tab_19: focus on "Privacy":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_19.jpg]
Image tab_20: focus on "Terms of Service":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_20.jpg]
Image tab_21: focus on "Cookie Policy":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_21.jpg]
Image tab_22: focus on "List of Materials":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_22.jpg]
Image tab_23: focus on "ReCollect":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_23.jpg]
Image tab_24: focus on "Some City rates and fees changing January 1":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_24.jpg]
Image tab_25: focus on "Guelph residents can recycle all packaging starti\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_25.jpg]
Image tab_26: focus on "Keep Mattresses out of The Landfill":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_26.jpg]
Image tab_27: focus on "More Garbage and Recycling News":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_27.jpg]
Image tab_28: focus on "Download the Guelph Waste app for Android from th\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_28.jpg]
Image tab_29: focus on "Download the Guelph Waste app for iOS from the Ap\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_29.jpg]
Image tab_30: focus on "Solid Waste Management Master Plan":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphca\garbage-and-recycling\evidence\screens\tab_30.jpg]
Now return the completed checklist between <checklist> and </checklist>.