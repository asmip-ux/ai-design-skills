# Phase 6: Handoff and GitHub

Handoff always means giving the user the finished files and notes. GitHub is
optional: use this part only when the user wants the work kept there.

## Project layout

`scripts/init_project.py` creates it:

```
<client>-<product>/
  README.md        what it is and how to run it
  brief/           project brief
  research/        research log
  design/          direction board, Figma links
  site/            website code
  qa/              reference, actual, diff, report
  docs/            decision log, handoff notes
  .gitignore
```

## Rules

- Look for an existing repository for this client or product and reuse it.
- Ask before creating a repository or changing visibility. New repositories are
  Private.
- Push only after the user approves. Never force-push.
- Before the first push check: no passwords, keys or `.env` files, no client
  files the team may not store there, no `node_modules`, licences for fonts and
  images.
- Change an existing repository through a branch and a pull request.
- Say a push worked only after reading it back from GitHub (`git ls-remote`
  shows the same commit, or the file is visible in the browser).

## Access

Claude needs GitHub connected in Claude's settings, or the push must run on the
user's computer with their own Git sign-in. The user signs in themselves. Never
ask for a password or token in chat.
