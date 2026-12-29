# Phase 5: Visual QA

"Pixel-perfect" here means: compared at the same width, every visible difference
is either fixed or listed and accepted, and type, colour and spacing values match
the design. Browsers draw text slightly differently from Figma, so identical
pixels are not a realistic promise. Say this to the user and the client.

## Protocol

In the commands below, replace `scripts/` with the full path to this skill's
scripts folder and run them from the project folder.

1. **Reference images.** Save each Figma frame at 1x as
   `qa/reference/<page>-<width>.png`. Check the image width equals the frame
   width, because screenshot tools may scale large frames down. If the download
   is blocked, ask the user to export the frames as PNG at 1x.
2. **Build images.** Run the capture script (needs Python with Playwright):

   ```
   python scripts/capture_screenshots.py --url http://localhost:3000 --name home --widths 1440 390 --out qa/actual
   ```

3. **Compare.** For each width:

   ```
   python scripts/compare_screens.py qa/reference/home-1440.png qa/actual/home-1440.png --out qa/diff
   ```

   | Script verdict | Meaning | What to do |
   | --- | --- | --- |
   | MATCH | No differing areas found | Still check values in step 5 |
   | REVIEW | Small differing areas | Look at each one |
   | DIFFERENT | Large difference or height mismatch | Fix and repeat |
   | CANNOT COMPARE | Widths differ | Re-export at the right width |

4. **Look.** Open every `-side-by-side.png` and `-diff.png`. The percentage
   hides small but important faults on long pages, so judge each boxed area.
5. **Check values.** The script tolerates tiny colour shifts. Compare the
   captured `.styles.json` with Figma variables for font family, size, weight,
   line height, colour, padding, radius and shadow.
6. **Log each issue** as spacing, typography, alignment, colour, image, shadow or
   component, with severity: Blocker (broken or unusable), Major (clearly
   visible), Minor (visible on close inspection).
7. **Fix and repeat** from step 2. Re-check every width after a fix. After five
   rounds, report what remains and why instead of looping.
8. **Also check** hover and focus states, console errors, sideways scroll,
   keyboard use and long or missing content.

## Website check

Run this before the screenshot comparison, and always for websites:

```
python scripts/check_site.py site --min-pages 4 --report qa/site-check.json
```

It opens every page at 1440 and 390 and fails on broken links or images,
sideways scroll, a missing phone menu, pages that cannot be reached, motion that
never runs or content that stays hidden. Use `--min-pages 1` or `--no-motion`
only when the user asked for that. A PASS says the basics work. It does not say
the design is good, so look at every page yourself and watch the motion.

The check reads HTML files and recognises motion from the studio motion kit.

- For a framework app (React, Next.js, Astro), point it at the static export or
  build folder. If there is none, mark this check NOT RUN and use the screenshot
  steps on the running app.
- If the site animates with another library, add `--no-motion` and confirm the
  motion and reduced motion by watching the pages. Say that this was by eye.

## Report

Write `qa/qa-report.md` from the template. One status per page and width:

- **PASS**: compared this session, no open differences
- **PASS WITH ACCEPTED DIFFERENCES**: each listed, with who accepted it
- **FAIL**: open Blocker or Major issues
- **NOT VERIFIED**: no comparison ran, or there was no reference

If screenshots cannot be captured or compared here, the status is NOT VERIFIED.
A review by eye is useful but must be labelled "reviewed by eye, not compared".
