"""Makes the files in src/assets/brand from the artwork MAG5 supplied (27 Nov 2026). Run once; the results are kept
in the project, so this is only needed again when the artwork changes. Needs OpenCV and numpy.

    python tools/make_brand_assets.py <logo folder> <MAG5 Logo.svg made by: pdftocairo -svg "MAG5 Logo.pdf"> <extracted folder>

  <logo folder>       holds "TARGET PRO 10.png" (wordmark with strapline) and "TARGET PRO0.png" (sign over wordmark)
  <extracted folder>  holds the pictures taken out of the archives: ARM_D.png and brochure pages 20.png and 80.png
"""
from __future__ import annotations

import os
import re
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "src", "assets", "brand"))


def load(path, flag=cv2.IMREAD_UNCHANGED):
    im = cv2.imdecode(np.fromfile(path, dtype=np.uint8), flag)
    if im is None:
        raise SystemExit("cannot read " + path)
    return im


def save(name, im, quality=86):
    ext = os.path.splitext(name)[1]
    args = [cv2.IMWRITE_JPEG_QUALITY, quality] if ext == ".jpg" else [cv2.IMWRITE_PNG_COMPRESSION, 9]
    ok, buf = cv2.imencode(ext, im, args)
    buf.tofile(os.path.join(OUT, name))
    print("%-28s %5d x %-5d %5d KB" % (name, im.shape[1], im.shape[0], len(buf) // 1024))


def fit(im, width):
    s = width / im.shape[1]
    return cv2.resize(im, (width, max(1, round(im.shape[0] * s))), interpolation=cv2.INTER_AREA)


def box(alpha, pad=0):
    ys, xs = np.where(alpha > 20)
    return max(0, xs.min() - pad), max(0, ys.min() - pad), xs.max() + 1 + pad, ys.max() + 1 + pad


def white(im):
    """The grey of the mark becomes white, the yellow stays: the version for a dark background."""
    out = im.copy()
    b, g, r = (im[:, :, i].astype(int) for i in range(3))
    yellow = (r > 190) & (g > 190) & (b < 170)
    out[~yellow, :3] = 255
    return out


def bands(alpha):
    """Rows that hold something, as (first, last) runs separated by empty rows."""
    filled = (alpha > 20).any(axis=1)
    runs, start = [], None
    for y, f in enumerate(filled):
        if f and start is None:
            start = y
        if not f and start is not None:
            runs.append((start, y))
            start = None
    if start is not None:
        runs.append((start, len(filled)))
    return runs


def target_pro(folder):
    # wordmark with the strapline AIM-SHOOT-RELOAD under it
    im = load(os.path.join(folder, "TARGET PRO 10.png"))
    x0, y0, x1, y1 = box(im[:, :, 3])
    im = im[y0:y1, x0:x1]
    runs = [r for r in bands(im[:, :, 3]) if r[1] - r[0] > 40]
    word = im[runs[0][0]:runs[0][1]]
    pad = word.shape[0] // 12
    word = cv2.copyMakeBorder(word, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    full = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    save("target-pro.png", fit(word, 1200))
    save("target-pro-white.png", fit(white(word), 1200))
    save("target-pro-strapline.png", fit(full, 1200))
    save("target-pro-strapline-white.png", fit(white(full), 1200))

    # the sign: the letter G as a sight, with the yellow target
    im = load(os.path.join(folder, "TARGET PRO0.png"))
    x0, y0, x1, y1 = box(im[:, :, 3])
    im = im[y0:y1, x0:x1]
    runs = [r for r in bands(im[:, :, 3]) if r[1] - r[0] > 40]
    sign = im[runs[0][0]:runs[0][1]]
    sx0, _, sx1, _ = box(sign[:, :, 3])
    sign = sign[:, sx0:sx1]
    side = int(max(sign.shape[:2]) * 1.5)
    tile = np.zeros((side, side, 4), np.uint8)
    oy, ox = (side - sign.shape[0]) // 2, (side - sign.shape[1]) // 2
    tile[oy:oy + sign.shape[0], ox:ox + sign.shape[1]] = sign
    save("target-pro-sign.png", fit(tile, 512))
    save("target-pro-sign-white.png", fit(white(tile), 512))
    # the tab picture: the white sign on the dark of the site
    w = white(tile).astype(np.float32)
    a = w[:, :, 3:4] / 255
    dark = np.empty((side, side, 3), np.float32)
    dark[:] = (15, 14, 12)
    icon = (w[:, :, :3] * a + dark * (1 - a)).astype(np.uint8)
    save("favicon.png", fit(icon, 192))


def mag5(svg_path):
    """The company mark as a vector file, cut to its outline. Two versions: dark small letters for a light
    background, white small letters for a dark one."""
    text = open(svg_path, encoding="utf-8").read()
    paths = re.findall(r'<path[^>]*?fill="rgb\(([^)]*)\)"[^>]*? d="([^"]+)"', text)
    xs, ys, body = [], [], []
    for fill, d in paths:
        nums = [float(n) for n in re.findall(r"-?\d+\.?\d*", d)]
        xs += nums[0::2]
        ys += nums[1::2]
        rgb = [round(float(p.strip().rstrip("%")) * 2.55) for p in fill.split(",")]
        body.append((rgb, d.strip()))
    x0, y0, x1, y1 = min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1
    for name, small in (("mag5-logo.svg", "#221f1f"), ("mag5-logo-white.svg", "#ffffff")):
        out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.2f %.2f %.2f %.2f" role="img" aria-label="MAG5 Innovations Pvt Ltd">'
               % (x0, y0, x1 - x0, y1 - y0)]
        for rgb, d in body:
            colour = small if max(rgb) < 80 else "#%02x%02x%02x" % tuple(rgb)
            out.append('<path fill="%s" d="%s"/>' % (colour, d))
        out.append("</svg>")
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        print("%-28s %.0f x %.0f (vector)" % (name, x1 - x0, y1 - y0))


def pictures(folder):
    def find(name):
        for root, _, files in os.walk(folder):
            if name in files:
                return os.path.join(root, name)
        raise SystemExit(name + " not found under " + folder)

    save("range-exterior.jpg", load(find("ARM_D.png"), cv2.IMREAD_COLOR), 88)
    page = load(find("80.png"), cv2.IMREAD_COLOR)                 # brochure: target retrieval system
    save("target-retriever.jpg", fit(page[190:3100, 190:4140], 1600))
    page = load(find("20.png"), cv2.IMREAD_COLOR)                 # brochure cover: the range seen through its side
    save("range-cutaway.jpg", fit(page[1850:4960, 184:5205], 1800))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    os.makedirs(OUT, exist_ok=True)
    target_pro(sys.argv[1])
    mag5(sys.argv[2])
    pictures(sys.argv[3])
