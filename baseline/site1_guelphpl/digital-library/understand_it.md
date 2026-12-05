# Accessibility Checklist: Understand it

Page URL: https://www.guelphpl.ca/digital-library/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### D1: Do all form fields have visible labels or instructions tied to the input?

- Impact: High (weight 3)
- WCAG: 3.3.2 / 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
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
- **Evidence:** Only header forms on this page. Search selects and the locations/FAQ inputs have visible labels. The main search box uses `aria-label` but sits in the visible "Search the … for" sentence, which is enough.
- **Fix:** None (optional: give the `q` search inputs a visible label via `aria-labelledby`; change the orphan `<label>Preferred Locations</label>` to a heading or `<span>`).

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
- **Evidence:** Most links are descriptive. Weak: bare "Learn more" in the library card banner (l.1128), separated from its heading, and a generic "SERVICE" link (l.1185).
- **Fix:** Change l.1128 link text to `Learn more about getting a library card` (or add `aria-label`), give the l.787 system-message link a descriptive name (e.g. `Learn more about program location changes`), and give the l.1185 "Service" link a clearer name, e.g. `aria-label="Browse all services"`.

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
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** "Digital library | Guelph Public Library" (l.3).
- **Fix:** None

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

1. D3 (Medium, Partial): rename the banner "Learn more" (l.1128) to `Learn more about getting a library card`, and give the "SERVICE" card-type link (l.1185) a descriptive name.
