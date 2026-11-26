---
name: one-page-visual-design
description: Create, revise or review a one-page visual design in Stone Librande's sense, a single wall-ready or print-ready page where a diagram, map, matrix or annotated illustration shows how one bounded system works, such as a process or production cycle, value chain, supply chain, factory flow, product anatomy, roadmap, game or UX system. Produces an editable HTML and SVG page with PNG and PDF export at A4 to A1, a render, lint and self-critique loop, light and dark themes, and project brand tokens. Use for requests like one-pager, process map, cycle diagram, poster for the wall or visual spec. Not for prose executive summaries, single-page websites, slide decks, data dashboards or decorative posters with no explanatory model.
---

# One-Page Visual Design

> **Credit:** based on Stone Librande's "One Page Design Philosophy" talk (while creative director at EA Maxis, video: https://youtu.be/E9_wLks1kAg). The idea and the method are his; this skill packages them as an agent workflow. Not affiliated with or endorsed by Stone Librande or Electronic Arts.

Turn one bounded subject into a page people want on their wall: a visual model they can read at a glance, trace, challenge, write on and revise. It is a thinking tool and a working document, not a compressed essay, a dashboard of unrelated facts, a branded poster or a slide.

`<skill>` below is the folder containing this file. Run scripts as `python3 <skill>/scripts/render.py ...`. Read references only when the step says so.

## Principles that decide every choice (details and timestamps: [one-page-principles.md](references/one-page-principles.md))
1. **Relationships over sections.** Bibles and wikis chop a design into chunks and hide how parts connect; one page shows the connections [09:23].
2. **Nobody reads long documents;** people read headlines and pictures [10:32]. One page gets read.
3. **Title = why the page exists.** If you cannot write it, stop and discover [23:25]. Date and version every print.
4. **Default composition:** title, lots of white space, a main illustration or anchor in the middle, callouts around it, short notes [24:19].
5. **Three tiers** of information (glance, label, detail); type that no longer reads on the printed sheet is a failure, so cut instead [46:15].
6. **Every mark has a reason;** no decoration [22:24]. The shape of the diagram is part of the design [32:58].
7. **Rough first** (grayscale, early, show it), then polish [49:14]. A page that will not fit means the model is too big or wrongly shaped [37:42].
8. **Print it, hand it over, write on it;** success is people asking for a copy [44:08], [48:15].

## Route by mode
Inspect available project material first, then pick one row. Sparse evidence is a reason to discover, not permission to invent numbers, product philosophy or a brand.

| Mode | Use when | Steps to run | Stop and deliver |
|---|---|---|---|
| Discovery | subject, rules or relationships are too undefined to model | 0, 1, 2; step 4 only if a wireframe sharpens a question | the discovery outcome (`references/discovery-and-evidence.md`) |
| Exploration | the user wants to think visually before decisions settle | 0 to 8 | the page with status `exploration`, assumptions dashed, open questions first |
| Reference | important rules rest on sources or confirmed decisions | 0 to 8 | status `reference` only if the six readiness conditions hold; otherwise an exploration |
| Revision | a page exists, including a photo or scan of a marked-up print | 0, then 2 with the marks as change requests, then 5 to 8; redo 3 only if a mark changes the dominant relationship | the page with the version bumped, the old one in `archive/` |
| Review only | the user asks what is wrong with a page | 0, then the step 6 commands with `--out <scratch folder>` | a pass or fail line per gate G1-G10 with the evidence; change no file of the page |
| Unattended | nobody can answer questions | as Exploration; never ask, never promote to `reference`; mine the project and build an evidence table | as Exploration. No source at all: `--status-note "all values assumed"`, dashes only for what differs |

### Go back or stop (do not push on)
- **Step 1, no title can be written:** switch to Discovery.
- **Step 5 or 6, the content does not fit:** go back to step 3 if the shape is wrong, or to step 2 to cut or split the model. Never shrink type.
- **Step 6, no progress:** four iterations in a row with no drop in the count of lint errors plus listed defects. Stop and report what is stuck; go back to step 2 only if the user agrees to cut or split.
- **Step 7, the picture or brand breaks a gate that passed:** go back to step 6 and loop again before exporting.
- **Step 0, no browser:** steps 4 to 6 cannot reach their exits. Deliver the SVG with status `exploration` and say which gates were not checked.

## Workflow
Each step has an exit condition. Do not start the next until it holds. Reference files are read at the step that names them.

### 0. Environment and brand check (2 minutes)
- **Renderer:** `ls "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` (or `which chromium google-chrome`). Without a browser you cannot run the loop; say so and deliver SVG plus the quality gates table below, checked by reading the source.
- **Image tools:** note whether an image generator is available and whether a credit rule exists. Not needed for most pages.
- **Brand:** look for `brand/` (BRAND.md, tokens.css, logo/) and project instruction files. If present, read `references/brand-and-tokens.md` now. The brand guide's chart, line and logo rules win over template defaults.
- **Target:** audience, medium and sheet (default A3 landscape, light for print, dark for screens). Sizes, type floors and PDF rules: `references/canvas-print-and-themes.md`.
Exit: you know the renderer, brand status, sheet and theme(s).

