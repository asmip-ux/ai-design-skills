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

- "Use the Product Design Studio. Make an animated product website for this app."
  (paste the Figma link)
- "Use the Product Design Studio. New website for a physiotherapy clinic. Here is
  the client's brief."
- "Use the Product Design Studio. Redesign this website: (link). Keep our
  logo and colours."
- "Studio mode: add an invoices screen to this Figma file. Reuse our
  components." (paste the link)
- "Studio mode: build this approved Figma page as a website." (paste the link)
- "Studio mode: check this build against Figma." (link to both)

## Get the best result

Copy this and fill in the blanks:

> Use the Product Design Studio. Make a product website for **[app or product]**.
> Figma: **[link]**. Audience: **[who]**. Main action: **[download, sign up,
> book]**. Pages: **[home, features, how it works, pricing, about, contact]**.
> Motion: **[calm, product or showcase]**. Look: **[light or dark, two sites you
> like]**. Show me three directions before building.

## What you will be asked to approve

1. The brief
2. One of three visual directions, with the page plan and motion level
3. The design, before it is built
4. The QA result
5. Any push to GitHub or anything made public

## Good habits

- Give real content early. Placeholder text hides layout problems.
- Read the "Not tested" part of every QA report before telling a client.
- Do not promise a client identical pixels. Promise a measured comparison with
  listed exceptions.
- Do not paste passwords or keys into the chat.
