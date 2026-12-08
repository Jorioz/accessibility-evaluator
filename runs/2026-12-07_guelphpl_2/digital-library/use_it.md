# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/digital-library/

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
- **Evidence:** All 30 logged Tab stops land on visible controls in a logical order, and no clickable `<div>`/`<span>` without focus was found. Native `<button>` elements are used for the main menu ("Browse the library", "Programs and events", "Services"), the alert ("Read more", "Close message 1 of 1") and the 5 FAQ accordions. However 4 custom controls are not native buttons: the 3 header pop-up toggles `<a role="button" href="#" aria-haspopup="true" aria-expanded="false">` "Hours & Locations" and "Help", and `<a role="button" href="javascript:void(0);">` "Log In / My GPL" (Tab stops 6-8), plus `<div role="button" tabindex="0">` "Open chat" (outside the logged stops). As links, the 3 anchors get only Enter from the browser, and the div gets neither Enter nor Space. Nothing in the evidence shows that Space opens them or that Esc closes their overlays. The log covers only 30 of about 74 focusable elements.
- **Fix:** Replace the 3 header `<a role="button">` toggles (Hours & Locations, Help, Log In / My GPL) and `div[role=button]` "Open chat" with native `<button type="button">` elements, or add keydown handlers so Enter and Space open them, and close the opened overlays with Esc, returning focus to the toggle.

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
- **Evidence:** All 30 focus screenshots show a visible dark outline (outline auto 1-5px), and the resource tiles also darken. The search input (stop 12) uses `outline: none` but replaces it with a blue border and box-shadow. No outline-removal CSS was found in readable stylesheets, but only 30 of about 74 stops were logged.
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
- **Evidence:** The first 3 Tab stops are visible-on-focus skip links ("Skip to main navigation", "Skip to search", "Skip to content" href=#content-start), and all of their targets exist. The page also has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks, and axe passes `bypass` and `skip-link`.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (Partial, High): Make the header toggles "Hours & Locations", "Help" and "Log In / My GPL" (`a[role=button]`) and the "Open chat" `div[role=button]` native `<button>` elements, or script Enter and Space to open them and Esc to close their overlays.

