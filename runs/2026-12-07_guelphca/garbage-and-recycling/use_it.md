# Accessibility Checklist: Use it

Page URL: https://guelph.ca/living/environment/garbage-and-recycling/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### U1: Can every link, button and control be reached and operated with the keyboard alone?

- Impact: High (weight 3)
- WCAG: 2.1.1 (Level A) | AODA baseline: Yes
- Test method: Manual
- Who it affects: Keyboard, switch and screen reader users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [x] Fail
  - [ ] N/A
- **Score:** 0
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** The 4 view switches in the waste collection widget, `<a href="#">` "Calendar", "Wizard", "Waste Facility" and "Need help?", all have `tabindex="-1"` (focusable=no). The Tab log goes straight from "Share" (stop 16) to the address combobox (stop 17) and skips all four. None of them has tabindex 0 and they have no tab roles, so there is no roving-tabindex/arrow-key pattern. Keyboard users cannot open the Wizard, Waste Facility or Need help views, which blocks those tasks. Also unconfirmed: the widget's `<a role="button" href="#">` "Search" (stop 18) needs Space activation added by script; the `div.gt_switcher` "English" (cursor:pointer) is not focusable; the "Living", "Business" and "City Government" nav items have dropdown chevrons, but nothing shows their hidden submenus open from the keyboard; and nothing shows the language and "Share" `aria-haspopup` buttons close with Esc. Native header links, the search form and the content links are all reached in order.
- **Fix:** Remove `tabindex="-1"` from the Calendar/Wizard/Waste Facility/Need help links, or give them `role="tab"` inside a `role="tablist"` with roving `tabindex="0"` on the active tab and arrow-key handling. Change `<a role="button" href="#">Search</a>` to a native `<button type="button">`. Make the nav submenus open on keyboard focus/Enter with a toggle button using `aria-expanded`, and close the language/Share pop-ups on Esc.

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
- **Evidence:** The CSS rule `a:active, a:focus, img:active, img:focus {outline: none !important; border-style: none !important}` removes the focus ring from links, and most links get nothing in its place. In the Tab log, 17 of 30 stops show only `outline-offset` changed with `outline none`: stop 2 (logo "City of Guelph"), 10 ("English"), 11-13 (breadcrumbs), 14 ("Guelph page of the Circular Materials website."), 19-21 ("Privacy", "Terms of Service", "Cookie Policy"), 22 ("List of Materials"), 23 ("ReCollect"), 24-26 (Latest Updates links), and 28-29 (Google Play and App Store badges). The screenshots of these stops look the same as the unfocused page. Stop 27 ("More Garbage and Recycling News") loses its border on focus, so it looks less focused, not more. Stop 30 only changes border colour on a dark blue tile, which is barely visible. Visible indicators appear only on the search fields and buttons (stops 3, 4, 17, 18), the main nav glow (stops 5-9), the language/Share underline (stops 15-16) and the skip link (stop 1). The remaining ~42 links (sidebar, body links, footer) use the same `a:focus` rule, so the failure covers most of the page.
- **Fix:** Replace `a:focus {outline: none !important}` with a visible style, e.g. `a:focus-visible, button:focus-visible {outline: 3px solid #005fcc !important; outline-offset: 2px;}`. Make sure the ring contrasts at least 3:1 against both the blue header and dark tiles, and stop removing the border on `.more-news` links on focus.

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
- **Evidence:** The first Tab stop is a visible-on-focus "Skip to content" link to `#wp--skip-link--target`, and the target exists. The page also has `<header>`, `<nav>`, `<main>` and `<footer>` landmarks, and axe passes `bypass` and `skip-link`.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. U1 (Fail, High): Remove `tabindex="-1"` from the waste widget's Calendar/Wizard/Waste Facility/Need help links (or build them as a proper ARIA tablist with roving tabindex) so keyboard users can reach every view, and replace `<a role="button" href="#">Search</a>` with a native `<button>`.
2. U3 (Fail, High): Remove `outline: none !important` from the `a:focus, img:focus` rule and add a visible `:focus-visible` outline (at least 3:1 contrast) for all links, including breadcrumbs, body links, app badges, sidebar and footer links.

