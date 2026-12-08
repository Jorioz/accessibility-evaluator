# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/digital-library/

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
- **Evidence:** All 30 logged Tab stops reach the expected controls in order (skip links, translate select, header menus, search form, main nav buttons, alert buttons, resource cards). No clickable elements lack keyboard focus. Dropdown menus are native `<button aria-expanded>` elements, and the "Open chat" `div[role=button]` has tabindex=0.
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
- **Evidence:** All 30 focus screenshots show a visible outline (auto 1-5px dark ring, plus background or underline changes on resource cards and skip links). The search input (stop 12) sets `outline: none` but replaces it with a blue border and a box-shadow. No readable CSS removes the outline without a replacement.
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
- **Evidence:** Tab stops 1-3 are visible-on-focus skip links, including "Skip to content" (href=#content-start, target exists). The page also has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks, and axe passes `bypass` and `skip-link`.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. None
