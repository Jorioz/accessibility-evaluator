# Section Context: Use it (U1–U8)

Your question: **can users operate the page with a keyboard and assistive tech?** This covers keyboard access, focus, custom controls, skip links and target size.

## Your inputs

- The **accessibility tree** (roles, names, states, focusable elements).
- HTML of all interactive elements: `<a>`, `<button>`, `<input>`, `<select>`, `<textarea>`, elements with `tabindex`, `onclick`, or ARIA roles, plus any modals, menus and sticky headers.
- A **Tab-order log** from Playwright: each element focused in order as Tab is pressed, with a screenshot of each focused state (up to the first 30 stops).
- Element bounding boxes for target size.
- axe-core findings for: `button-name`, `link-name`, `aria-*`, `nested-interactive`, `tabindex`, `bypass`, `scrollable-region-focusable`, `target-size`.

## Tips for your checks

- **U1 Keyboard access:** Compare clickable things on the page with the Tab-order log. Fail if a clickable `<div>` or `<span>` (with `onclick` but no `tabindex` or role) never receives focus. Dropdown menus that only open on hover are a common fail.
- **U2 Keyboard trap:** Look for focus repeating the same few elements in the Tab-order log without moving on (often inside an embed, modal or widget). If the log ends normally, Pass with Confidence Medium.
- **U3 Visible focus:** In each focus screenshot, check that a visible outline, underline or change appears. CSS with `outline: none` or `outline: 0` and no replacement style is strong evidence of a Fail.
- **U4 Name, role, state:** In the accessibility tree, fail buttons or links with no name, icon-only buttons without `aria-label`, custom toggles or tabs with no role or no `aria-expanded` / `aria-selected` state.
- **U5 Focus order:** Fail if the Tab-order log jumps around the page out of visual reading order. Positive `tabindex` values (1 or higher) are a common cause.
- **U6 Bypass blocks:** Pass if the first Tab stop is a working "skip to content" link, or the page has a `<main>` landmark plus `<nav>`. Fail if neither.
- **U7 Focus not obscured:** In the focus screenshots, fail if a focused element is fully covered by a sticky header, cookie banner or chat widget.
- **U8 Target size:** Use bounding boxes. Fail targets under 24×24 CSS px that sit closer than 24px to another target. Links inside sentences are exempt.

## Overlaps to watch for

- **Focus outline contrast** belongs to S8 (See it). U3 only asks whether focus is visible at all.
- **Form field labels** belong to D1 (Understand it). U4 covers custom widgets and buttons, not plain labelled inputs.
- **Link text that is unclear** ("read more") belongs to D3. U4 only fails links with no name at all.
