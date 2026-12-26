---
name: slides-access
description: "Makes academic talk slides in the High contrast style (plain, large and safe) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: lecture, public talk, conference talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# High contrast slides

Turn research material into a talk in one consistent style. Mixed audiences, bright rooms, live captions and accessibility rules. Best for: lecture, public talk, conference talk.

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

**Feel:** Plain, large and safe.

**Color:** White, black #000000, blue #0B5CAD, orange #B34700. All text pairs pass 7 to 1 or come close.

**Type:** Verdana, titles 30 pt bold, text 20 pt or more. No italics, no all capitals.

**Layout:** One column, large gaps, titles in the same place. The bottom of the slide stays free for captions.

**Figures:** Different markers and dashes for each series, labels on the lines, alt text on every picture.

**Avoid:** Color as the only cue, text in pictures, fast animation, light gray.

**Watch:** Send the slides before the talk so that people can use their own tools.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#000000` | Titles and text | 21.0 to 1 |
| Quiet text | `#333333` | Sources, captions, axis labels | 12.6 to 1 |
| Panel | `#F0F0F0` | Boxes behind text |  |
| Line | `#000000` | Rules, axes, outlines |  |
| Accent | `#0B5CAD` | The one point on each slide | 6.7 to 1 |
| Second accent | `#B34700` | Only for a second group | 5.5 to 1 |

Series colors for charts, in this order: `#0B5CAD`, `#B34700`, `#000000`, `#5A5A5A`. Highlight one series with the accent and set the others to gray `#9A9A9A` whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Verdana, bold | 30 pt, at most two lines |
| Cover title | Verdana | 46 pt, smaller if it needs three lines |
| One-sentence slide | Verdana | 44 pt |
| Item name and text | Verdana | 22 and 22 pt |
| Large number | Verdana | up to 72 pt |
| Source and axis labels | Verdana | 14 pt, never smaller |
| Slide number | Verdana | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes with a thin outline and no fill.
- Icons: White icons on a filled square. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** Title at the left, lower half, with one icon at the lower right.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Boxes in a row with a large number in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Color-vision safe** (`p-cvd`)
- Feel: Readable for every kind of color vision.
- Color: Okabe-Ito colors in this order: #0072B2, #D55E00, #009E73, #CC79A7, #E69F00, #56B4E9.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Each series also has its own marker and dash pattern. Bars get direct labels or a hatch.
- Text and legend: Sans-serif, 8 to 9 pt. Names beside the data in a darker shade of the series color.
- Avoid: Red against green as the only cue, yellow text.

### Maps
**High-contrast ink** (`t-ink`)
- Feel: Loud, graphic, two tones.
- Color: Black #111111 and white. One accent, #E4002B.
- Basemap: Black water and streets, white land, dotted parks.
- Data layers: Classes in grays from white to black with black borders. Flows and points in the accent.
- Labels and legend: Heavy sans-serif in black with a white edge. White names on water.
- Avoid: A second color, gradients, thin type.

### Diagrams
**Flat vector** (`s-flat`)
- Feel: Neutral, tidy and quick to read.
- Color: White or very pale blue background. Muted fills such as #4C9F5D, #E5A019, #2476B8, #80573A and #6C7480. At most eight colors. One warm and one cool accent carry meaning.
- Shapes: Simple solid shapes, corners rounded by about 8 px. Two flat tones per object, the lighter one on the lit side. No outline.
- Lines and arrows: Solid arrows of even weight, about 5 px on a 960 px canvas, small filled heads.
- Text: Sans-serif such as Inter or Arial, semi-bold, dark gray #1E2A36, sentence case.
- Avoid: Gradients, textures, shadows, black outlines.

### Icons
**Bold line** (`i-bold`)
- Feel: Strong and simple.
- Color: Near black or one deep color.
- Shapes: Only the shapes needed to recognize the object.
- Lines: 2.6 units on a 24-unit grid, round ends, gaps of at least 2.5 units.
- Size and padding: Live area 20 of 24 units.
- Avoid: Fine details, thin accents, fills.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
