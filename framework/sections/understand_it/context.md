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
