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
- **Evidence:** Tabbed the whole page (68 stops): everything reachable, no traps. The 3 header dropdowns open on Enter but not Space. Chat launcher works with both. Esc doesn't close the mega menu.
- **Fix:** Replace the 3 header `<a href="#"/javascript:void(0) role="button">` dropdown triggers with `<button type="button" aria-expanded>` (or add a keydown handler that toggles on Space and calls preventDefault). Recommended: close open nav menus on Esc and return focus to the trigger.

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
- **Evidence:** Every stop shows a visible outline. Search box uses a blue border and glow instead.
- **Fix:** None. Optional: thicken the 1px outline on footer/content links to 2px for clarity.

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
- **Fix:** None. Optional: add `aria-label`s to distinguish the 4 `<nav>` landmarks.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (High, Partial): make the 3 header dropdown triggers (Hours & Locations, Help, Log In / My GPL) real `<button>`s so they open with Space as well as Enter; also close menus on Esc.