### 1. Contract
Write the title (one masthead line: about 55 characters at A3 landscape) and one sentence of at most 28 words: **This page helps [audience] understand or decide [specific thing] by showing [relationships].** Several independent subjects means several pages (a family of linked pages beats a miniature encyclopedia).
Exit: a title that states the job, not a topic (gate G1).

### 2. Information model (before any layout)
Extract and reconcile: nouns (actors, objects, places), verbs (actions, transfers), rules (triggers, quantities, timing), states, relationships (sequence, causality, dependency, containment), feedback, failure paths, evidence and boundaries (what belongs on another page). Add at least one **concrete example** that exercises the model, and one **exception** the model must survive. Label every claim: Observed, Specified, Decided, Proposed, Assumed, Open. A connector that cannot be labelled with a relationship means the relationship is not understood. Evidence labels, evidence table format and question bank: `references/discovery-and-evidence.md`.
Exit: model is consistent; unknowns are marked next to what they affect; numbers have sources (gate G5).

### 3. Grammar and recipe
Choose the form from the dominant relationship, not from taste: loop, flow, timeline or storyboard, system map, matrix, hierarchy, spatial map, state diagram, annotated anatomy, tension map (`references/visual-grammars.md`, including the shape test and quantity encodings). Then take the recipe its "Start from" column names and read only that recipe's section, the connector toolkit and "Adapting a recipe" in `references/layout-recipes.md`. Never bend the subject into the nearest recipe: a grammar whose row says `--recipe blank` starts from the empty template. At most two grammars, aligned on a shared axis. Do not default to a centred loop, numbered cards or a three-column poster. Pick the marks for the encoding sentence from the kit in `assets/library/INDEX.md` (node states, edge roles, callouts, icons, hatch) before inventing one.
Exit: one primary grammar, one recipe or `blank`, and a sentence saying what position, size, colour, shape and connector each encode (this sentence is what gate G3 tests).

### 4. Wireframe pass (P0)
Create the page with the generator, which sets the size block (four places that must agree), fits the title, and fills purpose, status, version, ISO date, footer and the recipe:
```bash
python3 <skill>/scripts/new_page.py design/one-page/<slug>.html --recipe R1 --size A3L --title "<title that states the job>" --purpose "<contract sentence>" \
    --evidence "Assumed: ... Specified: ..." --open "<open question>"
python3 <skill>/scripts/new_page.py design/one-page/<slug>.html --spec schedule.json        # R9 time-scaled swimlane from your data
python3 <skill>/scripts/new_page.py design/one-page/<slug>.html --force --fragment frag.svgfrag   # your own diagram, e.g. built with opd_draw.py
python3 <skill>/scripts/render.py design/one-page/<slug>.html --wire                         # grayscale wireframe view
```
(Other options: `--help`. `--force` rebuilds the file, so pass text as options rather than hand-editing.) Either edit the recipe's SVG, or write a short build script with `scripts/opd_draw.py`, which derives connector ends from the nodes and draws lanes, callouts, tables and legends (`assets/library/INDEX.md`); keep it beside the page. Use **real words**: nodes, connectors, quantities, the example and the exception; no illustration yet. Author in A3 millimetres inside the fixed stage (392 x 215; the lint's `svg-scale` checks the viewBox); lint hooks are in `references/render-and-critique-loop.md`. Replace every sample word and delete anything that encodes nothing.
Exit: `render.py page.html --wire` runs (it writes to `render/` next to the page) and you can state the structure from the PNG. No gate yet: a wireframe is allowed to fail the lint.

### 5. Structure and hierarchy pass (P1)
Render, **look at the PNG**, then answer in one sentence what the page explains. Fix hierarchy first: one dominant element (`.node.key` or the hero), visibly different type tiers (heads in `.th`, sentence case, never bold capitals at label size), reading path equals process order, legend next to what it explains, white space preserved, evidence status visible (solid decided, dashed proposed, dotted open). If detail does not fit: remove repetition and prose, group repeated structures, encode lists visually, link detail to another page, split genuine concepts.
Exit: gates G1-G4 below pass by eye, and G5 holds on the page (evidence status visible).

### 6. Legibility and lint loop (P2)
```bash
python3 <skill>/scripts/render.py page.html --theme both --tiles 2x2 --zoom 2   # PNGs + tiles + lint, ~2 s
python3 <skill>/scripts/render.py page.html --region X,Y,W,H --zoom 3           # box=[x,y,w,h] from a lint finding
python3 <skill>/scripts/render.py page.html --no-png --strict                   # exit 1 while errors remain
```
Each iteration: render, look (glance, squint, trace), read tiles, read the lint, list at most five defects by root cause, fix causes, re-render. Stop rule: "Go back or stop" above. Procedure, plain Chrome fallback commands, failure-mode table and lint reference: `references/render-and-critique-loop.md`.
Exit: gates G6, G7 and G10 below: 0 lint errors in every target theme, warnings fixed or justified, tiles readable.

