"""Makes src/assets/brand/make-in-india-white.png from the Make in India mark printed in the 2026 brochure
(MAG5-Brochure_2026_V4.pdf, the certificates page, page 17 of the file). Needs OpenCV and numpy.

    pdfimages -f 17 -l 17 -png -p MAG5-Brochure_2026_V4.pdf <folder>/im
    python tools/make_make_in_india.py <folder>/im-017-010.png

The mark in the brochure is black on white. The site is dark, so black becomes white and white becomes see-through.
The shape is not redrawn or changed, only cut to its outline.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "brand", "make-in-india-white.png"))


def main(path: str) -> None:
    grey = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_GRAYSCALE)
    if grey is None:
        raise SystemExit("cannot read " + path)
    alpha = 255 - grey                                   # black of the mark = solid, white = see-through
    ys, xs = np.where(alpha > 20)
    pad = 6
    y0, y1 = max(0, ys.min() - pad), min(grey.shape[0], ys.max() + 1 + pad)
    x0, x1 = max(0, xs.min() - pad), min(grey.shape[1], xs.max() + 1 + pad)
    alpha = alpha[y0:y1, x0:x1]
    out = np.full(alpha.shape + (4,), 255, np.uint8)
    out[:, :, 3] = alpha
    ok, buf = cv2.imencode(".png", out, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    buf.tofile(OUT)
    print("%s  %d x %d  %d KB" % (os.path.basename(OUT), out.shape[1], out.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
