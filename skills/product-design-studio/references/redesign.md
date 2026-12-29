# Website redesign

Read this when a website already exists and the user wants it redesigned or
improved. A redesign that looks better but loses pages, content, forms or search
traffic is a failed redesign, so understand the old site before designing.

## 1. Look at the current site

- Get the link, the code or the files. Open every page that the menu and footer
  reach, and capture each at 1440 and 390 with `scripts/capture_screenshots.py`
  into `qa/before/`.
- If the site cannot be opened from here, try a connected browser. Failing that,
  ask for screenshots or a PDF. Never describe a page you have not seen.

## 2. Write an inventory

One table in `brief/current-site.md`:

| Page and address | Job | Keep | Problems | New home |
| --- | --- | --- | --- | --- |

Also list what must survive: forms and where they send, sign-in, store links,
page titles and descriptions, tracking tools, legal pages and contact details.
Mark what cannot be seen from outside and ask the owner.

## 3. Review from three sides

Report the problems in order of harm, in plain words.

- **Business analyst:** can a visitor complete the main action? Which steps,
  pages or answers are missing?
- **Designer:** hierarchy, reading ease, consistency, phone layout,
  accessibility. Name what already works.
- **Client:** would I trust this? Is anything outdated, unproven or
  embarrassing?

## 4. Ask one short batch of questions

Why redesign now, what must stay (brand, pages, wording), who it is for, the
one main action, and two or three sites they like. Ask only what is not already
answered.

## 5. Agree the text, then the look

- Draft the text for every page, marked **kept**, **rewritten**, **new** or
  **removed**. Get approval before designing.
- Show two or three directions on the home page opening, each keeping the brand
  unless the user wants it changed. The user picks one.

## 6. Build safely

Build in a new folder or branch. Never change the live site or the only copy of
its code.

## 7. Compare and hand over

- Put before and after screenshots side by side for each page.
- Check every row of the inventory: each old page has a new home, each form and
  link still works or is listed as not connected.
- If addresses change, give the developer a redirect list (old to new).
- Going live is the owner's or developer's step. List what they must check.
