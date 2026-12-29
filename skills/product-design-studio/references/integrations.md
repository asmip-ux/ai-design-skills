# Capability check

Check what the job needs, with a harmless read call. Tools differ between the
Claude app, Claude Code and each employee's account, so never assume.

| Capability | How to check | If missing |
| --- | --- | --- |
| Figma | `whoami` on the Figma connector | Ask for PNG exports, offer HTML mockups |
| Mobbin | List saved collections | Use web search and public galleries |
| Web search and fetch | One search | Ask the user for references and say research is limited |
| Browser | List connected browsers or open a tab | Ask for screenshots |
| Run code | `python scripts/check_environment.py` | Design and specify only, QA is NOT VERIFIED |
| Screenshot capture | Same script, Playwright line | Ask before installing: `pip install playwright pillow` then `playwright install chromium` |
| GitHub | List repositories with the GitHub tools, or `gh auth status` | Guide the user to connect GitHub, see `github.md` |

A cloud session cannot open a website running only on the user's own computer.
Either build and test in the cloud session, or run the work in Claude Code on
that computer.

Report in plain words, for example: "Figma and Mobbin work. GitHub is not
connected, so I will prepare the files and you publish them."
