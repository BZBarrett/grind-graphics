---
name: slides-defense
description: "Makes academic talk slides in the Thesis defense style (composed, complete and easy to follow) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: thesis defense, seminar or invited talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Thesis defense slides

Turn research material into a talk in one consistent style. Defenses and committee meetings with several chapters. Best for: thesis defense, seminar or invited talk.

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

**Feel:** Composed, complete and easy to follow.

**Color:** White, navy #1D2F4F, muted gold #B5892E, gray-blue panels.

**Type:** Cambria for titles at 32 pt, Calibri for text at 20 pt.

**Layout:** Section names at the top with the current one marked. A roadmap slide, then one block for each chapter.

**Figures:** The same colors for the same group in every chapter.

**Avoid:** Crowded chapter summaries, changing color meanings, university crests on every slide.

**Watch:** Number the backup slides so that you can jump to them in questions.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#1D2F4F` | Titles and text | 13.4 to 1 |
| Quiet text | `#5A6880` | Sources, captions, axis labels | 5.6 to 1 |
| Panel | `#EEF2F7` | Boxes behind text |  |
| Line | `#C3CCDA` | Rules, axes, outlines |  |
| Accent | `#B5892E` | The one point on each slide | 3.2 to 1 |
| Second accent | `#1D2F4F` | Only for a second group | 13.4 to 1 |

Series colors for charts, in this order: `#1D2F4F`, `#B5892E`, `#5E8C8A`, `#A65A4A`. Highlight one series with the accent and set the others to gray `#B9C2CF` whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Cambria, bold | 32 pt, at most two lines |
| Cover title | Cambria | 48 pt, smaller if it needs three lines |
| One-sentence slide | Cambria | 48 pt |
| Item name and text | Calibri | 22 and 14 pt |
| Large number | Cambria | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.65 inch from the top, in the same place on every slide.
- Boxes: Flat boxes in the panel color, square corners.
- Icons: White icons on a filled circle. One color for all.
- At the edge: Section names in small type at the top, the current one in the accent color. Number at the lower right.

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
**Compact journal** (`p-journal`)
- Feel: Compact and neutral, for one journal column.
- Color: #1F4E9E, #D1603D and #6B7280, then darker or lighter steps.
- Frame and grid: Left and bottom axes only, 0.8 pt, short outward ticks, no grid.
- Marks: Lines 1 to 1.2 pt, markers 3.5 pt, uncertainty bands at 15% opacity. Bars without outlines.
- Text and legend: Arial or Helvetica, 7 to 8 pt. No title. Frameless legend in an empty corner.
- Avoid: Background color, bold text, decorative markers.

### Maps
**Light gray journal** (`t-light`)
- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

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
