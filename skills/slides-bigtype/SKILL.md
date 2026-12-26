---
name: slides-bigtype
description: "Makes academic talk slides in the Large type style (loud and simple, six words or fewer) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: keynote, lightning talk, public talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Large type slides

Turn research material into a talk in one consistent style. Back rows, big halls and talks with few slides. Best for: keynote, lightning talk, public talk.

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

**Feel:** Loud and simple. Six words or fewer.

**Color:** White content slides, yellow #FFD21F message slides, black text.

**Type:** Arial Black for titles at 36 pt and up, Arial for the rest at 22 pt.

**Layout:** One statement or one number for each slide. Yellow slides mark turning points.

**Figures:** One chart form, thick marks, labels in 20 pt.

**Avoid:** Paragraphs, tables with more than four rows, small captions.

**Watch:** Slides alone make a poor handout. Put the detail in the notes.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#111111` | Titles and text | 18.9 to 1 |
| Quiet text | `#4A4A4A` | Sources, captions, axis labels | 8.9 to 1 |
| Panel | `#F4F4F4` | Boxes behind text |  |
| Line | `#111111` | Rules, axes, outlines |  |
| Accent | `#FFD21F` | The one point on each slide | 1.4 to 1 |
| Second accent | `#1E5AD6` | Only for a second group | 6.0 to 1 |

Series colors for charts, in this order: `#1E5AD6`, `#111111`, `#9A9A9A`, `#FFD21F`. Highlight one series with the accent and set the others to gray `#C4C4C4` whenever the title is about one group.
The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Arial Black, regular | 36 pt, at most two lines |
| Cover title | Arial Black | 64 pt, smaller if it needs three lines |
| One-sentence slide | Arial Black | 60 pt |
| Item name and text | Arial | 22 and 22 pt |
| Large number | Arial Black | up to 72 pt |
| Source and axis labels | Arial | 14 pt, never smaller |
| Slide number | Arial | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: White icons on a filled circle. One color for all.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** The page in the accent color with a very large title at the top.
- **Question or key sentence:** One sentence on a page in the accent color.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right in a box filled with the accent. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Large type** (`p-poster`)
- Feel: Loud, brief and legible at two meters.
- Color: #D7263D, #1B4DD8 and #1A1A1A on white.
- Frame and grid: Thick 2.4 pt left and bottom axes, three ticks each, no grid.
- Marks: Lines 5 pt, no markers. Wide bars.
- Text and legend: Bold sans-serif, at least 24 pt in print. One-word names beside the data.
- Avoid: Small notes, legends, more than four series.

### Maps
**High-contrast ink** (`t-ink`)
- Feel: Loud, graphic, two tones.
- Color: Black #111111 and white. One accent, #E4002B.
- Basemap: Black water and streets, white land, dotted parks.
- Data layers: Classes in grays from white to black with black borders. Flows and points in the accent.
- Labels and legend: Heavy sans-serif in black with a white edge. White names on water.
- Avoid: A second color, gradients, thin type.

### Diagrams
**Bold editorial** (`s-editorial`)
- Feel: Bold and direct, readable across a room.
- Color: White, black, #D7D7D2 and three strong flat colors: #E4281B, #1553D6, #0B7A4B. Each has one meaning.
- Shapes: Large simple silhouettes. No detail that does not change the message.
- Lines and arrows: Very thick arrows, 8 to 10 px, large heads.
- Text: Extra-bold sans-serif, one to three plain words per label.
- Avoid: Gradients, thin lines, long labels, soft tints.

### Icons
**Bold line** (`i-bold`)
- Feel: Strong and simple.
- Color: Near black or one deep color.
- Shapes: Only the shapes needed to recognize the object.
- Lines: 2.6 units on a 24-unit grid, round ends, gaps of at least 2.5 units.
- Size and padding: Live area 20 of 24 units.
- Avoid: Fine details, thin accents, fills.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
