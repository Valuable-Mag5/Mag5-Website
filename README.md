# MAG5 website (mag5.in), new version

A static site: nine pages, one stylesheet, one script. No server program and no packages; only Python 3 to build.

## Folders

| Path | What it is |
|---|---|
| `src/layout.html` | Header, menu and footer, shared by every page |
| `src/pages/*.html` | The content of each page. The comment at the top holds the title and description |
| `src/assets/css/mag5.css` | All styling |
| `src/assets/js/mag5.js` | Menu, gallery, picture viewer, enquiry form |
| `src/assets/css/motion.css`, `src/assets/js/motion.js` | Scroll and hover motion, only on pages marked `motion: on` |
| `src/assets/js/vendor/` | GSAP 3.15.1 and its ScrollTrigger, as published on npm (free for commercial sites, gsap.com/standard-license) |
| `build.py` | Puts the pages into the layout and writes `site/` |
| `site/` | The built site. This folder is what goes on the web server. Never edit it by hand |

## Build

```
python build.py --preview
```

Pictures are taken from the live site, so the pages can be looked at on this PC. Then serve `site/`:

```
python -m http.server 4173 --bind 127.0.0.1 --directory site
```

and open http://127.0.0.1:4173/

Before upload:

```
python build.py
```

Pictures are then addressed as `assets/img/...`, the same paths the present site uses.

## Preview on GitHub Pages

The repository is https://github.com/Valuable-Mag5/Mag5-Website. On every push to `main`,
`.github/workflows/pages.yml` runs `python build.py --preview` and publishes `site/` to GitHub Pages, as a preview
that anyone with the link can open. Preview builds carry a "noindex" line so search engines leave them out. This
does not touch mag5.in.

## The live site on Vercel

The real site is served by Vercel, project `mag5-website`, which builds every push to `main`. `vercel.json` holds
the settings: `python3 build.py` (pictures from the site itself, no "noindex" line), the built `site/` folder
published, nothing to install. On Vercel's own address, https://mag5-website.vercel.app, every answer carries
"X-Robots-Tag: noindex", so search engines list only mag5.in. The project is on Vercel's free Hobby plan, by the
owner's choice (22 Dec 2026), although Vercel's terms keep Hobby for non-commercial use and allow it to be removed
without notice; Pro is about $20 a month.

`vercel.json` also forwards (permanently) every address of the old site that the new one does not have: the blog
and its 18 posts, `education.html`, `products.html`, three landing pages and the five old pages below. Posts about
the founder go to About, posts and pages about ranges to Ranges, the soundproof booth post to Inside the range, the
blog index to the home page. A new page with one of those names would never be reached: take its line out first.

The one picture of the old site's `assets/img/` that a page still uses (`visit/...`, in the gallery) is kept in
`src/assets/img/`, under the same path.

## Pictures

The site uses the pictures that are already on mag5.in under `assets/img/`. A picture is written in a page as
`{{img:Gallery/pic11.jpg}}`. New pictures go into `assets/img/` on the server and are used the same way.

## Logos and pictures from MAG5's own artwork

`src/assets/brand/` holds the MAG5 logo (vector, red and amber, as on the 2024 exhibition stand), the Target Pro
wordmark, strapline version and sign, the tab picture (the MAG5 letters, `favicon-mag5.svg` and `.png`, made by
`tools/make_favicon.py`), and three pictures: the range from outside, the range seen
through its side and the target retriever. They are written in pages as plain paths,
`assets/brand/...`, and are uploaded with the site. `tools/make_brand_assets.py` shows how they were made from the
supplied files.

## Photographs and content from the 2026 brochure

The pages follow `MAG5-Brochure_2026_V4.pdf`: the four systems (MAG5-CSR-50, MAG5-CSR-120, MAG5-CTSR, BattleFocus-6),
the technical specification, the software, certificates and clientele. `src/assets/photos/` holds the photographs
taken out of that brochure; `tools/make_photos.py` lists which picture became which file and how it was cut.
The site no longer uses the names MAG5-CSR-50 and MAG5-CSR-120: the live-fire ranges are named by length (10, 25,
50 and 100 m) with a choice of 2, 3, 6 or 8 lanes, and MAG5-CTSR is written "CTSR", the containerised tunnel-based shooting range. `CLAUDE.md` has the owner's decisions that differ from the
brochure.

