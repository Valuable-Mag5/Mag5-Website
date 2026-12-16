"""Builds the MAG5 website: every page in src/pages is wrapped in src/layout.html and written to site/.

    python build.py             pictures by their path on the web server (assets/img/...), for upload
    python build.py --preview   pictures taken from the live site, to look at the pages on this PC

No packages are needed. The pictures are the ones already on mag5.in, under the same paths, so the built site can
be uploaded over the present one and the pictures are found.
"""
from __future__ import annotations

import datetime
import hashlib
import os
import re
import shutil
import sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(HERE, "site")
LIVE_IMAGES = "https://mag5.in/assets/img/"
LOCAL_IMAGES = "assets/img/"

# old address -> new page, so links and search results that point at the present site keep working
REDIRECTS = {
    "features.html": "target-pro.html",
    "specification.html": "range-engineering.html",
    "shootingmodes.html": "containerised-range.html",
    "schedule.html": "contact.html",
    "anil-girkar.html": "about.html",
}


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def front_matter(text: str) -> tuple[dict, str]:
    """The comment at the top of a page: 'key: value' lines."""
    m = re.match(r"\s*<!--(.*?)-->", text, re.S)
    if not m:
        raise SystemExit("a page has no comment with title and description at the top")
    meta = {}
    for line in m.group(1).strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, text[m.end():].lstrip()


def fill(text: str, values: dict, images: str) -> str:
    for key, value in values.items():                  # the page goes in first, so its pictures are filled in too
        text = text.replace("{{" + key + "}}", value)
    text = re.sub(r"\{\{img:([^}]+)\}\}", lambda m: images + quote(m.group(1).strip()), text)
    left = re.findall(r"\{\{[^}]+\}\}", text)
    if left:
        raise SystemExit("not filled in: " + ", ".join(sorted(set(left))))
    return text


def main() -> None:
    preview = "--preview" in sys.argv
    images = LIVE_IMAGES if preview else LOCAL_IMAGES
    layout = read(os.path.join(SRC, "layout.html"))
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"))

    # a short mark that changes whenever the stylesheet or the script changes, so that a browser which has
    # the old ones stored fetches the new ones instead of showing new pages with old styling
    def mark_of(*parts: str) -> str:
        mark = hashlib.md5()
        for part in parts:
            with open(os.path.join(SRC, "assets", part), "rb") as f:
                mark.update(f.read())
        return mark.hexdigest()[:8]

    version = mark_of("css/mag5.css", "js/mag5.js")
    # the scroll and hover motion: only on a page with "motion: on" in the comment at its top
    motion = mark_of("css/motion.css", "js/motion.js")
    motion_css = '\n<link rel="stylesheet" href="assets/css/motion.css?v=%s">' % motion
    motion_js = '\n<script src="assets/js/motion.js?v=%s" defer></script>' % motion

    pages = sorted(n for n in os.listdir(os.path.join(SRC, "pages")) if n.endswith(".html"))
    for name in pages:
        meta, body = front_matter(read(os.path.join(SRC, "pages", name)))
        values = {
            "title": meta["title"],
            "description": meta["description"],
            "page": name,
            "body_class": meta.get("class", ""),
            "year": str(datetime.date.today().year),
            "v": version,
            # a preview is not the real site: ask search engines to leave it out
            "robots": '\n<meta name="robots" content="noindex, nofollow">' if preview else "",
            "motion-css": motion_css if meta.get("motion") == "on" else "",
            "motion-js": motion_js if meta.get("motion") == "on" else "",
            "content": body,
        }
        for section in ("solutions", "about", "gallery", "contact"):
            values["on-" + section] = ' aria-current="page"' if meta.get("nav") == section else ""
        write(os.path.join(OUT, name), fill(layout, values, images))

    for old, new in REDIRECTS.items():
        write(os.path.join(OUT, old),
              '<!doctype html>\n<meta charset="utf-8">\n<title>MAG5 Innovations</title>\n'
              '<meta http-equiv="refresh" content="0; url=%s">\n<link rel="canonical" href="https://mag5.in/%s">\n'
              '<p><a href="%s">This page has moved.</a></p>\n' % (new, new.split("#")[0], new))

    print("%d pages and %d redirects written to %s (%s pictures)" % (
        len(pages), len(REDIRECTS), OUT, "live-site" if preview else "local"))


if __name__ == "__main__":
    main()
