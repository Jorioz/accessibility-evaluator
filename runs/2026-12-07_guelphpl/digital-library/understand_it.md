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
- **Evidence:** All visible fields are labelled: header selects use `<label>` "Search the" and "by", the catalogue search `<input type=search>` has aria-label="Enter search term" next to visible "Search the Catalogue by Keyword" text and a "Search" submit button, and the translate `<select>` has aria-label="Language Translate Widget" with visible "Select Language"; axe `label` and `select-name` pass, and the empty submit of form #2 just runs a search with no error needed.
- **Fix:** None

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
- **Evidence:** Most of the 165 links have clear text, but a few fail: 2 "Learn more" links go to different places (https://www.guelphpl.ca/news/some-main-library-programs-shift-to-alternative-sp… and https://www.guelphpl.ca/librarycard/) with no aria-label; 1 image-only link to https://www.guelphpl.ca/tech-help/ has an empty accessible name (text="" name=""); and the "SERVICE" link (→ /explore/?post-type=service) is vague out of context.
- **Fix:** Give each "Learn more" a distinct name (e.g. aria-label="Learn more about program location changes" and aria-label="Learn more about getting a library card"); add alt="Tech Help" to the image in the /tech-help/ link (or aria-hidden="true" tabindex="-1" if it duplicates "Access Tech Help"); rename "SERVICE" to "Browse all services".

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
- **Evidence:** `<title>` is "Digital library | Guelph Public Library", which matches the h1 and names the site.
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
- **Evidence:** `<html lang="en-CA">` is present and valid; axe html-has-lang and html-lang-valid pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. D3 (Partial, Medium): give the 2 "Learn more" links distinct aria-labels, add alt text to the empty image link to /tech-help/, and rename the vague "SERVICE" link.

