---
name: slides-latex
description: "Makes academic talk slides in the LaTeX talk style (formal, compact and familiar) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, seminar or invited talk, lecture."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# LaTeX talk slides

Turn research material into a talk in one consistent style. Math, theory and computer science audiences who expect a Beamer look. Best for: conference talk, seminar or invited talk, lecture.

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

**Feel:** Formal, compact and familiar.

**Color:** Pale gray page #FAFAFA, dark slate band #23373B, orange #C5571B for alerts, teal #1B7F79 for examples.

**Type:** Cambria for titles and text, Cambria Math for equations. Titles 30 pt in the band.

**Layout:** Title band across the top. Content below in one or two columns. Slide number at the lower right.

**Figures:** Serif labels that match the text, thin axes, booktabs tables.

**Avoid:** Blue shaded boxes, navigation symbols, rows of tiny section names.

**Watch:** Numbered equations help only if you refer back to them.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FAFAFA` | Background of content slides |  |
| Title band | `#23373B` | Band behind the title, with #FFFFFF text |  |
| Text | `#23373B` | Titles and text | 12.0 to 1 |
| Quiet text | `#56666A` | Sources, captions, axis labels | 5.7 to 1 |
| Panel | `#ECEFEF` | Boxes behind text |  |
| Line | `#B9C3C5` | Rules, axes, outlines |  |
| Accent | `#C5571B` | The one point on each slide | 4.2 to 1 |
| Second accent | `#1B7F79` | Only for a second group | 4.6 to 1 |

Series colors for charts, in this order: `#C5571B`, `#1B7F79`, `#5C6F9E`, `#7E878A`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Cambria, regular | 30 pt, at most two lines |
| Cover title | Cambria | 46 pt, smaller if it needs three lines |
| One-sentence slide | Cambria | 48 pt |
| Item name and text | Cambria | 22 and 22 pt |
| Large number | Cambria | up to 72 pt |
| Source and axis labels | Cambria | 14 pt, never smaller |
| Slide number | Cambria | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title in a full-width band at the top, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Flat boxes in the panel color, square corners.
- Icons: Line icons inside a thin circle. One color for all.
- At the edge: Speaker, short title and number in small gray type at the bottom.

### Slide by slide

- **Cover:** Title in the middle, speaker below it, nothing else.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Boxes in a row with a large number in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**LaTeX native** (`p-latex`)
- Feel: At home in a LaTeX article.
- Color: Blue, red and brown, each with a paler fill: #0000C8, #C80000, #7A4A1E.
- Frame and grid: Full frame, inward ticks on all sides, faint gray grid.
- Marks: Thin 0.9 pt lines with filled, outlined markers. Bars with a thin darker outline.
- Text and legend: Computer Modern, same size as the text. Axis labels in math notation. Legend in a thin box.
- Avoid: Sans-serif type, thick lines, shadows.

### Maps
**Light gray journal** (`t-light`)
- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

### Diagrams
**Thin line art** (`s-line`)
- Feel: Precise and minimal, ready for editing.
- Color: White background, black lines #1B1F24. Color only on arrows or one highlighted part, one red and one blue at most.
- Shapes: Outlined shapes with white fill. No shading. Shared edges drawn once.
- Lines and arrows: One stroke weight everywhere, 1 pt at print size. Arrows use the same weight with small heads.
- Text: Light or regular sans-serif, same black.
- Avoid: Varying line weights, fills, hatching, shadows.

### Icons
**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
