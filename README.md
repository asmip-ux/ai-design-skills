# AI Design Skills

Reusable Claude skills for designers and developers at any company.
A skill is a folder of instructions that teaches Claude one way of working.

## Skills

| Skill | Version | What it does | Get it |
| --- | --- | --- | --- |
| [Product Design Studio](skills/product-design-studio) | 0.4.0 | Takes a brief, a Figma app design or an existing website to an animated, multi-page product website with screenshot-based QA | [Download](https://github.com/asmip-ux/ai-design-skills/raw/main/downloads/product-design-studio.skill) |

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

**Claude app:** download the `.skill` file, open Customize, then Skills, and
upload it. Code execution must be enabled.

**Claude Code:** download the file, unzip it and move the folder into
`.claude/skills` inside your user folder.

Then say, for example: "Use the Product Design Studio. Make an animated
product website for this app." and paste the Figma link.

## Status

Early version (below 1.0). The scripts and the motion kit have been tested on
Linux in Chromium with small test pages. Version 0.4.0, including the redesign
mode, has not yet been run through a full project, or tested on Windows, Safari
or Firefox. Figma and other connectors are yours to set up.

## Privacy

This repository holds no client work, project files or credentials. Please do
not include any in an issue or a pull request.

## Updates

[CHANGELOG.md](CHANGELOG.md) and [release notes](release-notes).
