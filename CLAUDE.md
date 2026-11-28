# MAG5 website (mag5.in)

New version of the company website for MAG5 Innovations Pvt. Ltd. The company is MAG5; the product brand is
Target Pro. Read `README.md` for folders, build and upload.

## Working on it

- Edit only under `src/`. Never edit `site/`; it is rebuilt by `python build.py --preview` (pictures from the live
  site, for viewing on this PC) or `python build.py` (for upload).
- Preview: the `mag5-site` entry in `.claude/launch.json` serves `site/` on port 4173.
- Scripts that contain backslashes must be written with the Write or Edit tool, not a shell heredoc.
- After a change, check the pages at phone and desktop width: no sideways scrolling, no missing pictures.

## Content rules

- The source of truth for products and claims is `MAG5-Brochure_2026_V4.pdf` (in the owner's Downloads folder):
  MAG5-CSR-50, MAG5-CSR-120, MAG5-CTSR, BattleFocus-6, projected targets to 300 m, hit detection under 5 mm (tested),
  Defence Industrial Licence, two patents, deployed with the Indian Army (Jammu & Kashmir) and the Mauritius
  Police Force.
- Hit detection figure: the site says "± 1 mm" at the owner's request (28 Nov 2026). The brochure still says
  under 5 mm; do not change the site back to match it.
- Also at the owner's request (28 Nov 2026), not in the brochure: Navi Mumbai Police Headquarters is listed as a
  deployment (the owner said "3 lane"; no model name was given, so none is written), and the phrase "mobile containerised shooting
  ranges" reads "mobile modular shooting ranges" everywhere (hero, top bar, footer, home and Ranges page titles,
  home description and questions). "Containerised" stays where it names the product or the licence (the CSR models,
  the Defence Industrial Licence, captions) and in the address `containerised-range.html`.
- Also from the owner (28 Nov 2026), not in the brochure: range lengths 10, 25, 50 and 100 m and 2, 3, 6 and 8
  lanes, shown as two plain lists on the home and Ranges pages. The owner confirmed two further ranges, 50 m with 6 lanes
  and 100 m with 8 lanes; each has a card without a picture. No model name, container size, photograph or other
  detail was given for them: do not write any until the owner supplies it.
- The Make in India and Startup India marks come from the brochure's certificates page; each is a tile in the
  certificates lists, and the Make in India mark is also small in the footer.
- Home page slideshow (owner's photographs, 28 Nov 2026): the installed range is cut below the roof sign, as the
  rule below requires, although the owner's photograph shows it. The owner's target-retriever photograph and the
  small BattleFocus picture were left out (2022 material; too small). Ask before adding either.
  The third slide is the instructor at the desk (owner's request, 28 Nov 2026, replacing the empty control room):
  the brochure photograph `control-room.jpg`, enlarged, with the faces of the two soldiers behind the glass
  softened, as the rule below requires. It is a little soft; a full-size photograph was asked for. The owner
  wanted it "zoomed out" to show the instructor's cabin, so on a wide screen it is shown whole in the upper right.
  The first slide is the firer at the bench seen from behind (owner's request, same day): a frame of the owner's
  range video in Downloads, chosen because the picture the owner pasted of the same view was small.
- The targets picture (`terrains.jpg`) stands beside the heading of "The shift" on the home page at the owner's
  request (28 Nov 2026).
- The company phone number was taken off every page "for now" at the owner's request
  (28 Nov 2026). Put it back only when the owner asks. The enquiry form still asks the visitor for their phone.
- Do not invent client names, project counts or figures. Do not describe how hits are detected.
- Use real photographs before renders. Do not show a soldier's face, the unit designation, or the roof sign of the
  installed range that names the formation.
- Removed at the owner's request, do not bring back: exhibition pictures, visit pictures with uniformed officers,
  the founder section and portrait.
- Not on the site until the owner confirms: "ISO 12208:2020", the salesperson's mobile number.
- "ISO 13485:2016" and "CMMI Maturity Level 5" are on the site: the owner showed both certificates on 28 Nov 2026.
  Certification marks in the tiles (owner's decision, 28 Nov 2026, who accepted logos from the internet):
  ISO 13485 is the badge picture the owner sent; UL and FCC are the public-domain files from Wikimedia Commons
  (FCC turned white); ISO 9001, ISO 45001 and CMMI are plain seals drawn here to match the ISO 13485 badge, because
  no official or freely licensed file exists for them. They are not the certifier's marks and not ISO's own logo.
- Simulated target distance: the site says 10 to 500 m at the owner's request (28 Nov 2026); the brochure says 300 m.
- The 2022 material (target retriever, distraction mode, 8D sound, shaking platform, solar, training modes) is not
  on the site; two pages from it are kept unbuilt in `src/pages-archive/`.

## Open

- The enquiry form posts to Web3Forms (the same service as the Edubeam website), set up by the owner on 28 Nov 2026.
  The access key is in `src/pages/contact.html`; it is meant to be public. Web3Forms emails each enquiry to the
  mailbox chosen in the owner's Web3Forms account, which is also where that mailbox and the allowed website are
  changed. If the key is taken out, the form opens the visitor's mail program instead. The live site's own form
  goes through a server program not seen.
- Blog pages and Google Tag Manager of the live site are not carried over.
- Nothing has been uploaded. Upload only when the owner asks.
