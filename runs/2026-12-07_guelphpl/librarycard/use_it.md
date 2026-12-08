# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/librarycard/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### U1: Can every link, button and control be reached and operated with the keyboard alone?

- Impact: High (weight 3)
- WCAG: 2.1.1 (Level A) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard, switch and screen reader users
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
- **Evidence:** All 30 logged Tab stops land in logical order on native links, selects, the search input and `<button>` menu toggles ("Browse the library", "Programs and events", "Services", "Read more", "Close message 1 of 1"); utility-bar toggles are `<a role="button">` that receive focus; the "Open chat" `<div role="button">` has tabindex=0; no clickable elements without keyboard focus were found and axe reports no tabindex/nested-interactive/scrollable-region violations.
- **Fix:** None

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
- **Evidence:** All 30 focus screenshots (tab_01 to tab_30) show a visible dark/white outline ring around the focused element; the search input (stop 12) removes the outline but shows a blue border/box-shadow change, which is faint but visible; no outline:none rules found in readable stylesheets.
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
- **Evidence:** Tab stop 3 is a visible-on-focus "Skip to content" link (href=#content-start, target exists), after "Skip to main navigation" and "Skip to search"; the page also has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks, and axe passes bypass and skip-link.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. None

