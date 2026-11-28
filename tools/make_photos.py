"""Makes src/assets/photos from the pictures inside the 2026 brochure (MAG5-Brochure_2026_V4.pdf).

    pdfimages -j -p MAG5-Brochure_2026_V4.pdf <folder>/im
    python tools/make_photos.py <folder>

Each line below: file taken out of the brochure, name on the site, the part used (left, top, right, bottom as a share
of the picture) and the width on the site. Phone watermarks at the lower edge are cut off. The picture of the
installed range is cut below the roof sign, so the formation's name and badge are not shown.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "photos"))

PHOTOS = [
    ("im-003-011.jpg", "firing-point.jpg", (0, 0, 1, 0.885), 2000),          # firer at the booth, MAG5 panel
    ("im-005-016.jpg", "firing-at-targets.jpg", (0, 0, 0.327, 1), 628),      # firer and the projected targets
    ("im-005-016.jpg", "control-room-view.jpg", (0.334, 0.10, 0.661, 0.93), 628),   # lanes seen from the control room
    ("im-007-021.jpg", "two-lanes.jpg", (0, 0, 1, 1), 701),                  # two firers, two lanes
    ("im-007-023.jpg", "csr-120.jpg", (0, 0, 1, 1), 1302),
    ("im-007-027.jpg", "ctsr.jpg", (0, 0, 1, 1), 1570),
    ("im-007-029.jpg", "battlefocus.jpg", (0, 0, 1, 0.93), 1600),            # laser simulator room
    ("im-012-042.jpg", "control-room.jpg", (0, 0, 1, 1), 691),
    ("im-012-044.jpg", "firer-display.jpg", (0, 0, 1, 1), 691),
    ("im-012-046.jpg", "acoustic.jpg", (0, 0, 1, 1), 691),
    ("im-013-050.jpg", "bullet-trap.jpg", (0, 0, 1, 0.9), 1066),
    ("im-013-052.jpg", "ventilation.jpg", (0, 0, 1, 1), 691),
    ("im-013-054.jpg", "target-end.jpg", (0, 0, 1, 1), 691),
    ("im-013-056.jpg", "scenario.jpg", (0, 0, 1, 1), 885),
    ("im-014-060.jpg", "instructor-desk.jpg", (0, 0, 1, 0.9), 1605),
    ("im-015-068.jpg", "software-program.jpg", (0, 0, 1, 1), 691),
    ("im-015-070.jpg", "software-reports.jpg", (0, 0, 1, 1), 1234),
    ("im-015-072.jpg", "terrains.jpg", (0, 0, 1, 1), 691),
    ("im-018-095.jpg", "installed-range.jpg", (0, 0.50, 1, 1), 1230),        # below the roof sign
    ("im-001-000.jpg", "range-exterior-2026.jpg", (0, 0, 1, 1), 2000),
]


def main(folder: str) -> None:
    os.makedirs(OUT, exist_ok=True)
    for src, name, (l, t, r, b), width in PHOTOS:
        im = cv2.imdecode(np.fromfile(os.path.join(folder, src), dtype=np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            raise SystemExit("cannot read " + src)
        h, w = im.shape[:2]
        im = im[round(t * h):round(b * h), round(l * w):round(r * w)]
        if im.shape[1] > width:
            im = cv2.resize(im, (width, round(im.shape[0] * width / im.shape[1])), interpolation=cv2.INTER_AREA)
        ok, buf = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 86])
        buf.tofile(os.path.join(OUT, name))
        print("%-26s %5d x %-5d %4d KB" % (name, im.shape[1], im.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
