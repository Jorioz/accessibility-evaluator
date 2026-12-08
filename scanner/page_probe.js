// Runs inside the page (page.evaluate). Returns everything the three agents
// need about the DOM as plain JSON. Nothing here changes how the page behaves,
// except tagging focusable elements with data-a11y-ix so the Tab log can find
// them again.
() => {
  const MAX_HTML = 400;

  const clip = (s, n = MAX_HTML) => {
    s = (s || "").replace(/\s+/g, " ").trim();
    return s.length > n ? s.slice(0, n - 1) + "…" : s;
  };
  // outerHTML without children, e.g. <img src="..." alt="">
  const openTag = (el) => {
    const c = el.cloneNode(false);
    for (const a of ["srcset", "data-srcset", "sizes", "style"]) c.removeAttribute(a);
    const h = c.outerHTML;
    const end = h.indexOf(">");
    return clip(end > 0 ? h.slice(0, end + 1) : h);
  };
  const shortHTML = (el, n = MAX_HTML) => {
    const c = el.cloneNode(true);
    c.querySelectorAll("[srcset],[style]").forEach((x) => { x.removeAttribute("srcset"); x.removeAttribute("style"); });
    c.querySelectorAll("svg").forEach((s) => { s.innerHTML = "…"; });
    return clip(c.outerHTML, n);
  };
  const text = (el) => clip(el.innerText || el.textContent || "", 200);

  const cssPath = (el) => {
    if (!(el instanceof Element)) return "";
    const parts = [];
    while (el && el.nodeType === 1 && parts.length < 6) {
      if (el.id && document.querySelectorAll("#" + CSS.escape(el.id)).length === 1) {
        parts.unshift("#" + CSS.escape(el.id));
        break;
      }
      let part = el.tagName.toLowerCase();
      const cls = [...el.classList].filter((c) => !/^(is-|has-|js-)/.test(c)).slice(0, 2);
      if (cls.length) part += "." + cls.map((c) => CSS.escape(c)).join(".");
      const sibs = el.parentElement ? [...el.parentElement.children].filter((s) => s.tagName === el.tagName) : [];
      if (sibs.length > 1) part += `:nth-of-type(${sibs.indexOf(el) + 1})`;
      parts.unshift(part);
      el = el.parentElement;
    }
    return parts.join(" > ");
  };

  const isRendered = (el) => {
    if (!el.getClientRects().length) return false;
    const s = getComputedStyle(el);
    return s.visibility !== "hidden" && s.display !== "none" && parseFloat(s.opacity) !== 0;
  };
  // "sr-only" style: in the accessibility tree but not visible on screen.
  const isVisuallyHidden = (el) => {
    if (!isRendered(el)) return true;
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    if (r.width <= 1 || r.height <= 1) return true;
    if (s.clip && s.clip.startsWith("rect(0")) return true;
    if (s.clipPath && /inset\(50%/.test(s.clipPath)) return true;
    if (r.right < 0 || r.bottom < -5000 || r.left > document.documentElement.scrollWidth) return true;
    return false;
  };
  const visibility = (el) => (!isRendered(el) ? "hidden" : isVisuallyHidden(el) ? "visually-hidden" : "visible");

  const box = (el) => {
    const r = el.getBoundingClientRect();
    return { x: Math.round(r.left + scrollX), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) };
  };

  // Approximate accessible name (the aria snapshot has the exact names).
  const byIds = (ids) => (ids || "").split(/\s+/).map((id) => document.getElementById(id)).filter(Boolean)
    .map((e) => (e.innerText || e.textContent || "").trim()).join(" ");
  const accName = (el) => {
    const lb = el.getAttribute("aria-labelledby");
    if (lb && byIds(lb)) return clip(byIds(lb), 200);
    const al = el.getAttribute("aria-label");
    if (al && al.trim()) return clip(al, 200);
    if (el.tagName === "IMG") return clip(el.getAttribute("alt") || "", 200);
    if (["INPUT", "SELECT", "TEXTAREA"].includes(el.tagName)) {
      if (el.labels && el.labels.length) return clip([...el.labels].map((l) => l.innerText).join(" "), 200);
      if (["submit", "button", "reset"].includes(el.type)) return clip(el.value || "", 200);
      return clip(el.getAttribute("title") || el.getAttribute("placeholder") || "", 200);
    }
    let t = (el.innerText || "").trim();
    if (!t) {
      t = [...el.querySelectorAll("img[alt], [aria-label]")]
        .map((x) => x.getAttribute("alt") || x.getAttribute("aria-label")).join(" ").trim();
    }
    return clip(t || el.getAttribute("title") || "", 200);
  };

  const all = (sel) => [...document.querySelectorAll(sel)];

  // ------------------------------------------------------------ page basics
  const meta = {
    url: location.href,
    title: document.title,
    html_lang: document.documentElement.getAttribute("lang"),
    html_open_tag: openTag(document.documentElement),
    doc_height: document.documentElement.scrollHeight,
    doc_width: document.documentElement.scrollWidth,
  };

  // ------------------------------------------------------------ See it
  const images = all("img, svg, [role=img], picture, video, audio, iframe, object, embed, input[type=image]")
    .filter((el) => !(el.tagName === "svg" && el.closest("svg") !== el && el.parentElement.closest("svg")))
    .map((el) => {
      const link = el.closest("a[href], button");
      const tag = el.tagName.toLowerCase();
      const o = {
        tag, selector: cssPath(el), visibility: visibility(el), box: box(el),
        html: tag === "svg" ? shortHTML(el, 300) : openTag(el),
      };
      if (tag === "img") {
        o.alt = el.hasAttribute("alt") ? el.getAttribute("alt") : null; // null = attribute missing
        o.src = clip(el.currentSrc || el.src, 200);
        o.aria_hidden = el.closest("[aria-hidden=true]") ? true : undefined;
      }
      if (tag === "svg") {
        o.title = el.querySelector("title") ? text(el.querySelector("title")) : null;
        o.aria_hidden = el.closest("[aria-hidden=true]") ? true : undefined;
      }
      if (link) {
        o.in_link = { tag: link.tagName.toLowerCase(), href: link.getAttribute("href"), link_text: text(link), name: accName(link) };
      }
      return o;
    });

  const headings = all("h1,h2,h3,h4,h5,h6,[role=heading]").map((el) => ({
    level: el.getAttribute("aria-level") || el.tagName.replace(/^H/, ""),
    text: text(el),
    visibility: visibility(el),
    selector: cssPath(el),
    in_landmark: (el.closest("header,nav,main,aside,footer,[role]") || {}).tagName?.toLowerCase() || null,
  }));

  // Text that looks like a heading (big or bold, short) but is not coded as one.
  const fakeHeadings = [];
  for (const el of all("p, div, span, strong, b")) {
    if (fakeHeadings.length >= 25) break;
    if (el.closest("h1,h2,h3,h4,h5,h6,[role=heading],a,button,label,nav,li,th,td,legend")) continue;
    if (el.children.length > 1) continue;
    const t = (el.innerText || "").trim();
    if (!t || t.length > 80 || t.split(/\s+/).length > 10) continue;
    const s = getComputedStyle(el);
    const big = parseFloat(s.fontSize) >= 22;
    const bold = parseInt(s.fontWeight, 10) >= 600 && parseFloat(s.fontSize) >= 18;
    if ((big || bold) && visibility(el) === "visible") {
      fakeHeadings.push({ text: clip(t, 100), font_size: s.fontSize, font_weight: s.fontWeight, selector: cssPath(el), html: openTag(el) });
    }
  }

  const lists = all("ul, ol, dl, [role=list]").map((el) => ({
    tag: el.tagName.toLowerCase(), role: el.getAttribute("role"), items: el.children.length,
    non_li_children: [...el.children].filter((c) => !["LI", "SCRIPT", "TEMPLATE", "DT", "DD", "DIV"].includes(c.tagName)).length,
    in_nav: !!el.closest("nav,[role=navigation]"), selector: cssPath(el), first_items: [...el.children].slice(0, 3).map(text),
  }));
  const stray_li = all("li").filter((li) => !li.parentElement.matches("ul,ol,menu,[role=list]")).length;

  const tables = all("table, [role=table], [role=grid]").map((el) => ({
    selector: cssPath(el), role: el.getAttribute("role"),
    rows: el.querySelectorAll("tr").length, th: el.querySelectorAll("th").length,
    caption: el.querySelector("caption") ? text(el.querySelector("caption")) : null,
    layout_hint: el.getAttribute("role") === "presentation" || el.querySelectorAll("tr").length < 2,
    html: shortHTML(el, 500),
  }));

  const landmarks = all("header, nav, main, aside, footer, section[aria-label], section[aria-labelledby], form[aria-label], [role=banner], [role=navigation], [role=main], [role=complementary], [role=contentinfo], [role=search], [role=region]")
    .map((el) => ({
      tag: el.tagName.toLowerCase(), role: el.getAttribute("role"),
      label: el.getAttribute("aria-label") || (el.getAttribute("aria-labelledby") ? byIds(el.getAttribute("aria-labelledby")) : null),
      nested_in: (el.parentElement && el.parentElement.closest("header,nav,main,aside,footer")) ? el.parentElement.closest("header,nav,main,aside,footer").tagName.toLowerCase() : null,
      visibility: visibility(el), html: openTag(el),
    }));

  // ------------------------------------------------------------ Use it
  const FOCUSABLE = "a[href], area[href], button, input:not([type=hidden]), select, textarea, summary, iframe, [tabindex], [contenteditable=true], audio[controls], video[controls]";
  const NATIVE = /^(A|BUTTON|INPUT|SELECT|TEXTAREA|SUMMARY|IFRAME|AREA)$/;
  let ix = 0;
  const interactive = all(FOCUSABLE + ", [onclick], [role=button], [role=link], [role=menuitem], [role=tab], [role=checkbox], [role=switch], [role=option], [aria-haspopup], [aria-expanded]")
    .map((el) => {
      if (!el.hasAttribute("data-a11y-ix")) el.setAttribute("data-a11y-ix", String(ix++));
      const tab = el.getAttribute("tabindex");
      return {
        ix: +el.getAttribute("data-a11y-ix"), tag: el.tagName.toLowerCase(), role: el.getAttribute("role"),
        name: accName(el), href: el.getAttribute("href"), tabindex: tab,
        focusable: el.matches(FOCUSABLE) && tab !== "-1" && !el.disabled,
        aria_expanded: el.getAttribute("aria-expanded"), aria_haspopup: el.getAttribute("aria-haspopup"),
        visibility: visibility(el), box: box(el), selector: cssPath(el), html: openTag(el),
      };
    });

  // Things that look clickable (onclick or cursor:pointer) but can't get keyboard focus.
  const notFocusable = [];
  for (const el of all("body *")) {
    if (notFocusable.length >= 40) break;
    if (NATIVE.test(el.tagName) || el.hasAttribute("tabindex") || el.isContentEditable) continue;
    if (el.closest("a[href],button,label,summary,[tabindex]:not([tabindex='-1'])")) continue;
    const hasClick = el.hasAttribute("onclick");
    let pointer = false;
    if (!hasClick) {
      if (el.parentElement && getComputedStyle(el.parentElement).cursor === "pointer") continue;
      pointer = getComputedStyle(el).cursor === "pointer";
    }
    if ((hasClick || pointer) && visibility(el) === "visible") {
      notFocusable.push({ reason: hasClick ? "onclick attribute" : "cursor:pointer", role: el.getAttribute("role"), text: text(el), selector: cssPath(el), html: openTag(el) });
    }
  }

  // CSS rules that remove the focus outline.
  const outlineRules = [];
  let unreadableSheets = 0;
  const walk = (rules, href) => {
    for (const r of rules) {
      if (outlineRules.length >= 40) return;
      if (r.cssRules && !r.selectorText) { walk(r.cssRules, href); continue; }
      if (!r.selectorText || !r.style) continue;
      const o = r.style.getPropertyValue("outline") || r.style.getPropertyValue("outline-style") || r.style.getPropertyValue("outline-width");
      if (/^(none|0(px)?)(\s|$)/.test(o.trim())) {
        outlineRules.push({
          selector: clip(r.selectorText, 200), declaration: clip(r.style.cssText, 200), sheet: href,
          applies_to_focus: /:focus/.test(r.selectorText),
          replacement: /box-shadow|border|background|text-decoration/.test(r.style.cssText),
        });
      }
    }
  };
  for (const sh of document.styleSheets) {
    try { walk(sh.cssRules, clip(sh.href || "inline <style>", 120)); } catch (e) { unreadableSheets++; }
  }

  const firstLinks = all("a[href], button").slice(0, 8).map((el) => ({
    text: text(el), href: el.getAttribute("href"), visibility: visibility(el), html: openTag(el),
    target_exists: el.getAttribute("href") && el.getAttribute("href").startsWith("#") && el.getAttribute("href").length > 1
      ? !!document.getElementById(decodeURIComponent(el.getAttribute("href").slice(1))) : null,
  }));

  // ------------------------------------------------------------ Understand it
  const fieldInfo = (el) => {
    const labels = el.labels ? [...el.labels] : [];
    const describedby = el.getAttribute("aria-describedby");
    return {
      tag: el.tagName.toLowerCase(), type: el.getAttribute("type"), id: el.id || null, name: el.getAttribute("name"),
      visibility: visibility(el),
      labels: labels.map((l) => ({ text: text(l), visibility: visibility(l), wraps: l.contains(el), html: openTag(l) })),
      aria_label: el.getAttribute("aria-label"),
      aria_labelledby: el.getAttribute("aria-labelledby") ? byIds(el.getAttribute("aria-labelledby")) : null,
      title: el.getAttribute("title"), placeholder: el.getAttribute("placeholder"),
      aria_describedby: describedby ? clip(byIds(describedby), 200) : null,
      required: el.required || el.getAttribute("aria-required") === "true",
      aria_invalid: el.getAttribute("aria-invalid"), autocomplete: el.getAttribute("autocomplete"),
      html: openTag(el),
    };
  };
  const forms = all("form").map((f, i) => ({
    index: i, selector: cssPath(f), action: f.getAttribute("action"), method: (f.getAttribute("method") || "get").toLowerCase(),
    role: f.getAttribute("role"), aria_label: f.getAttribute("aria-label"),
    fieldsets: [...f.querySelectorAll("fieldset")].map((fs) => ({ legend: fs.querySelector("legend") ? text(fs.querySelector("legend")) : null })),
    fields: [...f.querySelectorAll("input:not([type=hidden]):not([type=submit]):not([type=button]):not([type=image]), select, textarea")].map(fieldInfo),
    submit: [...f.querySelectorAll("[type=submit], button:not([type]), input[type=image]")].map((b) => ({ name: accName(b), html: openTag(b) })),
    visibility: visibility(f),
  }));
  const loneFields = all("input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea")
    .filter((el) => !el.form).map(fieldInfo);
  const captcha = all("iframe[src*=recaptcha], iframe[src*=hcaptcha], .g-recaptcha, .h-captcha, iframe[src*=turnstile]").map(openTag);

  const links = all("a[href], [role=link]").map((el) => ({
    text: text(el), name: accName(el), href: el.href || el.getAttribute("href"),
    aria_label: el.getAttribute("aria-label"), title: el.getAttribute("title"),
    visibility: visibility(el), only_image: !(el.innerText || "").trim() && !!el.querySelector("img,svg"),
    new_window: el.getAttribute("target") === "_blank",
  }));

  return {
    meta,
    see_it: { images, headings, fake_headings: fakeHeadings, lists, stray_li, tables, landmarks },
    use_it: {
      interactive, clickable_not_focusable: notFocusable, outline_none_rules: outlineRules,
      unreadable_stylesheets: unreadableSheets, first_links: firstLinks,
      focusable_count: interactive.filter((x) => x.focusable && x.visibility !== "hidden").length,
    },
    understand_it: { forms, fields_outside_forms: loneFields, captcha, links },
  };
}
