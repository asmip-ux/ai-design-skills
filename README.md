# AI Design Skills

Reusable Claude skills for designers and developers at any company.
A skill is a folder of instructions that teaches Claude one way of working.

## Skills

| Skill | Version | What it does | Get it |
| --- | --- | --- | --- |
| [Product Design Studio](skills/product-design-studio) | 0.2.0 | Takes a brief through research, design direction, Figma, a responsive build and screenshot-based QA | [Download](https://github.com/asmip-ux/ai-design-skills/raw/main/downloads/product-design-studio.skill) |

## What Product Design Studio does

- **Creative direction:** three structurally different options, checks against
  generic AI patterns, and honest pushback on weak decisions
- **Figma:** inspects the file first and reuses its components and tokens
- **Build:** responsive, accessible websites that follow your existing stack
- **Visual QA:** screenshots compared at matching widths, with a report that
  says what was and was not verified

## Install

**Claude app:** download the `.skill` file, open Customize, then Skills, and
upload it. Code execution must be enabled.

**Claude Code:** download the file, unzip it and move the folder into
`.claude/skills` inside your user folder.

Then say, for example: "Use the Product Design Studio. New website for a
neighbourhood bakery."

## Status

Early version (below 1.0). The screenshot scripts have been tested on Linux
against a small test page. It has not yet been run through a full project or
tested on Windows. Figma and other connectors are yours to set up.

## Privacy

This repository holds no client work, project files or credentials. Please do
not include any in an issue or a pull request.

## Updates

[CHANGELOG.md](CHANGELOG.md) and [release notes](release-notes).
