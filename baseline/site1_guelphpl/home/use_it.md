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
- **Evidence:** Tabbed the whole page (113 stops): everything reachable in order, no traps. The 3 header dropdowns ("Hours & Locations", "Help", "Log In / My GPL") open on Enter but Space scrolls the page. Esc doesn't close menus once focus is inside. Chat launcher didn't open in testing.
- **Fix:** Replace the 3 header `<a role="button">` triggers with `<button type="button" aria-expanded>` (or add a Space keydown handler that calls preventDefault). Close the dropdowns and the mega menu on Esc from anywhere inside them and return focus to the trigger. Check in a real browser that `#mosio_widget_tab` opens on Enter and Space.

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
- **Evidence:** Every stop shows a visible focus indicator (browser focus ring; blue glow on the search box).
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
- **Evidence:** Three skip links appear on focus and work. Header, nav, main and footer landmarks present.
- **Fix:** None (optional: add `tabindex="-1"` to `#header_main_nav` so focus moves there, and label the `<nav>` elements).

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (High, Partial): make the 3 header dropdown triggers respond to Space (use `<button>`), close dropdowns and the mega menu on Esc, and check the Mosio chat tab with the keyboard in a real browser.
