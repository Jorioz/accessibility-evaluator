# Section Context: Understand it (D1–D8)

Your question: **can users understand the content and complete forms?** This covers form labels, errors, link text, unexpected changes, login, titles, language and headings.

## Your inputs

- The page's `<html lang>`, `<title>`, and all headings (`<h1>`–`<h6>`) in order.
- HTML of all forms: inputs, labels, placeholders, `aria-describedby`, `aria-invalid`, error messages, and any CAPTCHA.
- A list of every link with its text, accessible name and destination URL.
- A **form-submit test** from Playwright: a screenshot and HTML after submitting each form empty, plus whether the page changed when a `<select>` or radio option was changed.
- axe-core findings for: `label`, `label-title-only`, `form-field-multiple-labels`, `autocomplete-valid`, `link-name`, `html-has-lang`, `html-lang-valid`, `document-title`, `empty-heading`.

## Tips for your checks

- **D1 Form labels:** Each input needs a visible label linked by `<label for>`, wrapping, or `aria-labelledby`. Placeholder text alone is a Fail. Search boxes with a visible button labelled "Search" and an `aria-label` can Pass.
- **D2 Error messages:** Use the form-submit test. Fail if errors are shown only by colour or an icon, appear only in a pop-up that disappears, or don't say which field is wrong. Pass needs text naming the field and how to fix it. Mark N/A if the page has no forms.
- **D3 Link purpose:** Fail repeated vague link text ("click here", "read more", "learn more") that points to different places, unless an `aria-label` makes each one clear. Bare URLs as link text count as Partial.
- **D4 No unexpected changes:** Use the form-submit test. Fail if changing a `<select>` or radio option submits the form, opens a new window or navigates away without warning.
- **D5 Accessible login:** Mark N/A if there is no login. Fail on puzzle CAPTCHAs with no alternative, or password fields that block paste (`onpaste="return false"`, `autocomplete="off"` on passwords).
- **D6 Page title:** Fail if `<title>` is missing, generic ("Home", "Untitled", "Document") or doesn't say what the page is.
- **D7 Page language:** Pass if `<html lang>` is present and valid (e.g. `en`, `en-CA`, `fr`). Fail if missing or invalid.
- **D8 Headings and labels:** Fail headings that don't describe their section ("Welcome", "Section 2" over unrelated content) or labels that don't say what to enter.

## Overlaps to watch for

- Whether headings are **coded** as headings belongs to S3 (See it). D8 only judges whether their **wording** is clear.
- Links with **no name at all** belong to U4 (Use it). D3 judges whether the name is **clear**.
- Errors shown **only in red** fail both S5 and D2. This is a real double failure: mark both, and say so in the evidence.
