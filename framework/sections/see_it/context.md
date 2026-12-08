# Section Context: See it (S1–S3)

Your question: **can users perceive the content?** This covers images, contrast, structure, captions, colour, zoom and reflow.

## Your inputs

- Full-page screenshots at **1280px** (desktop), **320px** (reflow) and **200% zoom**.
- HTML of all `<img>`, `<svg>`, `<video>`, `<audio>`, `<iframe>`, headings, lists, tables and landmark elements.
- axe-core findings for: `image-alt`, `role-img-alt`, `svg-img-alt`, `color-contrast`, `heading-order`, `list`, `listitem`, `td-headers-attr`, `th-has-data-cells`, `landmark-*`, `video-caption`.

## Tips for your checks

- **S1 Alt text:** Fail empty or useless alt on informative images ("image", "photo", "IMG_2041.jpg", the file name). Decorative images (spacers, background flourishes) should have `alt=""`. An image inside a link needs alt describing where the link goes.
- **S2 Text contrast:** Rely on axe `color-contrast` results. Text over images or gradients is often marked incomplete by axe: judge it from the screenshot.
- **S3 Semantics:** Look for text styled as a heading but coded as `<div>` or `<p>`, skipped heading levels, more than one `<h1>`, visual lists not coded as `<ul>`/`<ol>`, and data tables without `<th>`.
  - Passing axe `heading-order`, `list` and `landmark-*` rules does not mean the structure is right. axe does not check the following, so check them yourself in the heading list, landmarks and screenshots:
    - headings inside menus (including hidden mega-menus) that come before the page's `<h1>`, so a screen reader user meets them before the main heading;
    - more than one `<nav>` without an `aria-label` to tell them apart;
    - a visual grid or group of cards or links built from `<div>`s instead of a list;
    - duplicated or leftover heading text (for example the same heading twice, or "DRAFT").
  - One or more of these on a page whose structure is otherwise sound is a **Partial**, not a Pass.

## Overlaps to watch for

- Missing **form labels** belong to D1 (Understand it), not S3.
- **Landmarks** used for skipping navigation belong to U6. S3 covers whether the page structure is coded correctly at all.
