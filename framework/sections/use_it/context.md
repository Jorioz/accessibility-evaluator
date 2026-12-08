# Section Context: Use it (U1, U3, U6)

Your question: **can users operate the page with a keyboard and assistive tech?** This covers keyboard access, focus, custom controls, skip links and target size.

## Your inputs

- The **accessibility tree** (roles, names, states, focusable elements).
- HTML of all interactive elements: `<a>`, `<button>`, `<input>`, `<select>`, `<textarea>`, elements with `tabindex`, `onclick`, or ARIA roles, plus any modals, menus and sticky headers.
- A **Tab-order log** from Playwright: each element focused in order as Tab is pressed, with a screenshot of each focused state (up to the first 30 stops).
- Element bounding boxes for target size.
- axe-core findings for: `button-name`, `link-name`, `aria-*`, `nested-interactive`, `tabindex`, `bypass`, `scrollable-region-focusable`, `target-size`.

## Tips for your checks

- **U1 Keyboard access:** Compare clickable things on the page with the Tab-order log. Fail if a clickable `<div>` or `<span>` (with `onclick` but no `tabindex` or role) never receives focus. Dropdown menus that only open on hover are a common fail.
  - Reaching a control with Tab is not the same as being able to use it. The Tab log only shows focus; it cannot show what Enter, Space or Esc do.
  - Custom controls built from an `<a>`, `<div>` or `<span>` with `role="button"` (often with `aria-expanded`) must open with both Enter and Space. A link only gets Enter from the browser and a `<div>` gets neither, so Space has to be added by script and is often missing. Menus and pop-ups that open should also close with Esc.
  - If the page has such custom controls and nothing in the evidence shows they work with Space and Esc, rate U1 **Partial**, quote the controls, and say in the Evidence what could not be confirmed. Only give Pass when every interactive control is a native `<button>`, `<a href>` used as a link, or form field, or the evidence shows the custom ones work.
  - The log only covers the first stops. When the page has many more focusable elements than were logged, keep Confidence at Medium or Low.
- **U3 Visible focus:** In each focus screenshot, check that a visible outline, underline or change appears. CSS with `outline: none` or `outline: 0` and no replacement style is strong evidence of a Fail.
  - Use the `changed on focus` and `outline` values in the Tab log together with the screenshots. A focus ring that is hard to see in a small crop, or cut off at the edge of an image, is not proof that it is missing. Only count a stop as having no indicator when the log also shows nothing changed on focus, or `outline: none` with no replacement.
- **U6 Bypass blocks:** Pass if the first Tab stop is a working "skip to content" link, or the page has a `<main>` landmark plus `<nav>`. Fail if neither.

## Overlaps to watch for

- **Form field labels** belong to D1 (Understand it).
- **Link names**, missing or unclear, belong to D3 (Understand it).
