---
name: slides-stage
description: "Makes academic talk slides in the Dark stage style (cinematic and focused) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: keynote, conference talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Dark stage slides

Turn research material into a talk in one consistent style. Large dark rooms, recorded talks and bright imagery. Best for: keynote, conference talk.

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

**Feel:** Cinematic and focused.

**Color:** Blue-black #10151E, text #EEF2F7, amber #FFB347 for the point, soft blue #6FB3E0 for the rest.

**Type:** Calibri, titles 36 pt bold, text 20 pt or more.

**Layout:** Dark on every slide. One bright object at a time. Panels only slightly lighter than the page.

**Figures:** Thick bright lines on dark, thin gray gridlines, dark maps with glowing data.

**Avoid:** Pure black, thin gray text, red on black, white figure boxes.

**Watch:** Figures with white backgrounds must be redrawn. Check the room light, because dark slides wash out in bright rooms.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#10151E` | Background of content slides |  |
| Text | `#EEF2F7` | Titles and text | 16.3 to 1 |
| Quiet text | `#A9B5C4` | Sources, captions, axis labels | 8.8 to 1 |
| Panel | `#1C2430` | Boxes behind text |  |
| Line | `#3A4657` | Rules, axes, outlines |  |
| Accent | `#FFB347` | The one point on each slide | 10.3 to 1 |
| Second accent | `#6FB3E0` | Only for a second group | 8.0 to 1 |

Series colors for charts, in this order: `#FFB347`, `#6FB3E0`, `#7FD1AE`, `#E58CA8`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is light enough for text on this dark page.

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
- Boxes: Boxes in the panel color with rounded corners.
- Icons: Line icons on a pale rounded tile. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** A full-page picture with a panel for the title at the lower left.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Cards in a row, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Dark slide** (`p-dark`)
- Feel: High contrast for a dim room.
- Color: Background #10151F, text #F2F4F8. Highlight #FFC857, then #6EC6FF and #A7B0C0.
- Frame and grid: Thin gray-blue left and bottom axes, no grid.
- Marks: Lines 3 pt, no markers, faint bands.
- Text and legend: Sans-serif, at least 18 pt on the slide. A title that states the finding. Names at line ends.
- Avoid: Pure black, saturated red or blue text.

### Maps
**Dark basemap** (`t-dark`)
- Feel: Focused, with data that glows.
- Color: Land #1D232C, water #0E1217, streets #2C3440 to #4A5766. Data from #23405A through #3FA0A8 to #F4F1A1, accent #FFB347.
- Basemap: Streets only slightly lighter than land. Water darker than land. No edges.
- Data layers: High values light, low values dark. Points with a dark edge.
- Labels and legend: Light gray sans-serif with a dark edge around names.
- Avoid: Pure white fills, dark blues in the data, thin red lines.

### Diagrams
**Dark background** (`s-dark`)
- Feel: Focused, made for a projector.
- Color: Background #0E1422. Text #F2F5FA. Amber #FFC24B, cyan #4CC3FF, coral #FF6A55 and teal #35C29A.
- Shapes: Flat shapes in dark navy with one or two lit accents. Thin lighter borders where shapes touch.
- Lines and arrows: Light gray arrows. Key arrows in an accent.
- Text: Semi-bold sans-serif, larger than in print.
- Avoid: Glow, neon, gradients, dark blue on black.

### Icons
**Gradient tile** (`i-gradient`)
- Feel: Polished, like software.
- Color: One hue per tile, lighter at the upper left, darker at the lower right. White icon.
- Shapes: Rounded square, thin light edge on top, faint shadow below.
- Lines: White bold line.
- Size and padding: Icon fills 60% of the tile.
- Avoid: Two-hue gradients, glass effects, glow.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
