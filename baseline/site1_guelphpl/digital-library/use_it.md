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
- **Evidence:** Tabbed the whole page (75 stops): everything reachable, no traps. "Hours & Locations", "Help" and "Log In / My GPL" are links acting as buttons; Enter opens them but Space scrolls the page. Esc doesn't close open menus.
- **Fix:** Change the 3 header triggers to `<button type="button" aria-expanded>` (or handle Space with preventDefault). Make Esc close dropdowns and mega menus and return focus to their trigger.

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
- **Evidence:** Every stop shows a focus indicator. Mostly the thin browser outline, faint but visible on the green category cards. Search box uses a blue glow instead.
- **Fix:** None (optional: use a stronger custom `:focus-visible` outline, 2px+, instead of relying on thin browser defaults on dark header backgrounds).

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
- **Evidence:** Three skip links are the first Tab stops and appear on focus. `<main>` and `<nav>` landmarks present.
- **Fix:** None (optional: put "Skip to content" first).

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (High, Partial): turn the `<a href="#">` / `javascript:void(0)` header dropdown triggers ("Hours & Locations", "Help", "Log In / My GPL") into real buttons that respond to Space, and make Esc close menus and return focus to the trigger.
(U3 and U6 passed.)
