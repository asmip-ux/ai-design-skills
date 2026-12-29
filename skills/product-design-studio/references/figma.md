# Phase 3: Figma

## Connect correctly

- Take the file key and node id from the Figma link.
- Call `create_session` before other file tools when the connector offers it.
- Load `figma:figma-use` before writing with `use_figma`,
  `figma:figma-design-to-code` before `get_design_context`, and
  `figma:figma-create-new-file` before creating a file, when installed.
- For a new file, ask which team it belongs in if there is more than one.

## Inspect before anything else

1. `get_metadata` for pages and frames, `get_screenshot` for how they look
2. `get_variable_defs` for colour, type and spacing tokens
3. `get_libraries` and `search_design_system` for existing components
4. Note grid, spacing steps, type scale, radii, shadows, icon set, naming

Report a short inventory: what exists, what you will reuse and what is missing.
Read the frames you need, not the whole file, because the connector has usage
limits.

## Reuse before creating

- Use component instances, variables and styles. Do not detach to restyle.
- Create a component only when nothing fits, name it in the file's own style and
  record why.
- If the existing design has a problem outside your task, report it. Do not
  quietly fix it.

## Safe editing

- Ask before changing existing frames.
- Put new work on a new page named `Studio - <topic> - <date>`.
- Save a named version first when the connector offers it.

## Build quality

Auto layout, sensible constraints, bound variables, meaningful layer names, at
least a 1440 and a 390 frame for each page, and hover, focus, empty, loading and
error states where they apply. Screenshot your own frames and fix what you see
before asking for approval.

## Without the connector

Say Figma is not connected. Ask for PNG exports at 1x with each frame's width,
plus any tokens or a style guide. Offer HTML mockups for review.
