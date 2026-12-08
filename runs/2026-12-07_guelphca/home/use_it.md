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
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1.5
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Almost all controls are native `<a href>` links, the search `<input>` and a native `<button>` "Search", and the first 30 Tab stops reach them in logical order (skip link, logo, search, main nav, quick links, news). Two custom controls cannot be confirmed as operable: (1) the language switcher is an `<a href="#">` "English" (stop 10) wrapped in `<div class="gt_switcher notranslate">` with cursor:pointer and no tabindex; nothing shows that Enter/Space opens its language list or that Esc closes it. (2) The main-nav items "Living", "Business" and "City Government" show dropdown chevrons and have hidden submenus (e.g. "Arts and Culture", "Guelph Museums", "Market Square" are [hidden]); Tab goes straight from "Living" (stop 5) to "Business" (stop 6) without opening them, so it cannot be confirmed that the submenus open from the keyboard rather than on hover only (the CSS includes `.ubermenu-accessible .ubermenu-target`). Parent pages are reachable as links, so a workaround exists. Only 30 of about 58 visible focusable elements were logged.
- **Fix:** Make the main-nav dropdown toggles (Living, Business, City Government) open their submenus with Enter and Space and close with Esc, exposing `aria-expanded`; replace the GTranslate `<a href="#">` "English" switcher with a native `<button aria-expanded>` or `<select>` so the language list opens with Enter/Space and closes with Esc.

### U3: Is a visible focus indicator shown on every focused element?

- Impact: High (weight 3)
- WCAG: 2.4.7 (Level AA) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [x] Fail
  - [ ] N/A
- **Score:** 0
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** The rule `a:active, a:focus, img:active, img:focus {outline: none !important; border-style: none !important}` removes the focus outline from all links. In the Tab log 22 of 30 stops change only `outline-offset` with `outline none` and no box-shadow: stop 2 "City of Guelph" logo, stop 10 "English", stops 11-26 (all 16 quick links such as "Book a Facility", "Parking", "Water Bill") and stops 27-30 (news links such as "Guelph Transit launches digital signage"); their screenshots (tab_02, tab_10-tab_30) look identical to the unfocused state. Only the skip link, search input, search button and the 5 main-nav links (faint `box-shadow rgb(44,196,255) 0 0 5px` glow) show an indicator. Keyboard users cannot see where focus is across most of the page.
- **Fix:** Replace `a:focus {outline: none !important}` with a visible style, e.g. `a:focus-visible, button:focus-visible {outline: 3px solid #005fcc; outline-offset: 2px;}` so the logo, language switcher, quick-link tiles, news and footer links all show a clear focus ring.

### U6: Is there a skip link or landmarks to bypass repeated navigation?

- Impact: Medium (weight 2)
- WCAG: 2.4.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Keyboard, screen reader users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 2
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** First Tab stop is "Skip to content" (href=#wp--skip-link--target, target exists), visible on focus (tab_01), and the page has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks; axe `bypass` and `skip-link` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U3: Remove `outline: none !important` from `a:focus` and add a visible `:focus-visible` outline for all links (logo, "English", quick-link tiles, news and footer links).
2. U1: Make the Living/Business/City Government dropdowns and the "English" language switcher open with Enter and Space and close with Esc (native `<button aria-expanded>` toggles).
