# Accessibility Checklist: See it

Page URL: https://www.guelphpl.ca/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### S1: Do all informative images have meaningful alt text, and decorative images an empty alt (`alt=""`)?

- Impact: High (weight 3)
- WCAG: 1.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Blind / screen reader users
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
- **Evidence:** No missing alt (axe image-alt passed). The home-link logo has alt="Guelph Public Library" and the Translate logo has alt="Google Translate". The Holiday Programs banner (alt="", aria-hidden) sits in a link named "Holiday programs at the Library", which gives its main message. Spotlight photos, staff-list placeholders, the email envelope and Apps.png are decorative and use alt="". The 21 book covers use alt="" inside links that carry the title and author. All icon SVGs are aria-hidden.
- **Fix:** None

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
- **Result** (tick one):
  - [ ] Pass
  - [x] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 1.5
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** axe reports 1 violation: the email sign-up description `.c-banner__description--email` ("Sign up to get the latest updates on what's happening at Guelph Public Library!") is white #ffffff on green #508072 at 16px normal, ratio 4.49:1 (needs 4.5:1). This is an isolated, borderline failure. The 2 axe "incomplete" header selects ("Catalogue", "Keyword") show dark grey text on white in the screenshot and look readable. The banner text over the photo sits on a dark overlay and reads clearly. All other text passes.
- **Fix:** Darken the email banner background from #508072 to #4F7D70 or darker (or #3F6B5E for margin) so the white description text in `.c-banner__description--email` reaches at least 4.5:1.

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
- **Result** (tick one):
  - [x] Pass
  - [ ] Partial
  - [ ] Fail
  - [ ] N/A
- **Score:** 3
- **Confidence** (tick one):
  - [x] High
  - [ ] Medium
  - [ ] Low
- **Evidence:** There is one h1 ("Guelph Public Library Homepage", visually hidden) with a logical h2/h3 hierarchy (axe heading-order and page-has-heading-one passed). No text is styled as a heading without being coded as one. Nav menus, events, app links, book carousel and footer links all use `<ul>`/`<li>` (axe list and listitem passed). Landmarks header, nav, search, main and footer are present (axe landmark rules passed). There are no tables.
- **Fix:** None

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S2 (Partial, High): Darken the email sign-up banner background (#508072) so the white `.c-banner__description--email` text reaches at least 4.5:1.

