#!/usr/bin/env python3
"""Compare a Figma reference image with a build screenshot of the same width.

Usage: python compare_screens.py reference.png actual.png --out qa/diff
Exit code: 0 MATCH, 1 REVIEW or DIFFERENT, 2 CANNOT COMPARE.
"""
import argparse
import json
import sys
from pathlib import Path

# Never crash on a console that cannot print some characters (common on Windows).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

try:
    from PIL import Image, ImageChops, ImageDraw
except ImportError:
    print("CANNOT COMPARE: Pillow is not installed (pip install pillow)")
    sys.exit(2)

CELL = 16  # size in pixels of the blocks used to group differences


def load(path):
    image = Image.open(path).convert("RGBA")
    base = Image.new("RGBA", image.size, "white")
    return Image.alpha_composite(base, image).convert("RGB")


def pad(image, height):
    canvas = Image.new("RGB", (image.width, height), (255, 0, 255))
    canvas.paste(image, (0, 0))
    return canvas


def regions(mask, min_pixels):
    """Group neighbouring cells that contain differences into boxes."""
    hot = set()
    for top in range(0, mask.height, CELL):
        for left in range(0, mask.width, CELL):
            box = (left, top, min(left + CELL, mask.width), min(top + CELL, mask.height))
            if mask.crop(box).histogram()[255] >= min_pixels:
                hot.add((left // CELL, top // CELL))
    found = []
    while hot:
        stack = [hot.pop()]
        cells = list(stack)
        while stack:
            x, y = stack.pop()
            for near in ((x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                if near in hot:
                    hot.remove(near)
                    stack.append(near)
                    cells.append(near)
        xs, ys = [c[0] for c in cells], [c[1] for c in cells]
        found.append({"x": min(xs) * CELL, "y": min(ys) * CELL,
                      "width": min((max(xs) + 1) * CELL, mask.width) - min(xs) * CELL,
                      "height": min((max(ys) + 1) * CELL, mask.height) - min(ys) * CELL})
    return sorted(found, key=lambda r: (r["y"], r["x"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reference")
    ap.add_argument("actual")
    ap.add_argument("--out", default="qa/diff")
    ap.add_argument("--tolerance", type=int, default=8, help="colour difference ignored per channel (0-255)")
    ap.add_argument("--threshold", type=float, default=1.0, help="percent of differing pixels treated as DIFFERENT")
    ap.add_argument("--height-tolerance", type=int, default=2)
    ap.add_argument("--min-pixels", type=int, default=4, help="differing pixels needed to flag a block")
    args = ap.parse_args()

    for path in (args.reference, args.actual):
        if not Path(path).is_file():
            print(f"CANNOT COMPARE: there is no image at {path}")
            sys.exit(2)
    try:
        ref, act = load(args.reference), load(args.actual)
    except OSError:
        print("CANNOT COMPARE: one of the files is not a readable image")
        sys.exit(2)
    if ref.width != act.width:
        print(f"CANNOT COMPARE: reference is {ref.width}px wide, build is {act.width}px wide")
        sys.exit(2)

    height = max(ref.height, act.height)
    ref_p, act_p = pad(ref, height), pad(act, height)
    channels = ImageChops.difference(ref_p, act_p).split()
    worst = ImageChops.lighter(ImageChops.lighter(channels[0], channels[1]), channels[2])
    mask = worst.point(lambda v: 255 if v > args.tolerance else 0)
    # rows that exist in only one image always count as different
    if ref.height != act.height:
        ImageDraw.Draw(mask).rectangle([0, min(ref.height, act.height), ref.width, height], fill=255)

    percent = 100.0 * mask.histogram()[255] / (ref.width * height)
    boxes = regions(mask, args.min_pixels)
    height_diff = act.height - ref.height
    if abs(height_diff) > args.height_tolerance or percent > args.threshold:
        verdict = "DIFFERENT"
    elif boxes:
        verdict = "REVIEW"
    else:
        verdict = "MATCH"

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = Path(args.actual).stem
    overlay = Image.composite(Image.new("RGB", act_p.size, (255, 0, 0)),
                              Image.blend(act_p, Image.new("RGB", act_p.size, "white"), 0.6), mask)
    draw = ImageDraw.Draw(overlay)
    for number, box in enumerate(boxes, 1):
        x, y = box["x"], box["y"]
        draw.rectangle([x, y, x + box["width"] - 1, y + box["height"] - 1], outline=(0, 0, 255), width=2)
        draw.text((x + 3, y + 3), str(number), fill=(0, 0, 255))
    overlay.save(out / f"{stem}-diff.png")
    side = Image.new("RGB", (ref.width * 2 + 24, height), (40, 40, 40))
    side.paste(ref_p, (0, 0))
    side.paste(act_p, (ref.width + 24, 0))
    side.save(out / f"{stem}-side-by-side.png")
    result = {"verdict": verdict, "mismatchPercent": round(percent, 3), "heightDifference": height_diff,
              "tolerance": args.tolerance, "threshold": args.threshold,
              "reference": args.reference, "actual": args.actual, "regions": boxes}
    (out / f"{stem}-result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"{verdict}: {percent:.3f}% differ, height difference {height_diff}px, {len(boxes)} area(s). Files in {out}")
    sys.exit(0 if verdict == "MATCH" else 1)


if __name__ == "__main__":
    main()
