"""Makes src/assets/brand/cert-iso-13485.png from the ISO 13485 badge picture the owner supplied (28 Nov 2026).
Needs OpenCV and numpy.

    python tools/make_iso13485.py <the supplied picture>

The picture has a white background. The white around the badge becomes see-through so the badge can stand on the
dark site; the badge itself is not changed.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "brand", "cert-iso-13485.png"))


def main(path: str) -> None:
    im = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("cannot read " + path)
    h, w = im.shape[:2]
    # everything near-white that is joined to the edge of the picture is background
    near_white = (im.min(axis=2) > 222).astype(np.uint8)
    count, labels = cv2.connectedComponents(near_white, connectivity=4)
    edge = set(labels[0, :]) | set(labels[-1, :]) | set(labels[:, 0]) | set(labels[:, -1])
    background = np.isin(labels, [n for n in edge if n != 0]) & (near_white == 1)
    solid = (~background).astype(np.uint8)
    # keep the badge only (the largest piece), drop specks and the faint shadow under it
    count, labels, stats, _ = cv2.connectedComponentsWithStats(solid, connectivity=8)
    biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    solid = (labels == biggest).astype(np.uint8) * 255
    alpha = cv2.GaussianBlur(solid, (0, 0), 0.8)          # soften the cut edge
    ys, xs = np.where(alpha > 20)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    out = np.dstack([im[y0:y1, x0:x1], alpha[y0:y1, x0:x1]])
    ok, buf = cv2.imencode(".png", out, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    buf.tofile(OUT)
    print("%s  %d x %d  %d KB" % (os.path.basename(OUT), out.shape[1], out.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
