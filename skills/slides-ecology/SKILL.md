---
name: slides-ecology
description: "Makes academic talk slides in the Earth and ecology style (organic, grounded and hopeful) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, public talk, workshop or tutorial."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Earth and ecology slides

Turn research material into a talk in one consistent style. Environmental science, conservation and community work. Best for: conference talk, public talk, workshop or tutorial.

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

**Feel:** Organic, grounded and hopeful.

**Color:** White, forest #234D3C, moss #6F9B4B, clay #C2703D, pale green shapes in the corners.

**Type:** Trebuchet MS, titles 32 pt bold, text 20 pt.

**Layout:** Soft round shapes at the edges, round pictures, icons for species and places.

**Figures:** Natural colors with a clear light-to-dark order, watercolor or relief maps.

**Avoid:** Leaf clip art, green for everything, dark photos.

**Watch:** Green against red fails for some viewers. Use clay and forest with labels.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#234D3C` | Titles and text | 9.6 to 1 |
| Quiet text | `#5A7265` | Sources, captions, axis labels | 5.2 to 1 |
| Panel | `#EEF5E8` | Boxes behind text |  |
| Line | `#BED2B6` | Rules, axes, outlines |  |
| Accent | `#6F9B4B` | The one point on each slide | 3.2 to 1 |
| Second accent | `#C2703D` | Only for a second group | 3.7 to 1 |

Series colors for charts, in this order: `#234D3C`, `#C2703D`, `#6F9B4B`, `#3E86A0`. Highlight one series with the accent and set the others to gray `#B6C4B4` whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Trebuchet MS, bold | 32 pt, at most two lines |
| Cover title | Trebuchet MS | 44 pt, smaller if it needs three lines |
| One-sentence slide | Trebuchet MS | 48 pt |
| Item name and text | Trebuchet MS | 22 and 22 pt |
| Large number | Trebuchet MS | up to 72 pt |
| Source and axis labels | Trebuchet MS | 14 pt, never smaller |
| Slide number | Trebuchet MS | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes in the panel color with rounded corners.
- Icons: White icons on a filled circle. Each item may have its own color from the series.
- At the edge: Slide number at the lower right, nothing else. Pale round shapes in two corners.

### Slide by slide

- **Cover:** A round picture at the right, the title at the left.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Compact journal** (`p-journal`)
- Feel: Compact and neutral, for one journal column.
- Color: #1F4E9E, #D1603D and #6B7280, then darker or lighter steps.
- Frame and grid: Left and bottom axes only, 0.8 pt, short outward ticks, no grid.
- Marks: Lines 1 to 1.2 pt, markers 3.5 pt, uncertainty bands at 15% opacity. Bars without outlines.
- Text and legend: Arial or Helvetica, 7 to 8 pt. No title. Frameless legend in an empty corner.
- Avoid: Background color, bold text, decorative markers.

### Maps
**Watercolor** (`t-watercolor`)
- Feel: Soft and handmade.
- Color: Paper #FCFAF5, water #8FC3D8, parks #A9C98C, roads #D98C6A and #C96A54, ink #4B4038.
- Basemap: Wet, uneven edges, darker pigment at the borders, light paper grain.
- Data layers: Classes in cream to plum washes with clean borders. Points as crisp dots.
- Labels and legend: Old-style serif as clean type on top, never painted.
- Avoid: Hard outlines, pure black, painted letters.

### Diagrams
**Watercolor field guide** (`s-watercolor`)
- Feel: Warm and observational, like a field guide.
- Color: Warm white paper #FCF9F1. Natural transparent pigments: leaf green, ochre, sky blue, brick, umber.
- Shapes: Layered washes with soft pigment edges and slight blooms. Paper grain shows through. No outlines.
- Lines and arrows: Arrows as single brush strokes with tapered ends.
- Text: Italic serif, dark brown, printed cleanly on top.
- Avoid: Opaque color, black lines, soft edges on anything that encodes a value.

### Icons
**Two-tone** (`i-duotone`)
- Feel: Friendly and organized.
- Color: One hue per theme: outline in full color, fill in a 30% tint.
- Shapes: Closed shapes take the tint, open lines stay empty.
- Lines: 1.7-unit outline in the full color.
- Size and padding: Live area 20 of 24 units.
- Avoid: Two hues in one icon, gradients, black outlines.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
