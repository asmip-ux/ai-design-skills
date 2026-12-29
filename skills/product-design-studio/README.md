# Product Design Studio: user guide

You do not need to write code.

## Turn it on (once)

**Claude app (web or desktop)**

1. Download `downloads/product-design-studio.skill` from the repository.
2. Open Customize, then Skills, and upload the file. If the picker only accepts
   ZIP files, rename a copy to end in `.zip`.
3. Switch the skill on. Code execution must be enabled. If you cannot find
   these options, ask your Claude admin.

**Claude Code (including inside Cursor)**

1. Download the same file and unzip it.
2. Move the `product-design-studio` folder into `.claude/skills` inside
   your user folder.
3. Restart Claude Code.

## Connect your tools

Each person connects their own: Figma and Mobbin in Claude's connector settings,
and GitHub if you want Claude to work with repositories. The studio tells you
what is missing when it starts.

## Start a project

Say "Use the Product Design Studio" and describe the job. Examples:

- "Use the Product Design Studio. New website for a physiotherapy clinic. Here is
  the client's brief."
- "Studio mode: add an invoices screen to this Figma file. Reuse our
  components." (paste the link)
- "Studio mode: build this approved Figma page as a website." (paste the link)
- "Studio mode: check this build against Figma." (link to both)

## What you will be asked to approve

1. The brief
2. One of three visual directions
3. The design, before it is built
4. The QA result
5. Any push to GitHub or anything made public

## Good habits

- Give real content early. Placeholder text hides layout problems.
- Read the "Not tested" part of every QA report before telling a client.
- Do not promise a client identical pixels. Promise a measured comparison with
  listed exceptions.
- Do not paste passwords or keys into the chat.
