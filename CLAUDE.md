# MAG5 website (mag5.in)

New version of the company website for MAG5 Innovations Pvt. Ltd. The company is MAG5; the product brand is
Target Pro. Read `README.md` for folders, build and upload.

## Working on it

- Edit only under `src/`. Never edit `site/`; it is rebuilt by `python build.py --preview` (pictures from the live
  site, for viewing on this PC) or `python build.py` (for upload).
- Preview: the `mag5-site` entry in `.claude/launch.json` serves `site/` on port 4173.
- Scripts that contain backslashes must be written with the Write or Edit tool, not a shell heredoc.
- After a change, check the pages at phone and desktop width: no sideways scrolling, no missing pictures.

## Look

- Owner, 15 Dec 2026: the first look (near-black pages, lemon yellow, tall all-capitals headings, yellow corner
  brackets on pictures) was "game type" and not right for a defence company. The site is now white pages with deep
  navy for the header, hero, closing band and footer, and one gold used only for the main button on navy, thin
  rules and the "Deployed" badge. Headings are Barlow in sentence case; only the small labels are in capitals.
  Do not bring back the black-and-yellow look, Barlow Condensed or all-capitals headings.
- The colours are set once at the top of `src/assets/css/mag5.css`: the names give light values on the page and
  navy values inside the navy parts. The certificate tiles stay navy because several of the marks are white.

- Motion (owner, 16 Dec 2026): section reveals and headings tied to the scroll with GSAP, a small lift and a gold edge
  on cards, soft light behind the page; text and product details unchanged, fast on phones, off for reduced motion.
  The owner saw the home page first and then said "Add to other pages": all nine pages have `motion: on`. A heading
  already in view when a page opens must stay as it is, never turn pale. The background light is steel blue, not gold (gold stays for the button, thin rules and badge). The
  heading and lead at the top only slide, never fade: a fade made the page count as later on phones.

## Content rules

- The source of truth for products and claims is `MAG5-Brochure_2026_V4.pdf` (in the owner's Downloads folder):
  MAG5-CSR-50, MAG5-CSR-120, MAG5-CTSR, BattleFocus-6, projected targets to 300 m, hit detection under 5 mm (tested),
  Defence Industrial Licence, two patents, deployed with the Indian Army (Jammu & Kashmir) and the Mauritius
  Police Force.
- Range names (owner, 15 Dec 2026): the site does not use the brochure's model names MAG5-CSR-50 and MAG5-CSR-120
  any more; the owner found "120" misleading (it is container feet, not metres). The live-fire ranges are named by
  length: 10 m, 25 m, 50 m and 100 m range, in the menu, footer, cards, Ranges page, enquiry list and specification
  table. Lanes are a choice of 2, 3, 6 or 8 for any length, not fixed per length. Container sizes (40+10 ft, 120 ft)
  are no longer written for them. The tunnel-based range, MAG5-CTSR in the brochure, is written "CTSR" everywhere, without
  "MAG5-" (owner, 15 Dec 2026: first asked for "CTR", then the same evening, after the document below, answered
  "yes CTSR"). Its full form is "Containerised tunnel-based shooting range". BattleFocus-6 keeps its name. Do not
  bring the CSR names back, and do not write "CTR". The picture
  files `csr-120.jpg` and `ctsr.jpg` and the address `#ctsr` on the Ranges page keep their names.
- Hit detection figure: the site says "± 1 mm" at the owner's request (28 Nov 2026). The brochure still says
  under 5 mm; do not change the site back to match it.
- Also at the owner's request (28 Nov 2026), not in the brochure: Navi Mumbai Police Headquarters is listed as a
  deployment (the owner said "3 lane"; no model name was given, so none is written), and the phrase "mobile containerised shooting
  ranges" reads "mobile modular shooting ranges" everywhere (hero, top bar, footer, home and Ranges page titles,
  home description and questions). "Containerised" stays where it names the product or the licence (the CSR models,
  the Defence Industrial Licence, captions) and in the address `containerised-range.html`.
- Also from the owner (28 Nov 2026), not in the brochure: range lengths 10, 25, 50 and 100 m and 2, 3, 6 and 8
  lanes, shown as two plain lists on the home and Ranges pages. The 50 m and 100 m ranges each have a card without a
  picture (first given as 50 m with 6 lanes and 100 m with 8 lanes; on 15 Dec 2026 the owner said any length can
  have any of the lane counts, so the cards no longer fix the lanes). No model name, container size, photograph or other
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
- The targets picture (`terrains.jpg`) stood beside the heading of "The shift" on the home page at the owner's
  request (28 Nov 2026); the owner's document of 15 Dec 2026 took it out again (see below). Do not put it back.
