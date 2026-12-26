---
name: slides-grant
description: "Makes academic talk slides in the Grant briefing style (purposeful, with aims you can count) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: grant or panel briefing, job talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Grant briefing slides

Turn research material into a talk in one consistent style. Funding panels, project pitches and progress reports. Best for: grant or panel briefing, job talk.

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

**Feel:** Purposeful, with aims you can count.

**Color:** White, dark green #14453D, green #217A52, amber #E3A02C for risks.

**Type:** Calibri, titles 34 pt bold, text 20 pt.

**Layout:** Problem, gap, aims, approach, timeline, team, budget. Aims keep their number and color throughout.

**Figures:** Timeline with milestones, one figure of early results, one impact number.

**Avoid:** Long methods, small Gantt charts, claims without a source.

**Watch:** Follow the call. Reviewers score what it asks for, in its order.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#14453D` | Titles and text | 10.8 to 1 |
| Quiet text | `#547069` | Sources, captions, axis labels | 5.4 to 1 |
| Panel | `#ECF5F0` | Boxes behind text |  |
| Line | `#BBD3C8` | Rules, axes, outlines |  |
| Accent | `#217A52` | The one point on each slide | 5.3 to 1 |
| Second accent | `#E3A02C` | Only for a second group | 2.3 to 1 |

Series colors for charts, in this order: `#217A52`, `#E3A02C`, `#14453D`, `#4C86A8`. Highlight one series with the accent and set the others to gray `#B7C6BF` whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Calibri, bold | 34 pt, at most two lines |
| Cover title | Calibri | 46 pt, smaller if it needs three lines |
| One-sentence slide | Calibri | 48 pt |
| Item name and text | Calibri | 22 and 14 pt |
| Large number | Calibri | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.65 inch from the top, in the same place on every slide.
- Boxes: Boxes in the panel color with rounded corners.
- Icons: White icons on a filled circle. One color for all.
- At the edge: Section names in small type at the top, the current one in the accent color. Number at the lower right.

### Slide by slide

- **Cover:** A block in the accent color holds the title. A picture fills the rest.
- **Question or key sentence:** A color column with an icon at the left, the sentence at the right.
- **Steps:** Boxes in a row with a large number in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right in a box filled with the accent. Source line below.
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
**Planning pastel** (`t-planning`)
- Feel: Friendly and tidy, like a public planning board.
- Color: Ground #FFFDF8, buildings #F1DDC2, water #CDE8F2, parks #BFE3B4, highway #F6B8A4, accent #EF7F63.
- Basemap: White streets with beige edges, building blocks, small round trees in parks.
- Data layers: Classes in peach to mauve with white borders. Proposals in coral.
- Labels and legend: Rounded sans-serif in warm dark gray.
- Avoid: Black, saturated red, hatching, technical symbols.

### Diagrams
**Flat vector** (`s-flat`)
- Feel: Neutral, tidy and quick to read.
- Color: White or very pale blue background. Muted fills such as #4C9F5D, #E5A019, #2476B8, #80573A and #6C7480. At most eight colors. One warm and one cool accent carry meaning.
- Shapes: Simple solid shapes, corners rounded by about 8 px. Two flat tones per object, the lighter one on the lit side. No outline.
- Lines and arrows: Solid arrows of even weight, about 5 px on a 960 px canvas, small filled heads.
- Text: Sans-serif such as Inter or Arial, semi-bold, dark gray #1E2A36, sentence case.
- Avoid: Gradients, textures, shadows, black outlines.

### Icons
**Round badge** (`i-badge`)
- Feel: Clear nodes that stand out.
- Color: Solid mid or dark color per theme, white icon.
- Shapes: Perfect circle, line icon inside.
- Lines: White line, 2.3 units before scaling.
- Size and padding: Icon fills 60% of the circle. All circles equal.
- Avoid: Pale circles, shadows, borders.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
