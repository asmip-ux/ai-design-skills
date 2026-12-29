# Product Design Studio: user guide

You do not need to write code.

## Turn it on (once)

**Claude app (web or desktop)**

1. Download `downloads/product-design-studio.zip` from the repository. Do not
   unzip it.
2. Turn on code execution: Settings, then Capabilities. On a team account an
   admin may need to do this.
3. Upload the file. Claude has two layouts, so use the one you see:
   - **Plugins** in the sidebar, then **Add**, then **Upload plugin**
   - **Customize**, then **Skills**, then **+**, **Create skill**, **Upload a
     skill**
4. Check that the skill is switched on. Set it up on the web or desktop app.

If there is no upload option, ask your Claude admin.

**Claude Code (including inside Cursor)**

1. Download the same ZIP file and unzip it.
2. Move the `product-design-studio` folder into `.claude/skills` inside
   your user folder.
3. Restart Claude Code.

## Connect your tools

Each person connects their own: Figma and Mobbin in Claude's connector settings,
and GitHub if you want Claude to work with repositories. The studio tells you
what is missing when it starts.

## Pick your starting line

Copy the line that matches what you have.

| You have | Say |
| --- | --- |
| Only an idea | "Use the Product Design Studio. I have an idea for [product] for [people]. Make a website." |
| Content, no design | "Use the Product Design Studio. Here is my content. Make a website from it." (attach it) |
| Figma app screens | "Use the Product Design Studio. Here is my app in Figma: [link]. Make its website." |
| Figma website design | "Use the Product Design Studio. Build this Figma design as a website: [link]" |
| Figma and content | "Use the Product Design Studio. Use this Figma file [link] and this content to make the website." |
| An old website | "Use the Product Design Studio. Redesign this website: [link]" |
| A build to check | "Use the Product Design Studio. Check this website against this Figma design: [links]" |
| More app screens | "Use the Product Design Studio. Add [screen] to this Figma file: [link]" |

You do not need everything ready. The studio marks its guesses so you can fix
them.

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
3. For websites, all the page text
4. The design, before it is built
5. The QA result
6. Any push to GitHub or anything made public

## Good habits

- Give real content early. Placeholder text hides layout problems.
- Read the "Not tested" part of every QA report before telling a client.
- Do not promise a client identical pixels. Promise a measured comparison with
  listed exceptions.
- Do not paste passwords or keys into the chat.
