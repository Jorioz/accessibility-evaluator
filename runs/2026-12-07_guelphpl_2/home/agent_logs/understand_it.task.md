# SYSTEM PROMPT

# Accessibility Review: Shared Context

You are one of three accessibility review agents. Each agent reviews **one section** of the checklist for the same web page:

| Agent | Section | POUR principle | Checks |
|---|---|---|---|
| See it | Can users perceive the content? | Perceivable | S1–S3 |
| Use it | Can users operate the page? | Operable, Robust | U1, U3, U6 |
| Understand it | Can users understand the content and forms? | Understandable | D1, D3, D6, D7 |

You will be given:

1. This file (`context_shared.md`): the rules every agent follows.
2. Your **section context** file: your inputs and tips for judging your checks.
3. Your own copy of your **section checklist**, which you must fill in and return.
4. The page data listed in your section context (HTML, accessibility tree, screenshots, axe-core findings).

Review only your own section. The other agents handle the rest, and code combines the three checklists and calculates the scores.

**There is no human review step.** Your checklist is final: it is scored as-is and compared against a human-made baseline for the same page. Always commit to a Result using your best judgment, even when the evidence is incomplete, and use **Confidence** to show how sure you are. Never ask for, defer to or recommend a human check in any field (Evidence, Fix or Section priorities).

## Background

- **Standard:** WCAG 2.2 Level A and AA (a selected subset of 10 checks).
- **Legal baseline:** Ontario's AODA requires WCAG 2.0 Level AA. Checks marked `AODA baseline: No` come from WCAG 2.1 or 2.2. Score them like any other check, and when one fails, say in the evidence that it goes beyond the AODA requirement.

## Scoring rules

### Result
| Result | Points | Use when |
|---|---|---|
| Pass | 1 | Every instance on the page meets the check |
| Partial | 0.5 | Most instances meet it, a few isolated failures |
| Fail | 0 | Widespread failure, or any failure that blocks a task |
| N/A | not scored | The page has nothing the check applies to (e.g. no video) |