The Moving targets page (`src/pages/moving-target-system.html`) is not from the brochure. Its pictures are the
`target-*.jpg` files in `src/assets/photos/` and its two videos are in `src/assets/video/`; `CLAUDE.md` says where
each came from and what has still to be confirmed before the page goes public.

Left out on purpose, until MAG5 confirms: the roof sign of the installed range (it names the formation), the
photograph in which two soldiers' faces are clear, the unit designation, "ISO 12208:2020", and the salesperson's mobile number.

`src/assets/brand/make-in-india-white.png` is the Make in India mark from the brochure's certificates page, turned
white for the navy tiles by `tools/make_make_in_india.py`. It is one tile in the certificates lists on the home and About
pages and a small mark in the footer of every page. `src/assets/brand/startup-india.png` is the #startupindia mark
from the same brochure page, in its own colours, made by `tools/make_startup_india.py`; it is the tile next to it.

The top of the home page is a slideshow of five pictures (`mag5.js`, "home page: the pictures at the top"): the
firer at the bench, the installed range, the instructor's cabin, BattleFocus-6 and containers being placed by crane.

- `hero-firing-point.jpg`: one frame of the owner's range video, levelled, made by `tools/make_hero_firing_point.py`.
- `hero-installed.jpg` and `hero-deployment.jpg`: cut by `tools/make_hero_slides.py` from photographs the owner sent.
- `hero-instructor.jpg`: made by the same tool from the brochure photograph `control-room.jpg`, enlarged, with the
  faces of the soldiers behind the glass softened. On a wide screen it is shown whole and smaller, in the upper
  right of the slideshow (`.hero-inset` in `mag5.css`), so that the desk and the instructor are seen.

To add a picture, add one more `<img class="hero-bg" data-src="...">` line in `src/pages/index.html`.

Certification marks, `src/assets/brand/cert-*`: `cert-iso-13485.png` is the badge picture the owner supplied, cut
out by `tools/make_iso13485.py`. `cert-ul.svg` and `cert-fcc-white.svg` are the public-domain files "UL Mark.svg"
and "FCC New Logo.svg" from Wikimedia Commons (the FCC one turned white). `cert-iso-9001.svg`, `cert-iso-45001.svg`
and `cert-cmmi-5.svg` are plain seals written by hand in the same style; replace them with the certifier's own
marks when MAG5 has those files.

`src/pages-archive/` holds two pages written from the 2022 material (target retriever, training modes). They are
not built.

## Motion

A page gets the scroll and hover motion when the comment at its top has the line `motion: on`. All
nine pages have it; take the line out and that page is still again. GSAP is served from this site, and fetched after the page has loaded; a visitor who has asked for reduced
motion, or who saves data, does not fetch it and sees the still page. If GSAP does not load, the plain
appear-on-scroll of `mag5.js` stays. The class `settles` on a heading lets its second sentence move into place.

## Domain

mag5.in's DNS is at Google's name servers (`ns-cloud-c*.googledomains.com`); its email is Google Workspace (the MX
records and the SPF and DMARC lines). Only the website records point to Vercel: `mag5.in` (A) and `www` (CNAME),
with the values Vercel's Domains page gives. Never change the name servers or the mail records.

The old server (82.180.152.235) is still where `python build.py` output was meant to be uploaded; with the domain at
Vercel it is no longer used. `build.py` writes the five old addresses below as small forwarding pages as well, for
the GitHub preview: `features.html`, `specification.html`, `shootingmodes.html`, `schedule.html`, `anil-girkar.html`.

## Not done yet

- The blog is not carried over: its addresses forward to the new pages, and the footer has no Blog link.
- The Google Tag Manager code of the present site is not in the new pages.

## Enquiry form

The form on the Contact page posts to [Web3Forms](https://web3forms.com) (`https://api.web3forms.com/submit`), which
emails the enquiry on. There is no server program of our own.

- The access key is the hidden `access_key` field in `src/pages/contact.html`. It is meant to be public.
- The mailbox that receives the enquiries, and the website the form is allowed on, are set in the Web3Forms
  account that owns the key, not in this folder. The free plan allows 250 enquiries a month.
- The sending, thank-you and failure messages are in `src/assets/js/mag5.js`.
- With an empty key the form opens the visitor's own mail program instead.
