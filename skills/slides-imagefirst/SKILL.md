---
name: slides-imagefirst
description: "Makes academic talk slides in the Image first style (immersive, the picture is the slide) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: keynote, public talk, seminar or invited talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Image first slides

Turn research material into a talk in one consistent style. Field photos, satellite scenes, architecture and design. Best for: keynote, public talk, seminar or invited talk.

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

**Feel:** Immersive. The picture is the slide.

**Color:** White text panels on full pictures, black #14171A text, one burnt orange accent #C8401C.

**Type:** Calibri bold, titles 36 pt, text 20 pt and up in short lines.

**Layout:** Full-page picture with one text panel at the lower left. Chart slides stay plain white.

**Figures:** One large image or map, never a collage.

**Avoid:** Text straight on a busy picture, stretched or pixelated images, stock photos.

**Watch:** Pictures need at least 1,920 pixels in width, a credit and permission.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#14171A` | Titles and text | 18.0 to 1 |
| Quiet text | `#555D66` | Sources, captions, axis labels | 6.7 to 1 |
| Panel | `#F2F4F5` | Boxes behind text |  |
| Line | `#CBD1D6` | Rules, axes, outlines |  |
| Accent | `#C8401C` | The one point on each slide | 5.0 to 1 |
| Second accent | `#2B6777` | Only for a second group | 6.3 to 1 |

Series colors for charts, in this order: `#C8401C`, `#2B6777`, `#8B949D`, `#E0A93B`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Calibri, bold | 36 pt, at most two lines |
| Cover title | Calibri | 44 pt, smaller if it needs three lines |
| One-sentence slide | Calibri | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Calibri | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: White icons on a filled circle. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** A full-page picture with a panel for the title at the lower left.
- **Question or key sentence:** A color column with an icon at the left, the sentence at the right.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**One line in focus** (`p-focus`)
- Feel: One story, everything else as context.
- Color: Highlight #E4572E. All others #C4C8CE with names in #6B7280.
- Frame and grid: Left and bottom axes, no grid.
- Marks: The key series is about 60% thicker and ends in a dot with its value. Others are thin and have no markers.
- Text and legend: Sans-serif, 9 pt. The key name is bold.
- Avoid: A second highlight, a legend, graying out a result that contradicts the claim.

### Maps
**Satellite overlay** (`t-satellite`)
- Feel: Real ground, with thin graphics on top.
- Color: Imagery darkened by about 20%. Roads #F4F1E4, highway #FFE9A8, accent #00E5FF. Data in yellow to dark red.
- Basemap: Imagery below, thin roads, no fills for water or parks.
- Data layers: Classes at 60% opacity with white borders. Points in cyan with a dark edge.
- Labels and legend: White bold sans-serif with a dark edge.
- Avoid: Green or brown data colors, thin dark lines, small gray text.

### Diagrams
**Soft 3D render** (`s-render3d`)
- Feel: Friendly, tangible and polished.
- Color: White or light gray background. Matte green, amber, sky blue, coral and slate.
- Shapes: Rounded clay-like solids, one key light from the upper left, soft shadows on a plain floor, slightly raised camera.
- Lines and arrows: Arrows as thick rounded 3D rods with cone heads.
- Text: Leave clear space for labels and add them later as flat text.
- Avoid: Glossy reflections, busy backgrounds, tiny parts, text on the objects.

### Icons
**Round badge** (`i-badge`)
- Feel: Clear nodes that stand out.
- Color: Solid mid or dark color per theme, white icon.
- Shapes: Perfect circle, line icon inside.
- Lines: White line, 2.3 units before scaling.
- Size and padding: Icon fills 60% of the circle. All circles equal.
- Avoid: Pale circles, shadows, borders.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
