---
name: slides-chalk
description: "Makes academic talk slides in the Chalkboard style (warm, informal and patient) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: lecture, workshop or tutorial."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Chalkboard slides

Turn research material into a talk in one consistent style. Teaching, tutorials and step-by-step derivations. Best for: lecture, workshop or tutorial.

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

**Feel:** Warm, informal and patient.

**Color:** Board green #22382F, chalk white #F3F1E6, yellow #F6D76B, soft blue #9CCBE0.

**Type:** Comic Sans MS for titles and text, because it is on most computers and reads as handwriting.

**Layout:** Dashed outlines, open space for you to write in, one step for each slide.

**Figures:** Hand-drawn look, thick lines, no fills.

**Avoid:** Pure white boxes, photographs with hard edges, dense tables.

**Watch:** Casual by design. Not for a job talk.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#22382F` | Background of content slides |  |
| Text | `#F3F1E6` | Titles and text | 11.1 to 1 |
| Quiet text | `#C0CDBF` | Sources, captions, axis labels | 7.6 to 1 |
| Panel | `#2C463B` | Boxes behind text |  |
| Line | `#8FA596` | Rules, axes, outlines |  |
| Accent | `#F6D76B` | The one point on each slide | 8.9 to 1 |
| Second accent | `#9CCBE0` | Only for a second group | 7.2 to 1 |

Series colors for charts, in this order: `#F6D76B`, `#9CCBE0`, `#F0A58F`, `#BFE0A8`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is light enough for text on this dark page.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Comic Sans MS, bold | 32 pt, at most two lines |
| Cover title | Comic Sans MS | 46 pt, smaller if it needs three lines |
| One-sentence slide | Comic Sans MS | 48 pt |
| Item name and text | Comic Sans MS | 22 and 22 pt |
| Large number | Comic Sans MS | up to 72 pt |
| Source and axis labels | Comic Sans MS | 14 pt, never smaller |
| Slide number | Comic Sans MS | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes with a dashed outline and no fill.
- Icons: Line icons without a background. Each item may have its own color from the series.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** Title in the middle, speaker below it, nothing else.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Boxes in a row with arrows between them, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Hand-drawn chart** (`p-handdrawn`)
- Feel: Casual, a sketch of an idea.
- Color: Simple blue, red and green on white.
- Frame and grid: Wobbly left and bottom axes, no grid.
- Marks: Slightly wavy 2.4 pt lines with a white halo where they cross. Data positions stay correct.
- Text and legend: Comic-style hand lettering, names at line ends.
- Avoid: Use for final results, wobble so strong that values shift.

### Maps
**Hand-drawn map** (`t-hand`)
- Feel: Informal and open to change.
- Color: Paper #FFFDF6, ink #4A463E, water #BFDDEB, parks #CFE5B8, highway #D9793B, accent #C8385A.
- Basemap: Slightly wavy pen lines, flat fills with dark outlines, one pen width for each road class.
- Data layers: Classes in warm yellows to brick with pen borders. Points as filled dots.
- Labels and legend: Neat handwriting, larger than usual.
- Avoid: Perfect straight lines, gradients, small print type.

### Diagrams
**Chalkboard** (`s-chalk`)
- Feel: A clear explanation on a classroom board.
- Color: Dark green board #2A4038 with faint smudges. White chalk plus pale yellow, pale blue and pale coral.
- Shapes: Dry, broken chalk outlines. Fills are loose parallel strokes.
- Lines and arrows: Chalk arrows in the color of the thing they describe.
- Text: Neat hand lettering in white or a pale chalk color, large enough for the back row.
- Avoid: Neon colors, glossy effects, small text.

### Icons
**Chalk** (`i-chalk`)
- Feel: Like a teacher's board.
- Color: White, pale yellow, pale blue, coral and mint on #2A4038.
- Shapes: Single-line drawings, no fill.
- Lines: 1.7 units, slightly soft edges.
- Size and padding: Live area 20 of 24 units.
- Avoid: White backgrounds, neon, smudges over lines.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
