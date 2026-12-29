# Phase 4: Build

## Choose the stack

If a codebase exists, follow its stack and conventions. Otherwise:

| Need | Default |
| --- | --- |
| Quick prototype or single page | Plain HTML, CSS and a little JavaScript |
| Marketing or content site | Astro, or Next.js with static output, plus Tailwind CSS |
| Web app or dashboard | Next.js, React, TypeScript, Tailwind CSS, shadcn/ui |

Tell the user the choice and the reason in one sentence. Check current official
documentation before using a library version you are unsure of. Ask before
installing software on their computer.

## Keep design and code aligned

- Turn Figma variables into CSS custom properties or theme tokens first. No
  one-off values where a token exists.
- Build shared components to mirror Figma component names and variants.
- Export images and icons from Figma. If an asset cannot be fetched, use a
  labelled placeholder and list it.
- Use only fonts the client may license for web use.
- If the design cannot be built as drawn, say so and propose the nearest option.

## Quality floor

- Semantic HTML, keyboard access, visible focus, alt text, WCAG 2.2 AA contrast
- Works at 390, 768 and 1440, with no sideways scroll at 320
- Respects reduced motion
- Targets: Largest Contentful Paint under 2.5 s, Cumulative Layout Shift under
  0.1, Interaction to Next Paint under 200 ms. Report them only if measured.
- Build completes and the browser console is free of errors before QA

Widths with no Figma frame are your design judgement. List them so the designer
can review them.
