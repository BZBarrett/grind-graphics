---
name: slides-clinical
description: "Makes academic talk slides in the Clinical conference style (clean, careful and complete) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, grant or panel briefing."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Clinical conference slides

Turn research material into a talk in one consistent style. Medicine, public health and trials. Best for: conference talk, grant or panel briefing.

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

**Feel:** Clean, careful and complete.

**Color:** White, dark blue #16324F, clinical blue #1F77B4, orange #D9702B for harm or risk.

**Type:** Arial, titles 30 pt bold, tables 16 to 18 pt.

**Layout:** Fixed order: question, design, participants, primary result, harms, limits. Key numbers in blue panels.

**Figures:** Estimates with intervals, numbers at risk, flow diagram for participants.

**Avoid:** Relative risks without absolute numbers, 3D charts, red and green as the only cue.

**Watch:** Add a disclosure slide, and no patient detail that could identify someone.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#16324F` | Titles and text | 13.1 to 1 |
| Quiet text | `#566B7F` | Sources, captions, axis labels | 5.5 to 1 |
| Panel | `#EAF3FA` | Boxes behind text |  |
| Line | `#BFD2E2` | Rules, axes, outlines |  |
| Accent | `#1F77B4` | The one point on each slide | 4.8 to 1 |
| Second accent | `#D9702B` | Only for a second group | 3.3 to 1 |

Series colors for charts, in this order: `#1F77B4`, `#D9702B`, `#5F8F6B`, `#7F8C99`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Arial, bold | 30 pt, at most two lines |
| Cover title | Arial | 42 pt, smaller if it needs three lines |
| One-sentence slide | Arial | 48 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Arial | up to 72 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Boxes in the panel color with rounded corners.
- Icons: White icons on a filled circle. One color for all.
- At the edge: Speaker, short title and number in small gray type at the bottom.

### Slide by slide

- **Cover:** A band in the accent color across the middle holds the title.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Boxes in a row with arrows between them, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right in a box filled with the accent. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Clinical journal** (`p-medical`)
- Feel: Sober and trustworthy.
- Color: Navy #00468B, rose #AD5F6B, slate #7C8B99.
- Frame and grid: Light horizontal grid, left and bottom axes.
- Marks: Lines 1.8 pt with small markers, thin bands or error bars, numbers at risk where time-to-event data are shown.
- Text and legend: Arial, 8 pt. The y-axis title sits flat above the axis. Group names beside the data. Give n and intervals.
- Avoid: Bright colors, 3D, effects without intervals.

### Maps
**Light gray journal** (`t-light`)
- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

### Diagrams
**Shaded textbook** (`s-shaded`)
- Feel: Clear and lifelike, like a good textbook.
- Color: Very light background. Natural colors with controlled saturation.
- Shapes: Smooth gradients, light from the upper left, small highlights, soft contact shadows. Realistic proportions, simplified detail.
- Lines and arrows: Medium arrows with a faint shadow, one color per process.
- Text: Semi-bold sans-serif, near black.
- Avoid: Photorealism, glossy plastic, drama in the lighting.

### Icons
**Round badge** (`i-badge`)
- Feel: Clear nodes that stand out.
- Color: Solid mid or dark color per theme, white icon.
- Shapes: Perfect circle, line icon inside.
- Lines: White line, 2.3 units before scaling.
- Size and padding: Icon fills 60% of the circle. All circles equal.
- Avoid: Pale circles, shadows, borders.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
