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
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1.5
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** All 30 logged Tab stops reach their controls in a logical order and no clickable element without focus was found. Most controls are native (`<button>` for "Browse the library", "Programs and events", "Services", "Read more", "Close message 1 of 1", "Search"; `<select>`s; `<a href>` links). However, 3 utility-bar menu toggles are custom links: `<a role="button" href="#" aria-expanded="false" aria-haspopup="true">` "Hours & Locations", `<a role="button" href="#">` "Help" and `<a role="button" href="javascript:void(0);">` "Log In / My GPL" (stops 6-8). As links they get Enter from the browser, but nothing in the evidence shows they open with Space or that their overlays close with Esc. The three `role="tab"` tablists ("Curated for you", "Newly added", "New to CloudLibrary") use roving tabindex (only the selected tab is focusable), so arrow-key switching is required but could not be confirmed. The log covers only 30 of about 92 focusable elements.
- **Fix:** Change the "Hours & Locations", "Help" and "Log In / My GPL" toggles from `<a role="button" href="#">` to native `<button type="button" aria-expanded="false">` (or add a keydown handler that opens them on Space and closes the overlay on Esc, returning focus to the toggle), and make sure the `role="tablist"` widgets switch tabs with Left/Right arrow keys.

### U3: Is a visible focus indicator shown on every focused element?

- Impact: High (weight 3)
- WCAG: 2.4.7 (Level AA) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 3
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** All 30 logged stops change style on focus and the crops show a clear dark outline (skip links, nav buttons, event links, "View more events"); the search input (stop 12) uses `outline: none` but replaces it with a blue border and box-shadow that is visible in tab_12; no `outline: none` rules were found in readable stylesheets (log covers 30 of about 92 stops).
- **Fix:** None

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
- **Evidence:** The first three Tab stops are visible-on-focus skip links ("Skip to main navigation", "Skip to search", "Skip to content" -> `#content-start`, target exists), and the page has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks; axe `bypass` and `skip-link` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (Partial, High): Make the "Hours & Locations", "Help" and "Log In / My GPL" `<a role="button">` toggles native `<button>` elements (or script Space to open and Esc to close), and confirm arrow-key support in the `role="tablist"` widgets.