- How a range is built (owner, 15 Dec 2026): the ranges are now modular; all fabrication is done at the factory and
  assembly and erection are done at the site. The four steps on the home and Ranges pages say this (factory
  fabrication, transport, assembly and erection, operational training). Other lines still describe a range that
  arrives as a finished ISO container ("travels as a standard ISO container", "shipped ready to run", "a place to
  stand the container"); the owner was asked whether to change them.
- Moving targets page (`src/pages/moving-target-system.html`, owner's request, 15 Dec 2026): physical target systems
  (pop-up, turning, moving on a track, target retrieval), asked for because tenders require them and so that the
  words are found by search. The owner gave a competitor's page as reference and said not to copy it; the text was
  written here from what such tenders usually ask for. It has no figures (speeds, distances, numbers of targets):
  none were given, so none are written. The owner has still to confirm each statement and say which of the four
  kinds MAG5 supplies. The page is linked from the menu, footer, home page, Ranges page links and the enquiry list.
  The catalogue's own figures (battery, wireless distance, temperatures) are not written either: not asked for.
- Pictures and videos of that page (owner, 15 Dec 2026). The owner sent one photograph of an indoor range with
  target retrieval carriers on overhead rails (`target-retrieval.jpg`, also on the home page), two videos
  (`src/assets/video/target-popup.mp4`, cut to start after its opening title, which named how hits are sensed;
  `target-retrieval.mp4`; both without sound) and a product catalogue PDF, saying "use image from the PDF which
  match with our product". From the catalogue: `target-turning.jpg` and `target-moving.jpg`, cut
  from its pages 16 and 2 and set on white (a third, the control case of its page 13, was taken out again: see
  below). The catalogue is another maker's (Shandong Lanjian Intelligent
  Equipment Technology Co., Ltd., named on its page 18), and the photograph shows a maker's label on a carrier at
  the right edge. Asked who makes the target systems, the owner answered "Made by MAG5" (15 Dec 2026), so the
  page says MAG5 builds them and "Made in India", and the home page answer "What does MAG5 make?" lists them. The
  pictures are still the other maker's: the owner was told so and asked for MAG5's own photographs to replace
  them, and whether the maker has agreed to their use. The owner then said to put the page on the public
  preview link (15 Dec 2026), and it was pushed with these pictures. That go-ahead was for the preview only; asked again
  before going live, the owner answered "Yes, use them live" (22 Dec 2026). At first nothing was retouched; the owner then said "remove any chinese letter or
  wording make sure" (15 Dec 2026), so: the range photograph is cut to leave out the carrier with the maker's label
  at the right edge, the number plate and the stickers along the top, and the stripe of the two near carriers is
  smeared plain; the screens and printed slip of the control case are blurred; in the pop-up video the yellow
  sticker is plain yellow and the exit sign on the far wall is painted out; in the range video the red wall signs
  are plain red. The pop-up video still carries the maker's two English captions ("Side View Demonstration",
  "Varied usage states of the product from different angles"). If new pictures of these products are added, check
  them enlarged for lettering first.
- Target slideshow and control section (owner, 15 Dec 2026). The owner asked for "a slid show of all the targets
  type so people will understand we have all", on the home page section and "inside page also": the four kinds
  (pop-up, turning, moving, retrieval) change every 3.5 seconds in the home page's Moving target systems section
  and at the top of the Moving targets page (`.slideshow` in the pages, the style sheet and `mag5.js`).
  `target-popup.jpg` is a frame of the pop-up video cut so that neither caption is in it. The owner also said
  "Remove the box monitoring system use our application images of instructor application": the catalogue's
  control case is off the site and its file deleted; the control section shows `instructor-desk.jpg` and
  `software-program.jpg` (the "Add New Program" screen, which has settings for pop-up, rotating and moving
  targets). `software-reports.jpg` was not used there because its sample score card names a unit. Do not bring
  the control case back.
- Owner's document "Mag5 Web Implementations_V1.docx" (15 Dec 2026), five points, all done:
  1. "The shift" on the home page: the targets picture is out, and the two lists became one table of four rows
     (Time, Location, Safety, Upkeep), each with a drawn icon, the conventional range with a cross and the MAG5
     range with a tick. The words of the eight points are unchanged; the four row names were added here.
  2. "CTSR- Containerised Tunnel based Shooting Range remove tube base word": every "tube", "tubular" and
     "ballistic tubes" on the site now reads "tunnel", "tunnel-based", "ballistic tunnels", and the full form is
     written "Containerised tunnel-based shooting range". Asked whether the document meant the name to be "CTSR" again, the owner
     answered "yes CTSR", so the name is CTSR on every page. Do not write "tube" or "tubular" for this range.
  3. Target Pro page: the heading "The targets your force already uses" reads "Targets used by the defence
     forces" (the document: "Use wording respectively like Targets used by Defiance Forces").
  4. "add animating hover effcts": cards, tiles, pictures, menu entries, lists and buttons move a little under the
     pointer (one block at the end of `mag5.css`); nothing moves for a visitor who has asked for reduced motion,
     and nothing on a touch screen.
  5. "In Ranges add 1 additional Proiduct Bullet Trap": new page `src/pages/bullet-trap.html`, linked from the
     menu, footer, Ranges page links, Inside the range and the enquiry list. It says only what the brochure says
     about the trap; no sizes, calibres or capacity were given, so none are written.
- The company phone number was taken off every page "for now" at the owner's request
  (28 Nov 2026). Put it back only when the owner asks. The enquiry form still asks the visitor for their phone.
- Do not invent client names, project counts or figures. Do not describe how hits are detected.
- Use real photographs before renders. Do not show a soldier's face, the unit designation, or the roof sign of the
  installed range that names the formation.
- Removed at the owner's request, do not bring back: exhibition pictures, visit pictures with uniformed officers,
  the founder section and portrait. Also, from the gallery only (15 Dec 2026): the design view of the tubular
  range (`ctsr.jpg`, which stays on the home and Ranges pages) and the design view of the range in a desert with
  an aircraft (`assets/brand/range-exterior.jpg`, deleted).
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
- Going live (owner, 22 Dec 2026): the site is served by Vercel (project `mag5-website`, `vercel.json`) and mag5.in is
  to point there; README "The live site on Vercel" and "Domain" say how. The owner chose Vercel's free Hobby plan
  after being told Vercel's terms keep it for non-commercial use. The old blog, `education.html` and `products.html`
  are not carried over: the owner chose to forward their addresses to the new pages, and the footer's Blog link is
  gone. Google Tag Manager of the old site is not carried over. Change only the website DNS records, never the name
  servers or the Google Workspace mail records.
