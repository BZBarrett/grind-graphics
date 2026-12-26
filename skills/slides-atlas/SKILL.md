---
name: slides-atlas
description: "Makes academic talk slides in the Map atlas style (like a page from a good atlas) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, seminar or invited talk, lecture."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Map atlas slides

Turn research material into a talk in one consistent style. Geography, planning and field sciences with many maps. Best for: conference talk, seminar or invited talk, lecture.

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

**Feel:** Like a page from a good atlas.

**Color:** White, deep green #21483F, river blue #3C7FA6, ochre #B9792B, map frame in gray-green.

**Type:** Cambria for titles at 30 pt, Calibri for text. Italic for water names.

**Layout:** Double frame with tick marks at the edge, as on a printed map. Maps get two thirds of the slide.

**Figures:** Maps in atlas colors, one legend style, scale bar on every local map.

**Avoid:** Screenshots of web maps, rainbow ramps, north arrows as decoration.

**Watch:** The frame needs room. Keep content 0.7 inch from the edge.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#21483F` | Titles and text | 10.2 to 1 |
| Quiet text | `#55706A` | Sources, captions, axis labels | 5.4 to 1 |
| Panel | `#EEF4EF` | Boxes behind text |  |
| Line | `#8FA79E` | Rules, axes, outlines |  |
| Accent | `#3C7FA6` | The one point on each slide | 4.4 to 1 |
| Second accent | `#B9792B` | Only for a second group | 3.6 to 1 |

Series colors for charts, in this order: `#3C7FA6`, `#B9792B`, `#21483F`, `#A8493B`. Highlight one series with the accent and set the others to gray `#B4C3BD` whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Cambria, bold | 30 pt, at most two lines |
| Cover title | Cambria | 42 pt, smaller if it needs three lines |
| One-sentence slide | Cambria | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Cambria | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.8 inch at the sides. Title at the top left, starting 0.7 inch from the top, in the same place on every slide.
- Boxes: Flat boxes in the panel color, square corners.
- Icons: Line icons inside a thin circle. One color for all.
- At the edge: Slide number at the lower right, nothing else. A double frame with ticks near the slide edge.

### Slide by slide

- **Cover:** Title inside a framed box in the middle.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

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
**School atlas** (`t-atlas`)
- Feel: Warm and familiar, like a classroom atlas.
- Color: Land #FBF3D9, water #A9D6EE, parks #A8D5A0, roads #E8B64C, #D9603B and #B3261E. Data in yellow to brick, accent #7B3FA0.
- Basemap: Two or three fine shore lines inside the water. Roads by class color.
- Data layers: Areas with thin olive-brown borders. Points in purple so that they differ from roads.
- Labels and legend: Humanist sans-serif in dark brown. Water names in blue italic.
- Avoid: Pure white land, neon colors, shadows.

### Diagrams
**Contour lines** (`s-contour`)
- Feel: Analytical, like a map of influence.
- Color: Pale paper #FBFAF5. One line color per theme, for example #2F7F4F, #D2553F, #4F79C0, #B87B0E.
- Shapes: Forms appear only as evenly spaced nested lines. The outer line is thicker than the inner ones. No fills.
- Lines and arrows: Thin arrows, 3 px, in the theme color.
- Text: Small semi-bold sans-serif with a paper-colored halo.
- Avoid: Fills, uneven spacing, numbers on the lines unless I supply them.

### Icons
**Two-tone** (`i-duotone`)
- Feel: Friendly and organized.
- Color: One hue per theme: outline in full color, fill in a 30% tint.
- Shapes: Closed shapes take the tint, open lines stay empty.
- Lines: 1.7-unit outline in the full color.
- Size and padding: Live area 20 of 24 units.
- Avoid: Two hues in one icon, gradients, black outlines.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
