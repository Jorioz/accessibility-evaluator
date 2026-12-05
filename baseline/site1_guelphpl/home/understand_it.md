# Accessibility Checklist: Understand it

Page URL: https://www.guelphpl.ca/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### D1: Do all form fields have visible labels or instructions tied to the input?

- Impact: High (weight 3)
- WCAG: 3.3.2 / 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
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
- **Evidence:** Most fields have visible labels. Newsletter email field (l.1240) has a hidden label, so the placeholder is the only visible cue and it disappears on typing.
- **Fix:** Make the label on `label[for=js-email-input-m-98psvyc3uanw]` visible (remove `a11y-visually-hidden`), and add `type="email"` and `autocomplete="email"`. Optional: give the search submit button visible "Search" text.

### D3: Is each link's purpose clear from its text (no bare "click here" or "read more")?

- Impact: Medium (weight 2)
- WCAG: 2.4.4 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
- **Result** (tick one):
  - [ ] Pass
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** Most links are descriptive. Weak: "Find out more" in the territorial acknowledgement banner (l.1757), separated from its heading, and repeated "View All" links that go to different searches.
- **Fix:** Change the banner button to `Find out more about truth and reconciliation`, or add an `aria-label`. Give each carousel "View All" link an `aria-label`, e.g. `View all New eBooks`.

### D6: Does each page have a unique, descriptive `<title>`?

- Impact: Low (weight 1)
- WCAG: 2.4.2 (Level A) | AODA baseline: Yes
- Test method: Auto
- Who it affects: Screen reader users, all users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1
- **Confidence** (tick one):
  - [ ] High
  - [x] Medium
  - [ ] Low
- **Evidence:** "Guelph Public Library" (l.3). Fine for a homepage.
- **Fix:** None (optional: `Home | Guelph Public Library`).

### D7: Is the page language set with a `lang` attribute on `<html>`?

- Impact: Low (weight 1)
- WCAG: 3.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto
- Who it affects: Screen reader users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** `<html lang="en-CA">` (l.1).
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. D1 (High, Partial): make the newsletter email label visible and add `type="email"`/`autocomplete="email"`.
2. D3 (Medium, Partial): make "Find out more" (territorial acknowledgement banner) and the carousel "View All" links specific.
