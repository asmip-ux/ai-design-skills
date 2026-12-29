#!/usr/bin/env python3
"""Capture full-page screenshots and key styles at fixed widths (scale 1).

Example:
  python capture_screenshots.py --url http://localhost:3000 --name home --widths 1440 390 --out qa/actual
"""
import argparse
import json
import sys
from pathlib import Path

# Never crash on a console that cannot print some characters (common on Windows).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

STYLE_JS = """
() => [...document.querySelectorAll('h1,h2,h3,h4,p,a,button,input,label,[data-qa]')]
  .filter(e => e.getClientRects().length)
  .slice(0, 200)
  .map(e => {
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    return {
      element: e.tagName.toLowerCase(), qa: e.dataset.qa || null,
      text: (e.innerText || '').trim().slice(0, 60),
      x: Math.round(r.x), y: Math.round(r.y + scrollY),
      width: Math.round(r.width), height: Math.round(r.height),
      fontFamily: s.fontFamily, fontSize: s.fontSize, fontWeight: s.fontWeight,
      lineHeight: s.lineHeight, letterSpacing: s.letterSpacing, color: s.color,
      backgroundColor: s.backgroundColor, padding: s.padding,
      borderRadius: s.borderRadius, boxShadow: s.boxShadow
    };
  })
"""

SCROLL_JS = """
async () => {
  for (let y = 0; y < document.body.scrollHeight; y += innerHeight) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 100));
  }
  scrollTo(0, 0);
  await document.fonts.ready;
}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", required=True, help="web address, or the path of a local HTML file")
    ap.add_argument("--name", required=True, help="page name used in file names")
    ap.add_argument("--widths", type=int, nargs="+", default=[1440, 390])
    ap.add_argument("--height", type=int, default=900, help="window height used for layout")
    ap.add_argument("--wait", type=int, default=500, help="extra wait in milliseconds")
    ap.add_argument("--out", default="qa/actual")
    ap.add_argument("--overwrite", action="store_true", help="replace earlier captures")
    args = ap.parse_args()
    if "://" not in args.url:
        local = Path(args.url).expanduser()
        if local.is_file():
            args.url = local.resolve().as_uri()
        elif local.suffix in (".html", ".htm"):
            sys.exit(f"NOT VERIFIED: there is no file at {args.url}")
        else:
            args.url = "http://" + args.url

    out = Path(args.out)
    targets = [out / f"{args.name}-{w}.png" for w in args.widths]
    existing = [str(t) for t in targets if t.exists()]
    if existing and not args.overwrite:
        sys.exit("Already exists (use --overwrite or another --out): " + ", ".join(existing))
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("NOT VERIFIED: Playwright is not installed. pip install playwright; playwright install chromium")

    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            sys.exit("NOT VERIFIED: the screenshot browser did not start. Try: playwright install chromium")
        for width, target in zip(args.widths, targets):
            page = browser.new_page(viewport={"width": width, "height": args.height},
                                    device_scale_factor=1, reduced_motion="reduce")
            errors = []
            page.on("console", lambda m, e=errors: e.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda exc, e=errors: e.append(str(exc)))
            try:
                response = page.goto(args.url, wait_until="load", timeout=60000)
            except Exception:
                sys.exit(f"NOT VERIFIED: could not open {args.url}. Is the address right and the site running?")
            if response is not None and response.status >= 400:
                sys.exit(f"The page answered with status {response.status}. Nothing captured for {width}.")
            page.evaluate(SCROLL_JS)
            page.wait_for_timeout(args.wait)
            scroll_width = page.evaluate("document.documentElement.scrollWidth")
            page.screenshot(path=str(target), full_page=True, animations="disabled")
            report = {"url": args.url, "width": width, "consoleErrors": errors,
                      "horizontalOverflow": scroll_width > width, "elements": page.evaluate(STYLE_JS)}
            target.with_suffix(".styles.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
            print(f"saved {target}  console errors: {len(errors)}  sideways scroll: {scroll_width > width}")
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
