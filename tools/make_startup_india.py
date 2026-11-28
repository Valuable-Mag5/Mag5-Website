"""Makes src/assets/brand/startup-india.png from the #startupindia mark printed in the 2026 brochure
(MAG5-Brochure_2026_V4.pdf, the certificates page, page 17 of the file). Needs OpenCV and numpy.

    pdfimages -f 17 -l 17 -png -p MAG5-Brochure_2026_V4.pdf <folder>/im
    python tools/make_startup_india.py <folder>/im-017-006.png <folder>/im-017-007.png

The first file holds the colours, the second says which parts are see-through. The two are joined and cut to the
outline of the mark. Colours and shape are not changed.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "brand", "startup-india.png"))


def load(path: str, flag: int):
    im = cv2.imdecode(np.fromfile(path, dtype=np.uint8), flag)
    if im is None:
        raise SystemExit("cannot read " + path)
    return im


def main(colour_path: str, mask_path: str) -> None:
    colour = load(colour_path, cv2.IMREAD_COLOR)
    alpha = load(mask_path, cv2.IMREAD_GRAYSCALE)
    if colour.shape[:2] != alpha.shape[:2]:
        raise SystemExit("the two files are not the same size")
    ys, xs = np.where(alpha > 20)
    pad = 4
    y0, y1 = max(0, ys.min() - pad), min(alpha.shape[0], ys.max() + 1 + pad)
    x0, x1 = max(0, xs.min() - pad), min(alpha.shape[1], xs.max() + 1 + pad)
    out = np.dstack([colour[y0:y1, x0:x1], alpha[y0:y1, x0:x1]])
    ok, buf = cv2.imencode(".png", out, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    buf.tofile(OUT)
    print("%s  %d x %d  %d KB" % (os.path.basename(OUT), out.shape[1], out.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
