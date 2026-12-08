# Accessibility Checklist: Use it

Page URL: https://www.guelphpl.ca/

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
- **Evidence:** All 30 logged Tab stops land in a logical order on native links, buttons, selects and the search input, including the header menu triggers ("Hours & Locations", "Help", "Log In / My GPL" as role=button with aria-expanded) and the main nav menu buttons ("Browse the library", "Programs and events", "Services"); no clickable elements without keyboard focus were found. The only tabindex=-1 items are duplicate image links next to focusable title links, inactive tabs in roving-tabindex tablists, and off-screen carousel items.
- **Fix:** None

### U3: Is a visible focus indicator shown on every focused element?

- Impact: High (weight 3)
- WCAG: 2.4.7 (Level AA) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard users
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
- **Evidence:** 29 of 30 focus screenshots show a clear dark outline (skip links, header buttons, selects, nav buttons, alert buttons, event links). The search input (stop 12) sets `outline: none` but replaces it with a blue border and glow, which is faint but still visible. One failure: stop 23, the homepage banner link "Holiday programs at the Library" (875x22px, `outline auto 1px`), shows no visible outline in its focus screenshot. The ring is hidden at the bottom of the banner image. Only the first 30 of about 92 focusable elements were logged.
- **Fix:** Give the banner link a high-contrast focus style that is not clipped, e.g. `.banner a:focus-visible { outline: 3px solid #000; outline-offset: 2px; box-shadow: 0 0 0 5px #fff; }`, and remove `overflow: hidden` from its container or apply the outline to the whole banner card.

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
- **Evidence:** Tab stops 1 to 3 are visible-on-focus skip links ("Skip to main navigation", "Skip to search", "Skip to content" -> #content-start, target exists), and the page has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks; axe `bypass` and `skip-link` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U3 (Partial, High): Add a visible, unclipped focus outline to the homepage banner link "Holiday programs at the Library".

