---
name: slides-notebook
description: "Makes academic talk slides in the Field notebook style (curious and in progress) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: workshop or tutorial, lab meeting, lecture."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Field notebook slides

Turn research material into a talk in one consistent style. Fieldwork, methods stories, workshops and early ideas. Best for: workshop or tutorial, lab meeting, lecture.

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

**Feel:** Curious and in progress.

**Color:** White paper with a pale blue grid, ink blue #27408B, orange #E2703A for marks.

**Type:** Comic Sans MS titles at 34 pt, Calibri text at 20 pt.

**Layout:** Grid page, white cards with thin outlines, sketches and photos placed like cut-outs.

**Figures:** Hand-drawn charts and maps, visible dots for single observations.

**Avoid:** Glossy pictures, gradients, formal logos.

**Watch:** Mark preliminary results as preliminary. The look alone does not say it.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#27408B` | Titles and text | 9.6 to 1 |
| Quiet text | `#56648F` | Sources, captions, axis labels | 5.8 to 1 |
| Panel | `#FFFFFF` | Boxes behind text |  |
| Line | `#D3DEF0` | Rules, axes, outlines |  |
| Accent | `#E2703A` | The one point on each slide | 3.2 to 1 |
| Second accent | `#27408B` | Only for a second group | 9.6 to 1 |

Series colors for charts, in this order: `#E2703A`, `#27408B`, `#4E9A6B`, `#8E6BB0`. Highlight one series with the accent and set the others to gray `#A9B4D0` whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Comic Sans MS, bold | 34 pt, at most two lines |
| Cover title | Comic Sans MS | 44 pt, smaller if it needs three lines |
| One-sentence slide | Comic Sans MS | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Comic Sans MS | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: White cards with a soft shadow.
- Icons: Line icons without a background. Each item may have its own color from the series.
- At the edge: Slide number at the lower right, nothing else. A fine grid behind everything.

### Slide by slide

- **Cover:** Title inside a framed box in the middle.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Cards in a row, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Graph paper** (`p-graphpaper`)
- Feel: Hands-on, like a lab notebook.
- Color: Panel #F7FBF5, green grid #A9CFB2 and #D8EBDC. Red, blue and dark green series.
- Frame and grid: Full green frame with major and minor grid lines at round values.
- Marks: Thin lines, open markers filled white.
- Text and legend: Sans-serif, 9 pt, names beside the data.
- Avoid: Dense scatter, filled bands, dark fills.

### Maps
**Hand-drawn map** (`t-hand`)
- Feel: Informal and open to change.
- Color: Paper #FFFDF6, ink #4A463E, water #BFDDEB, parks #CFE5B8, highway #D9793B, accent #C8385A.
- Basemap: Slightly wavy pen lines, flat fills with dark outlines, one pen width for each road class.
- Data layers: Classes in warm yellows to brick with pen borders. Points as filled dots.
- Labels and legend: Neat handwriting, larger than usual.
- Avoid: Perfect straight lines, gradients, small print type.

### Diagrams
**Hand-drawn sketch** (`s-sketch`)
- Feel: Informal and thoughtful, an idea in progress.
- Color: Off-white paper #FDFBF5, dark marker #2B2B2B, four marker colors: green, amber, blue, coral.
- Shapes: Slightly wobbly closed outlines. Fills are loose diagonal strokes that show the paper.
- Lines and arrows: Uneven marker strokes, open arrowheads, as if drawn in one go.
- Text: Clear handwriting, large, dark, spelled exactly as given.
- Avoid: Perfect geometry, messy letters, more than four colors.

### Icons
**Hand-drawn** (`i-handdrawn`)
- Feel: Informal and warm.
- Color: Dark pen, pale fill, warm white paper.
- Shapes: Slightly uneven outlines, fill a little off register.
- Lines: About 1.6 units with small, even wobble.
- Size and padding: Live area 19 of 24 units.
- Avoid: Scribbles, different pens, messy overlaps.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
