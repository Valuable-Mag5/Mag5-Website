"""Makes the three new pictures of the slideshow at the top of the home page, from photographs the owner sent on
28 Nov 2026. Needs OpenCV and numpy.

    python tools/make_hero_slides.py <installed range> <control room> <containers being placed>

Each line below: name on the site, the part used (left, top, right, bottom as a share of the photograph) and a note.
  - The installed range is cut below the roof sign, so the formation's name and badge are not shown.
  - The control room is cut above the phone watermark at the lower edge.
  - The containers being placed: most of the white sky is cut away and the picture is made a little darker, so it
    does not glare next to the other, darker pictures.
The other two pictures of the slideshow, firing-point.jpg and battlefocus.jpg, were already on the site.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "photos"))

SLIDES = [
    ("hero-installed.jpg", (0, 0.385, 1, 0.955), 1.0),      # below the roof sign
    ("hero-control-room.jpg", (0, 0, 1, 0.89), 1.0),        # above the watermark
    ("hero-deployment.jpg", (0, 0.36, 0.80, 0.79), 1.35),   # less sky, darker; the right fifth is cut so the
                                                            # lettering on the container stands clear of the headline
]


def main(paths: list[str]) -> None:
    for path, (name, (l, t, r, b), gamma) in zip(paths, SLIDES):
        im = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            raise SystemExit("cannot read " + path)
        h, w = im.shape[:2]
        im = im[round(t * h):round(b * h), round(l * w):round(r * w)]
        if gamma != 1.0:
            table = (np.linspace(0, 1, 256) ** gamma * 255).astype(np.uint8)
            im = cv2.LUT(im, table)
        if im.shape[1] > 2000:
            im = cv2.resize(im, (2000, round(im.shape[0] * 2000 / im.shape[1])), interpolation=cv2.INTER_AREA)
        ok, buf = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 84])
        buf.tofile(os.path.join(OUT, name))
        print("%-24s %5d x %-5d %4d KB" % (name, im.shape[1], im.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
