# Accessibility Checklist: See it

Page URL: https://guelph.ca/

In each check, tick exactly one box (`[x]`) under Result and under Confidence, and replace every `TODO`. Do not change check text, IDs, impact or reference fields. See `context_shared.md` for how to score.

### S1: Do all informative images have meaningful alt text, and decorative images an empty alt (`alt=""`)?

- Impact: High (weight 3)
- WCAG: 1.1.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Blind / screen reader users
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
- **Evidence:** No image is missing alt, and the important ones are meaningful: header and footer logo `alt="City of Guelph"`, the Related Websites logos ("Guelph Police Service", "Guelph Public Library" and others), the social icons ("Facebook", "YouTube" and others) and "Front of south end community centre". However, the 16 decorative quick-link icons sit inside links that already have visible text, yet they have generic non-empty alt such as `alt="City Icon"` (Book a Facility), `alt="Briefcase Icon"`, `alt="Gavel Icon"` and `alt="Water Icon"`. Screen readers therefore read link names like "City Icon Book a Facility" (WCAG failure F39). Two Featured images repeat their link text: `img.wp-image-199819` `alt="Downtown Infrastructure Renewal Program"` (axe image-redundant-alt) and `alt="Strategic Plan"` next to the link text "Guelph's Strategic Plan". The language flag `alt="en"` sits next to the text "English" and adds only a language code. That is about 19 noisy or redundant alts, while the informative images are covered.
- **Fix:** Set `alt=""` on the 16 quick-link icon images (icons8-*.png) and on the gtranslate flag images. Set `alt=""` on the Featured images whose link already has text (downtown-infrastructure.png, funding-and-incentives.jpg, SP_WebHead-home2-768x206.jpg), or give the link one name.

### S2: Does body text have at least 4.5:1 contrast against its background (3:1 for large text)?

- Impact: High (weight 3)
- WCAG: 1.4.3 (Level AA) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Low vision, colour-blind users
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
- **Evidence:** axe found no contrast violations. Its 5 incomplete items (the "English" language link and the `.external-link-favicon` event and "Downtown Infrastructure Renewal Program" links) are only unresolved because of background images. In the screenshots they show as dark grey or dark blue text on white, or white text on a dark bar. The other text also looks sufficient: navigation and footer are white on near-black, news links dark blue and dates grey on white.
- **Fix:** None

### S3: Are headings, lists, tables and landmarks marked up with proper semantic HTML?

- Impact: High (weight 3)
- WCAG: 1.3.1 (Level A) | AODA baseline: Yes
- Test method: Auto + Manual
- Who it affects: Screen reader users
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
- **Evidence:** The heading structure is broken:
  - There is no `<h1>` on the page (axe page-has-heading-one).
  - The page has only 4 headings, and the first two are `h3` "News and Notices" and `h3` "Upcoming Events". They come before the only `h2`, "Featured", so the levels are skipped and in the wrong order.
  - The 16-item quick-link icon grid (Book a Facility … Water Bill) has no heading at all.

  The landmarks are also invalid: there are two `<main>` elements, with `main.wp-block-group` nested inside `main#wp--skip-link--target` (axe landmark-no-duplicate-main, landmark-main-is-top-level and landmark-unique).

  Several visual groups are built from `<div>`s instead of lists: the 16 quick-link cards, the 4 Featured cards, the 5 Related Websites logos and the 7 social media links. The only content lists coded as lists are the news list, the events list and the footer links.

  Navigation menus are correctly coded as `<ul>`, and there are no tables.
- **Fix:** Add one `<h1>` (for example a visually hidden `<h1>City of Guelph</h1>` at the top of the main content). Make "News and Notices", "Upcoming Events", "Featured" and "Related Websites" `<h2>`. Add an `<h2>` such as "Popular Services" above the icon grid. Change the inner `<main class="wp-block-group has-global-padding">` to a `<div>` or `<section>` so there is one top-level `<main>`. Wrap the quick links, Featured cards, Related Websites logos and social links each in a `<ul>` with `<li>` items.

## Section priorities

List this section's fixes in order: High-impact Fails, then other Fails, then Partials, highest weight first. Write `None` if everything passed.

1. S3 (Fail, High): Add a single `<h1>`, renumber the section headings to `<h2>` (adding a heading for the quick-link grid), remove the nested duplicate `<main>`, and code the quick-link, Featured, Related Websites and social link groups as `<ul>`/`<li>` lists.
2. S1 (Partial, High): Set `alt=""` on the 16 quick-link icons, the language flag images and the Featured images that repeat their link text.
