"""Makes the first picture of the home page slideshow: the firer at the bench, seen from behind, with the lane ahead,
the firer's display on the left and the MAG5 panel on the right. Needs OpenCV and numpy.

    python tools/make_hero_firing_point.py "<120ft 3 Lane shooting range_High Resolution.mp4>"

On 28 Nov 2026 the owner pasted a small picture of this view (1050 x 541) and asked for it in the slideshow. The
owner's range video has the same view in full size, so the picture is taken from the video: one sharp frame just
after the scene starts, turned 4 degrees to stand level, and cut to the largest upright rectangle.
"""
from __future__ import annotations

import math
import os
import sys

import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "photos", "hero-firing-point.jpg"))

FRAME = 5933        # counted from 0
TURN = 4.0          # degrees clockwise


def main(video: str) -> None:
    clip = cv2.VideoCapture(video)
    clip.set(cv2.CAP_PROP_POS_FRAMES, FRAME)
    ok, im = clip.read()
    if not ok:
        raise SystemExit("cannot read frame %d of %s" % (FRAME, video))
    h, w = im.shape[:2]
    turn = cv2.getRotationMatrix2D((w / 2, h / 2), -TURN, 1.0)
    im = cv2.warpAffine(im, turn, (w, h), flags=cv2.INTER_LANCZOS4)
    t = math.radians(TURN)
    inner_h = h / (math.cos(t) + (w / h) * math.sin(t))
    inner_w = inner_h * w / h
    x0, y0 = int((w - inner_w) / 2), int((h - inner_h) / 2)
    im = im[y0:y0 + int(inner_h), x0:x0 + int(inner_w)]
    ok, buf = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 86])
    buf.tofile(OUT)
    print("%-24s %5d x %-5d %4d KB" % (os.path.basename(OUT), im.shape[1], im.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
