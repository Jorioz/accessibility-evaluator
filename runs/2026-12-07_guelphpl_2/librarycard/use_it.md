# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/librarycard/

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
- **Evidence:** All 30 logged Tab stops reached their controls in a logical order and no clickable element without focus was found ("Clickable-looking elements that cannot get keyboard focus: None found"). However, 4 custom controls are not native buttons: 3 header links with `role="button"` and `aria-expanded`/`aria-haspopup` ("Hours & Locations" `href="#"`, "Help" `href="#"`, "Log In / My GPL" `href="javascript:void(0);"`) and `<div role="button" tabindex="0">` "Open chat". A link gets only Enter from the browser and a div gets neither, and nothing in the evidence shows these open with Space or that their pop-ups close with Esc. The main-nav menu toggles ("Browse the library", "Programs and events", "Services") are native `<button>`s. Only 30 of about 69 focusable elements were logged, so "Open chat" was not seen receiving focus.
- **Fix:** Replace the `<a role="button">` header toggles (Hours & Locations, Help, Log In / My GPL) and `div[role="button"]` "Open chat" with native `<button type="button">` elements, or add keydown handlers so Enter and Space open them and Esc closes the opened overlay and returns focus to the toggle.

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
- **Evidence:** All 30 logged stops show a visible focus change in the screenshots (dark/white outline rings on links, buttons and selects; the search input at stop 12 swaps outline for a blue border and box-shadow), and no `outline: none` rules were found in readable stylesheets; the remaining ~39 focusable elements were not logged.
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
- **Evidence:** Tab stops 1-3 are visible-on-focus skip links ("Skip to main navigation", "Skip to search", "Skip to content" -> `#content-start`, target exists), and the page has `<main>`, `<nav>`, `<header>` and `<footer>` landmarks; axe `bypass` and `skip-link` passed.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (Partial, High): Make the `<a role="button">` header toggles (Hours & Locations, Help, Log In / My GPL) and `div[role="button"]` "Open chat" native `<button>` elements, or script Enter/Space to open and Esc to close them.

