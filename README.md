# AI Design Skills

Reusable Claude skills for designers and developers at any company.
A skill is a folder of instructions that teaches Claude one way of working.

## Skills

| Skill | Version | What it does | Get it |
| --- | --- | --- | --- |
| [Product Design Studio](skills/product-design-studio) | 0.5.0 | Takes an idea, your content, a Figma design or an existing website to an animated, multi-page product website with screenshot-based QA | [Download ZIP](https://github.com/asmip-ux/ai-design-skills/raw/main/downloads/product-design-studio.zip) |

## What Product Design Studio does

- **Creative direction:** three structurally different options, checks against
  generic AI patterns, and honest pushback on weak decisions
- **Figma:** inspects the file first and reuses its components and tokens
- **Product websites:** 4 to 6 linked pages with working product demos
- **Website redesign:** records the current site, agrees the text, then compares
  before and after
- **Motion:** a small animation kit that respects reduced motion
- **Build:** responsive, accessible websites that follow your existing stack
- **Visual QA:** screenshots compared at matching widths, with a report that
  says what was and was not verified

## Install

**Claude app (web or desktop):** download the ZIP and do not unzip it. Turn on
code execution under Settings, then Capabilities. Then upload the file using the
layout you see:

- **Plugins**, then **Add**, then **Upload plugin**
- **Customize**, then **Skills**, then **+**, **Create skill**, **Upload a skill**

**Claude Code:** unzip the file and move the folder into `.claude/skills` inside
your user folder.

Then say "Use the Product Design Studio" and what you have: an idea, your
content, a Figma link or an old website. The [user
guide](skills/product-design-studio/README.md) has a line to copy for each.

## Status

Early version (below 1.0). The scripts have been tested on Linux in Chromium,
including missing files and pages. Version 0.5.0 has not yet been tried by a new
user or run through a full redesign project, and is not tested on a real Windows
or Mac computer, or on Safari or Firefox. Figma and other connectors are yours to
set up.

## Privacy

This repository holds no client work, project files or credentials. Please do
not include any in an issue or a pull request.

## Updates

[CHANGELOG.md](CHANGELOG.md) and [release notes](release-notes).
