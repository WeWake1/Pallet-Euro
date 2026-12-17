# Development assets only

Wood textures (derived from CC0 ambientCG Wood096) and EPAL / IPPC stamp images for the local prototype.
The EPAL oval must not be published before the EPAL licence is granted. Delete this folder before launch.

`r4/`: the round-4 hero renders (Blender, `tools/render/hero/`). They show the EPAL oval and the `IN-XXX HT` placeholder, so they are dev-only like everything here.

`r5/` (round 5: the heroes "Two worlds", "In its place", "Look inside" and the scroll stories "The Mark" and "Your next container") is rendered by `tools/render/hero/` with the same dev marks (EPAL oval, `IN-XXX` placeholder). Dev only; re-render before launch. `*-sm` folders and files are the phone versions (every second frame, 800 px; stills 1200 px), made with `cwebp -resize`.

`marks/` (2026-12-17): the FSC, PEFC and IIP logos, shown on the Certifications page and the home page's wall of marks as tagged **placeholders** for internal review only (owner: "just as a placeholder ... this is all for internal use only"). They are those organisations' trade marks, not licensed to Pallet Euro: FSC and PEFC need a licence code and the certifier's approval, IIP its permission (CLAUDE.md hard rule 3). Copied from Wikipedia's files (en: `Forest_Stewardship_Council_(logo).svg`, `Indian_Institute_of_Packaging_Logo.svg`; Commons: `PEFC_Logo.svg`) and cleaned to plain shapes (no scripts, links or metadata). Delete before launch. ISO 9001 has no file on purpose: ISO does not let certified companies use its logo, so the page shows a stand-in for the certification body's mark.
