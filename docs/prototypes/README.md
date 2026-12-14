# Prototype history

Every design round, what it tried, and the owner's verdict. Screenshots are 1440 px desktop and 390 px phone.

## Round 1 · dark (7 Nov 2026) · rejected entirely

Folder: `round-1-dark/`. Code deleted.

| | Direction | Idea |
|---|---|---|
| A | The Register | Passport-style record card, guilloche linework, rubber stamps, certificate ledger |
| B | The Object | Huge "1200 × 800 × 144" numerals, pallet on black with callouts, technical drawing |
| C | The Port | Split-flap "how many fit" board, stencil type, "cleared for Europe" board |

Verdict: "I hate everything." The owner wanted a **light** background (the brief was misread as dark), and disliked every UI element.

## Round 2 · light (7 Nov 2026)

Folder: `round-2-light/`. Still viewable at `/prototype/round-2/` (code in `src/components/proto/archive/r2/`).

| | Direction | Idea |
|---|---|---|
| A | Studio | "Europe’s standard pallet, made in India." EPAL 1 render on white, cross-fading through five studio angles |
| B | Assembly | "Built to the EPAL standard." Live 3D EPAL 1 that builds itself, gets its marks, shows dimensions, can be pulled apart |
| C | Certified | "Licensed by EPAL. Check it yourself." Deep-blue block, cycling stack of certificate documents |

Verdict:
- **Keep:** the headline "Europe’s standard pallet, made in India." (A); the product cards after the hero (A); "Certified at every step" (B); "Your next container, on EPAL pallets" as the quote band (C).
- **Reject:** all three hero concepts. The five-angle turntable is "good but generic".

## Round 3 · hero concepts (7 Nov 2026)

Folder: `round-3-heroes/`. Still viewable at `/prototype/round-3/` (code in `src/components/proto/archive/r3/`). Every variant keeps the chosen headline and is followed by the kept sections (product cards, "Certified at every step", "Your next container" band). One typeface (Urbanist) except the band, which keeps its condensed caps.

| | Hero | Idea | Motion |
|---|---|---|---|
| A | The Line | All 28 pallets roll along a conveyor through a quality-check gate; a readout names each one as it passes | Continuous; hover stops it |
| B | The Stack | Tall stacks of EPAL 1 pallets drop into place one by one, with spec tags (scale) | 2.5 s build, then a slow sway |
| C | The Mark | Opens on a close-up of the corner block; the EPAL mark brands in hot orange and cools; the camera pulls back to the pallet | 4 s film, then a slow drift |
| D | The Container | A deep-blue 20' container opens its doors on a load of EPAL pallets (real floor-fit layout) | 3.5 s, doors and camera |

B, C and D are live 3D built from `pallet-geometry.json`; A uses the studio renders.

Verdict:
- **Not heroes, but keep the ideas:** C (The Mark) as an Apple-style scroll section after the hero; A (The Line) on a products or certifications page.
- **Disliked:** B (The Stack) and D (The Container). The container idea may move into the "Your next container" band.
- **Quality:** the live 3D (wood, container) looked "low quality, fake, non-realistic". Hence round 4: photoreal Blender renders only.

## Round 4 · photoreal heroes (7 Nov 2026)

Folder: `round-4-heroes/`. Still viewable at `/prototype/round-4/` (code in `src/components/proto/archive/r4/`). No live 3D: every picture is path-traced in Blender (Cycles) from the exact pallet geometry and the approved wood look, then played back as image frames. Scenes: `tools/render/hero/` (`jaali.py`, `resting.py`, `rann.py`), shared builder `tools/render/palletkit.py`. Frames in `public/dev/r4/` (dev only: EPAL oval and the `IN-XXX` placeholder).

| | Hero | Idea | Motion |
|---|---|---|---|
| A | Indian light | An EPAL 1 in a pale stone room; morning sun through a jaali (Indian stone lattice) throws its star pattern over the wall, floor and pallet. Europe's standard pallet, Indian light | Desktop: the cursor moves the sun (48 frames, 1.3 MB). Touch: slow drift |
| B | On the headline | The headline very large on white; the pallet is set down on the word "pallet," with its real contact shadow; the word gives a little under the weight | 1.7 s set-down, hover lifts it; "Set it down again" |
| C | White desert | One EPAL 1 alone on a white salt desert (after the Great Rann of Kutch) under a physical sky; headline in the sky | Seamless 9.5 s camera sway (72 frames, 3.2 MB); Pause button |

Phones: the picture comes first (5:4), then the headline. Header floats transparent over A and C on computers.

