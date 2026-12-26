---
name: slides-mlconf
description: "Makes academic talk slides in the ML conference style (friendly and modular) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, lightning talk, lab meeting."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# ML conference slides

Turn research material into a talk in one consistent style. Machine-learning talks, spotlights and project pages. Best for: conference talk, lightning talk, lab meeting.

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

**Feel:** Friendly and modular.

**Color:** White, violet #6750C9, teal #1C9C8A, peach #EF8354, pale tints of each for boxes.

**Type:** Calibri, titles 36 pt bold, model names in the same case as in the paper.

**Layout:** Rounded tinted cards, one color for each module, the same color for that module on every later slide.

**Figures:** Ablations as short tables, your method in bold and in the accent color.

**Avoid:** Rainbow gradients, robot pictures, logos of every library.

**Watch:** Pastels are weak on projectors. Keep text dark and lines strong.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#2A2640` | Titles and text | 14.5 to 1 |
| Quiet text | `#655F7D` | Sources, captions, axis labels | 6.0 to 1 |
| Panel | `#F3F1FC` | Boxes behind text |  |
| Line | `#D2CCEC` | Rules, axes, outlines |  |
| Accent | `#6750C9` | The one point on each slide | 5.9 to 1 |
| Second accent | `#1C9C8A` | Only for a second group | 3.4 to 1 |

Series colors for charts, in this order: `#6750C9`, `#1C9C8A`, `#EF8354`, `#3E8EDE`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Calibri, bold | 36 pt, at most two lines |
| Cover title | Calibri | 46 pt, smaller if it needs three lines |
| One-sentence slide | Calibri | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Calibri | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Rounded boxes, each in a pale tint of its own color.
- Icons: Line icons on a pale rounded tile. Each item may have its own color from the series.
- At the edge: One dot for each section at the lower left, the current one filled.

### Slide by slide

- **Cover:** Three cards: a large one for the title, one for a picture, one for the event.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Boxes in a row with arrows between them, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Conference pastel** (`p-mlconf`)
- Feel: Friendly and dense, for conference papers.
- Color: Muted #5B8DB8, #E39A6F and #8DB38B.
- Frame and grid: Thin gray frame on all sides, fine dashed light-gray grid behind the data.
- Marks: Lines 2 to 2.5 pt, a different marker per series, dashed for baselines, bands at 22% opacity.
- Text and legend: Sans-serif, 9 to 10 pt. Legend in one row above the plot.
- Avoid: Jet or rainbow maps, thin lines, legends over data.

### Maps
**Planning pastel** (`t-planning`)
- Feel: Friendly and tidy, like a public planning board.
- Color: Ground #FFFDF8, buildings #F1DDC2, water #CDE8F2, parks #BFE3B4, highway #F6B8A4, accent #EF7F63.
- Basemap: White streets with beige edges, building blocks, small round trees in parks.
- Data layers: Classes in peach to mauve with white borders. Proposals in coral.
- Labels and legend: Rounded sans-serif in warm dark gray.
- Avoid: Black, saturated red, hatching, technical symbols.

### Diagrams
**Soft pastel modules** (`s-pastel`)
- Feel: Light, organized and approachable, like a machine-learning method figure.
- Color: White background. Zone fills #FFF4E3, #EDF7EF and #EEF2FB. Objects in soft green, amber, blue and coral at medium saturation. Strong color only for the new part.
- Shapes: Related parts sit inside large rounded zones (about 20 px corners) with 2 px dashed borders. Objects are flat with rounded corners.
- Lines and arrows: Thin gray-blue arrows, 3 to 4 px. Solid for the main flow, dashed for auxiliary flow.
- Text: Sans-serif, semi-bold, #3B4552. Labels sit in small white rounded tags. Zone names at the top.
- Avoid: Pale text, heavy black outlines, more than four zones.

### Icons
**Soft tile** (`i-tile`)
- Feel: Calm and tidy.
- Color: Tile in a 16% tint, icon in the full color.
- Shapes: Rounded square, corner radius a quarter of the side.
- Lines: About 1.4-unit line after scaling.
- Size and padding: Icon fills 60% of the tile.
- Avoid: Borders, shadows, dark tiles.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
