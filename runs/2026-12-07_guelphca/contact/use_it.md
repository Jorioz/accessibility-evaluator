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
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1.5
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [x] Low
- **Evidence:** All visible content links, the search field and the Search `<button>` are native and appear in the Tab order (stops 1-30 follow HTML order). Two problems remain. (1) The main-nav dropdowns "Living", "Business" and "City Government" (shown with a chevron) have hidden submenus (e.g. "Arts and Culture", "Guelph Museums", "Market Square" marked [hidden]). Tab goes straight from "Living" (stop 5) to "Business" (stop 6), with no separate toggle button, so the submenu links seem to open only on hover and cannot be reached by keyboard. (2) The language switcher is a custom control: `<a href="#">` "English" (stop 10) inside `<div class="gt_switcher notranslate">`, which has cursor:pointer but cannot take focus. Nothing in the evidence shows it opens with Enter/Space or closes with Esc. The log covers only 30 of about 119 focusable elements.
- **Fix:** Add a `<button aria-expanded="false" aria-controls="...">` toggle next to each of the "Living", "Business" and "City Government" nav links that opens the submenu on Enter/Space and closes it on Esc. Rebuild the GTranslate "English" switcher as a native `<button aria-expanded>` (or a `<select>`) that works with Enter, Space and Esc.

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
- **Evidence:** The CSS rule `a:active, a:focus, img:active, img:focus {outline: none !important; border-style: none !important}` removes the focus outline from every link. Only the skip link (stop 1), the search input and button (stops 3-4) and the top nav links (stops 5-9, light-blue `box-shadow` glow) show focus. 22 of 30 logged stops show no visible change: "City of Guelph" logo (stop 2), "English" (stop 10), "Home" (stop 11), "Report a Problem" (stop 13, border-color changes but nothing is visible), and every content link in stops 12 and 14-30 (e.g. "info@guelph.ca", "mail slot at the front of City Hall", "ServiceGuelph", "recreation@guelph.ca", "Guelph Transit"). For these the log shows only `outline-offset` changed with `outline none`, and the screenshots match the unfocused state. Since the rule applies to all `<a>`, the rest of the page's roughly 90 content and footer links are affected too.
- **Fix:** Remove `outline: none !important` from the `a:focus, img:focus` rule and add a visible style such as `a:focus-visible { outline: 3px solid #1a5490; outline-offset: 2px; }` (use a light colour, e.g. `#fff`, on the dark nav bar and the blue header).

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
- **Evidence:** The first Tab stop is a visible "Skip to content" link (href=#wp--skip-link--target, target exists, shown in tab_01). The page also has `<header>`, `<nav>`, `<main>`, `<aside>` and `<footer>` landmarks. axe `bypass` and `skip-link` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U3: Remove `outline: none !important` from `a:focus, img:focus` and add a visible `:focus-visible` outline for all links, including the logo, "English", "Home", "Report a Problem" and every content link.
2. U1: Make the "Living", "Business" and "City Government" submenus reachable with toggle buttons that work with Enter, Space and Esc, and rebuild the "English" language switcher as a native button or select.