Verdict:
- **A (Indian light) is "still good enough"**: the fallback hero if no later concept wins.
- **Disliked:** B (On the headline) and C (White desert).
- Everything else asked after round 4 was answered yes (decisions #22–#27), and the owner asked to see the Mark and the container as Apple-style scroll stories.

## Round 5 · hero concepts and two scroll stories (8 Nov 2026)

Folder: `round-5-heroes/`. Archived at `/prototype/round-5/` (`?variant=A|B|C`). All photoreal Blender renders (`tools/render/hero/`), frames in `public/dev/r5/` (dev only: EPAL oval and the `IN-XXX` placeholder).

| | Hero | Idea | Motion |
|---|---|---|---|
| A | Two worlds | The same EPAL 1 from the same camera in two rooms: a north-European warehouse (white brick, cool light through a steel factory window, `europe.py`) and the Indian jaali room from round 4 (`jaali.py`). The seam between them follows the cursor: Europe's standard, made in India | Cursor moves the seam; phones: it sweeps by itself, drag to move |
| B | In its place | An anamorphic installation in a white gallery: the pallet's 20 wooden parts hang on fine wires at very different depths and line up into the exact pallet from one spot only (`anamorph.py`) | 61 orbit frames; on load it parts and settles; cursor movement fans the layers out, they settle when it rests; phones: every 7 s |
| C | Look inside | An EPAL 1 in low morning sun; a lens follows the cursor and shows it as an X-ray in the brand blue, with all 78 nails, and names the part under it (`xray.py`: photo, X-ray and an ID map) | Lens follows the cursor; phones: it wanders, touch to move |

Scroll stories under every hero (owner's request after round 4), pinned and scrubbed on computers, played once by themselves on phones (rule 7):
- **The Mark** (right after the hero, `mark.py`, 168 frames): a steel head brands "EPAL in oval" into the corner block (glow, smoke, cooling), the camera tracks to the IPPC HT mark, flies through the fork opening under the deck, and pulls back to the whole pallet. Captions use only facts checked on EPAL's page (decisions, after round 4).
- **Your next container** (the closing band, `container.py`, 150 frames): a weathered deep-blue 20' box opens its doors (right-hand door first, as on a real box) on 11 EPAL pallets of cartons; the camera rises, the roof lifts away and shows the standard 7 + 4 floor layout; it ends on the deep-blue quote card.

Verdict (23 Nov 2026, decisions #39–#42):
- **B (In its place) disliked.** No hero chosen. The owner likes the **simplicity of round 2's A and round 4's A**; wants two new simple heroes and one "crazy cool" one.
- **The Mark: loved**, with more frames for a smoother scroll (now 335 frames, phones 168). **The container: loved.**

## Round 6 · two simple heroes and one crazy one (23 Nov 2026)

Archived at `/prototype/round-6/` (`?variant=A|B|C`), followed by the Mark and container stories. Rendered on the Windows PC (RX 9060 XT): scenes `tools/render/hero/daybreak.py`, `neem.py`, `bullettime.py` (`python tools/render/run.py r6`), frames in `public/dev/r6/` with `-sm` phone versions (dev only: EPAL oval and `IN-XXX`). One component plays all three: `src/components/proto/r6/HeroFrames.astro`.

| | Hero | Idea | Motion |
|---|---|---|---|
| A | Daybreak | Round 2's white studio with a real sun: one EPAL 1, the light travels a whole day. Sunrise low on the left (warm, the low sun shines under the deck through the fork openings), noon high behind, sunset low on the right (the shadow reaches toward the headline) | 48 frames; the cursor carries the sun across; phones: it drifts back and forth |
| B | Neem shade | Round 4's calm in a new place: an EPAL 1 in a sunlit lime-plaster courtyard under a neem tree the camera never sees. Its dappled shade (procedural neem leaves on two canopy layers) moves gently over wall, floor and pallet; the top left, behind the headline, stays in calm shade | 48-frame seamless loop; moving the cursor stirs the breeze |
| C | Bullet time | The crazy one: a dropped EPAL 1 frozen at the instant its corner meets the studio floor, tilted hard, with a puff and a spray of sawdust hanging in the air (22,000 grains placed by formula plus a volume puff) | 61 orbit frames; the cursor circles the camera around the frozen moment; phones: it orbits by itself |

Tried and dropped before showing: a long striped shadow from a low sun (a 14 cm pallet's blocks and boards block every gap, so the shadow is a flat blob) and a granite block landing on the pallet (the dust cloud hid the product).

Verdict (23 Nov 2026, decision #51): **"good, but still not up to what we want."** No hero chosen; another round, keeping every round saved.

## Round 7 · the same brief, moving something other than the light (23 Nov 2026)

Archived at `/prototype/round-7/` (`?variant=A|B|C`), followed by the Mark and container stories. Rounds 4 and 6 all moved the sun or the shade; round 7 moves the drawing, the viewpoint and the wood itself. Scenes `tools/render/hero/blueprint.py`, `frieze.py`, `carved.py` (`python tools/render/run.py r7`), frames in `public/dev/r7/` with `-sm` phone versions (dev only: EPAL oval and `IN-XXX`). One component plays all three: `src/components/proto/r7/HeroFrames.astro`.

| | Hero | Idea | Motion |
|---|---|---|---|
| A | From the drawing | Round 2's white studio: the EPAL 1 as a deep-blue technical drawing (Freestyle ink, hidden edges dashed) turning into the real pallet part by part, in assembly order (bottom boards, blocks, stringer boards, deck boards, then nails and marks), with its dimension lines (1200, 800, 144 mm). The brand blue is in the picture itself | 22 frames; the cursor goes from the drawing (left) to the pallet (right); phones: it drifts |
| B | Eye level | The camera on the floor of a sunlit sandstone courtyard, a hand's height up, close to the long side: the pallet becomes a low frieze with its three branded blocks, the fork openings like doorways; behind, out of focus, an arcade of pointed arches against a bright sky | 41 frames; the cursor moves the camera along the pallet (parallax through the openings); phones: it drifts |
| C | Carved | The crazy one: a solid slab of spruce, exactly the size of an EPAL 1, turns to sawdust along a rough front and reveals the finished pallet inside; the dust bursts up and fades, heavier grains settle on the floor | 48 frames; the cursor carves (right = more pallet); phones: it drifts |

Verdict (23 Nov 2026, decision #58): "good", but not the final hero; **every hero moving with the cursor "is getting boring: try something new."**

## Inner pages · Inspect and Before/after (23 Nov 2026)

Live at `/prototype/inner/` (`?variant=A|B`). The owner's refinements of round 5's unused heroes (decision #52). Renders: `tools/render/hero/inspect.py` (`python tools/render/run.py inner`), in `public/dev/inner/`.

| | Demo | Idea |
|---|---|---|
| A | Inspect (product page) | The real studio photo of the EPAL 1; the part under the cursor gets a thin blue outline and a label with its name and size (from a one-colour-per-part ID map); the parts table beside it (names, sizes, quantities from EPAL's drawing; plain HTML) lights up with it, and hovering a row outlines every part of that kind |
| B | Before and after (About) | Same studio, camera and light: a generic unmarked worn pallet (grey timber, grime and mould, one deck board missing and one broken, a split-off corner, a twisted block, rusty nails standing proud) against the EPAL 1; a drag handle (computers: it follows the cursor) and three short facts on each side |

Verdict (decisions #60–#61): Before and after **approved** for the About page. Inspect: not needed on every product page; it moves to **one guide page** and needs a polished highlight, more than one view, layer by layer, and an exploded view to play or turn. Rebuilt as "Anatomy" (below).

## Round 8 · four kinds of motion, none of them the cursor (23 Nov 2026)

Archived at `/prototype/round-8/` (`?variant=A|B|C|D`), followed by the Mark and container stories. The owner picked all four kinds of motion offered (decision #59). Scenes: `tools/render/hero/layers.py` (one pallet in its layers: explode, assemble, film, orbit, orbit-ids), `container.py --still`, `jaali.py --glide`; frames in `public/dev/r8/`.

| | Hero | Motion |
|---|---|---|
| A | Built in layers | A scroll story: the hero stays pinned on computers while scrolling takes the EPAL 1 apart into its layers (top deck first), each layer named at its end, then the page carries on. Phones: plays once by itself |
| B | The journey | Scenes that advance by themselves, each with a slow push-in and a progress bar: 01 Made in India (round 7's sandstone courtyard), 02 Loaded for export (the deep-blue container, doors open), 03 To Europe’s standard (round 5's European warehouse). Tap a bar to jump |
| C | The family | Tap to transform: EPAL 1, EPAL 2, EPAL 3 and CP1 under the picture; a tap sends the pallet's parts flying up and drops the new one in, layer by layer. Until the first tap it changes by itself every few seconds |
| D | Living photograph | Plays by itself: round 4's Indian light (the owner's favourite so far) as a slow camera glide into the jaali-lit room and back, on a sine, with no seam and nothing to do |

## Inner pages · Anatomy (replaces Inspect) and Before/after (23 Nov 2026)

`/prototype/inner/?variant=A`: the guide page's anatomy viewer. "Take it apart" plays the exploded view (48 frames); taken apart, drag or the arrow buttons turn it all the way round (36 angles); "Layer by layer" steps through top deck boards, stringer boards, blocks, bottom deck boards and nails; any part can be picked on the pallet or in the list. The highlight is vector: outlines traced from a double-size ID map (`tools/render/trace_ids.py`), a white-and-blue line around the part, the rest softly veiled.

Round 8 verdict (decisions #65–#66): **"good, but they still ain't cutting it. Something more unique, cool yet simple."** Anatomy approved for the guide page after two fixes (no layer picked by itself; smoother turning), both done the same night (72 angles, eased turning).

## Round 9 · four bold pictures, motion later (23 Nov 2026)

Archived at `/prototype/round-9/` (`?variant=A|B|C|D`). After eight rounds built around motion, this round finds the picture first: four bold, simple stills (only a slow settle as the page opens); the chosen one gets its motion next. Scene: `tools/render/hero/r9.py --scene indigo|plan|upright|macro` (`python tools/render/run.py r9`), pictures in `public/dev/r9/` (2400×1350 with `-sm`).

| | Picture | Idea |
|---|---|---|
| A | Indigo | An EPAL 1 carrying rolls of indigo-dyed cloth on a white studio: India's own blue, close to the brand's deep blue, the one strong colour |
| B | Plan | Straight from above on warm stone in late sun: the boards and their long shadows as a graphic poster |
| C | Upright | The EPAL 1 standing on its end against a lime-washed wall, low sun from the front right, like a piece of design |
| D | Close-up | One corner, close and cinematic: deck board ends, the chamfer, the branded block, shallow focus |

Verdict (decision #68): **"very, very simple"**: simple meant unique, cool and simple, not plain.

## Round 10 · the owner's idea: one pallet, every industry (24–25 Nov 2026)

Archived at `/prototype/round-10/` (`?variant=A|B|C`), followed by the Mark and container stories. Built from the owner's own idea (decision #69): an EPAL pallet carrying a different industry's load, one detailed, unbranded product per industry. All three play by themselves (no cursor). The eleven loads (`tools/render/hero/loads.py`): FMCG (bottled drinks on slip sheets, stretch-wrapped), Automotive (tyres), Pharmaceuticals (cartons under a quilted thermal cover with a logger), Chemicals & Polymers (two 200-litre drums), Engineering & Heavy Industries (an electric motor on skids), Food & Agriculture (crates of mangoes), Manufacturing (copper wire on reels), Logistics & Warehousing (mixed cartons with tape and labels, wrapped), Textiles & Apparel (rolls of indigo cloth), Exporters & Importers (jute sacks), Building Materials (clay bricks, strapped). Forklift and racking: `tools/render/hero/warehouse.py`. Scenes: `tools/render/hero/r10.py --job industries|lift|delivery|still`.

| | Hero | Motion |
|---|---|---|
| A | The industries | The owner's idea: the camera circles one EPAL 1 in the white studio; every few seconds the load lifts away and the next industry's load comes down and settles (374 frames, a 38-second loop); the industry is named under the headline and marked in the list of industries under the hero (plain text, for search) |
| B | Lift | A forklift raises an EPAL 1 of bottled drinks to the second beam level of a racking stocked with every other industry's load, drives it in, sets it down and backs out; the camera rises with the load (132 frames, 5.5 s, plays once, then "Play again") |
| C | The delivery | The forklift combined with the industries: a forklift drives in carrying one industry's load, stops beside the headline while the industry is named, backs out, and the next one drives in. Photoreal sprites from an orthographic camera (every load × 4 wheel phases, transparent, with its own shadow), slid across the page, so it is smooth at any frame rate |

Verdict (decisions #76, #79): **"not fitting in the hero page at all."** A "The industries" moves to the About page, where the site shows the industries it serves.

## Round 11 · "something crazy", picked from a checklist (25 Nov 2026; B “Exact fit” kept for now, #122)

Live at `/prototype/` (`?variant=A..F`), followed by the Mark and container stories. Claude offered eight ideas as a checklist; the owner ticked six (decisions #77–#80). All six are photoreal loops that play by themselves on computers and phones, no cursor, no scroll. One player for all: `src/components/proto/r11/HeroLoop.astro` (seamless loop, or forward-rest-back for Dominoes; it reads the frame count from the folder). Scenes: `tools/render/hero/r11.py --job sliced|fit|infinity|silk|dominoes` and `opening.py` + `opening_comp.py` (`python tools/render/run.py r11 r11-opening`), frames in `public/dev/r11/<name>/` with `-sm` phone versions.

| | Hero | Idea |
|---|---|---|
| A | Sliced | The EPAL 1 cut into 40 slices; they draw apart round the middle in a soft sideways ripple, so its end profile repeats in perspective, then close into the whole pallet (120 frames, 5 s) |
| B | Exact fit | Pallet after pallet comes out of a plaster wall on a flush belt, through a hole cut to the exact end shape of an EPAL 1 (the wall stays in the fork openings like forks); a dim tunnel behind makes the empty hole a crisp silhouette (120 frames, constant speed) |
| C | Infinity room | One EPAL 1 in a white room with mirror walls and a luminous ceiling: the same pallet repeated endlessly, fading into white haze; the camera drifts on a closed path (144 frames) |
| D | Through the opening | An endless low flight through fork openings: factory (rows of fresh stacks) → Indian courtyard (jaali light) → port (deep-blue containers) → European warehouse → factory. In through the long side past the branded blocks; the next place shows through the opening before the camera reaches it (a holdout in the first render, filled by a second render of the next place; the boards round the camera cross-fade to the new light). 336 frames, 14 s |
| E | Blue silk | A sheet of deep-blue silk floats down over the EPAL 1, settles over its boards, and is drawn away up and to the right like a launch; bare pallet at both ends (two cloth simulations) |
| F | Dominoes | 13 EPAL 1 pallets on end, winding toward the camera, topple one after another in slow motion under a raking sun; the page plays it back faster and they rise again (rigid-body simulation, 144 frames) |

Not built (unticked): "78 nails" and "The flock".


## Logo round 1 · seven concepts, four palettes (27 Nov 2026, rejected: “the worst possible”)

Folder: `logo-round-1/` (`concepts.webp`: all seven with their icons at 32 and 16 px; `wall-*.webp`: three of the 28 facade renders; `page-A-desk.webp`: the demo page). Now at `/prototype/logo-r1/` (`?variant=A..G`, arrow keys; `?palette=1..4`; toggles for the PACKAGING line, four taglines, replay).

Every concept uses the same drawn capitals (`tools/brand/letters.py`): a Swiss-style grotesk in the pallet’s millimetres, stems 145 (an EPAL block), every square outer corner cut at 17 (EPAL’s corner chamfer).

| | Concept | Idea |
|---|---|---|
| A | Four-way | Four EPAL 1 footprints (1200 × 800, to scale) turning round a 400 × 400 square; slide in from four sides |
| B | Hallmark | A solid plate in the EPAL 1 footprint (17 mm chamfers), the name cut out of it; pressed in like a stamp |
| C | Footprint type | PALLET over EURO justified to exactly 1200 × 800; small sizes use the solid footprint |
| D | The Corner | A heavy corner piece (arms 3 : 2, 45° outer cut), the name stacked inside its angle |
| E | Grain to grid | Six grain bands bending round an implied knot, straight and evenly spaced on the right |
| F | The Plate | A solid 1200 × 800 plate, as tall as the capitals, before the name |
| G | The Profile | The EPAL 1’s long side at true scale, as wide as the name, carrying it (boards ≈ letter stems) |

Each concept is shown large with its 1–2.5 s motion, as painted aluminium letters on a white factory front (Blender, same wall and sun for all, `logo_wall.py`), in a website header, a browser tab (the page’s own favicon follows the concept), a chat avatar, a visiting card and reversed on the brand colour.

Claude’s ranking (not the owner’s): A and D strongest (own symbol, work at 16 px), G clear but literal; B reads as a label, C has no small mark, E reads as waves, F is plain.

## Logo round 2 · the stack, after the owner’s reference (27 Nov 2026, rejected: “not up to the standard”)

Folder: `logo-round-2/` (`reference.png`: the owner’s reference; `page-A-desk.webp`: the demo page). Now at `/prototype/logo-r2/` (`?variant=A..E`).

Every bar is an EPAL 1 seen from its short end (800 wide, fork openings between legs at 100, 145, 100 mm), drawn as a bar 124 high with the openings cut 62 up, 40 apart: the reference’s proportions, not its picture (`tools/brand/stack.py`).

| | Symbol | Idea |
|---|---|---|
| A | Five high | Five pallets stacked: every bar a pallet, every cut a fork opening |
| B | Lifted | The same, the top pallet lifted clear: the moment it is placed or picked |
| C | Steps | Each pallet one leg (100 mm) further right; the stack climbs; outline 1200 × 780 |
| D | The E | Two short pallets turn the stack into an E |
| E | PE | Two stacks spell P and E (the P’s bowl has a real hole) |

Each is shown white over a Blender photo of a long wall of unmarked EPAL 1 pallets in low sun (`logo_stack.py`, like the reference’s fortress photo), then deep blue on paper with its motion (pallets arrive bottom first), then at 96–16 px (with a small-size cut), in a browser tab, as an app icon and burnt into a pallet block. Symbol only: no name, tagline or palette yet.

Claude’s ranking (not the owner’s): A strongest (plain, honest, closest to the reference in spirit), with B’s lift as its motion; D the reserve; C reads as stairs; E is busy at small sizes.

## Logo round 3 · “The Bridge” (28 Nov 2026; superseded 14 Dec by the designer’s logo, now at `/prototype/logo-r3/`)

The brief after two rejected rounds (#114–#117): pure abstract with a hidden picture, the pallet hidden and seen second, monumental, calm, precise, technical; bars, squares and blocks; no letters, no circles. Live at `/prototype/logo-r3/` (was `/prototype/logo/`) (`?variant=A` five bars, `B` six bars).

Stacked bars, each an EPAL 1 seen from its long side. The fork openings are cut up from below and grow in equal steps, so they rise into two stepped arches: a bridge (two, because an EPAL pallet has two fork openings). The top bar stays whole. Only the bottom bar is a pallet at true proportions, so the pallet is what you notice second. Every number is EPAL’s: bars 1200 × 145 (a deck board), 42 apart (the deck gap), openings cut 78 high (a block), bottom legs 145 and openings 382.5.

Shown as blue steel bars on a board-formed concrete wall in low sun and burnt into the middle block of an unmarked EPAL 1 (Blender, `logo_r3.py`); on paper with its motion and a “Show the hidden pallet” button; with the name (stand-in face); and small, with a three-bar cut for 32 px and below.

About 40 other abstract ideas were sketched and dropped before showing (reasons in `docs/decisions.md`, 2026-11-28).


## Site round 1 · the whole site, three directions (30 Nov 2026; turned down 1 Dec: “not a huge fan”, archived at `/prototype/site-r1/`)

Folder: `site-round-1/` (screenshots). The owner asked for everything except the logo: hero B for now, the five categories, an entrance, the Mark less zoomed in and smoother, and several versions of every page.

**Home** (`/prototype/`, switches `?entrance=` and `?cats=`):

| | Entrance | Idea |
|---|---|---|
| A | Sliced | The blue is nine deck boards: gaps open, the boards slide apart and carry the name off in strips |
| B | Doors | Two container doors with the name across them; the lock bars turn, the right door swings open first |
| C | Exact fit | A hole cut to the EPAL 1’s end profile opens under the name; we fly through the middle block into the hero |
| D | Engraved | A laser line rasters the name in, line by line; the blue lifts away |
| E | Horizon | A hairline draws across; the name rises above it, “packaging” drops below; the blue splits |
| F | Forks | A fork slides in under the name, takes the weight and lifts the blue away |

| | Categories | Idea |
|---|---|---|
| 1 | Index | One row per category: name, what is in it, the picture |
| 2 | Line-up | The five pictures on one floor line, at true relative scale |
| 3 | Expand | Five tall panels; the one you point at opens on deep blue |

Then the Mark (second cut: 0.75 m from the block, no flight under the deck, 497 frames), “Certified at every step”, “Before you order” (four guides, one technical drawing each, from real data), “Questions buyers ask” (FAQ schema), the container story.

**Inner pages** (`?variant=`, kept while moving between pages): Products hub, the five category pages and “Others”, all 28 product pages, About, Contact (quote form), Certifications, Guides with one full guide, Privacy.

| | Direction | Idea |
|---|---|---|
| A | Showroom | Image-led: big studio renders on white and mist, generous space, rounded panels (Jay Wood, We Are Pallets) |
| B | Drawing office | Swiss and technical: strict grid, hairlines, numbered sections, line drawings from the real geometry, specifications first |
| C | Statement | Editorial: condensed capitals, full-bleed photoreal scenes, deep-blue bands (Golden Pallet) |

Claude’s recommendation (not the owner’s): entrance C, categories 1, inner pages A with B’s drawing and specification table on product and category pages.

## Site round 2 · bolder, simpler, closer to the references (1 Dec 2026; verdict 14 Dec: categories 6, look D page by page; archived at `/prototype/site-r2/`)

Folder: `site-round-2/` (screenshots; `chip-blocks-review.webp` is the board that approved the pressed-chip EPAL blocks). The owner asked for more photoreal and motion, bolder and simpler, more distinctive, closer to the references (#142). The three reference sites were studied page by page first (screenshots kept out of this public repo).

| | Entrance | Idea |
|---|---|---|
| G | Exact fit, in depth | Round 1's C with a real wall: the opening's face and back edge grow apart as the camera passes through |
| H | Conveyor | The EPAL 1 end profile streams under the name, faster and faster, and carries the blue away |
| I | Through the name | The letters become windows onto the page; the camera flies through the E of EURO |
| J | Dock door | A roller shutter with the name rolls up over its drum, slat by slat |
| K | Pressed | A plate presses the name into the blue, which then lifts away |

| | Categories | Idea |
|---|---|---|
| 4 | One a screen | Each category a full screen: huge name, huge pallet; the next slides over it on computers |
| 5 | Big list | Five huge names, full width; the picture follows the pointer |
| 6 | Five tiles | Five big tiles, EPAL twice the size on deep blue |

| | Inner pages | After |
|---|---|---|
| D | Billboard: full-bleed photoreal heads, huge condensed capitals, deep-blue bands, square tiles | Golden Pallet |
| E | Gallery: huge sentence-case type on white, very large rounded photographs, plain lists | We Are Pallets |
| F | Monument: centred, white space, the pallet as an object, a sideways product rail | Jay Wood |

All inner pages share one markup (five blocks); the looks are layout, type and colour. Claude’s recommendation (not the owner’s): entrance G, categories 4, inner pages D.

The owner’s verdict (14 Dec, #144–#152): categories **6 Five tiles**; look **D**, adjusted page by page (Products: D’s tiles plus round 1 A’s “all 28 pallets” grid; Guides: D with plainer headings; new versions of Certifications, About and Contact). Contact D, E and F were “too shabby”. The entrance is still open (#143, asked again as #165).


## The final logo · the designer’s symbol, rebuilt, and six typefaces (14 Dec 2026; face 4 Zalando Sans Expanded chosen, #154)

Folder: `site-round-3/` (`logo-board.webp`). The designer’s symbol is final (#153): five black bars, each with an opening cut from below, the openings widening downwards. The owner sent a screenshot of it in a white box and asked for it to be made properly without the box (black bars on light, white on dark), and for professional samples of the typeface, which is still open.

Live at `/prototype/logo/` (`?face=1..6`, `?case=A` as set, `T` title case, `C` capitals): the symbol big; the six faces side by side; black on light and white on deep blue and on a render; in use (the site header at real size, a browser tab, a visiting card); small sizes, with a three-bar cut below about 24 px (now the favicon); the construction drawing.

The symbol, measured from the screenshot and made exact (`tools/brand/final.py`): five bars 255 × 20 on a 32 pitch, openings 12 deep, legs 105 / 90 / 75 / 60 / 45, the middle three bars with 8 × 8 corner cuts; every edge within 1–2 px of the designer’s file. The name in two lines tied to the bars: cap height two bar pitches, “Pallet” on the top of the third bar, “Euro” on the bottom of the fifth. ™, not ® (nothing filed, #92).

| | Face | Feel | Foundry, licence |
|---|---|---|---|
| 1 | Switzer, title case | Calm: a Swiss-style grotesk, nothing in it that will date | Indian Type Foundry, Ahmedabad; ITF Free Font Licence (logos and trade-mark registration allowed) |
| 2 | IBM Plex Sans, title case | Engineered: the face in the designer’s file, set properly | Bold Monday for IBM; SIL OFL |
| 3 | Schibsted Grotesk, title case | Sturdy: a compact Nordic newspaper grotesk | Bakken & Bæck, Oslo; SIL OFL |
| 4 | Zalando Sans Expanded, capitals | Monumental: wide capitals as long as the bars | Zalando, Berlin; SIL OFL |
| 5 | Barlow, capitals | Industrial: from the DIN family of road signs and drawings | Jeremy Tribby; SIL OFL |
| 6 | Hubot Sans, title case | Mechanical: squared curves, flat cuts | Degarism Studio for GitHub; SIL OFL |

Every page of the prototype and `/` already use face 1 in title case (`src/data/logo.ts`). Claude’s recommendation: 1 Switzer, title case.


## Site round 3 · look D, page by page (14 Dec 2026; answered the same evening, #160–#165)

Folder: `site-round-3/` (`products-hub.webp`, `about-ABC.webp`, `about-industries.webp`, `contact-ABC.webp`, `certifications-ABC.webp`, `guides.webp`, `phones.webp`). Round 2 is archived at `/prototype/site-r2/`.

- **Home** (`/prototype/`): categories 6 “Five tiles” by default (`?cats=6|4|5`); the guides section is now “Pallet guides.”
- **Products** (`/prototype/products/`): D’s five category tiles plus a dark “Others” tile, “Made to your size”, then **“All 28 pallets.”** grouped by category in round 1 A’s showroom grid (render, code, name, size). The category pages use the same grid.
- **About** (`?about=`): A Profile (the company at a glance, all placeholders), B Factory story (four chapters, from the drawing to the loaded container), C Commitments (four things a buyer can hold us to, each with its proof). All keep “Same size. Not the same pallet.” and “Where EPAL pallets work”, rebuilt: the list of industries over the empty side of the film, aligned, numbered, with a progress line.
- **Contact** (`?contact=`): A Statement (blue panel with large phone, WhatsApp and email beside the form), B Three ways (three large tiles, then the form), C Form first (round 1’s C with a large contact panel).
- **Certifications** (`?cert=`): A Wall of marks, B Read the pallet (the marks on a render with a key, then every certificate), C Documents (each certificate as a paper). Logos only as CLAUDE.md rule 3 allows; the rest are marked placeholders.
- **Guides** (`?gh=`): D kept, the first guide larger; five plain headings: A “Pallet guides.”, B “Guides for pallet buyers.”, C “EPAL pallet guides.”, D “How to buy the right pallet.”, E “Pallet buying guides.”

Checked at 1440 and 390 px: no console errors, no sideways overflow. Claude’s recommendation (not the owner’s): About B, Contact A, Certifications A with B’s pallet under it, Guides heading A.

## Site round 4 · the seven fixes (14 Dec 2026, evening; awaiting #178–#189)

The owner's fixes #170–#176 and answers #154–#169 (`docs/decisions.md`). Global switches on every prototype page: **Logo** (`?lc=C|T`), **Type** (`?ty=1|2`, 2 = the Zalando family), **Wood** (`?wd=B|A`, B = the re-rendered, rough-sawn wood where it exists).

| Where | What changed |
|---|---|
| `/prototype/` | Certificates as the wall of marks (marks press in like stamps); "Pallet guides." as four cards; entrances **L Stacked, M Bars part, N Home, O Into the page** made of the final logo (`?entrance=L..O`, L default); the Mark re-rendered with pressed-chip blocks in the new wood |
| `/prototype/certifications/` | `?cert=A|C`; under either, "Read the pallet." (B's picture, the numbers jump to the certificate) |
| `/prototype/about/` | One page: B's opening, Who we are, The people behind it, Our factory (five stations, drawn), How we check our work, the before/after and the industries film, Company details |
| `/prototype/contact/` | A with the logo on the blue panel, `?acc=1..3` (0 none) |
| `/prototype/guides/` | "Pallet guides."; no heading switch |

**The wood (#172, #176):** the approved look measured hue 30°, saturation 0.15 on the renders (pale cream) and read as a toy up close (glossy, 3 mm rounded edges, identical boards, a perfectly square build, bright nails). `palletkit --look rich` with the rough-sawn scan Wood061: matt raised fibres and saw marks, 1 mm edges, boards off square by up to 1.2 mm, dirt in the joints, flush dull nails, the colour of fresh pine (hue 33°, saturation 0.26). Re-rendered in it: the Mark (`mark-w`), the About/Certifications photo (`inner-w`) and the five category pictures (`cats-w`); wood saturation on those renders went from 0.13–0.19 to 0.19–0.32.

| Picture (`site-round-4/`) | What it shows |
|---|---|
| `wood-compare.webp` | Old wood against the new: the Mark (corner, IPPC block, whole pallet), the About/Certifications photo, the EPAL category picture |
| `entrances-LMNO.webp` | Entrances L, M, N and O frozen at 150, 500, 850, 1150, 1450 and 1900 ms (1440 × 900) |
| `home-certs-guides.webp` | Home: "Certificates you can check." (the wall of marks) and "Pallet guides." (four cards) |
| `phones.webp` | The same two sections on a phone (390 px): rows to swipe |
| `about.webp` | About's new sections: Who we are, The people behind it, Our factory, How we check our work, Company details |
| `contact-accents.webp` | Contact A with the logo accent 1, 2 and 3 |

