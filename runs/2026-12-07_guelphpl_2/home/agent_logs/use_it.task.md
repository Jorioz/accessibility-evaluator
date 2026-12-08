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

Page URL: https://www.guelphpl.ca/
Collected 2026-12-07T23:27:32 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/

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
- [visually-hidden] "Skip to main navigation" href=#header_main_nav target exists: True
- [hidden] "Skip to main navigation" href=#header_main_nav target exists: True
- [visually-hidden] "Skip to search" href=#desktop_search_form target exists: True
- [hidden] "Skip to search" href=#mobile_search_form target exists: True
- [visually-hidden] "Skip to content" href=#content-start target exists: True
- "Translate" href=https://translate.google.com
- [hidden] "Hours & Location, opens an overlay" href=https://guelphpl.bibliocommons.com/locations
- [hidden] "Help Help, opens an overlay" href=https://www.guelphpl.ca/using-the-library

### Landmarks
- <header> role=None label=null
- <div> role=search label=null
- [hidden] <div> role=search label=null
- <nav> role=None label=null
- <main> role=None label=null
- <footer> role=None label=null

### Tab-order log (30 Tab presses from the top of the page; the page has about 92 focusable elements, so this covers the first part only)
`changed on focus` lists the CSS properties that differ from the element's unfocused style. Each stop has a screenshot crop of the focused element (shown below as tab_NN).
`[off-screen]` means focus went to an element that is not visible in the viewport.
- stop 1: <a> "Skip to main navigation" href=#header_main_nav | changed on focus: outline-style, outline-width, outline-color, outline-offset, border-color, border-width, background-color, color, text-decoration-line | outline auto 5px | box-shadow none
- stop 2: <a> "Skip to search" href=#desktop_search_form | changed on focus: outline-style, outline-width, outline-color, outline-offset, border-color, border-width, background-color, color, text-decoration-line | outline auto 5px | box-shadow none
- stop 3: <a> "Skip to content" href=#content-start | changed on focus: outline-style, outline-width, outline-color, outline-offset, border-color, border-width, background-color, color, text-decoration-line | outline auto 5px | box-shadow none
- stop 4: <select> "Language Translate Widget" | changed on focus: outline-style, outline-width, outline-color | outline auto 1px | box-shadow none
- stop 5: <a> "Translate" href=https://translate.google.com | changed on focus: outline-style, outline-width, outline-color, outline-offset, text-decoration-line | outline auto 5px | box-shadow none
- stop 6: <a> role=button "Hours & Locations Hours & Locations" href=# | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 7: <a> role=button "Help Help" href=# | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 8: <a> role=button "Log In / My GPL User Log In / My GPL." href=javascript:void(0); | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 9: <a> "Guelph Public Library" href=https://www.guelphpl.ca | changed on focus: outline-style, outline-width, outline-color, outline-offset, text-decoration-line | outline auto 5px | box-shadow none
- stop 10: <select> "Catalogue Website FAQs Events" | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 11: <select> "Keyword Title Author Subject Series Tag List User Broadened Keyword" | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 12: <input> "Enter search term" | changed on focus: outline-width, box-shadow, border-color | outline none 0px | box-shadow rgba(0, 0, 0, 0.075) 0px 1px 1px 0px inset, rgba(…
- stop 13: <button> "Search" | changed on focus: outline-style, outline-width, outline-color, outline-offset, background-color | outline auto 5px | box-shadow none
- stop 14: <a> "Advanced Search" href=https://guelphpl.bibliocommons.com/search?_gl=1*qkqy1u*_ga*… | changed on focus: outline-style, outline-width, outline-color, outline-offset, text-decoration-line | outline auto 5px | box-shadow none
- stop 15: <button> "Browse the library" | changed on focus: outline-style, outline-width, outline-color | outline auto 5px | box-shadow none
- stop 16: <button> "Programs and events" | changed on focus: outline-style, outline-width, outline-color | outline auto 5px | box-shadow none
- stop 17: <a> "Digital library" href=https://www.guelphpl.ca/digital-library | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 18: <button> "Services" | changed on focus: outline-style, outline-width, outline-color | outline auto 5px | box-shadow none
- stop 19: <a> "Get a library card" href=https://www.guelphpl.ca/library-cards | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 5px | box-shadow none
- stop 20: <a> "Learn more" href=https://www.guelphpl.ca/news/some-main-library-programs-shi… | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 1px | box-shadow none
- stop 21: <button> "Read more" | changed on focus: outline-style, outline-width, outline-color, text-decoration-line | outline auto 5px | box-shadow none
- stop 22: <button> "Close message 1 of 1" | changed on focus: outline-style, outline-width, outline-color | outline auto 5px | box-shadow none
- stop 23: <a> "Holiday programs at the Library" href=https://guelphpl.bibliocommons.com/v2/events?programs=6aea0… | changed on focus: outline-style, outline-width, outline-color | outline auto 1px | box-shadow none
- stop 24: <a> "Write a Letter to Santa" href=https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2… | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 1px | box-shadow none
- stop 25: <a> "Write a Letter to Santa" href=https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2… | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 1px | box-shadow none
- stop 26: <a> "Bouncing Babies: First Keepsake Craft" href=https://guelphpl.bibliocommons.com/events/6adcfc9929c3d6003… | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 1px | box-shadow none
- stop 27: <a> "Main Library" href=https://www.guelphpl.ca/locations/3 | changed on focus: outline-style, outline-width, outline-color, outline-offset, text-decoration-line | outline auto 1px | box-shadow none
- stop 28: <a> "Shake, Rattle and Read" href=https://guelphpl.bibliocommons.com/events/6a58e8d0f4e5db3d0… | changed on focus: outline-style, outline-width, outline-color, outline-offset | outline auto 1px | box-shadow none
- stop 29: <a> "Scottsdale Branch" href=https://www.guelphpl.ca/locations/6 | changed on focus: outline-style, outline-width, outline-color, outline-offset, text-decoration-line | outline auto 1px | box-shadow none
- stop 30: <a> "View more events" href=https://guelphpl.bibliocommons.com/v2/events?_gl=1*qkqy1u*_… | changed on focus: outline-style, outline-width, outline-color, outline-offset, border-color, color, text-decoration-line | outline auto 1px | box-shadow none

### Clickable-looking elements that cannot get keyboard focus (onclick or cursor:pointer, no tabindex)
None found.

### CSS rules that set outline to none/0 (20 cross-origin stylesheets could not be read)
None found in readable stylesheets.

### Interactive elements (HTML order). `focusable=no` = removed from Tab order or not natively focusable
- [visually-hidden] <a> "" tabindex=-1 focusable=no 1x1px
- [visually-hidden] <a> "Skip to main navigation" 152x21px
- [visually-hidden] <a> "Skip to search" 91x21px
- [visually-hidden] <a> "Skip to content" 98x21px
- <select> "Language Translate Widget" 149x21px
- <a> "Translate" 91x17px
- <a> role=button "Hours & Locations Hours & Locations" aria-expanded=false aria-haspopup=true 162x45px
- <a> role=button "Help Help" aria-expanded=false aria-haspopup=true 72x45px
- <a> role=button "Log In / My GPL User Log In / My GPL." aria-expanded=false aria-haspopup=true 150x45px
- <a> "Guelph Public Library" 271x19px
- <select> "Search the" 120x34px
- <select> "by" 112x34px
- <input> "Enter search term" aria-haspopup=listbox 363x34px
- <button> "Search" 46x35px
- <a> "Advanced Search" 96x17px
- <button> "Browse the library" aria-expanded=false aria-haspopup=menu 186x50px
- <button> "Programs and events" aria-expanded=false aria-haspopup=menu 234x50px
- <a> "Digital library" 134x50px
- <button> "Services" aria-expanded=false aria-haspopup=menu 107x50px
- <a> "Get a library card" 164x50px
- <main> "1 message from the library The accessible lift for the Main\u2026" tabindex=-1 focusable=no 1280x3634px
- <div> "The accessible lift for the Main Library Program Room is ou\u2026" tabindex=-1 focusable=no 974x24px
- <a> "Learn more" 87x22px
- <button> "Read more" aria-expanded=false 122x40px
- <button> "Close message 1 of 1" 48x40px
- <a> "Holiday programs at the Library" 875x22px
- <a> "Write a Letter to Santa" 182x22px
- <a> "Write a Letter to Santa" 182x22px
- <a> "Bouncing Babies: First Keepsake Craft" 176x44px
- <a> "Main Library" 70x17px
- <a> "Shake, Rattle and Read" 184x22px
- <a> "Scottsdale Branch" 101x17px
- <a> "View more events" 148x22px
- <a> "" tabindex=-1 focusable=no 278x139px
- <a> "SERVICE" 46x17px
- <a> "Access Tech Help" 169x27px
- <a> "" tabindex=-1 focusable=no 278x139px
- <a> "SERVICE" 46x17px
- <a> "Printing and copying" 206x27px
- <a> "" tabindex=-1 focusable=no 278x139px
- <a> "Technology resources" 216x27px
- <a> "" tabindex=-1 focusable=no 278x139px
- <a> "SERVICE" 46x17px
- <a> "Makerspace" 121x27px
- <input> "Email Address" 336x40px
- <button> "Sign Up" 92x40px
- <button> role=tab "Transgender Trailblazers" tabindex=0 297x53px
- <button> role=tab "Bollywood Bangers" tabindex=-1 focusable=no 240x53px
- <button> role=tab "Fall Fiction" tabindex=-1 focusable=no 158x53px
- <button> role=tab "Women's Works" tabindex=-1 focusable=no 210x53px
- <button> role=tab "Toilet Tales" tabindex=-1 focusable=no 163x53px
- <a> "" tabindex=-1 focusable=no 253x127px
- <a> "STAFF LIST" 61x17px
- <a> "Long Live the Picture Book" 210x55px
- <a> "" tabindex=-1 focusable=no 253x127px
- <a> "STAFF LIST" 61x17px
- <a> "Read It Before You Watch It" 185x55px
- <a> "" tabindex=-1 focusable=no 253x127px
- <a> "STAFF LIST" 61x17px
- <a> "Historical Junior Fiction" 235x27px
- <a> "" tabindex=-1 focusable=no 253x127px
- <a> "STAFF LIST" 61x17px
- <a> "Book-strology: Scorpio season" 223x55px
- <a> "iOS app , opens a new window" 145x48px
- <a> "Android app , opens a new window" 145x48px
- <button> role=tab "Fiction" tabindex=0 118x53px
- <button> role=tab "Non-Fiction" tabindex=-1 focusable=no 166x53px
- <button> role=tab "Movies" tabindex=-1 focusable=no 120x53px
- <button> role=tab "Television" tabindex=-1 focusable=no 150x53px
- <button> role=tab "Video games" tabindex=-1 focusable=no 176x53px
- <button> role=tab "eBooks" tabindex=0 122x53px
- <button> role=tab "eAudiobooks" tabindex=-1 focusable=no 180x53px
- <div> "Miss Wolcott's Ghost, eBook, by Penny, Louise Miss Wolcott'\u2026" tabindex=-1 focusable=no 187x245px
- <a> "Miss Wolcott's Ghost, eBook, by Penny, Louise Miss Wolcott'\u2026" 153x234px
- <div> "The Things We Never Say, eBook, by Strout, Elizabeth The Th\u2026" tabindex=-1 focusable=no 187x245px
- <a> "The Things We Never Say, eBook, by Strout, Elizabeth The Th\u2026" 153x227px
- <div> "The End of Everything, eBook, by Harrison, M. John The End \u2026" tabindex=-1 focusable=no 187x245px
- <a> "The End of Everything, eBook, by Harrison, M. John The End \u2026" 153x227px
- <div> "Chain Reaction, eBook, by Child, Lee Chain Reaction by Chil\u2026" tabindex=-1 focusable=no 187x245px
- <a> "Chain Reaction, eBook, by Child, Lee Chain Reaction by Chil\u2026" 153x234px
- <div> "Switzy, eBook, by Cline, Emma Switzy by Cline, Emma" tabindex=-1 focusable=no 187x245px
- <a> "Switzy, eBook, by Cline, Emma Switzy by Cline, Emma" 153x232px
- <div> "Black Bag, eBook, by Kennard, Luke Black Bag by Kennard, Lu\u2026" tabindex=-1 focusable=no 187x245px
- <a> "Black Bag, eBook, by Kennard, Luke Black Bag by Kennard, Lu\u2026" 153x230px
- <div> "The Palm House, eBook, by Riley, Gwendoline The Palm House \u2026" tabindex=-1 focusable=no 187x245px
- <div> "The Palm House, eBook, by Riley, Gwendoline The Palm House \u2026" tabindex=-1 focusable=no 153x245px
- <a> "The Palm House, eBook, by Riley, Gwendoline The Palm House \u2026" tabindex=-1 focusable=no 153x227px
- [visually-hidden] <div> "All Them Dogs, eBook, by White, Djamel All Them Dogs by Whi\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "All Them Dogs, eBook, by White, Djamel All Them Dogs by Whi\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "All Them Dogs, eBook, by White, Djamel All Them Dogs by Whi\u2026" tabindex=-1 focusable=no 153x232px
- [visually-hidden] <div> "Helen of Nowhere, eBook, by Goodman, Makenna Helen of Nowhe\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "Helen of Nowhere, eBook, by Goodman, Makenna Helen of Nowhe\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "Helen of Nowhere, eBook, by Goodman, Makenna Helen of Nowhe\u2026" tabindex=-1 focusable=no 153x230px
- [visually-hidden] <div> "Men in the Off Hours, eBook, by Carson, Anne Men in the Off\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "Men in the Off Hours, eBook, by Carson, Anne Men in the Off\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "Men in the Off Hours, eBook, by Carson, Anne Men in the Off\u2026" tabindex=-1 focusable=no 153x239px
- [visually-hidden] <div> "East of Eden, eBook, by Steinbeck, John East of Eden by Ste\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "East of Eden, eBook, by Steinbeck, John East of Eden by Ste\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "East of Eden, eBook, by Steinbeck, John East of Eden by Ste\u2026" tabindex=-1 focusable=no 153x230px
- [visually-hidden] <div> "All in, eBook, by Baldacci, David All in by Baldacci, David" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "All in, eBook, by Baldacci, David All in by Baldacci, David" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "All in, eBook, by Baldacci, David All in by Baldacci, David" tabindex=-1 focusable=no 153x232px
- [visually-hidden] <div> "Ms. Pennypickle's Remarkable Road Race, eBook, by Grabenste\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "Ms. Pennypickle's Remarkable Road Race, eBook, by Grabenste\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "Ms. Pennypickle's Remarkable Road Race, eBook, by Grabenste\u2026" tabindex=-1 focusable=no 153x232px
- [visually-hidden] <div> "The Hollow, eBook, by Connelly, Michael The Hollow by Conne\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "The Hollow, eBook, by Connelly, Michael The Hollow by Conne\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "The Hollow, eBook, by Connelly, Michael The Hollow by Conne\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <div> "Maisy's Chinese New Year, eBook, by Cousins, Lucy Maisy's C\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "Maisy's Chinese New Year, eBook, by Cousins, Lucy Maisy's C\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "Maisy's Chinese New Year, eBook, by Cousins, Lucy Maisy's C\u2026" tabindex=-1 focusable=no 153x127px
- [visually-hidden] <div> "The Secrets We Hide, eBook, by Slaughter, Karin The Secrets\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "The Secrets We Hide, eBook, by Slaughter, Karin The Secrets\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "The Secrets We Hide, eBook, by Slaughter, Karin The Secrets\u2026" tabindex=-1 focusable=no 153x230px
- [visually-hidden] <div> "The Web of War, eBook, by Hale, Nathan The Web of War by Ha\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "The Web of War, eBook, by Hale, Nathan The Web of War by Ha\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "The Web of War, eBook, by Hale, Nathan The Web of War by Ha\u2026" tabindex=-1 focusable=no 153x207px
- [visually-hidden] <div> "Fight or Flight, eBook, by Kinney, Jeff Fight or Flight by \u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "Fight or Flight, eBook, by Kinney, Jeff Fight or Flight by \u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "Fight or Flight, eBook, by Kinney, Jeff Fight or Flight by \u2026" tabindex=-1 focusable=no 153x225px
- [visually-hidden] <div> "The Thoroughbreds, eBook, by Hilderbrand, Elin The Thorough\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "The Thoroughbreds, eBook, by Hilderbrand, Elin The Thorough\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "The Thoroughbreds, eBook, by Hilderbrand, Elin The Thorough\u2026" tabindex=-1 focusable=no 153x237px
- [visually-hidden] <div> "The Great Cake Caper, eBook, by Woodgate, Harry The Great C\u2026" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "The Great Cake Caper, eBook, by Woodgate, Harry The Great C\u2026" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "The Great Cake Caper, eBook, by Woodgate, Harry The Great C\u2026" tabindex=-1 focusable=no 153x228px
- [visually-hidden] <div> "View All" tabindex=-1 focusable=no 187x245px
- [visually-hidden] <div> "View All" tabindex=-1 focusable=no 153x245px
- [visually-hidden] <a> "View All" tabindex=-1 focusable=no 151x235px
- <button> "Reveal \"Newly added | eBooks\" items 7-12" 46x96px
- <button> "Reveal \"Newly added | eBooks\" items 1-6" 24x30px
- <button> "Reveal \"Newly added | eBooks\" items 7-12" 24x30px
- <button> "Reveal \"Newly added | eBooks\" items 13-18" 24x30px
- <button> "Reveal \"Newly added | eBooks\" items 19-21" 24x30px
- <a> "Find out more" 143x40px
- <a> "Guelph Public Library on Facebook" 34x34px
- <a> "Guelph Public Library on Instagram" 34x34px
- <a> "Guelph Public Library on Youtube" 34x34px
- <a> "About us" 63x20px
- <a> "Accessibility" 84x20px
- <a> "Get a Library card" 125x20px
- <a> "Library Board" 95x20px
- <a> "Policies" 52x20px
- <a> "Truth and reconciliation" 167x20px
- <a> "Central Library Public Art" 175x20px
- <a> "New Central Library" 139x20px
- <a> "Newsroom" 77x20px
- <a> "Career opportunities" 146x20px
- <a> "Donate" 51x20px
- <a> "Friends of the Guelph Public Library" 198x39px
- <a> "Volunteer" 69x20px
- <a> "Contact us" 74x20px
- <a> "Hours and locations" 140x20px
- <a> "Ask a Librarian" 104x20px
- <a> "Attend a program" 124x20px
- <a> "Newsletter sign up" 131x20px
- <a> "Share your story" 115x20px
- <a> "519-824-6220" 102x22px
- <a> "Contact Us" 211x37px
- <a> "Terms of Use , opens a new window" 92x20px
... 3 more elements not shown
(148 more are hidden with display:none/visibility:hidden, e.g. closed menus or mobile-only copies)

### Accessibility tree (Playwright ARIA snapshot)
```yaml
- link "Skip to main navigation":
  - /url: "#header_main_nav"
- link "Skip to search":
  - /url: "#desktop_search_form"
- link "Skip to content":
  - /url: "#content-start"
- banner:
  - combobox "Language Translate Widget":
    - option "Select Language" [selected]
    - option "Amharic"
    - option "Arabic"
    - option "Chinese (Simplified)"
    - option "Czech"
    - option "Dutch"
    - option "Filipino"
    - option "French (Canada)"
    - option "German"
    - option "Gujarati"
    - option "Hindi"
    - option "Hungarian"
    - option "Italian"
    - option "Japanese"
    - option "Korean"
    - option "Nepali"
    - option "Persian"
    - option "Polish"
    - option "Portuguese (Brazil)"
    - option "Punjabi (Gurmukhi)"
    - option "Russian"
    - option "Serbian"
    - option "Somali"
    - option "Spanish"
    - option "Swahili"
    - option "Tamil"
    - option "Tigrinya"
    - option "Turkish"
    - option "Ukrainian"
    - option "Urdu"
    - option "Vietnamese"
  - text: Powered by
  - link "Google TranslateTranslate":
    - /url: https://translate.google.com
    - img "Google Translate"
    - text: Translate
  - button "Hours & Locations"
  - button "Help"
  - button "User Log In / My GPL."
  - link "Guelph Public Library":
    - /url: https://www.guelphpl.ca
    - img "Guelph Public Library"
  - search:
    - text: Search the
    - combobox "Search the":
      - option "Catalogue" [selected]
      - option "Website"
      - option "FAQs"
      - option "Events"
    - text: by
    - combobox "by":
      - option "Keyword" [selected]
      - option "Title"
      - option "Author"
      - option "Subject"
      - option "Series"
      - option "Tag"
      - option "List"
      - option "User"
      - option "Broadened Keyword"
    - searchbox "Enter search term"
    - button "Search"
    - link "Advanced Search":
      - /url: https://guelphpl.bibliocommons.com/search
  - navigation:
    - list:
      - listitem:
        - button "Browse the library"
      - listitem:
        - button "Programs and events"
      - listitem:
        - link "Digital library":
          - /url: https://www.guelphpl.ca/digital-library
      - listitem:
        - button "Services"
      - listitem:
        - link "Get a library card":
          - /url: https://www.guelphpl.ca/library-cards
- main:
  - text: 1 message from the library
  - list:
    - listitem:
      - text: The accessible lift for the Main Library Program Room is out of service. We're adjusting some of our program locations to make them accessible for everyone.
      - link "Learn more":
        - /url: https://www.guelphpl.ca/news/some-main-library-programs-shift-to-alternative-spaces-while-program-room-lift-is-out-of-service/
      - text: .
      - button "Read more"
      - button "Close message 1 of 1"
  - heading "Guelph Public Library Homepage" [level=1]
  - article:
    - heading "Homepage banner" [level=2]
    - link "Holiday programs at the Library":
      - /url: https://guelphpl.bibliocommons.com/v2/events?_gl=1*1fb7ksk*_ga*MTg5NDc1NTU1LjE3NzMzNDQ3MDI.*_ga_G99DMMNG39*czE3OTUxMTUyNzQkbzc0MCRnMSR0MTc5NTExNTU1NSRqNDkkbDAkaDA.*_ga_XHWY82JB72*czE3OTUxMTUyNzQkbzc1MCRnMSR0MTc5NTExNTU1NSRqNDkkbDAkaDA.&programs=6aea0feb377296003a50afb1
      - heading "Holiday programs at the Library" [level=3]
    - heading "Upcoming events" [level=2]
    - list:
      - listitem:
        - heading "Write a Letter to Santa" [level=3]:
          - link "Write a Letter to Santa":
            - /url: https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2bd55bc3
        - text: Dec 7 | All day All Library Locations
      - listitem:
        - heading "Write a Letter to Santa" [level=3]:
          - link "Write a Letter to Santa":
            - /url: https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2bd55bc4
        - text: Dec 8 | All day All Library Locations
      - listitem:
        - 'heading "Bouncing Babies: First Keepsake Craft" [level=3]':
          - 'link "Bouncing Babies: First Keepsake Craft"':
            - /url: https://guelphpl.bibliocommons.com/events/6adcfc9929c3d60033322fed
        - text: Dec 8th | 10:00am - 11:00am
        - link "Main Library":
          - /url: https://www.guelphpl.ca/locations/3
      - listitem:
        - heading "Shake, Rattle and Read" [level=3]:
          - link "Shake, Rattle and Read":
            - /url: https://guelphpl.bibliocommons.com/events/6a58e8d0f4e5db3d00c21e01
        - text: Dec 8th | 10:00am - 10:30am
        - link "Scottsdale Branch":
          - /url: https://www.guelphpl.ca/locations/6
    - link "View more events":
      - /url: https://guelphpl.bibliocommons.com/v2/events
    - heading "Spotlight" [level=2]
    - link "Service":
      - /url: https://www.guelphpl.ca/explore/?post-type=service
    - heading "Access Tech Help" [level=3]:
      - link "Access Tech Help":
        - /url: https://www.guelphpl.ca/tech-help/
    - text: Our Tech Help service pairs you with a staff member who will provide free, one-on-one tech help.
    - link "Service":
      - /url: https://www.guelphpl.ca/explore/?post-type=service
    - heading "Printing and copying" [level=3]:
      - link "Printing and copying":
        - /url: https://www.guelphpl.ca/printing-scanning-and-copying/
    - text: All Guelph Public Library branches offer scanning, printing, and copying services in black and white, and colour.
    - heading "Technology resources" [level=3]:
      - link "Technology resources":
        - /url: https://www.guelphpl.ca/technology-resources/
    - text: Our technology resources support equitable access to information, devices, and digital skill learning opportunities.
    - link "Service":
      - /url: https://www.guelphpl.ca/explore/?post-type=service
    - heading "Makerspace" [level=3]:
      - link "Makerspace":
        - /url: https://www.guelphpl.ca/makerspace/
    - text: Guelph Public Library's Makerspace is where users go to discover, experiment and create in a hands-on learning environment.
    - heading "New Email Sign Up" [level=2]
    - text: Sign up to get the latest updates on what's happening at Guelph Public Library! Email Address
    - textbox "Email Address":
      - /placeholder: Your Email Address
    - button "Sign Up"
    - heading "Curated for you" [level=2]
    - tablist:
      - tab "Transgender Trailblazers" [selected]
      - tab "Bollywood Bangers"
      - tab "Fall Fiction"
      - tab "Women's Works"
      - tab "Toilet Tales"
    - tabpanel "Transgender Trailblazers"
    - heading "Staff picks" [level=2]
    - link "Staff List":
      - /url: https://www.guelphpl.ca/explore/?post-type=staff-list
    - heading "Long Live the Picture Book" [level=3]:
      - link "Long Live the Picture Book":
        - /url: https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139629667
    - text: Happy Picture Book Month! A time to celebrate the stories and illustrations that have captured our imaginations for generations.
    - link "Staff List":
      - /url: https://www.guelphpl.ca/explore/?post-type=staff-list
    - heading "Read It Before You Watch It" [level=3]:
      - link "Read It Before You Watch It":
        - /url: https://guelphpl.bibliocommons.com/v2/list/display/2822736187/3124088307
    - text: Discover the stories everyone is talking about. These young adult books have made the leap from page to screen, or soon will.
    - link "Staff List":
      - /url: https://www.guelphpl.ca/explore/?post-type=staff-list
    - heading "Historical Junior Fiction" [level=3]:
      - link "Historical Junior Fiction":
        - /url: https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139654557
    - text: Discover new worlds, learn about the past, and better understand the people around them.
    - link "Staff List":
      - /url: https://www.guelphpl.ca/explore/?post-type=staff-list
    - 'heading "Book-strology: Scorpio season" [level=3]':
      - 'link "Book-strology: Scorpio season"':
        - /url: https://guelphpl.bibliocommons.com/v2/list/display/2855380647/3139695657
    - text: These books celebrate Scorpio energy with simmering chemistry, hidden truths, and complicated relationships.
    - heading "The library at your fingertips..." [level=2]
    - paragraph: Search the catalogue, manage your account, find events, get directions to your nearest branch, and more using GPL's free library app, available now!
    - heading "Guelph Public Library app links" [level=2]
    - list:
      - listitem:
        - link "iOS app , opens a new window":
          - /url: https://apps.apple.com/ca/app/guelph-public-library/id6751371229
      - listitem:
        - link "Android app , opens a new window":
          - /url: https://play.google.com/store/apps/details?id=com.bibliocommons.guelphpl&hl=en
    - heading "Newly added" [level=2]
    - tablist:
      - tab "Fiction" [selected]
      - tab "Non-Fiction"
      - tab "Movies"
      - tab "Television"
      - tab "Video games"
    - tabpanel "Fiction"
    - heading "New to CloudLibrary" [level=2]
    - heading "Newly added" [level=2]
    - tablist:
      - tab "eBooks" [selected]
      - tab "eAudiobooks"
    - tabpanel "eBooks":
      - button "Reveal item 1" [disabled]
      - link "Miss Wolcott's Ghost, eBook, by Penny, Louise":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185140
      - link "The Things We Never Say, eBook, by Strout, Elizabeth":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185124
      - link "The End of Everything, eBook, by Harrison, M. John":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185144
      - link "Chain Reaction, eBook, by Child, Lee":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185137
      - link "Switzy, eBook, by Cline, Emma":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185135
      - link "Black Bag, eBook, by Kennard, Luke":
        - /url: https://guelphpl.bibliocommons.com/v2/record/S239C1185121
      - button "Reveal \"Newly added | eBooks\" items 7-12"
      - button "Reveal \"Newly added | eBooks\" items 1-6"
      - button "Reveal \"Newly added | eBooks\" items 7-12"
      - button "Reveal \"Newly added | eBooks\" items 13-18"
      - button "Reveal \"Newly added | eBooks\" items 19-21"
    - heading "Territorial acknowledgement" [level=2]
    - text: Guelph Public Library is situated on land that is part of Dish With One Spoon territory and the traditional territory of the Mississaugas of the Credit First Nation. Today, Guelph is home to many First Nations, Métis, and Inuit peoples.
    - link "Find out more":
      - /url: https://www.guelphpl.ca/truth-and-reconciliation/
- contentinfo:
  - heading "Footer Menu" [level=2]
  - list:
    - listitem:
      - link "Guelph Public Library on Facebook":
        - /url: https://www.facebook.com/GuelphLibrary/
    - listitem:
      - link "Guelph Public Library on Instagram":
        - /url: https://www.instagram.com/guelphpubliclibrary/?hl=en
    - listitem:
      - link "Guelph Public Library on Youtube":
        - /url: https://www.youtube.com/user/GuelphPublicLibrary
  - heading "Your Library" [level=3]
  - list:
    - listitem:
      - link "About us":
        - /url: https://www.guelphpl.ca/about-us/
    - listitem:
      - link "Accessibility":
        - /url: https://www.guelphpl.ca/accessibility/
    - listitem:
      - link "Get a Library card":
        - /url: https://www.guelphpl.ca/librarycard/
    - listitem:
      - link "Library Board":
        - /url: https://www.guelphpl.ca/library-board/
    - listitem:
      - link "Policies":
        - /url: https://www.guelphpl.ca/policies/
    - listitem:
      - link "Truth and reconciliation":
        - /url: https://www.guelphpl.ca/truth-and-reconciliation/
    - listitem:
      - link "Central Library Public Art":
        - /url: https://www.guelphpl.ca/central-library-public-art/
  - heading "Stay informed" [level=3]
  - list:
    - listitem:
      - link "New Central Library":
        - /url: https://www.guelphpl.ca/newcentrallibrary/
    - listitem:
      - link "Newsroom":
        - /url: https://www.guelphpl.ca/newsroom/
  - heading "Get involved" [level=3]
  - list:
    - listitem:
      - link "Career opportunities":
        - /url: https://www.guelphpl.ca/careers/
    - listitem:
      - link "Donate":
        - /url: https://www.guelphpl.ca/donate/
    - listitem:
      - link "Friends of the Guelph Public Library":
        - /url: https://fgpl.ca/
    - listitem:
      - link "Volunteer":
        - /url: https://www.guelphpl.ca/volunteer/
  - heading "Connect" [level=3]
  - list:
    - listitem:
      - link "Contact us":
        - /url: https://www.guelphpl.ca/contact/
    - listitem:
      - link "Hours and locations":
        - /url: https://guelphpl.bibliocommons.com/v2/locations
    - listitem:
      - link "Ask a Librarian":
        - /url: https://chat.mosio.com/par/chat/new_chat/GuelphPublicLibrary
    - listitem:
      - link "Attend a program":
        - /url: https://guelphpl.bibliocommons.com/v2/events
    - listitem:
      - link "Newsletter sign up":
        - /url: https://www.guelphpl.ca/preferences-for-customization
    - listitem:
      - link "Share your story":
        - /url: https://www.guelphpl.ca/shareyourstory/
  - heading "Contact the Library" [level=3]
  - text: Guelph Public Library 100 Norfolk St Guelph ON N1H 4J6
  - link "519-824-6220":
    - /url: tel:5198246220
  - link "Contact Us":
    - /url: https://www.guelphpl.ca/contact-us/
  - link "Terms of Use , opens a new window":
    - /url: http://guelphpl.bibliocommons.com/info/terms
  - link "Privacy Statement , opens a new window":
    - /url: http://guelphpl.bibliocommons.com/info/privacy
  - link "Accessibility Statement , opens a new window":
    - /url: https://guelphpl.bibliocommons.com/info/accessibility/
  - text: © 2026 Guelph Public Library
  - paragraph: Powered by BiblioCommons.
  - paragraph: "BiblioWeb: app06 Version 4.39.1 Last updated 2026/12/02 08:49"
- button "Open chat"
- img
```

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
None for this section's rules.

#### Passed (does not prove the check passes)
aria-allowed-attr, aria-allowed-role, aria-command-name, aria-conditional-attr, aria-deprecated-role, aria-hidden-body, aria-hidden-focus, aria-prohibited-attr, aria-required-attr, aria-required-children, aria-required-parent, aria-roles, aria-valid-attr-value, aria-valid-attr, button-name, bypass, link-name, nested-interactive, scrollable-region-focusable, skip-link, tabindex, target-size

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image tab_01: focus on "Skip to main navigation":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_01.jpg]
Image tab_02: focus on "Skip to search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_02.jpg]
Image tab_03: focus on "Skip to content":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_03.jpg]
Image tab_04: focus on "Language Translate Widget":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_04.jpg]
Image tab_05: focus on "Translate":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_05.jpg]
Image tab_06: focus on "Hours & Locations Hours & Locations":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_06.jpg]
Image tab_07: focus on "Help Help":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_07.jpg]
Image tab_08: focus on "Log In / My GPL User Log In / My GPL.":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_08.jpg]
Image tab_09: focus on "Guelph Public Library":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_09.jpg]
Image tab_10: focus on "Catalogue Website FAQs Events":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_10.jpg]
Image tab_11: focus on "Keyword Title Author Subject Series Tag List User\u2026":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_11.jpg]
Image tab_12: focus on "Enter search term":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_12.jpg]
Image tab_13: focus on "Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_13.jpg]
Image tab_14: focus on "Advanced Search":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_14.jpg]
Image tab_15: focus on "Browse the library":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_15.jpg]
Image tab_16: focus on "Programs and events":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_16.jpg]
Image tab_17: focus on "Digital library":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_17.jpg]
Image tab_18: focus on "Services":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_18.jpg]
Image tab_19: focus on "Get a library card":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_19.jpg]
Image tab_20: focus on "Learn more":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_20.jpg]
Image tab_21: focus on "Read more":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_21.jpg]
Image tab_22: focus on "Close message 1 of 1":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_22.jpg]
Image tab_23: focus on "Holiday programs at the Library":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_23.jpg]
Image tab_24: focus on "Write a Letter to Santa":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_24.jpg]
Image tab_25: focus on "Write a Letter to Santa":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_25.jpg]
Image tab_26: focus on "Bouncing Babies: First Keepsake Craft":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_26.jpg]
Image tab_27: focus on "Main Library":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_27.jpg]
Image tab_28: focus on "Shake, Rattle and Read":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_28.jpg]
Image tab_29: focus on "Scottsdale Branch":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_29.jpg]
Image tab_30: focus on "View more events":
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\tab_30.jpg]
Now return the completed checklist between <checklist> and </checklist>.