# Section Context: See it (S1–S8)

Your question: **can users perceive the content?** This covers images, contrast, structure, captions, colour, zoom and reflow.

## Your inputs

- Full-page screenshots at **1280px** (desktop), **320px** (reflow) and **200% zoom**.
- HTML of all `<img>`, `<svg>`, `<video>`, `<audio>`, `<iframe>`, headings, lists, tables and landmark elements.
- axe-core findings for: `image-alt`, `role-img-alt`, `svg-img-alt`, `color-contrast`, `heading-order`, `list`, `listitem`, `td-headers-attr`, `th-has-data-cells`, `landmark-*`, `video-caption`.

## Tips for your checks

- **S1 Alt text:** Fail empty or useless alt on informative images ("image", "photo", "IMG_2041.jpg", the file name). Decorative images (spacers, background flourishes) should have `alt=""`. An image inside a link needs alt describing where the link goes.
- **S2 Text contrast:** Rely on axe `color-contrast` results. Text over images or gradients is often marked incomplete by axe: judge it from the screenshot and tick Needs human review.
- **S3 Semantics:** Look for text styled as a heading but coded as `<div>` or `<p>`, skipped heading levels, more than one `<h1>`, visual lists not coded as `<ul>`/`<ol>`, and data tables without `<th>`.
- **S4 Captions:** If there is no `<video>` or embedded video `<iframe>`, mark N/A. If there is a `<track kind="captions">` or a YouTube/Vimeo embed, you cannot confirm accuracy: tick Needs human review.
- **S5 Colour alone:** Look in the screenshot for links distinguished only by colour (no underline) inside body text, required fields or errors shown only in red, and charts with colour-only legends.
- **S6 Zoom 200%:** Compare the 200% screenshot to desktop. Fail on text cut off, overlapping or hidden. Also fail if `<meta name="viewport">` contains `user-scalable=no` or `maximum-scale=1`.
- **S7 Reflow 320px:** In the 320px screenshot, fail on horizontal scrolling for main content. Wide data tables, maps and diagrams are allowed to scroll.
- **S8 Non-text contrast:** Check input borders, button edges and icons against their background in the screenshot. You cannot see focus outlines in static screenshots unless one is provided: tick Needs human review.

## Overlaps to watch for

- Missing **form labels** belong to D1 (Understand it), not S3.
- **Focus indicator** visibility belongs to U3 (Use it). S8 only covers its contrast, when you can see it.
- **Landmarks** used for skipping navigation belong to U6. S3 covers whether the page structure is coded correctly at all.
