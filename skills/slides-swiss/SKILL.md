---
name: slides-swiss
description: "Makes academic talk slides in the Swiss grid style (strict, confident, typographic) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: keynote, job talk, lightning talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Swiss grid slides

Turn research material into a talk in one consistent style. Design-aware audiences and bold single messages. Best for: keynote, job talk, lightning talk.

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

**Feel:** Strict, confident, typographic.

**Color:** White, black #111111 and red #D7261E. No tints.

**Type:** Arial bold. Titles 32 pt, tight, left. Very large numbers.

**Layout:** Two columns on every slide: a narrow one for the title, a wide one for the content. Everything hangs from one top line.

**Figures:** Flat black and red marks, thick axes, no gridlines.

**Avoid:** Rounded corners, shadows, centered text, a third color.

**Watch:** The narrow title column needs short titles, about eight words.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#111111` | Titles and text | 18.9 to 1 |
| Quiet text | `#565656` | Sources, captions, axis labels | 7.3 to 1 |
| Panel | `#F0F0F0` | Boxes behind text |  |
| Line | `#111111` | Rules, axes, outlines |  |
| Accent | `#D7261E` | The one point on each slide | 5.0 to 1 |
| Second accent | `#111111` | Only for a second group | 18.9 to 1 |

Series colors for charts, in this order: `#D7261E`, `#111111`, `#8A8A8A`, `#C7C7C7`. Highlight one series with the accent and set the others to gray `#BDBDBD` whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Arial, bold | 32 pt, at most two lines |
| Cover title | Arial | 66 pt, smaller if it needs three lines |
| One-sentence slide | Arial | 48 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Arial | up to 60 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.65 inch at the sides. Title in a narrow column at the left, content at the right, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: White icons on a filled square. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** A column in the accent color at the left, the title large at the right.
- **Question or key sentence:** A color column with an icon at the left, the sentence at the right.
- **Steps:** A list of rows with a rule between them.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right in a box filled with the accent. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Single hue** (`p-mono`)
- Feel: Calm and ordered.
- Color: One hue from dark to light: #08306B, #3F86C1, #9CC3E0. The darkest marks the main or largest group.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Same line weight for all, a different marker for each, matching pale bands.
- Text and legend: Sans-serif, 9 pt. Names beside the data in a readable dark shade.
- Avoid: More than four steps, use for unordered groups.

### Maps
**High-contrast ink** (`t-ink`)
- Feel: Loud, graphic, two tones.
- Color: Black #111111 and white. One accent, #E4002B.
- Basemap: Black water and streets, white land, dotted parks.
- Data layers: Classes in grays from white to black with black borders. Flows and points in the accent.
- Labels and legend: Heavy sans-serif in black with a white edge. White names on water.
- Avoid: A second color, gradients, thin type.

### Diagrams
**Geometric modernist** (`s-bauhaus`)
- Feel: Constructed, rhythmic and playful.
- Color: Warm off-white #F3EBDB with #D8301F, #1F4FA3, #F2B517 and #161616.
- Shapes: Only circles, semicircles, quarter circles, rectangles and straight lines. Shapes align on a visible grid.
- Lines and arrows: Thick straight lines with square ends.
- Text: Geometric sans-serif such as Jost, bold.
- Avoid: Freeform curves, outlines, shading, realistic detail.

### Icons
**Solid with cut lines** (`i-solid`)
- Feel: Compact and high in contrast.
- Color: One solid color per icon, inner lines in white.
- Shapes: Filled silhouettes with softened corners.
- Lines: White cut lines of 1 unit, all equal.
- Size and padding: Live area 21 of 24 units.
- Avoid: Outlines around the silhouette, more than three cut lines.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
