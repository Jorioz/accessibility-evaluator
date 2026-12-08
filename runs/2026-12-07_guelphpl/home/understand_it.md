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
- **Evidence:** axe `label`/`select-name` pass and every visible field has an accessible name, and the header "Search the [Catalogue] by [Keyword]" selects have visible `<label>`s. But 2 of the 5 visible fields have no visible label. (1) The "New Email Sign Up" input (`#js-email-input-m-98psvyc3uanw`, form #4) has a visually-hidden "Email Address" label, so its only visible label is placeholder="Your Email Address", which disappears when the user types. After an empty submit it gets aria-invalid=true and is described by "Please enter a valid email address", but the form_4 screenshot shows no visible error text next to the field, only a darker border. (2) The catalogue search input (`input[type=search]`, form #2) has only aria-label="Enter search term" and an icon-only magnifier button, with no visible label or "Search" button text. The Google Translate select (aria-label="Language Translate Widget") has the visible "Select Language" option text, so it passes.
- **Fix:** Make the "Email Address" label for `#js-email-input-m-98psvyc3uanw` visible (remove the visually-hidden class) and show the "Please enter a valid email address" message as visible text next to the field. Give the catalogue search input a visible label (e.g. `<label for>` "Search term") or add visible "Search" text to the submit button.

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
- **Evidence:** Most of the 197 links have clear text (nav items, event titles, footer links, eBook records). But 8 image-only card links have an empty accessible name: 4 Spotlight images (/tech-help/, /printing-scanning-and-copying/, /technology-resources/, /makerspace/) and 4 Staff picks images (bibliocommons list/display/2855384487/3139629667, 2822736187/3124088307, 2855384487/3139654557, 2855380647/3139695657). Each one repeats an adjacent titled link. There is also vague link text: "Learn more" in the alert banner (→ /news/some-main-library-programs-shift-…), "Find out more" (→ /truth-and-reconciliation/), and 7 repeated category links "SERVICE" / "STAFF LIST" that don't say where they go. Some names are duplicated or odd ("Hours & Locations Hours & Locations", "Log In / My GPL User Log In / My GPL.").
- **Fix:** On the 8 Spotlight and Staff picks image links, either give the `<img>` alt text matching the card title or merge each image and title into a single link (or add aria-hidden="true" tabindex="-1" to the duplicate image link). Change "Learn more" to "Learn more about Main Library program location changes" and "Find out more" to "Find out more about truth and reconciliation", or add an aria-label to each.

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
- **Evidence:** `<title>` is "Guelph Public Library", which names the site and is a suitable title for its homepage. axe `document-title` passes.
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
- **Evidence:** `<html lang="en-CA">` is present and valid. axe `html-has-lang` and `html-lang-valid` pass.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. D1 (Partial, High): Make the "Email Address" label on the newsletter sign-up input visible, show its "Please enter a valid email address" error as visible text, and give the catalogue search input a visible label or visible "Search" button text.
2. D3 (Partial, Medium): Give the 8 empty-name Spotlight and Staff picks image links an accessible name (or merge them with their title links), and make "Learn more" and "Find out more" say where they go.

