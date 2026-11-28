"""Makes the three owner's pictures of the slideshow at the top of the home page, from photographs the owner sent
on 28 Nov 2026. Needs OpenCV and numpy.

    python tools/make_hero_slides.py <installed range> <instructor at the desk> <containers being placed>

Each entry below: name on the site, the part used (left, top, right, bottom as a share of the photograph) and what
else is done to it.
  - The installed range is cut below the roof sign, so the formation's name and badge are not shown.
  - The instructor at the desk is the brochure photograph already on the site, src/assets/photos/control-room.jpg
    (691 x 497; the owner pasted a smaller copy of it on 28 Nov 2026 to ask for it here). The camera screen in the
    top corner is cut away, the faces of the two soldiers behind the glass are softened so they cannot be
    recognised, and the picture is enlarged; it stays a little soft. Ask the owner for the full-size photograph.
  - The containers being placed: most of the white sky is cut away and the picture is made a little darker, so it
    does not glare next to the other, darker pictures.
The other two pictures of the slideshow: hero-firing-point.jpg is made by make_hero_firing_point.py, and
battlefocus.jpg was already on the site.
"""
from __future__ import annotations

import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "photos"))

SLIDES = [
    {"name": "hero-installed.jpg", "part": (0, 0.385, 1, 0.955)},          # below the roof sign
    {"name": "hero-instructor.jpg", "part": (0, 0.13, 1, 1),                # without the camera screen      
     "soften": [(0.243, 0.197, 0.060, 0.068)],                              # faces behind the glass: centre x, y and
                                                                            # half width, half height, as shares of
                                                                            # the part used
     "enlarge_to": 1600},
    {"name": "hero-deployment.jpg", "part": (0, 0.36, 0.80, 0.79),          # less sky, darker; the right fifth is cut
     "gamma": 1.35},                                                        # so the lettering on the container stands
                                                                            # clear of the headline
]


def soften(im: np.ndarray, spots: list[tuple[float, float, float, float]]) -> np.ndarray:
    """Blurs an oval at each spot, fading out at its edge."""
    h, w = im.shape[:2]
    blurred = cv2.GaussianBlur(im, (0, 0), max(w, h) / 70)
    mask = np.zeros((h, w), np.float32)
    for cx, cy, rx, ry in spots:
        cv2.ellipse(mask, (round(cx * w), round(cy * h)), (round(rx * w), round(ry * h)), 0, 0, 360, 1.0, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), max(w, h) / 160)[:, :, None]
    return (im * (1 - mask) + blurred * mask).astype(np.uint8)


def enlarge(im: np.ndarray, width: int) -> np.ndarray:
    """Enlarges a small picture and sharpens it slightly."""
    im = cv2.resize(im, (width, round(im.shape[0] * width / im.shape[1])), interpolation=cv2.INTER_LANCZOS4)
    soft = cv2.GaussianBlur(im, (0, 0), 2.2)
    return cv2.addWeighted(im, 1.35, soft, -0.35, 0)


def main(paths: list[str]) -> None:
    for path, slide in zip(paths, SLIDES):
        im = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            raise SystemExit("cannot read " + path)
        h, w = im.shape[:2]
        l, t, r, b = slide["part"]
        im = im[round(t * h):round(b * h), round(l * w):round(r * w)]
        if "soften" in slide:
            im = soften(im, slide["soften"])
        gamma = slide.get("gamma", 1.0)
        if gamma != 1.0:
            table = (np.linspace(0, 1, 256) ** gamma * 255).astype(np.uint8)
            im = cv2.LUT(im, table)
        if im.shape[1] > 2000:
            im = cv2.resize(im, (2000, round(im.shape[0] * 2000 / im.shape[1])), interpolation=cv2.INTER_AREA)
        elif "enlarge_to" in slide and im.shape[1] < slide["enlarge_to"]:
            im = enlarge(im, slide["enlarge_to"])
        ok, buf = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 84])
        buf.tofile(os.path.join(OUT, slide["name"]))
        print("%-24s %5d x %-5d %4d KB" % (slide["name"], im.shape[1], im.shape[0], len(buf) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
