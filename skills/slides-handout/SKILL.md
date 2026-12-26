---
name: slides-handout
description: "Makes academic talk slides in the Print handout style (useful on paper, with room to write) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: lecture, thesis defense."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Print handout slides

Turn research material into a talk in one consistent style. Teaching notes, committees that print, and archives. Best for: lecture, thesis defense.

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

**Feel:** Useful on paper, with room to write.

**Color:** White, black and three grays. No color at all.

**Type:** Times New Roman for titles at 28 pt, Arial for text at 20 pt.

**Layout:** Content on the left, ruled lines for notes on the right. Every slide makes sense without the speaker.

**Figures:** Patterns and line styles in place of color, labels on the data.

**Avoid:** Dark fills, full-page pictures, builds that hide content.

**Watch:** It is a document as much as a talk. For a live audience, choose another style and print this one.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#111111` | Titles and text | 18.9 to 1 |
| Quiet text | `#4D4D4D` | Sources, captions, axis labels | 8.5 to 1 |
| Panel | `#F2F2F2` | Boxes behind text |  |
| Line | `#B5B5B5` | Rules, axes, outlines |  |
| Accent | `#111111` | The one point on each slide | 18.9 to 1 |
| Second accent | `#6B6B6B` | Only for a second group | 5.3 to 1 |

Series colors for charts, in this order: `#111111`, `#7A7A7A`, `#B0B0B0`, `#4D4D4D`. Highlight one series with the accent and set the others to gray `#BDBDBD` whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Times New Roman, bold | 28 pt, at most two lines |
| Cover title | Times New Roman | 40 pt, smaller if it needs three lines |
| One-sentence slide | Times New Roman | 36 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Times New Roman | up to 72 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes with a thin outline and no fill.
- Icons: Line icons without a background. One color for all.
- At the edge: Slide number at the lower right, nothing else. Ruled lines for handwriting at the right side of content slides.

### Slide by slide

- **Cover:** Title at the left, lower half, with one icon at the lower right.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** A list of rows with a rule between them.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Black-and-white safe** (`p-print`)
- Feel: Works in pure black and white.
- Color: Black, white and one mid gray.
- Frame and grid: Full thin black frame, no grid.
- Marks: Series differ by dash pattern and by filled or open marker. Bars differ by solid, hatched and dotted fill. Capped error bars.
- Text and legend: Sans-serif, 8 to 9 pt. Legend in a thin box.
- Avoid: Color, gray bands, more than four series.

### Maps
**Grayscale print** (`t-print`)
- Feel: Sober and safe in black and white.
- Color: White land, water #E2E2E2 with a #444444 outline, streets #BDBDBD to black.
- Basemap: Dotted parks, three road grays, black highway.
- Data layers: Classes in white, dots on light gray, hatching on mid gray, dark gray and near black.
- Labels and legend: Serif in black, italic for water.
- Avoid: Color, transparency, more than five classes.

### Diagrams
**Black-and-white print** (`s-print`)
- Feel: Sturdy and unambiguous after photocopying.
- Color: Black and white only.
- Shapes: Bold 2.5 px outlines. Each category has its own coarse pattern: solid black, diagonal hatch, dots, horizontal lines, white.
- Lines and arrows: Solid black arrows. Dashed or dotted for other relations.
- Text: Bold sans-serif in black with a white halo over patterns.
- Avoid: Gray fills, fine patterns, meaning that depends on color.

### Icons
**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
