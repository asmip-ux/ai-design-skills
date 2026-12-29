#!/usr/bin/env python3
"""Create a project folder from the studio templates. Existing files are never changed.

Usage: python init_project.py <projects-folder> <client-product>
"""
import re
import sys
from pathlib import Path

# Never crash on a console that cannot print some characters (common on Windows).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

TEMPLATES = Path(__file__).resolve().parent.parent / "assets" / "templates"
FOLDERS = ["brief", "research", "design", "site", "qa/reference", "qa/actual", "qa/diff", "docs"]
FILES = {
    "brief/project-brief.md": "project-brief.md",
    "research/research-log.md": "research-log.md",
    "design/direction-board.md": "direction-board.md",
    "docs/decision-log.md": "decision-log.md",
    "qa/qa-report.md": "qa-report.md",
    ".gitignore": "gitignore.txt",
}
HISTORY = (
    "# Studio direction history\n\n"
    "| Project | Layout model | Type | Colour strategy | Imagery | Motion |\n"
    "| --- | --- | --- | --- | --- | --- |\n"
)


def write_new(path, text):
    """Write only if the file does not exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "x", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print(f"created  {path}")
    except FileExistsError:
        print(f"kept     {path}")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    root, name = Path(sys.argv[1]).expanduser(), sys.argv[2]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        sys.exit("Project name must be lowercase letters, numbers and hyphens, like acme-portal")
    project = root / name
    for folder in FOLDERS:
        (project / folder).mkdir(parents=True, exist_ok=True)
    for target, template in FILES.items():
        write_new(project / target, (TEMPLATES / template).read_text(encoding="utf-8"))
    write_new(project / "README.md", f"# {name}\n\nPrivate project. Start with brief/project-brief.md.\n")
    write_new(root / "_studio" / "direction-history.md", HISTORY)
    print(f"Project ready: {project}")


if __name__ == "__main__":
    main()
