---
name: grind-graphics
description: Makes figures for papers, theses, posters and talks by asking a few short questions first, then drawing in a chosen style and checking the result. Covers charts, maps (choropleth, flow, street network, raster, locator), conceptual diagrams, schematics, workflows, graphical abstracts and matching icon sets, with 166 figure types, 61 looks and 171 icons to pick from. Use it whenever someone wants to make, plan, choose, restyle or fix a research figure, plot, map, diagram, graphical abstract or icon set, or wants a prompt for one, even if they only say "visualize this", "turn this into a figure", "what chart should I use" or "make it look like a journal figure".
license: CC-BY-4.0 for the skill, MIT for the Tabler icons (see LICENSE.txt and assets/icons/TABLER-LICENSE.txt)
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+. check_figure.py also needs Pillow.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Grind Graphics

Make a research figure with the person: look at what they have, ask what only they can answer, draw, check, revise.

Two things decide whether a figure works: the **figure type** (what is encoded, how it is arranged) and the **look** (color, line, type). They are independent. The type comes from the message and the data. The look comes from where the figure will appear and from taste. Settle the type first.

## 1. Look before you ask

Read everything they attached or pasted: data columns, units, group sizes, missing values, coordinate systems, draft text, an existing figure, a target journal. Every question that the material already answers is a question you should not ask. Note anything odd (duplicates, an unclear unit, a join key that will not match), because it may change the figure.

If nothing is attached and the request is only an idea ("a diagram of how trees cool streets"), that is enough to start asking.

## 2. Ask, in at most two rounds

Read `references/questions.md` for the question bank, the options to offer and the defaults.

- **Use the question tool if there is one** (a form or multiple-choice prompt). Otherwise send a short numbered list that can be answered with something like "1b, 2a, 3 skip".
- **Round 1: up to four questions** on the basics that are still open: message, kind of figure, where it will appear, and what they want back (code, editable vector file, picture, or a prompt for another tool).
- **Round 2: up to four questions** that depend on round 1: a shortlist of two or three figure types, three or four looks, and the one or two details for that kind of figure, such as the class method for a map or the unit of replication for a plot.
- Offer concrete options, put your recommendation first and say why in a few words. Always leave room for "you choose".
- Name types and looks in plain words, and link the demo so that they can see it: `https://bzbarrett.github.io/grind-graphics/img/ID.webp`. If you can show pictures, show them.

People came for a figure, not an interview. If the request is already specific, skip to step 3. If they say "just make it", or do not answer, take the defaults, say which ones you took in one line, and draw. A question is worth asking only when a wrong guess would cost them a redo or change what the figure claims.

## 3. Pick from the library

`scripts/library.py` searches and prints entries, so there is no need to load whole files:

```bash
python3 scripts/library.py search flow between places     # ranked matches, all groups
python3 scripts/library.py list maps                      # ids and one-line uses. Also: charts, diagrams, looks, icon-styles
python3 scripts/library.py show m-desire t-dark           # full entries
python3 scripts/library.py icons heat bus tree            # icon files that match
```

The ranking only matches words, so judge the hits yourself: a map question may rank a chart first. List the whole group when the first five do not fit.

Without Python, read the reference file for the group:

| Need | File | Ids |
|---|---|---|
| Maps and networks on maps | `references/types-maps.md` | `m-`, `g-`, `c-` |
| Charts from data | `references/types-charts.md` | `c-` |
| Schematics, concepts, icon diagrams, GIS methods | `references/types-diagrams.md` | `d-`, `k-`, `n-`, `g-` |
| Looks for diagrams and art | `references/looks-illustration.md` | `s-` |
| Looks for plots | `references/looks-plots.md` | `p-` |
| Looks for maps | `references/looks-maps.md` | `t-` |
| Icon styles and icon names | `references/icons.md` | `i-` |

Each type says what to **find** in the material, how to **arrange** it and what to **watch** for. Each look gives colors, shapes, lines, text and what to avoid. The example in an entry describes a demo. Never copy its content into the person's figure.

## 4. State the brief

Before drawing, write a short brief and keep to it:

```
Message: one sentence the reader should take away
Type: name (id)      Look: name (id)      Icons: style or none
Encodes: what position, color, size and line mean
Data: file, columns, n, what is left out and why
Output: format, final width in mm, smallest text
```

Wait for a yes only if something in it is a guess that would change what the figure claims. Otherwise show it and go on.

## 5. Draw

Choose the method by what must be exact:

- **Data plots and maps: code.** Values, axes, boundaries and coordinates come from files. Python or R, whichever they use.
- **Diagrams with labels: SVG, TikZ or Mermaid,** so that text stays exact and editable. Use the icons in `assets/icons/` (24 by 24, stroke 1.7, `currentColor`). Take all icons in a figure from one style, at one size, with one stroke width, because mixed sets are what makes icon figures look careless.
- **Illustration without data or exact labels: an image model,** if one is available. Add the text afterwards as real type.
- **They want a prompt for another tool:** build it with `python3 scripts/library.py prompt TYPE LOOK --message "..." --labels "A, B" --size "89 mm wide"` and edit it to fit their material.

Rules that hold for every figure, because breaking them makes the figure wrong and not just ugly:

- Do not invent, smooth, clip or drop values. If something is missing, stop and say so. If there is no data yet and they want a mock-up, print "Simulated data" on the figure.
- Do not draw boundaries, coastlines or streets from memory. Use their files or a named public source, and state the projection and the date. Map rates, not raw counts, when areas differ in size.
- Do not add steps, links or numbers that the material does not state. An arrow is a claim.
- State n, the unit of replication and what every interval shows, in the figure or the caption.
- Use a second cue besides color: a label, a marker, a dash or a pattern.
- Draw at the final size. Keep text at 7 pt or more in print, 18 pt on slides, 24 pt on posters.
- Never generate or alter photographs, microscopy, blots, scans or other evidence.
- Do not imitate a named artist, a brand or a protected character. Describe the qualities instead.

## 6. Check the render

Look at the actual picture, not the code. Then run:

```bash
python3 scripts/check_figure.py figure.png --width-mm 89
```

It reports resolution at the final width and content that touches the edge, and saves a sheet with the figure at true size, in grayscale and as seen with red-green color blindness. Look at that sheet. Then go through `references/checks.md` for the kind of figure. Fix what fails and render again before you show it.

## 7. Deliver and revise

Give the figure, the source (code or vector file) and a caption whose first sentence is the message. Name anything you assumed. If the figure goes to a journal and an image model made any part of it, point to the policy note in `references/checks.md`.

Then offer two or three specific next moves, such as "same map in grayscale for print" or "split the two groups into panels". When they ask for a change, make that change and leave the rest alone. For a second figure in the same paper, reuse the look, colors and icon style without asking again.

For a whole talk and not one figure, use the slide skills on https://bzbarrett.github.io/grind-graphics/#slides. Their styles name the matching looks from this library.
