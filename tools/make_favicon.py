"""Makes the tab picture (favicon) from the MAG5 logo: the four large letters M A G 5 in their red and amber,
without the small line "Innovations Pvt Ltd", which cannot be read at that size. Needs OpenCV and numpy.

    python tools/make_favicon.py

Reads src/assets/brand/mag5-logo.svg and writes, next to it:
  favicon-mag5.svg   for browsers that take a vector tab picture
  favicon-mag5.png   192 x 192, for the others
The background is see-through, so the letters can be as wide as the square allows.
"""
from __future__ import annotations

import os
import re

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "brand"))
LETTER_COLOURS = ("#ec1c24", "#e4a826")          # the red and the amber of the large letters
SIDE = 100.0                                     # the square the letters are placed in
MARGIN = 3.0


def letters():
    text = open(os.path.join(BRAND, "mag5-logo.svg"), encoding="utf-8").read()
    found = re.findall(r'<path fill="(#[0-9a-fA-F]{6})" d="([^"]+)"', text)
    return [(fill.lower(), d) for fill, d in found if fill.lower() in LETTER_COLOURS]


def outlines(d: str):
    """The closed outlines of one path as lists of points. The logo uses only M, L, C and Z with absolute numbers."""
    tokens = re.findall(r"[MLCZ]|-?\d+\.?\d*", d)
    out, current, i = [], [], 0
    while i < len(tokens):
        t = tokens[i]
        if t == "M":
            if current:
                out.append(current)
            current = [(float(tokens[i + 1]), float(tokens[i + 2]))]
            i += 3
        elif t == "L":
            current.append((float(tokens[i + 1]), float(tokens[i + 2])))
            i += 3
        elif t == "C":
            p0 = np.array(current[-1])
            p1, p2, p3 = (np.array((float(tokens[i + k]), float(tokens[i + k + 1]))) for k in (1, 3, 5))
            for s in np.linspace(0, 1, 17)[1:]:
                current.append(tuple((1 - s) ** 3 * p0 + 3 * (1 - s) ** 2 * s * p1 + 3 * (1 - s) * s ** 2 * p2 + s ** 3 * p3))
            i += 7
        elif t == "Z":
            i += 1
        else:
            raise SystemExit("unexpected part of a path: " + t)
    if current:
        out.append(current)
    return [o for o in out if len(o) > 2]


def main() -> None:
    parts = [(fill, d, outlines(d)) for fill, d in letters()]
    if len(parts) != 4:
        raise SystemExit("expected the four large letters, found %d" % len(parts))
    pts = np.array([p for _, _, outs in parts for o in outs for p in o])
    x0, y0 = pts.min(axis=0)
    x1, y1 = pts.max(axis=0)
    scale = (SIDE - 2 * MARGIN) / (x1 - x0)
    dx = MARGIN - x0 * scale
    dy = (SIDE - (y1 - y0) * scale) / 2 - y0 * scale

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" role="img" aria-label="MAG5">' % (SIDE, SIDE),
           '<g transform="translate(%.3f %.3f) scale(%.4f)">' % (dx, dy, scale)]
    svg += ['<path fill="%s" d="%s"/>' % (fill, d) for fill, d, _ in parts]
    svg += ["</g>", "</svg>"]
    with open(os.path.join(BRAND, "favicon-mag5.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(svg) + "\n")

    big = 192 * 8                                 # drawn large, then reduced, for smooth edges
    k = big / SIDE
    canvas = np.zeros((big, big, 4), np.uint8)
    for fill, _, outs in parts:
        r, g, b = (int(fill[n:n + 2], 16) for n in (1, 3, 5))
        mask = np.zeros((big, big), np.uint8)
        polys = [np.round((np.array(o) * scale + (dx, dy)) * k).astype(np.int32) for o in outs]
        cv2.fillPoly(mask, polys, 255)            # outlines inside outlines become holes (the A)
        canvas[mask > 0] = (b, g, r, 255)
    small = cv2.resize(canvas, (192, 192), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".png", small, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    buf.tofile(os.path.join(BRAND, "favicon-mag5.png"))
    print("favicon-mag5.svg and favicon-mag5.png written; letters %.0f x %.0f in a %g square" % (
        (x1 - x0) * scale, (y1 - y0) * scale, SIDE))


if __name__ == "__main__":
    main()