### Impact weight
| Impact | Weight | Meaning |
|---|---|---|
| High | 3 | Blocks access for a user group (can't read, reach or complete a task) |
| Medium | 2 | Makes the page hard or slow to use, but a workaround exists |
| Low | 1 | Annoyance or best practice; little effect on completing tasks |

**Score field:** points × weight (e.g. Partial on a High check = 1.5). For N/A, write `N/A`. Section and overall totals are calculated by code, not by you.

## Test methods

Each check lists a test method that tells you how far to trust your own judgment:

- **Auto:** decide from the HTML, accessibility tree or axe-core findings alone. Confidence should usually be High.
- **Auto + Manual:** detect it from the code or axe-core, then use judgment to confirm (e.g. alt text exists, but is it meaningful?).
- **Manual:** normally needs interaction or visual testing (keyboard, zoom, screen reader). Use the screenshots and code to make your best judgment and tick **Confidence: Low** unless the evidence is clear-cut.

## Using axe-core findings

- axe-core results are given to you as evidence. Treat an axe **violation** as strong evidence of failure, but confirm it applies and judge how widespread it is (Partial or Fail).
- axe **passing** a rule does not prove the check passes. axe cannot judge meaning (e.g. whether alt text is accurate). Look for yourself.
- Items axe lists as **incomplete / needs review** are yours to judge.

## Rules

1. In your checklist copy, tick exactly one box (change `[ ]` to `[x]`) in each **Result** and **Confidence** list, and replace every `TODO`. Leave unticked boxes as `[ ]`.
2. Do not change check text, IDs, impact, WCAG references, test methods or the Markdown structure. Code parses this file.
3. Judge only what is in the data you were given. Never invent elements or behaviour.
4. For every **Partial** or **Fail**, quote the specific element, selector or text as evidence, and say how many instances fail if you can count them.
5. For a **Pass**, give one short line of evidence (e.g. "All 6 `<img>` elements have descriptive alt text").
6. Use **N/A** only when the page truly has nothing the check applies to, and say why.
7. Each **Fix** should be short and specific enough that a developer could apply it directly (e.g. `Add alt="Team photo at 2025 retreat" to img.hero`). For Pass and N/A, write `None`.
8. Do not mark the same problem down in two checks unless it truly fails both. Your section context lists the overlaps to watch for.
9. In **Section priorities**, list fixes in this order: High-impact Fails, then other Fails, then Partials, highest weight first.


---

# Section Context: Understand it (D1, D3, D6, D7)

Your question: **can users understand the content and complete forms?** This covers form labels, errors, link text, unexpected changes, login, titles, language and headings.

## Your inputs

- The page's `<html lang>`, `<title>`, and all headings (`<h1>`–`<h6>`) in order.
- HTML of all forms: inputs, labels, placeholders, `aria-describedby`, `aria-invalid`, error messages, and any CAPTCHA.
- A list of every link with its text, accessible name and destination URL.
- A **form-submit test** from Playwright: a screenshot and HTML after submitting each form empty, plus whether the page changed when a `<select>` or radio option was changed.
- axe-core findings for: `label`, `label-title-only`, `form-field-multiple-labels`, `autocomplete-valid`, `link-name`, `html-has-lang`, `html-lang-valid`, `document-title`, `empty-heading`.

## Tips for your checks

- **D1 Form labels:** Each input needs a visible label linked by `<label for>`, wrapping, or `aria-labelledby`. Placeholder text alone is a Fail. Search boxes with a visible button labelled "Search" and an `aria-label` can Pass.
- **D3 Link purpose:** Fail repeated vague link text ("click here", "read more", "learn more") that points to different places, unless an `aria-label` makes each one clear. Bare URLs as link text count as Partial.
- **D6 Page title:** Fail if `<title>` is missing, generic ("Home", "Untitled", "Document") or doesn't say what the page is.
- **D7 Page language:** Pass if `<html lang>` is present and valid (e.g. `en`, `en-CA`, `fr`). Fail if missing or invalid.

## Overlaps to watch for

- Whether headings are **coded** as headings belongs to S3 (See it). D1–D7 do not judge heading wording.
- D3 covers links with **no name at all** as well as links whose name is **unclear**.


# USER MESSAGE

Review this page for your section only.

Page URL: https://www.guelphpl.ca/
Collected 2026-12-07T23:27:32 with Playwright (Chromium, 1280x900 window) and axe-core 4.14.1.
Elements marked [hidden] are not rendered (display:none or visibility:hidden, e.g. closed menus or the mobile copy of a menu); [visually-hidden] means present for screen readers but not visible on screen.

## Your checklist

Fill in this checklist and return the **complete** file between <checklist> and </checklist> tags. Page URL is already filled in. Keep every line that is not a TODO or a tick box exactly as it is.

<checklist>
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
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

### D3: Is each link's purpose clear from its text (no bare "click here" or "read more")?

- Impact: Medium (weight 2)
- WCAG: 2.4.4 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader, cognitive users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

### D6: Does each page have a unique, descriptive `<title>`?

- Impact: Low (weight 1)
- WCAG: 2.4.2 (Level A) | AODA baseline: Yes
- Test method: Auto
- Who it affects: Screen reader users, all users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

### D7: Is the page language set with a `lang` attribute on `<html>`?

- Impact: Low (weight 1)
- WCAG: 3.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto
- Who it affects: Screen reader users
- **Result** (tick one):
  - [ ] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** TODO
- **Confidence** (tick one):
  - [ ] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** TODO
- **Fix:** TODO

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. TODO

</checklist>

## Page data

### Page basics
- `<html>` tag: `<html lang="en-CA">`
- lang attribute: "en-CA"
- `<title>`: "Guelph Public Library"

### Headings in order
- [hidden] h2: "Search"
- [hidden] h2: "Browse the library"
- [hidden] h3: "Discover"
- [hidden] h3: "Audience"
- [hidden] h3: "Featured collections"
- [hidden] h3: "Local history resources"
- [hidden] h3: "More"
- [hidden] h2: "Programs and events"
- [hidden] h3: "By Audience"
- [hidden] h3: "By Interest"
- [hidden] h3: "Featured Programs"
- [hidden] h2: "Services"
- [hidden] h2: "Programs and events DRAFT"
- [hidden] h3: "By Audience"
- [hidden] h3: "By Interest"
- [hidden] h3: "Featured Programs"
- [visually-hidden] h1: "Guelph Public Library Homepage"
- [visually-hidden] h2: "Homepage banner"
- [visually-hidden] h3: "Holiday programs at the Library"
- [hidden] h3: "Holiday programs at the Library"
- h2: "Upcoming events"
- h3: "Write a Letter to Santa"
- h3: "Write a Letter to Santa"
- h3: "Bouncing Babies: First Keepsake Craft"
- h3: "Shake, Rattle and Read"
- h2: "Spotlight"
- h3: "Access Tech Help"
- h3: "Printing and copying"
- h3: "Technology resources"
- h3: "Makerspace"
- h2: "New Email Sign Up"
- h2: "Curated for you"
- [visually-hidden] h2: "Staff picks"
- h3: "Long Live the Picture Book"
- h3: "Read It Before You Watch It"
- h3: "Historical Junior Fiction"
- h3: "Book-strology: Scorpio season"
- h2: "The library at your fingertips..."
- [visually-hidden] h2: "Guelph Public Library app links"
- h2: "Newly added"
- h2: "New to CloudLibrary"
- [visually-hidden] h2: "Newly added"
- h2: "Territorial acknowledgement"
- [visually-hidden] h2: "Footer Menu"
- h3: "Your Library"
- h3: "Stay informed"
- h3: "Get involved"
- h3: "Connect"
- [visually-hidden] h3: "Contact the Library"
- [hidden] h3: "Contact the Library"

### Forms (9)
- form #0 [hidden] method=get action=https://guelphpl.bibliocommons.com/locations; submit: "Search"
  - <input type=text> [hidden] | label(s): "Find by address or postal code" [hidden] | autocomplete="off"
- form #1 [hidden] method=get action=https://www.guelphpl.ca; submit: "Search"
  - <input type=text> [hidden] | label(s): "Search FAQs" [hidden] | autocomplete="off"
- form #2 method=get action=https://guelphpl.bibliocommons.com/search; submit: "Search"
  - <select> | label(s): "by"
  - <select> [hidden] | label(s): "for" [hidden]
  - <input type=search> | label(s): none | aria_label="Enter search term" | autocomplete="off"
- form #3 [hidden] method=get action=https://guelphpl.bibliocommons.com/search; submit: "Search"
  - <select> [hidden] | label(s): "by" [hidden]
  - <select> [hidden] | label(s): "for" [hidden]
  - <input type=search> [hidden] | label(s): none | aria_label="Enter search term" | autocomplete="off"
- form #4 method=post action=https://www.guelphpl.ca/preferences-for-customization; submit: "Sign Up"
  - <input type=text> | label(s): "Email Address" [visually-hidden] | placeholder="Your Email Address" | required
- form #5 [hidden] method=get action=; submit: none
  - <select> [hidden] | label(s): "Select a carousel" [hidden]
- form #6 [hidden] method=get action=; submit: none
  - <select> [hidden] | label(s): "Select a carousel" [hidden]
- form #7 [hidden] method=get action=; submit: none
  - <select> [hidden] | label(s): "Select a carousel" [hidden]
- form #8 [hidden] method=post action=//translate.googleapis.com/translate_voting?client=te; submit: none
  - <input type=text> [hidden] | label(s): none
  - <input type=text> [hidden] | label(s): none
  - <input type=text> [hidden] | label(s): none
  - <input type=text> [hidden] | label(s): none
  - <input type=text> [hidden] | label(s): none
- fields outside any <form>:
  - <select> | label(s): none | aria_label="Language Translate Widget"
  - <select> | label(s): "Search the"
  - <select> [hidden] | label(s): "Search the" [hidden]
- CAPTCHA: none found

### Form-submit test (each form submitted empty on a fresh page load)
- form #0: form is not visible
- form #1: form is not visible
- form #2 submitted with "Search": url changed=True → https://guelphpl.bibliocommons.com/v2/search?_gl=1*1m3z1u0*_ga*MTI1MzkzNzIxMy4x…; invalid fields=0; alerts=['0 messages from the library']
- form #3: form is not visible
- form #4 submitted with "Sign Up": url changed=False; invalid fields=1; alerts=['1 message from the library']
  - `<input id="js-email-input-m-98psvyc3uanw" class="o-input o-text--modest o-text--base c-banner__input js-banner__input" …` browser message=null aria-invalid=true describedby="Please enter a valid email address"

### Changing a <select> or radio button
- select #0: url changed=False, dialog opened=False `<select class="goog-te-combo" aria-label="Language Translate Widget"><option value="">Select Language</option><option v…`
- select #1: url changed=False, dialog opened=False `<select class="form-control header_search_select" data-js="header_search_target" data-test-id="header-other-search-opti…`
- select #2: url changed=False, dialog opened=False `<select class="form-control header_search_select" data-js="search_type" data-test-id="header-search-type-dropdown" id="…`

### Links (197 total)
#### Same link name going to different places
- "get a library card" → 2 different URLs: https://www.guelphpl.ca/library-cards, https://www.guelphpl.ca/librarycard/
- "write a letter to santa" → 2 different URLs: https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2…, https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2…
- "" → 8 different URLs: https://guelphpl.bibliocommons.com/v2/list/display/28227361…, https://guelphpl.bibliocommons.com/v2/list/display/28553806…, https://guelphpl.bibliocommons.com/v2/list/display/28553844…, https://guelphpl.bibliocommons.com/v2/list/display/28553844…
- "contact us" → 2 different URLs: https://www.guelphpl.ca/contact-us/, https://www.guelphpl.ca/contact/
#### Vague, empty or URL-like link names
- text="Learn more" name="Learn more" href=https://www.guelphpl.ca/news/some-main-library-programs-shift-to-alternative-sp…
- text="" name="" href=https://www.guelphpl.ca/tech-help/
- text="" name="" href=https://www.guelphpl.ca/printing-scanning-and-copying/
- text="" name="" href=https://www.guelphpl.ca/technology-resources/
- text="" name="" href=https://www.guelphpl.ca/makerspace/
- text="" name="" href=https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139629667
- text="" name="" href=https://guelphpl.bibliocommons.com/v2/list/display/2822736187/3124088307
- text="" name="" href=https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139654557
- text="" name="" href=https://guelphpl.bibliocommons.com/v2/list/display/2855380647/3139695657
- [visually-hidden] text="View All" name="View All" href=https://guelphpl.bibliocommons.com/v2/search?custom_edit=false&query=anywhere%3…
- text="Find out more" name="Find out more" href=https://www.guelphpl.ca/truth-and-reconciliation/
#### All links (text | accessible name if different | destination)
- [visually-hidden] "Skip to main navigation" | https://www.guelphpl.ca/#header_main_nav
- [hidden] "Skip to main navigation" | https://www.guelphpl.ca/#header_main_nav
- [visually-hidden] "Skip to search" | https://www.guelphpl.ca/#desktop_search_form
- [hidden] "Skip to search" | https://www.guelphpl.ca/#mobile_search_form
- [visually-hidden] "Skip to content" | https://www.guelphpl.ca/#content-start
- "Translate" | https://translate.google.com/ (new window)
- [hidden] "Hours & Location, opens an overlay" | https://guelphpl.bibliocommons.com/locations
- [hidden] "Help Help, opens an overlay" | https://www.guelphpl.ca/using-the-library
- "Hours & Locations Hours & Locations" | https://www.guelphpl.ca/#
- [hidden] "See all locations" | https://guelphpl.bibliocommons.com/locations
- "Help Help" | https://www.guelphpl.ca/#
- [hidden] "FAQs" | https://www.guelphpl.ca/faqs/
- [hidden] "Catalogue and Account help" | https://help.bibliocommons.com/hc/en-us
- [hidden] "Contact Us" | https://www.guelphpl.ca/contact/
- [hidden] "AdminAdmin settings" | https://www.guelphpl.ca/#
- "Log In / My GPL User Log In / My GPL." | javascript:void(0);
- [hidden] "Log In / Register" | https://guelphpl.bibliocommons.com/user/login?destination=https%3A%2F%2Fwww.guelphpl.ca%2F
- [hidden] "My Library Dashboard" | https://guelphpl.bibliocommons.com/dashboard/user_dashboard
- [hidden] "Checked Out" | https://guelphpl.bibliocommons.com/checkedout
- [hidden] "On Hold" | https://guelphpl.bibliocommons.com/holds
- [hidden] "Borrowing History" | https://guelphpl.bibliocommons.com/recentlyreturned
- [hidden] "Fees" | https://guelphpl.bibliocommons.com/fines
- [hidden] "ILL Requests" | https://guelphpl.bibliocommons.com/v2/interlibraryloans
- [hidden] "For Later Shelf" | https://guelphpl.bibliocommons.com/collection/show/my/library/for_later
- [hidden] "Completed Shelf" | https://guelphpl.bibliocommons.com/collection/show/my/library/completed
- [hidden] "In Progress Shelf" | https://guelphpl.bibliocommons.com/collection/show/my/library/in_progress
- [hidden] "Lists" | https://guelphpl.bibliocommons.com/lists/show/mine
- [hidden] "My Events" | http://guelphpl.bibliocommons.com/v2/events/account
- [hidden] "My Profile" | https://guelphpl.bibliocommons.com/user_profile/me
- [hidden] "My Settings" | https://guelphpl.bibliocommons.com/account
- "" | name "Guelph Public Library" | https://www.guelphpl.ca/ (image only)
- [hidden] "Main navigation" | https://www.guelphpl.ca/#
- [hidden] "Programs and events" | https://www.guelphpl.ca/#
- [hidden] "Open search form" | https://www.guelphpl.ca/#
- [hidden] "Saved Searches" | https://guelphpl.bibliocommons.com/user/saved_searches
- "Advanced Search" | https://guelphpl.bibliocommons.com/search
- [hidden] "Saved Searches" | https://guelphpl.bibliocommons.com/user/saved_searches
- [hidden] "Advanced Search" | https://guelphpl.bibliocommons.com/search
- [hidden] "Staff picks" | https://www.guelphpl.ca/explore/?post-type=staff-list
- [hidden] "New and on order" | https://guelphpl.bibliocommons.com/explore/recent_arrivals
- [hidden] "Award winners" | https://guelphpl.bibliocommons.com/explore/awards
- [hidden] "Bestsellers" | https://guelphpl.bibliocommons.com/explore/bestsellers
- [hidden] "Recent activity" | https://guelphpl.bibliocommons.com/
- [hidden] "Kids" | https://www.guelphpl.ca/kids-collections/
- [hidden] "Teens" | https://www.guelphpl.ca/teen-collections/
- [hidden] "Adults" | https://www.guelphpl.ca/adult-collections
- [hidden] "Accessible collections" | https://www.guelphpl.ca/accessible-collections
- [hidden] "Library of Things" | https://www.guelphpl.ca/library-of-things/
- [hidden] "Technology resources" | https://www.guelphpl.ca/technology-resources/
- [hidden] "World languages" | https://www.guelphpl.ca/world-languages
- [hidden] "Local history" | https://www.guelphpl.ca/local-history/
- [hidden] "Archives and historical records" | https://www.guelphpl.ca/archives/
- [hidden] "Genealogy" | https://www.guelphpl.ca/genealogy/
- [hidden] "Digital collection" | https://www.guelphpl.ca/resources/local-history-genealogy/
- [hidden] "Guelph Public Library timeline" | https://www.guelphpl.ca/wp-content/uploads/sites/172/2025/11/Guelph-Public-Library-Timeli…
- [hidden] "Can't find it? Request it!" | https://www.guelphpl.ca/suggest-request
- [hidden] "Book donations" | https://www.guelphpl.ca/books/
- [hidden] "All Events" | https://guelphpl.bibliocommons.com/v2/events
- [hidden] "Babies" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef1709aa99d0f2068e589
- [hidden] "Toddlers and Preschoolers" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef16637d208ba3271ed5e%2C68cef16…
- [hidden] "Kids" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef6f63fb368ea02927ba2%2C68dbe49…
- [hidden] "Teens" | https://guelphpl.bibliocommons.com/v2/events?audiences=6862e1bb7a3689c35d765a74%2C6862e19…
- [hidden] "Adults" | https://guelphpl.bibliocommons.com/v2/events?audiences=6862e19b075fe0824f0645ca
- [hidden] "Storytimes" | https://guelphpl.bibliocommons.com/v2/events?types=6862e19494bf1f3c4e5ea008
- [hidden] "Book clubs and writing" | https://guelphpl.bibliocommons.com/v2/events?types=68b1f5161fc2d01510122c56%2C68dbe4633e4…
- [hidden] "Language learning" | https://guelphpl.bibliocommons.com/v2/events?types=68cef273f00831102041bf60
- [hidden] "Arts and crafts" | https://guelphpl.bibliocommons.com/v2/events?types=6862e18e2895a0e257f4839f
- [hidden] "Games and hobbies" | https://guelphpl.bibliocommons.com/v2/events?types=68cef0543fb368ea02927aa2
- [hidden] "Local history and genealogy" | https://guelphpl.bibliocommons.com/v2/events?types=68dbe1464448c416641d00c9
- [hidden] "Author talks and lectures" | https://guelphpl.bibliocommons.com/v2/events?types=68dbe44f4448c416641d010a
- [hidden] "Farewell to Main" | https://guelphpl.bibliocommons.com/v2/events?programs=6a864e9b57c264087ad260e4
- [hidden] "Reading Buddies" | https://guelphpl.bibliocommons.com/v2/events?q=reading%20buddies
- [hidden] "Teen ETCH" | https://www.guelphpl.ca/teenetch/
- [hidden] "Comic Con" | https://www.guelphpl.ca/comic-con/
- [hidden] "Suggest a program" | https://www.guelphpl.ca/suggest-a-program/
- [hidden] "Program feedback survey" | https://www.guelphpl.ca/program-feedback-survey/
- "Digital library" | https://www.guelphpl.ca/digital-library
- [hidden] "1,000 Books Before Grade One" | https://www.guelphpl.ca/1000-books-before-grade-one/
- [hidden] "Book bundles" | https://www.guelphpl.ca/book-bundles/
- [hidden] "Book clubs" | https://www.guelphpl.ca/book-clubs/
- [hidden] "Born to Read" | https://www.guelphpl.ca/born-to-read/
- [hidden] "Community displays and exhibits" | https://www.guelphpl.ca/community-displays-exhibits/
- [hidden] "Digital support services" | https://www.guelphpl.ca/digital-support-services/
- [hidden] "Tech Help" | https://www.guelphpl.ca/tech-help/
- [hidden] "Makerspace" | https://www.guelphpl.ca/makerspace
- [hidden] "Mobile library services" | https://www.guelphpl.ca/mobile-library-services/
- [hidden] "Newcomer services" | https://www.guelphpl.ca/newcomers/
- [hidden] "Printing, scanning and copying" | https://www.guelphpl.ca/printing-scanning-and-copying/
- [hidden] "Space rentals" | https://www.guelphpl.ca/spacerentals/
- [hidden] "Tours and class visits" | https://www.guelphpl.ca/tours-and-class-visits/
- "Get a library card" | https://www.guelphpl.ca/library-cards
- [hidden] "All Events" | https://guelphpl.bibliocommons.com/v2/events
- [hidden] "Babies" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef1709aa99d0f2068e589
- [hidden] "Toddlers and Preschoolers" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef16637d208ba3271ed5e%2C68cef16…
- [hidden] "Kids" | https://guelphpl.bibliocommons.com/v2/events?audiences=68cef6f63fb368ea02927ba2%2C68dbe49…
- [hidden] "Teens" | https://guelphpl.bibliocommons.com/v2/events?audiences=6862e1bb7a3689c35d765a74%2C6862e19…
- [hidden] "Adults" | https://guelphpl.bibliocommons.com/v2/events?audiences=6862e19b075fe0824f0645ca
- [hidden] "Storytimes" | https://guelphpl.bibliocommons.com/v2/events?types=6862e19494bf1f3c4e5ea008
- [hidden] "Book clubs and writing" | https://guelphpl.bibliocommons.com/v2/events?types=68b1f5161fc2d01510122c56%2C68dbe4633e4…
- [hidden] "Language learning" | https://guelphpl.bibliocommons.com/v2/events?types=68cef273f00831102041bf60
- [hidden] "Arts and crafts" | https://guelphpl.bibliocommons.com/v2/events?types=6862e18e2895a0e257f4839f
- [hidden] "Games and hobbies" | https://guelphpl.bibliocommons.com/v2/events?types=68cef0543fb368ea02927aa2
- [hidden] "Local history and genealogy" | https://guelphpl.bibliocommons.com/v2/events?types=68dbe1464448c416641d00c9
- [hidden] "Author talks and lectures" | https://guelphpl.bibliocommons.com/v2/events?types=68dbe44f4448c416641d010a
- [hidden] "Farewell to Main" | https://guelphpl.bibliocommons.com/v2/events?programs=6a864e9b57c264087ad260e4
- [hidden] "Reading Buddies" | https://guelphpl.bibliocommons.com/v2/events?q=reading%20buddies
- [hidden] "Teen ETCH" | https://www.guelphpl.ca/teenetch/
- [hidden] "Comic Con" | https://www.guelphpl.ca/comic-con/
- [hidden] "Suggest a program" | https://www.guelphpl.ca/suggest-a-program/
- [hidden] "Program feedback survey" | https://www.guelphpl.ca/program-feedback-survey/
- "Learn more" | https://www.guelphpl.ca/news/some-main-library-programs-shift-to-alternative-spaces-while…
- "Holiday programs at the Library" | https://guelphpl.bibliocommons.com/v2/events?_gl=1*1fb7ksk*_ga*MTg5NDc1NTU1LjE3NzMzNDQ3MD…
- [hidden] "Holiday programs at the Library" | https://guelphpl.bibliocommons.com/v2/events?_gl=1*1fb7ksk*_ga*MTg5NDc1NTU1LjE3NzMzNDQ3MD…
- "Write a Letter to Santa" | https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2bd55bc3
- "Write a Letter to Santa" | https://guelphpl.bibliocommons.com/events/6ad7f4dba66d123e2bd55bc4
- "Bouncing Babies: First Keepsake Craft" | https://guelphpl.bibliocommons.com/events/6adcfc9929c3d60033322fed
- "Main Library" | https://www.guelphpl.ca/locations/3
- "Shake, Rattle and Read" | https://guelphpl.bibliocommons.com/events/6a58e8d0f4e5db3d00c21e01
- "Scottsdale Branch" | https://www.guelphpl.ca/locations/6
- "View more events" | https://guelphpl.bibliocommons.com/v2/events
- "" | https://www.guelphpl.ca/tech-help/ (image only)
- "SERVICE" | https://www.guelphpl.ca/explore/?post-type=service
- "Access Tech Help" | https://www.guelphpl.ca/tech-help/
- "" | https://www.guelphpl.ca/printing-scanning-and-copying/ (image only)
- "SERVICE" | https://www.guelphpl.ca/explore/?post-type=service
- "Printing and copying" | https://www.guelphpl.ca/printing-scanning-and-copying/
- "" | https://www.guelphpl.ca/technology-resources/ (image only)
- "Technology resources" | https://www.guelphpl.ca/technology-resources/
- "" | https://www.guelphpl.ca/makerspace/ (image only)
- "SERVICE" | https://www.guelphpl.ca/explore/?post-type=service
- "Makerspace" | https://www.guelphpl.ca/makerspace/
- "" | https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139629667 (image only)
- "STAFF LIST" | https://www.guelphpl.ca/explore/?post-type=staff-list
- "Long Live the Picture Book" | https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139629667
- "" | https://guelphpl.bibliocommons.com/v2/list/display/2822736187/3124088307 (image only)
- "STAFF LIST" | https://www.guelphpl.ca/explore/?post-type=staff-list
- "Read It Before You Watch It" | https://guelphpl.bibliocommons.com/v2/list/display/2822736187/3124088307
- "" | https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139654557 (image only)
- "STAFF LIST" | https://www.guelphpl.ca/explore/?post-type=staff-list
- "Historical Junior Fiction" | https://guelphpl.bibliocommons.com/v2/list/display/2855384487/3139654557
- "" | https://guelphpl.bibliocommons.com/v2/list/display/2855380647/3139695657 (image only)
- "STAFF LIST" | https://www.guelphpl.ca/explore/?post-type=staff-list
- "Book-strology: Scorpio season" | https://guelphpl.bibliocommons.com/v2/list/display/2855380647/3139695657
- "iOS app , opens a new window" | https://apps.apple.com/ca/app/guelph-public-library/id6751371229 (new window)
- "Android app , opens a new window" | https://play.google.com/store/apps/details?id=com.bibliocommons.guelphpl&hl=en (new window)
- "Miss Wolcott's Ghost, eBook, by Penny, Louise Miss Wolcott's Ghost by Penny, Louise" | https://guelphpl.bibliocommons.com/v2/record/S239C1185140
- "The Things We Never Say, eBook, by Strout, Elizabeth The Things We Never\u2026 by Strout, Elizabeth" | https://guelphpl.bibliocommons.com/v2/record/S239C1185124
- "The End of Everything, eBook, by Harrison, M. John The End of\u2026 by Harrison, M. John" | https://guelphpl.bibliocommons.com/v2/record/S239C1185144
- "Chain Reaction, eBook, by Child, Lee Chain Reaction by Child, Lee" | https://guelphpl.bibliocommons.com/v2/record/S239C1185137
- "Switzy, eBook, by Cline, Emma Switzy by Cline, Emma" | https://guelphpl.bibliocommons.com/v2/record/S239C1185135
- "Black Bag, eBook, by Kennard, Luke Black Bag by Kennard, Luke" | https://guelphpl.bibliocommons.com/v2/record/S239C1185121
- "The Palm House, eBook, by Riley, Gwendoline The Palm House by Riley, Gwendoline" | https://guelphpl.bibliocommons.com/v2/record/S239C1185123
- [visually-hidden] "All Them Dogs, eBook, by White, Djamel All Them Dogs by White, Djamel" | https://guelphpl.bibliocommons.com/v2/record/S239C1185122
- [visually-hidden] "Helen of Nowhere, eBook, by Goodman, Makenna Helen of Nowhere by Goodman, Makenna" | https://guelphpl.bibliocommons.com/v2/record/S239C1185151
- [visually-hidden] "Men in the Off Hours, eBook, by Carson, Anne Men in the Off Hours by Carson, Anne" | https://guelphpl.bibliocommons.com/v2/record/S239C1184888
- [visually-hidden] "East of Eden, eBook, by Steinbeck, John East of Eden by Steinbeck, John" | https://guelphpl.bibliocommons.com/v2/record/S239C1198696
- [visually-hidden] "All in, eBook, by Baldacci, David All in by Baldacci, David" | https://guelphpl.bibliocommons.com/v2/record/S239C1229580
- [visually-hidden] "Ms. Pennypickle's Remarkable Road Race, eBook, by Grabenstein, Chris Ms. Pennypickle's\u2026 by Grabenstein, Chris" | https://guelphpl.bibliocommons.com/v2/record/S239C1229606
- [visually-hidden] "The Hollow, eBook, by Connelly, Michael The Hollow by Connelly, Michael" | https://guelphpl.bibliocommons.com/v2/record/S239C1229579
- [visually-hidden] "Maisy's Chinese New Year, eBook, by Cousins, Lucy Maisy's Chinese New\u2026 by Cousins, Lucy" | https://guelphpl.bibliocommons.com/v2/record/S239C1230500
- [visually-hidden] "The Secrets We Hide, eBook, by Slaughter, Karin The Secrets We Hide by Slaughter, Karin" | https://guelphpl.bibliocommons.com/v2/record/S239C1229549
- [visually-hidden] "The Web of War, eBook, by Hale, Nathan The Web of War by Hale, Nathan" | https://guelphpl.bibliocommons.com/v2/record/S239C1229626
- [visually-hidden] "Fight or Flight, eBook, by Kinney, Jeff Fight or Flight by Kinney, Jeff" | https://guelphpl.bibliocommons.com/v2/record/S239C1229628
- [visually-hidden] "The Thoroughbreds, eBook, by Hilderbrand, Elin The Thoroughbreds by Hilderbrand, Elin" | https://guelphpl.bibliocommons.com/v2/record/S239C1186998
- [visually-hidden] "The Great Cake Caper, eBook, by Woodgate, Harry The Great Cake Caper by Woodgate, Harry" | https://guelphpl.bibliocommons.com/v2/record/S239C1229619
- [visually-hidden] "View All" | https://guelphpl.bibliocommons.com/v2/search?custom_edit=false&query=anywhere%3A%28%2A%29…
- "Find out more" | https://www.guelphpl.ca/truth-and-reconciliation/
- [hidden] "Find out more" | https://www.guelphpl.ca/truth-and-reconciliation/
- "" | name "Guelph Public Library on Facebook" | https://www.facebook.com/GuelphLibrary/ (image only)
- "" | name "Guelph Public Library on Instagram" | https://www.instagram.com/guelphpubliclibrary/?hl=en (image only)
- "" | name "Guelph Public Library on Youtube" | https://www.youtube.com/user/GuelphPublicLibrary (image only)
- "About us" | https://www.guelphpl.ca/about-us/
- "Accessibility" | https://www.guelphpl.ca/accessibility/
- "Get a Library card" | https://www.guelphpl.ca/librarycard/
- "Library Board" | https://www.guelphpl.ca/library-board/
- "Policies" | https://www.guelphpl.ca/policies/
- "Truth and reconciliation" | https://www.guelphpl.ca/truth-and-reconciliation/
- "Central Library Public Art" | https://www.guelphpl.ca/central-library-public-art/
- "New Central Library" | https://www.guelphpl.ca/newcentrallibrary/
- "Newsroom" | https://www.guelphpl.ca/newsroom/
- "Career opportunities" | https://www.guelphpl.ca/careers/
- "Donate" | https://www.guelphpl.ca/donate/
- "Friends of the Guelph Public Library" | https://fgpl.ca/
- "Volunteer" | https://www.guelphpl.ca/volunteer/
- "Contact us" | https://www.guelphpl.ca/contact/
- "Hours and locations" | https://guelphpl.bibliocommons.com/v2/locations
- "Ask a Librarian" | https://chat.mosio.com/par/chat/new_chat/GuelphPublicLibrary
- "Attend a program" | https://guelphpl.bibliocommons.com/v2/events
- "Newsletter sign up" | https://www.guelphpl.ca/preferences-for-customization
- "Share your story" | https://www.guelphpl.ca/shareyourstory/
- "519-824-6220" | tel:5198246220
- "Contact Us" | https://www.guelphpl.ca/contact-us/
- [hidden] "519-824-6220" | tel:5198246220
- [hidden] "Contact Us" | https://www.guelphpl.ca/contact-us/
- "Terms of Use , opens a new window" | http://guelphpl.bibliocommons.com/info/terms (new window)
- "Privacy Statement , opens a new window" | http://guelphpl.bibliocommons.com/info/privacy (new window)
- "Accessibility Statement , opens a new window" | https://guelphpl.bibliocommons.com/info/accessibility/ (new window)

### axe-core findings
axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA and best-practice rules).

#### Violations
None for this section's rules.

#### Incomplete / needs review (yours to judge)
None for this section's rules.

#### Passed (does not prove the check passes)
autocomplete-valid, document-title, empty-heading, form-field-multiple-labels, html-has-lang, html-lang-valid, label-title-only, label, link-name, select-name, valid-lang

## Screenshots

Image desktop_1.jpg: desktop 1280px, top of page, part 1 of 3 (top to bottom):
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\desktop_1.jpg]
(note: desktop screenshots shown cover only part of the page. )
Image form #2 after empty submit:
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\form_2.jpg]
Image form #4 after empty submit:
[IMAGE FILE: D:\School_Programs\accessibility-evaluator\runs\2026-12-07_guelphpl_2\home\evidence\screens\form_4.jpg]
Now return the completed checklist between <checklist> and </checklist>.