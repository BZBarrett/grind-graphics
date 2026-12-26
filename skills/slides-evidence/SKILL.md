---
name: slides-evidence
description: "Makes academic talk slides in the Assertion and evidence style (direct and calm, the headline speaks, the picture shows) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: conference talk, seminar or invited talk, thesis defense."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Assertion and evidence slides

Turn research material into a talk in one consistent style. The default for results talks. One claim per slide, one picture that proves it. Best for: conference talk, seminar or invited talk, thesis defense.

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

**Feel:** Direct and calm. The headline speaks, the picture shows.

**Color:** White, near-black #1C2430 text, one teal accent #0B7A75. Everything that is not the point is gray.

**Type:** Arial. Headlines are full sentences, bold, 32 pt, at most two lines. Text 20 to 22 pt.

**Layout:** Headline at the upper left on every slide. The picture fills the rest. No bullet lists.

**Figures:** One highlighted series, others gray, labels on the data. No legend box.

**Avoid:** Topic titles such as Results, bullet lists, decoration, logos on every slide.

**Watch:** Headlines take longer to write. Write them first, as an outline of the talk.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#1C2430` | Titles and text | 15.6 to 1 |
| Quiet text | `#5B6573` | Sources, captions, axis labels | 5.9 to 1 |
| Panel | `#F1F4F6` | Boxes behind text |  |
| Line | `#CBD2DA` | Rules, axes, outlines |  |
| Accent | `#0B7A75` | The one point on each slide | 5.2 to 1 |
| Second accent | `#E08E2B` | Only for a second group | 2.6 to 1 |

Series colors for charts, in this order: `#0B7A75`, `#E08E2B`, `#5B6573`, `#7A5BA6`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Arial, bold | 32 pt, at most two lines |
| Cover title | Arial | 52 pt, smaller if it needs three lines |
| One-sentence slide | Arial | 48 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Arial | up to 72 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Flat boxes in the panel color, square corners.
- Icons: Line icons without a background. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** Title at the left, lower half, with one icon at the lower right.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Boxes in a row with arrows between them, an icon in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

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
**Light gray journal** (`t-light`)
- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

### Diagrams
**Gray plus one accent** (`s-grayaccent`)
- Feel: Quiet, with one clear point.
- Color: White background. Neutral grays #6E747C, #8A8F96, #B4B9BF, #D3D6DA and #E4E5E7. One accent, #0F7FBF, only on the single element or path that carries the message.
- Shapes: Flat solid shapes. Darker gray for what is nearer or more important.
- Lines and arrows: Gray arrows. Arrows on the key path take the accent and are slightly thicker.
- Text: Sans-serif, dark gray. Labels on the key path are bold and in the accent.
- Avoid: A second accent, colored backgrounds, decorative icons.

### Icons
**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
