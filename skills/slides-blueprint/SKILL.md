---
name: slides-blueprint
description: "Makes academic talk slides in the Blueprint style (technical, exact and planned) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, lecture."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Blueprint slides

Turn research material into a talk in one consistent style. Methods, systems, engineering and infrastructure. Best for: conference talk, lecture.

## How to work

1. **Read first.** Go through the paper, draft, data, figures or old deck. Note the main claim, the numbers with their n and intervals, and the figures worth showing.
2. **Ask a few questions.** Use `references/questions.md`: at most two rounds of four, skipping what the material answers. If the person says "just make it", take the defaults and say which.
3. **Write the titles.** Pick a plan from `references/talk-plans.md` for the time slot. Write one full-sentence title for each slide and read them in order. They should tell the talk on their own. This is the step that decides whether the talk works, so do it before any design.
4. **Choose the evidence.** For each title pick the slide kind that proves it, from `references/layouts.md`. Most slides should show a figure, a map, a diagram or a number, not a list.
5. **Build.** Write `outline.json` and run the builder:
   ```bash
   pip install python-pptx
   python3 scripts/build_deck.py outline.json -o talk.pptx
   ```
   It prints `CHECK` lines for text that does not fit. Cut words there. Do not shrink the type.
6. **Check.** Run `python3 scripts/check_deck.py talk.pptx --minutes 12`, render all slides and look at each one. Then go through `references/checks.md`.
7. **Hand over.** Give the .pptx, the list of titles, anything you assumed, and one or two ideas for the next step. When they ask for a change, change that and leave the rest.

Without Python, follow the specification below in PowerPoint, Keynote, Google Slides or any slide tool you have. `references/other-tools.md` has the same colors and fonts for Beamer, Quarto and Marp.

## Rules that hold for every talk

- **Never invent results.** Numbers come from the person's files. If a slide needs a placeholder, print "Simulated data" on it.
- **State the uncertainty.** Put n and the interval on the slide where you show the estimate.
- **One idea for each slide,** and about one slide a minute.
- **Redraw figures for the room.** Labels at 14 pt or more, one highlighted item, no more than four series.
- **Never draw boundaries or streets from memory** on a map. Use the person's files or a named public source.
- **Do not alter photographs, scans or microscopy** other than cropping, and say so if you crop.
- **An official template wins.** If the event or university requires one, use its file and keep only the structure and the wording rules.

## The style

**Feel:** Technical, exact and planned.

**Color:** Blue #153E75, white lines, pale blue #A9C6E8, yellow #FFD84D for the one point.

**Type:** Courier New for titles in capitals at 28 pt, Arial for text at 20 pt.

**Layout:** Fine grid, outlined boxes, numbered parts, everything aligned to the grid.

**Figures:** White line drawings with labels, exploded views, dimension lines.

**Avoid:** Filled shapes, photos without treatment, warm colors other than the accent.

**Watch:** Printing costs a lot of ink. Export a white version for handouts.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#153E75` | Background of content slides |  |
| Text | `#FFFFFF` | Titles and text | 10.6 to 1 |
| Quiet text | `#BCD2EC` | Sources, captions, axis labels | 6.9 to 1 |
| Panel | `#1B4A89` | Boxes behind text |  |
| Line | `#2B5C9C` | Rules, axes, outlines |  |
| Accent | `#FFD84D` | The one point on each slide | 7.7 to 1 |
| Second accent | `#A9C6E8` | Only for a second group | 6.0 to 1 |

Series colors for charts, in this order: `#FFD84D`, `#A9C6E8`, `#FFFFFF`, `#7FD1C7`. Highlight one series with the accent and set the others to gray `#6F97C9` whenever the title is about one group.
The accent is light enough for text on this dark page.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Courier New, bold, capitals | 28 pt, at most two lines |
| Cover title | Courier New | 36 pt, smaller if it needs three lines |
| One-sentence slide | Courier New | 40 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Courier New | up to 72 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes with a thin outline and no fill.
- Icons: Line icons without a background. One color for all.
- At the edge: Slide number at the lower right, nothing else. A fine grid behind everything.

### Slide by slide

- **Cover:** Title inside a framed box in the middle.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Boxes in a row with arrows between them, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Dark slide** (`p-dark`)
- Feel: High contrast for a dim room.
- Color: Background #10151F, text #F2F4F8. Highlight #FFC857, then #6EC6FF and #A7B0C0.
- Frame and grid: Thin gray-blue left and bottom axes, no grid.
- Marks: Lines 3 pt, no markers, faint bands.
- Text and legend: Sans-serif, at least 18 pt on the slide. A title that states the finding. Names at line ends.
- Avoid: Pure black, saturated red or blue text.

### Maps
**Blueprint** (`t-blueprint`)
- Feel: Technical and exact.
- Color: Ground #143D73, water #1B4C8C, lines #6F97C9 to white, accent #FFD84D.
- Basemap: Fine grid, thin white outlines, hatched parks, no solid fills except water.
- Data layers: Classes from dark to light blue. Flows and points in yellow.
- Labels and legend: Monospaced capitals in white.
- Avoid: Warm fills, thick lines, shadows.

### Diagrams
**Blueprint** (`s-blueprint`)
- Feel: Technical and exact.
- Color: Blueprint blue #174A8C, white and pale blue lines #DCEBFF, fine grid at 16 px and stronger grid at 80 px.
- Shapes: White outlines with no fill. Diagonal hatching where something is cut through.
- Lines and arrows: Thin uniform lines, dimension lines with end ticks, small arrowheads.
- Text: Monospaced capitals in white. Dimensions only if I supply them.
- Avoid: Perspective, color coding, invented measurements.

### Icons
**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
