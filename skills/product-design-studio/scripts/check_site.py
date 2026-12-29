#!/usr/bin/env python3
"""Check a static website folder: pages, links, layout and whether motion really runs.

Example:
  python check_site.py site --min-pages 4
  python check_site.py site --min-pages 1 --no-motion   (user asked for a still page)
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

# Never crash on a console that cannot print some characters (common on Windows).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

STATE_JS = """
() => {
  const items = [...document.querySelectorAll('[data-reveal],[data-split] .word,[data-stagger] > *')];
  const hidden = items.filter(e => e.getClientRects().length && +getComputedStyle(e).opacity < 0.99);
  const h1 = document.querySelectorAll('h1');
  return {
    title: document.title.trim(), h1: h1.length, total: items.length, hidden: hidden.length,
    kinds: ['reveal','split','stagger','story','tabs','compare','marquee','count','parallax']
      .filter(k => document.querySelector('[data-' + k + ']')),
    broken: [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.getAttribute('src')),
    noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).length,
    wide: document.documentElement.scrollWidth > innerWidth,
    links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
    ids: [...document.querySelectorAll('[id]')].map(e => e.id),
    visibleNav: [...document.querySelectorAll('header a[href], header button, nav a[href], nav button')]
      .filter(e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden')
      .map(e => ({ href: e.getAttribute('href'), button: e.tagName === 'BUTTON' }))
  };
}
"""

SCROLL_JS = """
async () => {
  const step = Math.max(200, innerHeight / 2);
  for (let y = 0; y <= document.body.scrollHeight; y += step) {
    scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 90));
  }
  document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
  await new Promise(r => setTimeout(r, 1800));
}
"""


def local_target(href):
    """Return (file part, anchor) for a link inside the site, or None for outside links."""
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or href.startswith("/"):
        return None
    return unquote(parts.path), parts.fragment


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--min-pages", type=int, default=4)
    ap.add_argument("--no-motion", action="store_true", help="the user asked for a still design")
    ap.add_argument("--report", help="write the findings to this JSON file")
    args = ap.parse_args()

    site = Path(args.folder).resolve()
    pages = sorted(p for p in site.rglob("*.html")
                   if "node_modules" not in p.relative_to(site).parts)
    if not pages or not (site / "index.html").exists():
        sys.exit("FAIL: no index.html in " + str(site))
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("NOT VERIFIED: Playwright is not installed. pip install playwright; playwright install chromium")

    fails, warns, info = [], [], {}
    linked = {}
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            sys.exit("NOT VERIFIED: the screenshot browser did not start. Try: playwright install chromium")
        for path in pages:
            name = path.relative_to(site).as_posix()
            for width in (1440, 390):
                page = browser.new_page(viewport={"width": width, "height": 860}, reduced_motion="no-preference")
                errors = []
                page.on("console", lambda m, e=errors: e.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda exc, e=errors: e.append(str(exc)))
                page.goto(path.as_uri(), wait_until="load")
                first = page.evaluate(STATE_JS)
                page.evaluate(SCROLL_JS)
                last = page.evaluate(STATE_JS)
                tag = f"{name} at {width}"
                if errors:
                    fails.append(f"{tag}: console error: {errors[0][:120]}")
                if last["wide"]:
                    fails.append(f"{tag}: scrolls sideways")
                if last["broken"]:
                    fails.append(f"{tag}: broken images: {', '.join(str(b)[:60] for b in last['broken'][:3])}")
                if not last["title"]:
                    fails.append(f"{tag}: no page title")
                if last["h1"] != 1:
                    fails.append(f"{tag}: needs exactly one h1, has {last['h1']}")
                if last["noAlt"]:
                    fails.append(f"{tag}: {last['noAlt']} images without alt text")
                if not args.no_motion:
                    if first["total"] == 0 or first["hidden"] == 0:
                        fails.append(f"{tag}: no entrance motion detected")
                    elif last["hidden"]:
                        fails.append(f"{tag}: {last['hidden']} items never appeared after scrolling")
                if width == 1440:
                    info[name] = {"motion": first["kinds"]}
                    linked[name] = set()
                    for href in last["links"]:
                        target = local_target(href)
                        if target is None:
                            if href.startswith("/"):
                                warns.append(f"{name}: link {href} starts with / and will not work from a folder")
                            continue
                        file, anchor = target
                        dest = (path.parent / file).resolve() if file else path
                        if not dest.is_file():
                            fails.append(f"{name}: link to missing page {href}")
                            continue
                        if anchor and anchor != "top":
                            html = dest.read_text(encoding="utf-8", errors="ignore")
                            if anchor not in last["ids"] if dest == path else not re.search(
                                    r'id=["\']' + re.escape(anchor) + r'["\']', html):
                                fails.append(f"{name}: link to missing section {href}")
                        if site in dest.parents:
                            linked[name].add(dest.relative_to(site).as_posix())
                elif len(pages) > 1:
                    nav = last["visibleNav"]
                    has_menu = any(n["button"] for n in nav)
                    page_links = {n["href"] for n in nav if n["href"] and ".html" in n["href"]}
                    if not has_menu and len(page_links) < 2:
                        fails.append(f"{tag}: no usable menu on phones")
                page.close()

                if width == 1440 and not args.no_motion:
                    still = browser.new_page(viewport={"width": width, "height": 860}, reduced_motion="reduce")
                    still.goto(path.as_uri(), wait_until="load")
                    state = still.evaluate(STATE_JS)
                    if state["hidden"]:
                        fails.append(f"{name}: reduced motion still hides {state['hidden']} items")
                    still.close()
        browser.close()

    seen, queue = set(), ["index.html"]
    while queue:
        current = queue.pop()
        if current not in seen:
            seen.add(current)
            queue.extend(linked.get(current, ()))
    for name in info:
        if name not in seen:
            fails.append(f"{name}: cannot be reached from the home page")
    if len(pages) < args.min_pages:
        fails.append(f"only {len(pages)} page(s); this job needs at least {args.min_pages}")
    signature = {"story", "tabs", "compare"}
    if not args.no_motion and not any(signature & set(v["motion"]) for v in info.values()):
        warns.append("no scroll story, demo tabs or before and after slider found: check the signature moment")

    for name, value in info.items():
        print(f"page  {name}  motion: {', '.join(value['motion']) or 'none'}")
    for line in warns:
        print("WARN ", line)
    for line in fails:
        print("FAIL ", line)
    verdict = "FAIL" if fails else "PASS"
    print(f"SITE CHECK: {verdict} ({len(pages)} pages, {len(fails)} failures, {len(warns)} warnings)")
    if args.report:
        Path(args.report).write_text(json.dumps(
            {"verdict": verdict, "pages": info, "failures": fails, "warnings": warns}, indent=2), encoding="utf-8")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
