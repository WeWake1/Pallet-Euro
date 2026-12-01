# Handoff: Pallet Euro Packaging website

Read this first in every Claude Code session, on either machine. It carries everything from the earlier sessions that is not obvious from the code: where the work stands, what the owner has decided, how they like to work, how to set up a new machine, and how the renders are made. Owner answers are logged in full in `docs/decisions.md`; every design round with screenshots is in `docs/prototypes/README.md`.

**At the end of every session:** update "Status" below and add a line to "Session log" at the bottom. The owner commits and pushes themselves (decided 2026-11-23); commit or push only when they ask.

---

## 1. Status (last updated 2026-12-01)

- **Stage (2026-12-01): site round 2, and every EPAL picture re-rendered with pressed-chip blocks.**
  - **Round 1 of the site** was committed by the owner and turned down ("not a huge fan"): archived at `/prototype/site-r1/` (own components in `src/components/proto/site-r1/`). Answers #127–#142 in `docs/decisions.md`: another round of entrances (C "Exact fit" was liked), categories ("simple, bold and clearer"), inner pages; round 2 should be **more photoreal and motion, bolder and simpler, more distinctive, closer to the references** (Jay Wood, We Are Pallets, Golden Pallet: see `docs/prototypes/README.md`, site round 2).
  - **EPAL blocks are pressed wood chips** (owner, 2026-12-01; EPAL's own photos confirm it on EPAL 1, 2, 3 and CP): `palletkit.chip_tex_material` (CC0 scan `tools/render/textures/Chipboard008`) on every EPAL-family recipe (`CHIP_BLOCKS`), plus **EPAL's control staple** on the middle blocks (yellow on EPAL 1–3, blue on CP). Same in `render_pallet.py` (catalogue and GLB: chip blocks get `textures/web/chip.jpg` with box UVs). Approved on a review board (#139–#141). The compressed wood pallet was rebuilt to INKA's real design (`categories.py`, texture Chipboard003).
  - **Site round 2 built (2026-12-01), waiting for the owner's picks #143–#145:** home `/prototype/` with entrances G–K (`?entrance=`) and category layouts 4–6 (`?cats=`); every inner page in one markup with three looks, D Billboard / E Gallery / F Monument (`?variant=`, kept between pages). Checked on desktop and 390 px phones: 0 errors, 0 overflow; type check 0 errors.
  - **Re-render queue** `tools/render/rerender_chip.py`, started detached on 2026-12-01 22:30 (survives the session; log `tools/render/out/rerender_chip.log`; finished steps leave `tools/render/out/rerender_chip/<step>.done`, so running it again carries on): catalogue (EPAL family + collar, with GLBs), stills (categories, r9, worlds, before/after photo, container still), hero B (r11 fit), container film, anatomy (+ trace), the Mark (second cut), the industries film. About 4.5 h on the PC.
- **Hero:** rounds 5 to 11 (details in section 6 and `docs/decisions.md`); round 11's B "Exact fit" is the hero for now (#122), the fallback round 4's A "Indian light".
- **Approved inner-page pieces now in place:** before/after on About (#61), "The industries" on About (#79, as a section: `site/IndustriesFilm.astro`), the Anatomy viewer on the guide "What makes an EPAL pallet" (#66).
- **Production home page** `/` (started 2026-11-23, decision #33): production layout, SEO head, schema, launch gate, `robots.txt`, sitemap, 404. Mobile Lighthouse 100 / 100 / 100 (SEO 69 only because of `noindex`). It does not yet carry this round's work: port the chosen versions after the owner picks.
- **Logo:** a designer is making it (2026-11-30). Logo rounds 1–3 (`/prototype/logo-r1/`, `/logo-r2/`, `/logo/`) are on hold; #118–#121 are superseded unless the owner reopens them. The trial logo (the owner's older symbol) is still on all prototype pages: `src/data/logo-trial.ts`, the two `Logo.astro` files, `public/favicon.svg`. The entrance sets the name in the site face until the logo arrives.
- **Waiting on the owner:** #127–#138 (this round), the company facts from round 2 (address, phones, email, WhatsApp, founding, experience, factory figures; domain confirmed: palleteuro.com).
- **Catalogue rendered on the PC (2026-11-23, decision #53):** 28 pallets × 5 studio views in `src/assets/products/<slug>/`, 28 GLB models in `public/models/` (dev marks; about 74 s per pallet with its GLB). Used by the prototype's product pages (pictures, and the GLB behind "Turn it in 3D").
- **Why the second machine:** the owner wants to do heavier Blender work on their Windows PC (AMD Radeon RX 9060 XT, 32 GB RAM). Section 3 explains the setup.
- **Windows PC: set up and verified (2026-11-23).** Every round-5 scene renders on the RX 9060 XT and matches the Mac's frames; the site builds; the review scripts run. Two Windows-only render bugs were fixed in `tools/render/hero/common.py` (section 3, step 7). cwebp is installed.
- **Nothing is public yet.** Every page is `noindex`. The EPAL licence is applied for, not granted (see CLAUDE.md hard rules 1 and 2).
- **Repo privacy (owner's decision, 2026-11-23):** the GitHub repo `WeWake1/Pallet-Euro` is **public** and stays public for now. Claude pointed out the cost: anyone can see the EPAL-oval renders, the older renders with Ambica's `IN-083 HT` mark, and the notes naming Ambica (this file included), which conflicts with hard rules 1 and 2. The owner chose to keep it public. Do not change the visibility unless they ask; mention it again only before anything goes live (domain, Search Console, directories).

## 2. Run it

```
npm ci                  # once per machine (Node 24, see .nvmrc)
npm run proto           # dev server on http://127.0.0.1:4322
```

Open `http://127.0.0.1:4322/prototype/` (the home prototype: `?entrance=A..F&cats=1..3`), `/prototype/products/` and every inner page (`?variant=A|B|C`), `/prototype/diagrams/` (the guide drawings), `/prototype/round-11/` … `/round-2/` (hero archives), `/prototype/inner/` (anatomy, before/after on their own), `/prototype/logo/` (logo round 3, on hold). `/` is the production home page in progress.
Astro 7 may start the dev server in the background and return at once: `npx astro dev status`, `npx astro dev logs`, `npx astro dev stop`. On the Mac, port 4321 belongs to another project; that is why this one uses 4322.
Astro 7 allows one dev server per project: if `npm run proto` says "Another astro dev server is already running", stop the old one (`npx astro dev stop`, or close its terminal) and start again.
`npm run check` type-checks (0 errors expected; one deprecation hint in the round-2 archive is known).
`vite.server.forwardConsole` is off in `astro.config.mjs` on purpose: with it on, Vite 7 crashed the dev server.

## 3. Set up a new machine (Windows PC with the Radeon)

All steps were done on the PC on 2026-11-23. The notes in italics are what that setup found.

1. **Git for Windows**, then `git clone https://github.com/WeWake1/Pallet-Euro.git`. Line endings are pinned by `.gitattributes`; leave them alone.
2. **Node.js 24**, then `npm ci` and `npm run proto` (section 2). *The PC has Node 22.23.5, which every package accepts (Astro 7.4.7 needs 22.23.4 or newer), so it was kept; move it to 24 when convenient.*
3. **Blender 5.1.x** (the Mac uses 5.1.2; keep both machines on the same version so renders match). Blender's Cycles supports the RX 9000 (RDNA 4) cards through **HIP** since Blender 4.4, with AMD's Adrenalin driver 24.6.1 or newer: install the latest Adrenalin driver. Check Edit > Preferences > System > Cycles Render Devices > HIP lists the RX 9060 XT. *The PC has 5.1.2. HIP lists two devices there: the RX 9060 XT and the CPU's built-in "AMD Radeon(TM) Graphics". `common.py` renders on the dedicated card only (the heaviest Mark frame took 26 s on the card alone, 34 s on both).*
4. **Python 3** on PATH (only for `tools/render/run.py`; the scenes run on Blender's own Python).
5. **cwebp** for the phone-size images: download libwebp from https://developers.google.com/speed/webp/download, unzip, add its `bin` folder to PATH (or set `CWEBP`). *On the PC: libwebp 1.6.0 (signature checked against the WebP release key) in `%LOCALAPPDATA%\Programs\libwebp-1.6.0-windows-x64\`, its `bin` folder on the user PATH (new terminals only).*
6. **Google Chrome** for the review scripts in `tools/shot/` (or set `CHROME` to `chrome.exe` / `msedge.exe`).
7. **First render test:** `python tools/render/run.py mark --test --frames 0`. It should print `DEVICE HIP: AMD Radeon RX 9060 XT` and write `.render-test/mark/000.webp`. A `WARNING no GPU found` line means Blender fell back to the CPU: fix the driver first. Force a backend with `--device HIP` or the env var `PE_RENDER_DEVICE`. *Passes on the PC. Before the fix, Blender on Windows wrote every frame under the drive root (`C:\.render-test\...`) while the log said WROTE, so the repo folder stayed empty; `common.py` now makes `--out` absolute. Blender's `CUEW initialization failed` line (no NVIDIA card) is harmless; `run.py` hides it.*
8. **Long renders:** stop the PC from sleeping while plugged in (Windows Settings > System > Power), or a queue pauses for hours. That happened twice on the Mac. *Already so on the PC: sleep and hibernate are off on AC power.*
9. **Claude Code:** open this folder. `CLAUDE.md` loads by itself and points here. The project skills in `.claude/skills/` (grilling, prototype, karpathy-guidelines) come with the repo. Claude's own memory from the Mac does not travel; its content is in section 5.
10. **Keyword research (optional, later):** OpenSEO is a separate project, not in this repo (section 10).

## 4. The project in one page

- **Company:** Pallet Euro Packaging ("Pallet Euro" large, "packaging" small), a new Indian company focused on EPAL pallets. Goal: be the name every Indian buyer thinks of for EPAL pallets. **SEO is the top priority** on every decision.
- **Range:** all 28 pallets, EPAL family first (EPAL 1/2/3, CP1–CP9), then pinewood, hardwood, GMA and the collar (plain names, no EPAL marks). Data: `src/data/range28.ts`, `src/data/products-ambica-source.json`, geometry `src/data/pallet-geometry.json`.
- **Site plan (decided):** multi-page. Home; Products (one page per pallet); Certifications (one page per certificate, each with a Verify link); About; Contact/Quote; Guides (articles answering buyers' searches). Home page first, then the inner pages.
- **Stack:** Astro 7 + TypeScript, React islands, Tailwind v4. Static build for Hostinger, one PHP file for the quote form. All text and links in the static HTML.
- **Hard rules:** in `CLAUDE.md` (no Ambica connection, no EPAL oval in public before the licence, certificate rules, never invent facts, EPAL product names, renders are dev-only, phone performance).
- **Look (decided):** light background (never dark), deep blue `#0B3A9E`, Urbanist everywhere, bold condensed capitals (Sofia Sans Condensed) only for big statement bands. Rich, premium motion; no video, ever.
- **Kept from earlier rounds:** headline "Europe’s standard pallet, made in India."; product cards (`home/Range.astro`); "Certified at every step" (`home/CertifiedSteps.astro`); the deep-blue "Your next container, on EPAL pallets" quote band (now the end of the container scroll story).
- **3D policy (decided):** everything visitors look at is a photoreal Blender render (stills or frame sequences). Live 3D only for "drag to rotate" on product pages, loaded on tap. "The Line" (all pallets on a conveyor) goes on the Products page. The Mark is a scroll story right after the hero; the container is a scroll story at the end.

## 5. Working with the owner (carried over from Claude's memory on the Mac)

- **Who:** the founder of Pallet Euro Packaging, with 20+ years in pallets. They also own Ambica Patterns India Pvt Ltd, a separate pallet company in Bengaluru (heat-treated pinewood pallets, ISPM-15 HT, not EPAL). Ambica must never be connected to Pallet Euro in public. Vision: India's largest EPAL manufacturer, the brand buyers think of first. They write long, emphatic briefs, want premium, unique output, and hate generic AI-looking sites. They rely on Claude Code for the web and Blender work.
- **Ask at every decision.** Use numbered questions, each with a recommended answer, worded so "yes" accepts it (the `grilling` skill). For visual or motion choices, build a working demo with variants on one route (the `prototype` skill). If the brief contradicts itself, ask before building: guessing "dark" from a contradictory first brief cost a full redo. Do the fact-finding yourself, then batch real decisions into one short round. When they say "idk", decide or show options as variants. When they delegate, decide, say so in one line, and log it. Log every answer in `docs/decisions.md` the same day.
- **Taste:** premium-corporate polish over clever metaphors. Reference sites they like most: Jay Wood, We Are Pallets, Golden Pallet (white, big confident headlines, one strong colour). They judge by polish and clarity, not novelty alone, but keep asking for "creative unique" heroes.
- **What has landed so far:** photoreal + a real-looking space + Indian character + interactive light (round 4's "Indian light"); scroll stories (the Mark, the container: "loved"). What failed: anything dark; live WebGL ("low quality, fake"); turntables ("good but generic"); playful type tricks; empty landscapes; short films that build up to the message (a hero should be one striking statement from its first frame; this reading is not confirmed by the owner); and, after rounds 4–7, **heroes that move with the cursor ("getting boring")**.
- **Never reuse** round 1's ideas: guilloche/passport/MRZ, rubber stamps, split-flap boards, stencil type, monospace "technical" styling, huge dimension numerals as the hero.
- **Phones:** no scroll-driven or pinned motion (play once by itself instead), no Lenis, no dot-grid backgrounds, 3D off the first load, Lighthouse mobile 99–100.
- **EPAL register (for checking the licence and competitors):** https://www.epal-pallets.org/eu-en/licensee-search. Results come from POSTing the page's main form (`module-map-main-form`, TYPO3 fields `tx_licenseesearch_pi1[...]` with the hidden `__referrer`/`__trustedProperties`) to `/eu-en/licensee-search/licenseesearch.json?...findByFilter...` with `tx_licenseesearch_pi1[search][countryCode]=IND`. Snapshot 2026-11-07: 23 active Indian licences (codes up to IND-039). Jay Wood Industry holds IND-007 and IND-016.

## 6. Design rounds so far (details and screenshots: `docs/prototypes/README.md`)

| Round | Date | What | Verdict |
|---|---|---|---|
| 1 | 7 Nov | Three dark directions | Rejected entirely; never reuse |
| 2 | 7 Nov | Light: Studio, Assembly (live 3D), Certified | Kept the headline and three sections; all heroes rejected |
| 3 | 7 Nov | The Line, Stack, Mark, Container (live three.js) | Mark → scroll story; Line → Products page; 3D looked fake |
| 4 | 7 Nov | Photoreal: Indian light, On the headline, White desert | Indian light = fallback hero; others disliked |
| 5 | 8 Nov | Two worlds, In its place, Look inside + Mark and container scroll stories | Heroes turned down (B disliked); both scroll stories loved |
| 6 | 23 Nov | Daybreak, Neem shade, Bullet time (two simple, one crazy) | "Good, but not up to what we want" |
| 7 | 23 Nov | From the drawing, Eye level, Carved (moving the drawing, the viewpoint, the wood; not the light) | "Good", not final; cursor motion "getting boring" |
| 8 | 23 Nov | Built in layers (scroll), The journey (scenes), The family (tap), Living photograph (plays by itself) | "Good", not cutting it: "more unique, cool yet simple" |
| 9 | 23 Nov | Four bold stills (Indigo, Plan, Upright, Close-up); motion after the pick | "Very, very simple" |
| 10 | 24–25 Nov | The owner's idea: The industries (loads change), Lift (forklift into racking), The delivery (forklift + industries) | "Not fitting in the hero"; The industries → About page |
| 11 | 25 Nov | "Something crazy", ticked from a checklist: Sliced, Exact fit, Infinity room, Through the opening, Blue silk, Dominoes | **Awaiting verdict** |

Round 5 in one line each:
- **A Two worlds** (`r5/HeroWorlds.astro`): the same EPAL 1 from the same camera in a European warehouse (cool light through a steel window) and the Indian jaali room. The cursor moves the seam; on phones it sweeps by itself.
- **B In its place** (`r5/HeroAnamorph.astro`): an anamorphic installation. The pallet's 20 parts hang on wires at different depths and line up only from one spot. Cursor movement fans the layers apart; they settle when the cursor rests. This was the recommended pick.
- **C Look inside** (`r5/HeroXray.astro`): a lens shows the pallet as a blue X-ray with all 78 nails and names the part under it (from an ID-map render).
- **The Mark** (`r5/MarkFilm.astro`, 335 frames since 23 Nov; phones 168): a steel head brands the EPAL oval (glow, smoke, cooling) → IPPC HT mark → fly under the deck → whole pallet. Captions use only facts checked on EPAL's page (`docs/decisions.md`, after round 4).
- **Container** (`r5/ContainerFilm.astro`, 150 frames): a deep-blue 20' container opens (right-hand door first), 11 EPAL pallets of cartons, the roof lifts for the 7 + 4 floor layout, ending on the blue quote card.

## 7. Code map

**Production (stays at launch):**
- `src/pages/index.astro`: the home page in progress (hero stand-in: a still of round 5's B). `404.astro`. `robots.txt.ts` (blocks all crawlers until launch).
- `src/layouts/Base.astro`: the production layout (SEO head, fonts, header, footer, reveal-on-view). `src/styles/site.css`: tokens and buttons (light only).
- `src/components/site/`: `Seo.astro`, `Header.astro` (Menu button below 1100 px; below 560 px the quote button moves into the menu), `Footer.astro`, `Hero.astro`, `Range.astro`, `Certified.astro`, `QuoteBand.astro`, `Logo.astro`, `Icon.astro`. Ported from the prototype's kept sections, with real links.
- `src/data/logo-trial.ts`: the trial logo as one SVG path (used by both `Logo.astro` files; `public/favicon.svg` is a hand-kept copy). The prototype one shrinks it up to 420 px.
- `src/data/site.ts`: company facts (placeholders in `{{braces}}`), navigation, and **`LAUNCHED`, the launch gate** (false: `noindex` everywhere and `robots.txt` blocks crawling). `src/lib/schema.ts`: Organization and WebSite JSON-LD (no `sameAs`, no parent company).
- `astro.config.mjs`: `site` (domain not confirmed), `@astrojs/sitemap` (prototype and 404 left out), CSS inlined into every page.
- Product links use `/products/<slug>/` with the slugs in `src/data/range28.ts` (open question #36). Those pages do not exist yet.

**Prototype (deleted before launch):**
- **Site round 2 (2026-12-01):** the inner pages are built from `src/components/proto/site/v2/` (`Shell.astro` header/crumbs/footer/schema and the D/E/F switch with the computer-only photo drift; `Head`, `Band`, `Items`, `Split`, `List`; all looks in `v2.css`). `CategoryPage.astro`, `ProductPage.astro`, `OthersPage.astro` and the pages in `src/pages/prototype/` use them. Round 1 (A/B/C, `Page.astro`, `inner.css`) lives only in the frozen archive `src/components/proto/site-r1/` + `src/pages/prototype/site-r1/` (it still shares `src/data/`). Entrances G–K: `site/Entrance.astro`; categories 4–6: `site/Categories.astro`.
- **The site prototype (2026-11-30):** `src/pages/prototype/index.astro` (home), `products/index.astro` (hub), `products/[slug].astro` (the five categories, "Others" and the 28 products: `CategoryPage.astro`, `OthersPage.astro`, `ProductPage.astro`), `about.astro`, `contact.astro`, `certifications.astro`, `guides/index.astro`, `guides/[slug].astro`, `privacy.astro`, `diagrams.astro` (review aid). Components in `src/components/proto/site/`: `Page.astro` (inner-page shell: header, breadcrumbs + BreadcrumbList schema, footer, the A/B/C switch kept in sessionStorage), `inner.css` (the three directions: `a-`, `b-`, `c-` classes), `SiteHeader.astro` (Products menu), `SiteFooter.astro`, `Entrance.astro` (six entrances; production logic in its comment), `Categories.astro` (three layouts), `MarkFilm.astro` (second cut), `HomeGuides.astro`, `Faq.astro`, `GuideDiagram.astro` (six drawings from real data), `Plan.astro` (a pallet from above, to scale; `L` turns it to the stated length), `Drawing.astro` (front, end and plan with dimensions), `ContainerPlan.astro`, `QuoteForm.astro` (posts to `/quote.php` in production; honeypot `website`), `IndustriesFilm.astro`, `catalogue.ts` (the 28 with renders, recipe, category, page path). Data: `src/data/categories.ts`, `guides.ts`, `faq.ts`. `src/components/proto/Picker.astro` (several URL switches); `Proto.astro` takes `params` and `persist`.
- `src/pages/prototype/logo.astro`: **logo round 3, "The Bridge"** (`?variant=A|B`; data `src/data/logo-r3.json` from `tools/brand/bridge.py`; photos `public/dev/logo/r3/`). Review: `node tools/shot/logo.mjs <outdir> AB 1 [width]`.
- `src/pages/prototype/logo-r2.astro`: logo round 2 (stacked pallets A-E, rejected; data `src/data/logo-r2.json` from `tools/brand/stack.py`).
- `src/pages/prototype/logo-r1.astro`: logo round 1, rejected (concepts A-G, `?palette=1..4`); `src/components/proto/logo/` (`LogoUse.astro`, `palettes.ts`); data `src/data/logo-concepts.json` (generated by `tools/brand/marks.py`).
- `tools/brand/`: the logo tools. `letters.py` (the drawn capitals: glyphs from geometry with skia-pathops, the 17 mm corner cut, word layout, SVG and Blender output) `marks.py` (round 1's seven concepts; writes `src/data/logo-concepts.json` and `tools/render/out/logo/*.json`) `stack.py` (round 2's stack symbols; writes `src/data/logo-r2.json`) and `bridge.py` (round 3, "The Bridge"; writes `src/data/logo-r3.json` with the name as outlines in a stand-in face, Helvetica Neue from macOS, and `tools/render/out/logo/bridge-<key>.json` for Blender). `tools/shot/svg2png.mjs <key> <out.png> [width] [colour]` makes the transparent PNG the block scene burns in (`tools/render/out/logo/bridge-<key>.png`, colour #160C06). Setup once per machine: `python3 -m venv tools/brand/.venv && tools/brand/.venv/bin/pip install skia-pathops fonttools`, then `tools/brand/.venv/bin/python tools/brand/marks.py`.
- `src/pages/prototype/round-11.astro`: round 11 (archive since 2026-11-30). `round-2/3/4.astro`: frozen archives.
- `src/layouts/Proto.astro`: prototype layout (noindex, fonts, `?variant=` before first paint, `[data-reveal]` observer).
- `src/components/proto/home/`: the live home sections shared by the current round (Header, HeroCopy, Range, CertifiedSteps, ContainerBand, Footer, `home.css` scoped under `.pe`, `when-shown.ts` to start a hero only when its variant is visible).
- `src/components/proto/r11/HeroLoop.astro`: the one player for all six round-11 heroes (mode `loop`, or `bounce` for Dominoes; frame count read from `public/dev/r11/<name>/` at build time; a light wash behind the headline with `scrim`). `src/pages/prototype/round-10.astro`: round 10 archive.
- `src/components/proto/r10/`: the round-10 heroes (`HeroIndustries`, `HeroLift`, `HeroDelivery`), the list of industries (`Industries.astro`, `industries.ts`); "The industries" is meant for the About page (#79). `src/pages/prototype/round-9.astro`: round 9 archive.
- `src/components/proto/r9/HeroStill.astro`: the round-9 heroes (one still each, a slow settle). `src/components/proto/r8/`: the round-8 heroes (`HeroScroll`, `HeroScenes`, `HeroTransform`, `HeroLoop`), shown by `src/pages/prototype/round-8.astro`. `round-7.astro`: round 7 archive.
- `src/components/proto/r7/HeroFrames.astro`: the three round-7 heroes (frames scrubbed by the cursor; with `dims`, the dimension lines from the scene's `dims.json`, kept in register with the canvas crop). `src/pages/prototype/round-6.astro` (uses `r6/HeroFrames.astro`) and `round-5.astro`: archives (round 5's components stay in `r5/`, which the live page still uses for the films).
- `src/pages/prototype/inner.astro` + `src/components/proto/inner/`: `Anatomy.astro` (the guide page's exploded view, layer by layer; vector outlines from `outlines.json`) and `BeforeAfter.astro`. Parts data by layer: `src/data/epal1-parts.ts`.
- `src/components/proto/r5/`: round-5 heroes, `Film.astro` + `film.ts` (scroll film: pinned and scrubbed on screens over 900 px, play-once on phones, lazy frame loading, rests on whole frames), `seq.ts` (frame player: coarse-to-fine loading, cross-fade, cover crop around a focus point).
- `src/components/proto/r4/`: round-4 heroes (still used by nothing live; the archive has its own frozen copy).
- `src/components/proto/archive/r2|r3|r4/`: frozen copies of each round (do not edit).
- `src/components/proto/Switcher.astro`: the floating variant switcher (prototype only). `Icon.astro`: Phosphor icons inlined at build time. `Logo.astro`.
- `src/data/`: `certificates.ts` (placeholders in `{{braces}}` or with X; never publish), `range28.ts`, `pallet-geometry.json` (exact part coordinates in mm), `products-ambica-source.json` (catalogue data copied from the Ambica repo).
- `src/lib/containers.ts`: container sizes and `floorFit()` (11 Euro pallets in a 20', standard single-tier layouts). `pallet-drawing.ts`: technical drawing helper.
- `src/assets/dev-renders/`: catalogue renders copied from the Ambica repo (carry `IN-083 HT`, dev only).
- `public/dev/`: dev-only renders and textures (`r4/`, `r5/` with `*-sm` phone versions, `stamps/`, `textures/`). Delete before launch.
- `tools/render/`: `palletkit.py` (pallet builder for Blender: geometry, approved wood look, nails, marks from `brand.json`), `brand.json` (dev marks: EPAL oval + `IN-XXX HT` placeholder), `stamps/`, `textures/` (ambientCG Wood096 pine, Wood060 hardwood, CC0), `hero/` scenes, `run.py`, `make_small.py`.
- `tools/shot/`: `sheet.mjs` (contact sheet), `shots.mjs` (page screenshots with errors and overflow), `browser.mjs` (finds Chrome on Mac or Windows).
- `docs/`: `decisions.md`, `prototypes/` (history + screenshots per round), this file.

## 8. Render pipeline

**How it works:** each scene in `tools/render/hero/` imports `common.py`, which imports `palletkit.py`. That resets the Blender scene, builds the materials and gives helpers. Every scene builds the exact EPAL 1 with `C.build_pallet()` (deterministic: palletkit seeds its randomness from the recipe name, so the same pallet comes out in every scene), sets up its room, lights and camera, then renders frame by frame to WebP. Output paths are relative to the repo root.

**Render with saved settings:** `python tools/render/run.py --list` shows every scene. Examples:
- `python tools/render/run.py mark`: renders all frames, then makes the phone versions.
- `python tools/render/run.py xray worlds`
- `python tools/render/run.py mark --test --frames 0,26,72,114,167`: half size, 24 samples, written to `.render-test/` (ignored by git).
- Then review with `node tools/shot/sheet.mjs public/dev/r5/mark sheet.png 3 1800 "^(000|040|080|120|167)\."`.

| Scene | Script | Output | Settings |
|---|---|---|---|
| The Mark film | `mark.py` | `public/dev/r5/mark/000-334.webp` (every half story frame) | 1600×900, 48 spp; 72 min on the PC |
| The Mark, second cut (2026-11-30) | `mark.py --cut v2` (`run.py mark2`) | `public/dev/home/mark/000-496.webp` (every quarter story frame) + `mark-sm` (249) | 1600×900, 48 spp; about 2 h on the PC (frames 64–224 have smoke, about 26 s each). If a run stops, resume with `--frames N-496`, then `python tools/render/make_small.py film home/mark` |
| Chip-block check (2026-12-01) | `chipcheck.py --view whole/corner/centre` (`run.py chipcheck`) | `tools/render/out/chipcheck/` | 1600×1000, 128 spp; the review board for #139 |
| Re-render queue (2026-12-01) | `tools/render/rerender_chip.py` (start detached: `Start-Process python -ArgumentList 'tools/render/rerender_chip.py' -WindowStyle Hidden`) | everything with EPAL pallets: catalogue + GLBs, stills, hero B, container, anatomy, the Mark, industries | about 4.5 h; log `tools/render/out/rerender_chip.log`; a finished step leaves `out/rerender_chip/<step>.done` |
| Home categories (2026-11-30) | `categories.py --item epal/used/custom/compressed/collar` (`run.py cats`) | `public/dev/home/cats/<item>.webp` + `-sm` (transparent, contact shadow faded before the frame edge) | 1600×1200, 128 spp; one camera and scale for all five |
| Round 6 A Daybreak | `daybreak.py` | `public/dev/r6/daybreak/00-47.webp` | 1920×1080, 64 spp |
| Round 6 B Neem shade | `neem.py` | `public/dev/r6/neem/00-47.webp` (loop) | 1920×1080, 64 spp |
| Round 6 C Bullet time | `bullettime.py` | `public/dev/r6/bullettime/00-60.webp` | 1920×1080, 48 spp; all three about 45 min on the PC |
| Round 7 A From the drawing | `blueprint.py` | `public/dev/r7/blueprint/00-21.webp` + `dims.json` | 1920×1080, 64 spp; photo and ink rendered apart, `compose_lines.py` lays the ink over in brand blue (run.py does it) |
| Round 7 B Eye level | `frieze.py` | `public/dev/r7/frieze/00-40.webp` | 1920×1080, 64 spp |
| Round 7 C Carved | `carved.py` | `public/dev/r7/carved/00-47.webp` | 1920×1080, 64 spp |
| Inner pages | `inspect.py --pass photo/generic/ids` (`run.py inner`) | `public/dev/inner/` | 1920×1200, 128 spp; ids.png: red = 10 × id |
| Anatomy (guide) | `layers.py --job film/orbit/orbit-ids` (`run.py anatomy`), then `python tools/render/trace_ids.py tools/render/out/anatomy-ids public/dev/inner/anatomy/outlines.json` | `public/dev/inner/anatomy/film` (48), `orbit` (72, every 5°), `outlines.json` (36, every 10°) | 1600×1000, 64 spp; IDs at 3200×2000, traced with OpenCV (`pip install opencv-python-headless`) |
| Round 8 A, C | `layers.py --job explode` / `--job assemble --recipe X` (`run.py r8-layers`) | `public/dev/r8/explode` (60 + `layers.json`), `public/dev/r8/assemble/<epal1|epal2|epal3|cp1>` (36 each) | 1920×1080, 64 / 48 spp |
| Round 8 B, D | `container.py --still`, `jaali.py --glide` (`run.py r8-more`) | `public/dev/r8/scenes/still.webp`, `public/dev/r8/glide` (72) | 2400×1350 / 1920×1080 |
| Round 9 | `r9.py --scene indigo/plan/upright/macro` (`run.py r9`) | `public/dev/r9/<scene>.webp` (+ `-sm`) | 2400×1350, 128 spp; about 25 s each |
| Round 10 A | `r10.py --job industries` (`run.py r10-industries`) | `public/dev/r10/industries/000-373.webp` + `industries.json` | 1920×1080, 48 spp; about 53 min on the PC |
| Round 10 B | `r10.py --job lift` (`run.py r10-lift`) | `public/dev/r10/lift/000-131.webp` | 1920×1080, 32 spp; about 25 s a frame (a stocked racking) |
| Round 10 C | `r10.py --job delivery` (`run.py r10-delivery`) | `public/dev/r10/delivery/<load>-<0..3>.webp` (transparent) + `delivery.json`; phone sprites `delivery-sm/` (960 px, made with `cwebp -q 80 -alpha_q 90 -resize 960 540`; run.py does not make them) | 1920×1080, 48 spp; 13 min |
| Checking a load | `r10.py --job still --load KEY` | `<KEY>.webp` | one load on the EPAL 1 |
| Round 11 A, B, C, E, F | `r11.py --job sliced/fit/infinity/silk/dominoes` (`run.py r11`) | `public/dev/r11/<job>/000-NNN.webp` | 1920×1080, 48 spp (infinity 64); sliced 120, fit 120, infinity 144, silk 180, dominoes 144 frames; on the PC sliced 21 min, fit 17, infinity 29, silk 21, dominoes 17 (1 h 45 in all, about 7–12 s a frame) |
| Round 11 D | `opening.py --place factory/india/port/europe --pass seg/portal/portal2` (`run.py r11-opening`: all twelve runs in that order, then `opening_comp.py`) | intermediates in `tools/render/out/opening/`, final `public/dev/r11/opening/000-335.webp` | 1920×1080, 40 spp, motion blur; on the PC seg 43 min, portal 32 min, portal2 a few seconds a frame (it renders only a border round the far opening) |
| Logo round 1 (facade) | `logo_wall.py` (`run.py logo-wall`; run `tools/brand/marks.py` first) | `public/dev/logo/wall/<concept>-<palette>.webp` + `-sm` (make_small kind `photos`) | 1920×1080, 64 spp; 28 images in 5 min on the Mac |
| Logo round 2 (backdrop) | `logo_stack.py` (`run.py logo-stack`) | `public/dev/logo/r2/stack.webp` + `-sm` | 2400×1800, 96 spp, webp q 94 (q 84 banded the sky); 30 s on the Mac |
| Logo round 3 (wall, block) | `logo_r3.py --job wall|block --key A|B` (`run.py logo-r3`; run `tools/brand/bridge.py` and `svg2png.mjs` first) | `public/dev/logo/r3/{wall,block}-{A,B}.webp` + `-sm` | 2400×1600, 96 spp, q 92 |
| Catalogue (28 pallets) | `render_pallet.py` via `render_all.py` | `src/assets/products/<slug>/1-5.webp`, `public/models/<slug>.glb` | 1600 px, 128 spp; about 74 s per pallet (5 views + GLB) on the PC, 35 min for all |
| Container film | `container.py` | `public/dev/r5/container/000-149.webp` | 1600×900, 32 spp |
| In its place (hero B) | `anamorph.py` | `public/dev/r5/anamorph/00-60.webp` (frame 30 = sweet spot) | 1920×1080, 40 spp |
| Two worlds, Europe | `europe.py` | `public/dev/r5/worlds/europe.webp` | 2400×1350, 128 spp |
| Two worlds, India | `jaali.py --frames 24` | `public/dev/r5/worlds/india.webp` | 2400×1350, 128 spp |
| Look inside (hero C) | `xray.py --pass photo/xray/ids` | `public/dev/r5/xray/` | 2400×1350, 128 spp; ids.png: red = 10 × part number |
| Round 4 (archive) | `jaali.py`, `rann.py`, `resting.py` | `public/dev/r4/` | commands in each script's docstring |

Phone versions (`make_small.py`): films every second frame at 800×450 (`mark-sm`, `container-sm`), hero frames at 960×540 (`anamorph-sm`), stills at 1200×675 (`*-sm.webp`). Pages pick them on screens up to 900 px wide.

**Timings on the Mac (M4, 10-core GPU), rough:** Mark about 1 h in total (smoke frames about 45 s each, the rest about 15 s); container about 40 min; anamorph about 30 min; each 2400×1350 still 1–3 min.

**Timings on the PC (RX 9060 XT, HIP),** one full-quality frame per scene on 2026-11-23, each including about 3 s of scene setup: Mark smoke frame 26 s, plain frame about 6 s; container 9 s; anamorph 13 s; 2400×1350 stills 12–27 s; X-ray IDs 3 s. Estimated from those (not yet measured end to end): Mark about 25 min, container about 15 min, anamorph about 10 min.

**Lessons:**
- Pressed-chip blocks: a procedural material read as terrazzo or MDF; a CC0 scan (ambientCG Chipboard008, box projection, random offset per object) reads true. Bright scans wash out under the studio light: darken them (`value`) rather than desaturate. The GLB gets the same scan at 1K with box UVs (`render_pallet.py`), and the staple is kept out of the AO bake.
- A long render queue started from the Bash tool dies with the Claude session; start it detached with PowerShell `Start-Process ... -WindowStyle Hidden`, and make each step resumable.
- Always render one test frame at half size first (`--test`), look at it, then run the sequence.
- One Blender process at a time: on the Mac, three in parallel were slower than two.
- Volume smoke is slow: keep it to the frames that show it (`mark.py` fades it out by frame 56).
- Exposure: AgX "Medium High Contrast". Pale wood turns pink if overexposed.
- Seamless backgrounds use a world shader that shows a flat colour to camera rays, and a floor that fades into that colour with camera distance (no horizon line).
- A generated image must be saved to a file and reloaded before Cycles sees it (the `_*.png` files in `hero/`, now ignored by git).
- An anamorphic part must keep the depth order of the real pallet (deck closest, then stringer boards, blocks, bottom boards), or hidden parts show through.
- The scroll player must rest on whole frames, or a half cross-fade leaves a double image when scrolling stops.
- Blender on Windows resolves a relative output path from the drive root (`C:\`), not the working folder: keep every path handed to Blender absolute (`common.py` does this for `--out`; the textures and stamps already are).
- Freestyle (ink lines) draws nothing over holdout surfaces: for a lines-only pass give every surface a fully transparent material instead (`blueprint.py`). AgX shifts any line colour, so render the lines white on transparent and colour them afterwards (`compose_lines.py`).
- Exact booleans fail silently (the object renders empty) on a cutter with duplicate points or flipped faces: build cutters with bmesh and run `recalc_face_normals` (`frieze.py`, `carved.py`, `inspect.py`).
- The seamless studio's backdrop must be as bright as the lit floor, or a grey band shows where the floor fades out: about `bg_strength=3` for a white studio under AgX.
- Cutting a part into pieces: Object Info > Random differs per object, so every piece of one board gets a different tone. `r11.py` (`own_random`) makes the wood read a per-object property `pe_rand` instead and gives all pieces of a part the same value. Apply the bevel before slicing (`new_from_object`), or each cut gets a bevelled groove.
- `bpy.ops.object.transform_apply(scale=True)` also applies location and rotation (their defaults are True): pass `location=False, rotation=False` when only the scale should go.
- Mirror rooms: a tinted mirror loses light on every bounce and the far reflections go dark; use a perfectly white mirror and fade it into an emission haze by Light Path > Glossy Depth (`r11.py --job infinity`).
- Cloth: wind barely moves a sheet lying flat on something. To take a draped cloth off, start a second simulation from the settled shape (`new_from_object` with only the cloth modifier on) and pin one edge to an animated hook (`r11.py --job silk`).
- Rigid bodies and cloth simulate only when frames are stepped in order (`scene.frame_set`): simulate every frame first and record the result, then render the frames wanted (`--job dominoes`).
- A portal (another place seen through an opening): a holdout card over the far opening, visible to the camera only, gives alpha 0 there even with an opaque film; render the other place from the same relative camera and lay the first render over it (`opening.py`, `opening_comp.py`). Keep the space behind the arrival pallet empty, since the portal camera looks through it from there. The camera's clip start must be a few millimetres inside a 100 mm opening. Two seam rules learnt the hard way: (1) the camera's look-ahead past the end of one stretch must follow the next stretch's path (`Flight.at` goes on along it), or the heading jumps 2–6° at every hand-off; (2) once the camera is inside the opening, the far pallet of the next place is big enough to see, so its own opening needs the place after next (`portal2`), or it flips from wall to that place at the seam. A fast camera loop needs whole frames on the page (`HeroLoop` `hold`): the player's usual cross-fade between neighbouring frames shows a double picture when the camera moves fast.

**Render rules from the owner (do not break; copied from the earlier catalogue handoff on the Mac):**
- Chamfers only where the official drawing has them; no generic bevels. Corner chamfer through every layer at that corner: EPAL 1 = 17 mm, EPAL 2/3 = 24 mm, CP = 20 mm, all at 45°.
- Outer bottom boards of EPAL-type pallets: chamfered only between the blocks, on the outer top edge, about 11 mm deep with curved run-outs. The pinewood middle bottom board has no chamfer. GMA notches are rounded.
- Approved look (5 Nov 2026): pale straight-grain spruce, 3 mm eased edges, small bright nails, a few knots on one deck board per pallet, CC0 textures Wood096 (pine) and Wood060 (hardwood). Wood095 was rejected. Never open the `.blend` files inside texture zips. If the look changes, test one pallet and get the owner's OK before re-rendering all 28.
- **Where the marks go (EPAL's own sheets; EPAL-licensed pallets only):** EPAL 1/2/3: EPAL oval on the left and right corner blocks; IPPC mark (plus licence number, year and month) on the centre block. CP1–CP9: IPPC mark on the left-hand corner block, CP type and EPAL ID on the centre block, EPAL oval on the right-hand corner block. Pinewood, hardwood, GMA and collar are not EPAL: IPPC mark only. Never stamp the company name on the pallets.
- **Open data issue:** for CP8/CP9 board counts, EPAL's sheets say 28 and 24 but the drawings give 21 and 18 (the renders follow the drawings). Settle it with the licence documents. Pinewood/hardwood/GMA/collar layouts were measured from a reference range; the owner's production drawings win.
- **Content rules from that handoff:** specs may match Jay Wood's range, but all text must be original (never copy their text or images). Use real names (EPAL 1/2/3, CP1–CP9, "pallet collar"). Never reuse Ambica's page text or photos. EPAL load ratings only on licensed pallets.

**Launch re-render (blocker):** once the EPAL licence and Pallet Euro's own HT code exist, set `tools/render/brand.json` (`ippc.code`, marks) and re-render everything: the hero scenes and films via `run.py`, and the 28 catalogue products plus GLBs via `python tools/render/render_all.py` (set `"glb": true` in `brand.json`, or pass `--glb`). The catalogue renderer came from the Ambica repo on 2026-11-23 (`render_pallet.py`, `pallets.py`, `make_stamps.py`; Metal-only GPU code replaced, output paths made absolute). `make_stamps.py` redraws the IPPC stamp from `brand.json` once the real HT code exists. `brand.json` holds EPAL's mark layouts for EPAL 1–3 and CP1–CP9.

## 9. Open questions waiting on the owner

- Site round 2 (asked 2026-12-01): #143 entrance, #144 category layout, #145 inner-page look; #146 reminder: minimum order, lead time, reply time, hours (#135); #147 keyword research (#138). Full text: `docs/decisions.md`.
- Answered 2026-12-01 (#127–#142): round 1 turned down; chip blocks, staple and the two new category pictures approved.
- (Answered, kept for reference) The rest of the site (asked 2026-11-30): #127 entrance, #128 category layout, #129 inner-page direction, #130 "Others" items, #131 used/repaired EPAL, #132 compressed wood, #133 category pictures, #134 the Mark second cut, #135 minimum order, lead times and hours, #136 order steps, #137 the other guides, #138 keyword research. Full text: `docs/decisions.md`.
- Round 11: #81 is answered for now (B "Exact fit", #122); #82 (keep D "Through the opening" for a section further down) is still open.
- Trial logo (asked 2026-11-28): #114 site blue or the file's blue; #115 confirm no other business has used it (only matters if it becomes a candidate).
- Logo round 3 verdict (asked 2026-11-28): #118–#121, on hold while a designer makes the logo (2026-11-30). (#103–#113 are void: rounds 1 and 2 were rejected.)
- Round 2 (still open): domain, own factory address/phones/email, which EPAL products the licence covers, status of the other certificates (numbers, issuers, validity, scans), trademark ® or ™, what "SOP" and "IIP" mean, whether to mention 20+ years of experience, real figures (capacity, area, HT chamber, people), launch timing.

## 10. Not in this repo (on the Mac only)

- **Ambica site repo** `/Users/wewake/VSC/APIPL/apiplSite`: the original 28-product render pipeline and assets. What this project uses is already copied in: `palletkit.py` (lines 1–741 of its `render_pallet.py`), textures, stamps, geometry, catalogue data, dev renders (one cut-out per pallet plus some extra views, `src/assets/dev-renders/`). Since 2026-11-23 also the batch catalogue renderer (`render_pallet.py`, `pallets.py`, `make_stamps.py`, stamp artwork; fetched read-only from GitHub `WeWake1/apiplSite`, which this PC's git login can read). **Deliberately not copied:** Ambica's 28 GLB models and its 5-view catalogue renders (they carry `IN-083 HT`; `render_all.py` regenerates both with Pallet Euro's dev marks). Never edit that repo, and never let it show on this site.
- There are no `.blend` files to carry: every scene is built by a script, so the round-4/5 renders can be remade from this repo alone (proven on the PC on 2026-11-23).
- **Earlier Pallet Euro attempt** `github.com/WeWake1/PalletEuro`: EPAL stamp setup, product copy, guides. Reuse data and copy only, not its design.
- **OpenSEO** (`../open-seo` next to this folder on the Mac, cloned from `github.com/every-app/open-seo`) with the owner's DataForSEO key in `.env.local`. On the PC: clone it next to this repo, copy `.env.example` to `.env.local`, paste the key (never commit it), follow its README. DataForSEO gives $1 free credit; the minimum top-up is $50.
- **Claude's memory files** on the Mac: their content is now in section 5.
- **The chat transcripts** of the earlier sessions: not copied. This file, `docs/decisions.md` and `docs/prototypes/README.md` hold what matters from them.

## 11. Next steps (when the owner is ready)

1. Get #143–#147 answered; check the re-render queue finished (all steps `.done` in `tools/render/out/rerender_chip/`) and look at the new hero, Mark and container frames; the logo from the designer (then: the entrance's name, the header, the favicon). Remind the owner of #135 (minimum order, lead times, hours).
2. Port the chosen versions into production (`src/pages/`, on `Base.astro`): the home page (entrance with the once-per-visit head script described in `Entrance.astro`, hero, the Mark, categories, guides, FAQ, container story), the Products hub, category and product pages (all 28), About, Contact with the PHP form (`/quote.php`: honeypot `website`, server-side checks, mail to the owner), Certifications (then one page per certificate), Guides, Privacy. Keep `noindex` until launch; Lighthouse mobile 99–100 (deferred frames and lighter phone frames; the 3D model only on tap; self-host `@google/model-viewer` instead of the prototype's CDN). Move each product's geometry recipe into `src/data/range28.ts` so nothing in production imports `products-ambica-source.json` (the prototype's `catalogue.ts` reads it only for that mapping).
3. Keyword research with OpenSEO (#138), then settle titles, H1s, descriptions and addresses; write the other five guides from checked sources (#137).
4. "The Line" (all pallets on a conveyor, approved for the Products page, #25): render it photoreal when the Products direction is chosen.
5. Launch blockers (`docs/decisions.md`): EPAL licence certificate; re-render all renders and GLBs with Pallet Euro's marks; real company details; delete the prototype (`src/pages/prototype/`, `src/components/proto/`, `src/layouts/Proto.astro`, `src/assets/dev-renders/`, `public/dev/`).

## 12. Session log

- **2026-11-06/07:** Kickoff. Brief, EPAL register research, skills installed (`.claude/skills/`), stack chosen, Astro scaffold, OpenSEO cloned. Round 1 (dark) was rejected; rounds 2 and 3 were built and judged.
- **2026-11-07:** Round 4, the first photoreal Blender heroes (new `palletkit.py`, `tools/render/hero/`). Indian light became the fallback.
- **2026-11-07/08:** Round 4 archived. Round 5 built: three heroes plus the Mark and container scroll films. About 3 h of GPU renders; the Mac slept twice mid-queue. Docs and decisions updated.
- **2026-11-23:** Prepared the move to the Windows PC.
  - Added this handoff file and pointed CLAUDE.md at it.
  - `common.py` now picks the GPU automatically (Metal / OptiX / HIP / CUDA / oneAPI).
  - Added `tools/render/run.py` (saved render settings) and `make_small.py` (phone versions).
  - Moved the review scripts into `tools/shot/` (puppeteer-core as a dev dependency).
  - Git: ignore Python caches and generated textures; `.gitattributes` for line endings; `.nvmrc`; `npm run proto`.
  - Found the GitHub repo is public. The owner chose to keep it public, and to commit and push themselves (`docs/decisions.md` #29–#30).
- **2026-11-23 (on the Windows PC):** Set up and verified the PC (section 3).
  - Fixed two Windows-only render bugs in `common.py`: frames were written under `C:\` instead of the repo, and Cycles also used the CPU's built-in GPU (about 25% slower).
  - Every round-5 scene renders on the RX 9060 XT; frames match the Mac's. The PC's timings are in section 8.
  - The site type-checks and builds; the review scripts run (hero B, desktop and phone: 0 errors, 0 overflow).
  - Kept Node 22.23.5.
  - Later the same day (owner: "stop the old dev server, install whatever you want, start the final home page"):
    - Stopped the stale dev server; installed cwebp.
    - Built the production foundation (section 7). Mobile Lighthouse 100/100/100 (SEO 69 = the `noindex` gate).
    - Two small visual changes from the prototype: grey small text darkened for contrast (`--ink-3` #7a8396 → #667085); phone header shows logo and Menu only.
    - Re-asked the round-5 questions and asked #35–#38.
- **2026-11-23 (evening, PC):** Round-5 verdict (#39–#47): heroes turned down, both scroll stories loved.
  - Mark film re-rendered with 335 frames (smoother scroll; `mark.py` samples every half story frame).
  - Round 6 built and rendered: Daybreak, Neem shade, Bullet time (`docs/prototypes/README.md`). Round 5 archived at `/prototype/round-5/`.
  - Product URLs now carry "epal" for EPAL-licensed products (`productPath()` in `range28.ts`).
  - Catalogue renderer brought over from GitHub `apiplSite`; tested on EPAL 1 and CP3 (views + GLB) on the Radeon. `brand.json`: EPAL 2/3 and CP mark layouts.
  - Waiting: round-6 questions #48–#50.
- **2026-11-23 (night, PC):** Round-6 verdict (#51–#53): no hero ("good, but not up to what we want"); the X-ray and Two worlds ideas kept only if refined; catalogue render approved.
  - Round 6 archived at `/prototype/round-6/`. Round 7 built and rendered (`blueprint.py`, `frieze.py`, `carved.py`; `compose_lines.py` colours the drawing's ink).
  - Inner-page demos at `/prototype/inner/`: the part inspector (`inspect.py` photo + ID map, `Inspect.astro`, `epal1-parts.ts`) and before/after (`inspect.py --pass generic`, `BeforeAfter.astro`).
  - Catalogue rendered: 28 × 5 views + 28 GLBs with dev marks (35 min). Not used by any page yet (#57).
  - Shared sawdust helper moved into `common.py` (`grains`, `set_grains`). New review script `tools/shot/inner.mjs`.
  - Waiting: round-7 questions #54–#57.
- **2026-11-23 (late night, PC):** Round-7 verdict (#58–#62): no hero, and no more cursor-driven heroes; the owner picked four kinds of motion for round 8.
  - Round 7 archived at `/prototype/round-7/`. Round 8 built: `layers.py` (explode, assemble, film, orbit, orbit-ids), `container.py --still`, `jaali.py --glide`; components in `r8/`.
  - Anatomy viewer replaces the inspector (`Anatomy.astro`, `trace_ids.py`, OpenCV installed). Product cards switched to the catalogue renders.
  - Lesson: a render started with a trailing `&` in the Bash tool keeps running; two queues then share the GPU at half speed. Start long renders only with the tool's background option.
- **2026-11-23 (round-8 verdict, PC):** #65–#66. Round 8 archived at `/prototype/round-8/`; round 9 = four bold stills (`r9.py`, `r9/HeroStill.astro`), motion to follow the pick. Anatomy fixed: nothing selected by itself, selections clear (same item again, empty space, Esc), smooth eased turning on 72 angles. Waiting: #67.
- **2026-11-24:** Round 9 turned down (#68). The owner's idea for round 10 logged (#69); questions #70–#75 asked before building.
- **2026-11-24/25:** #70–#75 answered (all yes; Stepwell dropped, forklift wanted). Round 9 archived. Round 10 built: eleven loads (`loads.py`), forklift with telescoping mast and racking (`warehouse.py`), `r10.py` jobs, components in `r10/`. Lessons: building dozens of loaded pallets object by object slows Blender to a crawl (each `bpy.ops` call updates the whole scene): build each kind once into its own collection and place collection instances; Blender keeps running after its shell is stopped, so check for a leftover `blender.exe` before starting another render.

- **2026-11-25 (PC):** Round 10 turned down (#76); "The industries" goes to the About page (#79). Round 11 from a checklist the owner ticked (#77–#80): six loops (`r11.py`, `opening.py`, `opening_comp.py`, `r11/HeroLoop.astro`). Round 10 archived at `/prototype/round-10/`. After the first full render of D, the hand-offs between places were fixed (look-ahead along the next stretch; a `portal2` pass for the far opening; frames 60–83 of each stretch re-rendered in about 20 min), the flight plays whole frames, and the phone crops of Sliced and Dominoes moved right so their widest moment stays whole. Lessons in section 8. Waiting: #81, #82.

- **2026-11-27 (Mac):** Logo and brand identity started. Reviewed the designer's sheet; asked #83–#93 (name, colour, structure, uses, symbol directions, type, tagline, trademark, process). Later: #83–#93 answered; read the owner's FigJam board (strategy doc, moodboard, reference logos, mockups); added `SITE.legalName` and schema `legalName` ("Pallet-Euro Packaging LLP"); asked #94–#102, answered the same day. Built **logo round 1**: `tools/brand/` (drawn letters, seven concepts), `/prototype/logo/`, `logo_wall.py` (28 facade renders, 5 min), make_small kind `photos`, `tools/shot/logo.mjs`; Proto layout and global.css accept variant G. Lessons: paint in direct sun renders brighter under AgX (darken the paint, linear × 0.55); an SVG zoom panel needs `overflow: hidden` or the whole drawing spills out; Astro scoped `.a svg` beats `.b` (raise specificity). Waiting: #103–#108, #81–#82.
- **2026-11-27 (Mac, late):** Logo round 1 rejected ("the worst possible"); the owner said to leave everything else and focus on the logo, and sent one reference (stacked bars cut like boards on legs, white over a fortress photo). Sketched about 35 symbol ideas in that language on EPAL numbers, kept five. Built **logo round 2**: `tools/brand/stack.py`, `src/data/logo-r2.json`, `/prototype/logo/` (round 1 moved to `/prototype/logo-r1/`), backdrop scene `logo_stack.py` (`run.py logo-stack`). Lessons: the owner judges a logo by a bold symbol shown big on a strong photo, not by construction notes; webp q 84 bands a smooth sky (use q 94 for stills with sky). Waiting: #109–#113, #81–#82.
- **2026-11-28 (Mac):** Logo round 2 rejected; round-3 letter sketches (P, E, € cut from deck boards) also rejected ("I don't want you to use letters"). Asked four questions (#114–#117) and got a precise brief. Sketched about 40 abstract ideas; kept "The Bridge". Built `tools/brand/bridge.py`, `src/data/logo-r3.json`, `/prototype/logo/` (round 2 moved to `/prototype/logo-r2/`), `tools/render/hero/logo_r3.py` (board-formed concrete wall, burnt pallet block; `run.py logo-r3`), `tools/shot/svg2png.mjs`. Lessons: the owner sees every image Claude opens while working (sketch sheets included); a Brick texture on a vertical wall needs (x, z) fed in, or the boards run vertically. Waiting: #118–#121, #81–#82.
- **2026-11-28 (Mac):** At the owner's request, their older logo (not final, "just to see how it looks") was traced to SVG and put on all 11 prototype pages, `/` and the favicon. Checked at 1440, 1101, 390 and 320 px (no errors or overflow; at 320–360 px the prototype header's quote button is clipped, as it was before). Waiting: #109–#115, #81–#82.

- **2026-11-30 (PC):** The owner: finish the rest of the site while a designer makes the logo; hero B for now; categories; an entrance; the Mark less zoomed in, smoother, without the flight; several versions of every page. Asked #122–#126 first (answered). Built the home prototype (`/prototype/`, round 11 moved to `/round-11/`): six entrances, three category layouts, guides with drawings from real data, FAQ, full header and footer; the Mark second cut (`mark.py --cut v2`, 497 frames); five category renders (`categories.py`, a used EPAL 1 and a compressed wood pallet modelled); every inner page in three directions (Products hub, 5 categories, "Others", 28 products, About, Contact, Certifications, Guides, one full guide, Privacy). Checked EPAL 1/2/3 figures on EPAL's pages (all match). New review script `tools/shot/site.mjs` (entrance frozen at set times, sections, page strips). Lessons: in Git Bash, a bare `/prototype/` argument becomes a Windows path (use `MSYS_NO_PATHCONV=1` and `C:/...` output paths); CSS `rotateY` with a positive angle swings a door away from the viewer (y points down), and children of a turned element need their own `backface-visibility: hidden`; Chrome sends pointerenter when the page scrolls under a resting mouse (use pointermove for hover previews); a transparent render with a shadow catcher needs its shadow faded before the frame edge; `Image.save_render` re-applies the view transform (use `Image.save`). The Mark render stopped when the earlier session ended at frame 187 and was resumed with `--frames 187-496` (34 min); all 497 frames checked, phone versions made, captions retimed to the picture. Category renders final (21 s each; shadow faded before the frame edge). Type check: 0 errors. Nothing committed (the owner commits). Waiting: #127–#138.

- **2026-12-01 (PC):** The owner committed site round 1 and turned it down; EPAL blocks are pressed wood chips. Checked EPAL's photos (chip blocks on EPAL 1–3 and CP) and INKA/Litco for the compressed wood pallet. Built chip blocks (`chip_tex_material`, CC0 scans Chipboard008/003) and EPAL's control staple in `palletkit.py` and `render_pallet.py`; rebuilt the compressed wood pallet to INKA's form; made the used pallet more real; showed a review board (approved, #139–#141). Started the detached re-render queue `rerender_chip.py` (catalogue and GLBs, stills done on the day; hero, container, anatomy, Mark, industries running). Archived round 1 at `/prototype/site-r1/`; studied the three reference sites; built round 2: entrances G–K, category layouts 4–6, inner pages on shared blocks with three looks D/E/F. Desktop and phone checks clean; type check 0 errors. Nothing committed (the owner commits). Waiting: #143–#147.

## 13. Updating this file

At the end of each session: rewrite section 1 to match reality; add one line to section 12 (date, what changed, what is waiting); update sections 7–8 when code or render settings change; move answered questions out of section 9 (the full answers go in `docs/decisions.md`). Keep it short enough to read in five minutes.
