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
- **Evidence:** All visible fields have a programmatic name (axe `label` and `select-name` pass): the "Search the" and "by" selects have visible labels, and the Google Translate select has aria-label="Language Translate Widget" with visible "Select Language" text. 1 visible field has no visible label. The newsletter email input (`input#js-email-input-m-98psvyc3uanw.c-banner__input`, form #4 "New Email Sign Up") has only a visually-hidden `<label>` "Email Address" and placeholder="Your Email Address". On screen, the placeholder is the only label and it disappears once the user types. The input is `required`, but nothing visible says so. The catalogue search box (`input[type=search]`, aria-label="Enter search term") also has no visible label, but the visible "Search the Catalogue by Keyword" text and the search button give enough context, so it is acceptable.
- **Fix:** Make the email field's existing `<label>` "Email Address" visible (remove the visually-hidden class) or add a persistent visible label above `input.c-banner__input`, and mark it as required in the visible label text (e.g. "Email address (required)").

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
- **Evidence:** Most of the 197 links have descriptive text (navigation, event titles, book titles, footer links). The collected link data reports 8 image-only card links with an empty accessible name (text="" name=""): 4 in the Spotlight section (e.g. `a[href="https://www.guelphpl.ca/tech-help/"]`, `/printing-scanning-and-copying/`, `/technology-resources/`, `/makerspace/`) and 4 in Staff picks (e.g. `a[href=".../v2/list/display/2855384487/3139629667"]`). axe `link-name` passed, so these links may be hidden from assistive technology. Each one duplicates the title link next to it. The alert-bar link "Learn more" (→ /news/some-main-library-programs-shift-to-alternative-sp…) is vague on its own. The repeated "SERVICE" (3 instances) and "STAFF LIST" (4 instances) category links do not say where they go. The "Hours & Locations Hours & Locations" and "Help Help" links have names that repeat themselves. These are isolated problems, not widespread.
- **Fix:** Give each Spotlight/Staff picks image link `aria-hidden="true" tabindex="-1"`, or combine it with its title link (or give it alt text matching the title, e.g. alt="Access Tech Help"). Change the alert link to "Learn more about Main Library program location changes". Change the category links to e.g. "All services" / "All staff lists" or add `aria-label="Browse all services"`.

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
- **Evidence:** `<title>Guelph Public Library</title>` names the site, which suits its homepage; axe `document-title` passes.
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

1. D1 (Partial, High): Add a persistent visible "Email address (required)" label to the newsletter sign-up input `input.c-banner__input`, instead of relying on the placeholder.
2. D3 (Partial, Medium): Name or hide the 8 empty image links in Spotlight and Staff picks, make the alert-bar "Learn more" link descriptive, and make the "SERVICE"/"STAFF LIST" category link text clear.

