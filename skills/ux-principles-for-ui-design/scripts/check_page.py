#!/usr/bin/env python3
"""Measure basic usability and accessibility problems on a rendered page.

Usage:
  python3 check_page.py page.html
  python3 check_page.py page.html --width 1280
  python3 check_page.py page.html --click "text=Publish" --click "#next"

--click runs in order before measuring, so that later states can be checked.
Only point it at pages you may click through: clicks are real.

Needs Playwright with Chromium: pip install playwright && playwright install chromium
Exit code: 0 no failures, 1 failures found, 2 could not run.
Text under 12px is this skill's own limit; the other failures follow WCAG A/AA.
A clean result is not proof of accessibility or good usability.
"""
import argparse
import sys
from pathlib import Path

MEASURE = r"""
() => {
  const out = [];
  const add = (level, rule, what) => out.push([level, rule, what]);
  const clean = s => (s || '').replace(/\s+/g, ' ').trim();
  const visible = e => {
    const r = e.getBoundingClientRect();
    return r.width > 1 && r.height > 1 &&
      e.checkVisibility({opacityProperty: true, visibilityProperty: true});
  };
  const name = e => clean(e.getAttribute('aria-label') || e.innerText || e.placeholder ||
    e.name || e.id || e.tagName.toLowerCase()).slice(0, 45);

  // Color helpers. Text over images, gradients, or transparency is skipped, not guessed.
  const rgba = s => {
    const m = /^rgba?\(([^)]+)\)$/.exec(s);
    if (!m) return null;
    const p = m[1].split(/[ ,/]+/).map(Number);
    return p.length === 3 ? [...p, 1] : p;
  };
  const lum = c => {
    const [r, g, b] = c.slice(0, 3).map(v => {
      v /= 255;
      return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
    });
    return .2126 * r + .7152 * g + .0722 * b;
  };
  const background = e => {
    for (let n = e; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none' || Number(s.opacity) < 1) return null;
      const c = rgba(s.backgroundColor);
      if (!c) return null;
      if (c[3] === 1) return c;
      if (c[3] > 0) return null;
    }
    return [255, 255, 255, 1];
  };

  let skipped = 0;
  for (const e of document.body.querySelectorAll('*')) {
    if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'OPTION'].includes(e.tagName) || !visible(e)) continue;
    const text = clean([...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' '));
    if (!text) continue;
    const s = getComputedStyle(e), size = parseFloat(s.fontSize), label = text.slice(0, 45);
    if (size < 12) add('FAIL', 'Text under 12px', `${size}px "${label}"`);
    else if (size < 14) add('WARN', 'Text under 14px', `${size}px "${label}"`);
    if (e.closest(':disabled,[aria-disabled=true]')) continue;
    const fg = rgba(s.color), bg = background(e);
    if (!fg || fg[3] < 1 || !bg) { skipped++; continue; }
    const a = lum(fg), b = lum(bg), ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
    const large = size >= 24 || (size >= 18.66 && Number(s.fontWeight) >= 700);
    if (ratio < (large ? 3 : 4.5))
      add('FAIL', 'Low text contrast', `${(Math.floor(ratio * 100) / 100).toFixed(2)}:1 "${label}"`);
  }

  for (const e of document.querySelectorAll('input[placeholder],textarea[placeholder]')) {
    if (e.value || e.disabled || !visible(e)) continue;
    const s = getComputedStyle(e, '::placeholder'), fg = rgba(s.color), bg = background(e);
    if (!fg || fg[3] < 1 || Number(s.opacity) < 1 || !bg) { skipped++; continue; }
    const a = lum(fg), b = lum(bg), ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
    if (ratio < 4.5) add('FAIL', 'Low placeholder contrast',
      `${(Math.floor(ratio * 100) / 100).toFixed(2)}:1 "${clean(e.placeholder).slice(0, 45)}"`);
  }

  const controls = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=link]';
  for (const e of document.querySelectorAll(controls)) {
    let box = e;
    const choice = ['checkbox', 'radio', 'file'].includes(e.type);
    if (choice && e.labels && e.labels[0] && visible(e.labels[0])) box = e.labels[0];
    if (!visible(box)) continue;
    const inline = e.tagName === 'A' && getComputedStyle(e).display === 'inline' &&
      clean(e.parentElement.textContent).length > clean(e.textContent).length + 10;
    if (!inline) {
      const r = box.getBoundingClientRect(), side = Math.min(r.width, r.height);
      const what = `${Math.round(r.width)}x${Math.round(r.height)} "${name(e)}"`;
      if (side < 24) add('FAIL', 'Target under 24px', what);
      else if (side < 43.5) add('WARN', 'Target under 44px', what);
    }
    const aria = clean(e.getAttribute('aria-label'));
    if (e.matches('input,select,textarea')) {
      const button = ['submit', 'button', 'reset', 'image'].includes(e.type);
      const labelled = aria || e.getAttribute('aria-labelledby') || e.title ||
        (e.labels && [...e.labels].some(l => clean(l.textContent)));
      if (!button && !labelled) add('FAIL', 'Field without a label', name(e));
    } else {
      const text = clean(e.innerText);
      const image = e.querySelector('img[alt]:not([alt=""]),svg[aria-label],svg title');
      if (!text && !aria && !e.getAttribute('aria-labelledby') && !e.title && !image)
        add('FAIL', 'Control without a name', e.outerHTML.slice(0, 60));
      const norm = s => s.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
      if (aria && norm(text) && !norm(aria).includes(norm(text)))
        add('WARN', 'Spoken name lacks the visible text', `"${text.slice(0, 30)}" vs "${aria.slice(0, 40)}"`);
    }
  }
  if (!document.documentElement.lang) add('FAIL', 'Page language not set', '<html lang>');
  return {out, skipped, screens: document.documentElement.scrollHeight / innerHeight};
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", help="HTML file or http(s) URL")
    parser.add_argument("--width", type=int, default=390)
    parser.add_argument("--click", action="append", default=[], metavar="SELECTOR")
    args = parser.parse_args()

    if args.page.startswith(("http://", "https://")):
        url = args.page
    else:
        path = Path(args.page).resolve()
        if not path.is_file():
            print(f"File not found: {args.page}", file=sys.stderr)
            return 2
        url = path.as_uri()
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        print("Playwright is not installed. Check sizes, contrast, and 320px width by hand.", file=sys.stderr)
        return 2

    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": args.width, "height": 844 if args.width < 600 else 900},
                                    reduced_motion="reduce")
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(url)
            page.wait_for_timeout(1500)
            for selector in args.click:
                page.click(selector, timeout=5000)
                page.wait_for_timeout(1500)
            result = page.evaluate(MEASURE)
            page.set_viewport_size({"width": 320, "height": 700})
            page.wait_for_timeout(300)
            wide = page.evaluate("document.documentElement.scrollWidth")
            browser.close()
    except Error as error:
        print(f"Could not check the page: {str(error).splitlines()[0]}", file=sys.stderr)
        return 2

    found = {}
    for level, rule, what in result["out"]:
        found.setdefault((level, rule), []).append(what)
    if wide > 320:
        found[("FAIL", "Sideways scrolling at 320px")] = [f"content is {wide}px wide"]
    if errors:
        found[("FAIL", "Script error")] = errors
    for (level, rule), items in sorted(found.items()):
        print(f"{level}  {rule}: {len(items)}")
        for item in items[:5]:
            print(f"      {item}")
        if len(items) > 5:
            print(f"      and {len(items) - 5} more")
    print(f"INFO  Page length at {args.width}px: {result['screens']:.1f} screens")
    if result["skipped"]:
        print(f"INFO  Contrast not measured for {result['skipped']} texts (images, gradients, or transparency)")
    failed = any(level == "FAIL" for level, _ in found)
    print("Result:", "failures found" if failed else "no failures in this state")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
