#!/usr/bin/env python3
"""Show which local tools are available. Claude connectors are not visible here."""
import shutil
import subprocess
import sys

# Never crash on a console that cannot print some characters (common on Windows).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")


def version(cmd):
    path = shutil.which(cmd)
    if not path:
        return None
    try:
        out = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=30)
        return (out.stdout or out.stderr).strip().splitlines()[0]
    except Exception as exc:  # report, do not crash
        return f"found but did not run ({exc})"


def main():
    rows = [("Python", sys.version.split()[0])]
    try:
        import PIL
        rows.append(("Pillow (image compare)", PIL.__version__))
    except ImportError:
        rows.append(("Pillow (image compare)", None))
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            p.chromium.launch().close()
        rows.append(("Playwright + Chromium (screenshots)", "ready"))
    except ImportError:
        rows.append(("Playwright + Chromium (screenshots)", None))
    except Exception as exc:
        rows.append(("Playwright + Chromium (screenshots)", None))
        print(f"Playwright is installed but the browser did not start: {exc}\n")
    for label, cmd in (("Node.js", "node"), ("npm", "npm"), ("Git", "git"), ("GitHub CLI (optional)", "gh")):
        rows.append((label, version(cmd)))
    if shutil.which("gh"):
        ok = subprocess.run(["gh", "auth", "status"], capture_output=True).returncode == 0
        rows.append(("GitHub sign-in", "signed in" if ok else None))
    for label, value in rows:
        print(f"{'OK     ' if value else 'MISSING'}  {label}: {value or 'not available'}")


if __name__ == "__main__":
    main()
