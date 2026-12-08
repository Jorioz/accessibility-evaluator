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
- **Evidence:** All visible fields are labelled: the header search selects use `<label>` "Search the" and "by", the search input has aria-label="Enter search term" next to the visible "Search the Catalogue by Keyword" text and a submit button named "Search", and the Google Translate `<select>` has aria-label="Language Translate Widget" and shows "Select Language". axe `label` and `select-name` pass. The unlabelled Google Translate inputs in form #4 are hidden.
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
- **Evidence:** Most of the 165 links are descriptive, but 3 are not. Two links both named "Learn more" go to different places (https://www.guelphpl.ca/news/some-main-library-programs-shift-to-alternative-sp… in the alert banner, and https://www.guelphpl.ca/librarycard/ in the "Get a Library card" banner). Neither has an aria-label that tells them apart. One image-only link to https://www.guelphpl.ca/tech-help/ has an empty accessible name (text="", name="").
- **Fix:** Add aria-label="Learn more about program location changes at Main Library" to the alert-banner "Learn more" link and aria-label="Learn more about getting a library card" to the library-card banner link. On the image-only Tech Help link, give the `<img>` alt="Tech Help", or remove the duplicate image link from the tab order with aria-hidden="true" tabindex="-1" because "Access Tech Help" already links to the same URL.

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
- **Evidence:** `<title>` "Digital library | Guelph Public Library" names the page and the site, and it matches the h1 "Digital library".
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
- **Evidence:** `<html lang="en-CA">` is present and valid; axe `html-has-lang` and `html-lang-valid` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. D3 (Partial, Medium): Give the two "Learn more" links unique accessible names (e.g. aria-label="Learn more about getting a library card"), and give the image-only Tech Help link alt="Tech Help" or hide it from assistive technology.