### 7. Illustration, icons and brand pass (P3)
Only after structure is stable. Does the subject need a picture (an object, a place, an anchor)? If yes: SVG-built, supplied asset, or AI-generated hero with callouts as SVG on top; if no, leave it out. Icons come from the one family in `assets/library/icons.svg` (`new_page.py --icons`), only as labelled recognition aids for repeated categories. Apply the brand bridge and logo. Rules, prompts, acceptance checks and provenance: `references/illustration-and-assets.md`, `references/brand-and-tokens.md`. Re-run the loop; images change contrast, dpi and whitespace.
Exit: gate G9 below, and G6, G7 and G10 still pass after the re-run. No picture and no brand: G9 passes as "none found", say so in the handoff.

### 8. Export and hand over (P4)
```bash
python3 <skill>/scripts/render.py page.html --theme both --pdf --scale 2 --strict
```
Check the PDF: one page, correct size, text live, raster images >= 150 dpi (`pdfinfo`, `pdftoppm -r 100 -png file.pdf check`). Set status to `reference` only if readiness conditions hold. Write the handoff (below). Optionally run a cold-read test: give a fresh reader or sub-agent only the PNG and ask what it explains, how the flow runs, and what happens on failure.
Exit: gate G8 passes on the PDF and G1-G7, G9 and G10 still pass; files named and listed.

## Quality gates (all must hold for delivery; the lint covers only part)
| Gate | Check | Pass |
|---|---|---|
| G1 Purpose | title and purpose sentence | the intended reader can say what the page explains and why it exists |
| G2 Glance | 5-second look, then squint (`--scale 0.25`) | subject and dominant structure identified; one thing is biggest and it is the right thing |
| G3 Encoding | deletion test: remove boxes, colour, arrows, layout | information is lost; no device lacks a meaning; legend present |
| G4 Trace | follow the main relationship without narration | order and direction unambiguous; exception path visible; a concrete example proves the model |
| G5 Truth | evidence labels | sources/decisions/assumptions/open questions distinguishable; every number sourced |
| G6 Legibility | lint `font-too-small`, tiles | >= 7/8/10/14 pt at A4/A3/A2/A1 (14 px screen); three type tiers; text never shrunk to fit |
| G7 Contrast and access | lint `low-contrast`, light and dark; `aria-label` by reading the source (not linted) | text 4.5:1 (large 3:1); meaning never by colour alone; svg has `aria-label` |
| G8 Print | PDF check | 1 page, right size, images >= 150 dpi, nothing within 6 mm of the edge, date/version/status present |
| G9 Brand | brand files, if any | tokens, fonts, logo variant, clear space and chart rules applied; exceptions recorded |
| G10 Boundary | page count and density | one page at the intended size; <= ~320 words; whitespace >= 25%; detail linked, not crammed |

## Known failure modes (definitions: `references/visual-grammars.md`, Common failures; fixes by lint id: `references/render-and-critique-loop.md`, section 6)
Posterized prose; diagram wallpaper (arrows with no relationship); equal-weight soup; decorative metaphor; miniature encyclopedia; orphan legend; card collage (callouts or lanes as filled boxes that outweigh the model); false certainty (invented numbers); leftover template placeholders; illegible small type or bold capitals standing in for a head tier; overdense page; ugly connectors (diagonals mixed with elbows, lines through nodes, floating ends); mixed icon styles; brand colour used as category; AI illustration with wrong part counts or baked-in text; PDF that differs from the screen; one device carrying two meanings; several accents competing.

## Handoff (what to leave behind)
`<slug>.html` (plus its build script, if any), `render/` PNG and PDF per theme, `assets/` with provenance for generated images, and a short `handoff.md` with open questions and assumptions first. Contents of `handoff.md`, versioning and the print, annotate, return loop: `references/render-and-critique-loop.md`, section 8. Never overwrite a printed version without bumping it.

## Reference map
| Need | File |
|---|---|
| why and how (talk principles with timestamps) | `references/one-page-principles.md` |
| readiness test, evidence labels, question bank, unattended mode | `references/discovery-and-evidence.md` |
| choosing the form; shape test; semantic encoding audit; anti-slop | `references/visual-grammars.md` |
| copy-ready layouts and the connector toolkit | `references/layout-recipes.md` |
| render commands, loop, lint rules, failure fixes | `references/render-and-critique-loop.md` |
| sheet sizes, type tiers, PDF, light/dark, accessibility | `references/canvas-print-and-themes.md` |
| hero images, AI generation, icons, provenance | `references/illustration-and-assets.md` |
| brand tokens, logo, fonts, precedence | `references/brand-and-tokens.md` |
| page generator, recipe fragments, schedule spec | `scripts/new_page.py`, `assets/recipes/`, `scripts/lanes_gantt.py` |
| asset library: icons, components, connector and node classes, drawing helpers | `assets/library/INDEX.md`, `assets/library/icons.svg`, `scripts/opd_draw.py` |
| renderer, lint, starter page, lint fixture | `scripts/render.py`, `scripts/lint_page.js`, `assets/page-template.html`, `assets/lint-fixture.html` |
