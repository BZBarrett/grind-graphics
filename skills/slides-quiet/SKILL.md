---
name: slides-quiet
description: "Makes academic talk slides in the Quiet white style (airy and restrained, much empty space) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: seminar or invited talk, job talk, keynote."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Quiet white slides

Turn research material into a talk in one consistent style. Invited talks and small rooms where the speaker carries the story. Best for: seminar or invited talk, job talk, keynote.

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

**Feel:** Airy and restrained. Much empty space.

**Color:** White, soft black #22262B, cool gray #6E7681 and one muted blue #3E6C94, used only on data.

**Type:** Calibri, regular weight, titles 34 pt without bold. Few words.

**Layout:** Wide 1.1 inch margins, small title, one object in the middle, nothing boxed.

**Figures:** Thin lines, no gridlines unless needed, values printed next to marks.

**Avoid:** Boxes, fills, bold everywhere, more than one accent.

**Watch:** Faint grays can vanish on weak projectors. Keep text at #6E7681 or darker.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#22262B` | Titles and text | 15.2 to 1 |
| Quiet text | `#646C76` | Sources, captions, axis labels | 5.3 to 1 |
| Panel | `#F7F8F9` | Boxes behind text |  |
| Line | `#D5DADF` | Rules, axes, outlines |  |
| Accent | `#3E6C94` | The one point on each slide | 5.6 to 1 |
| Second accent | `#B9774A` | Only for a second group | 3.6 to 1 |

Series colors for charts, in this order: `#3E6C94`, `#B9774A`, `#7C8A5B`, `#8C93A0`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Calibri, regular | 34 pt, at most two lines |
| Cover title | Calibri | 50 pt, smaller if it needs three lines |
| One-sentence slide | Calibri | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Calibri | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 1.1 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: Line icons without a background. One color for all.
- At the edge: Short title and number in small gray type at the bottom.

### Slide by slide

- **Cover:** Title at the left, lower half, with one icon at the lower right.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Minimal ink** (`p-tufte`)
- Feel: Spare and literary.
- Color: Warm black and grays, one dark red #7A1F1F.
- Frame and grid: No box, no grid. Each axis spans only the range of the data and is labeled at its ends.
- Marks: Thin 1 pt lines, tiny markers.
- Text and legend: Old-style serif, about 10 to 11 pt. Names beside the data, no legend.
- Avoid: Fills, bold type, any mark that carries no data.

### Maps
**Minimal line** (`t-minimal`)
- Feel: Bare and light.
- Color: White land, water #EEF1F3, streets #DDDDDD to #888888, accent #E63946. Data in light to dark slate.
- Basemap: Hairline streets, no fills except water, no parks.
- Data layers: Classes without outlines or with white gaps. Points small and red.
- Labels and legend: Light sans-serif in near black, few names.
- Avoid: Boxes, shadows, colored basemap features.

### Diagrams
**Thin line art** (`s-line`)
- Feel: Precise and minimal, ready for editing.
- Color: White background, black lines #1B1F24. Color only on arrows or one highlighted part, one red and one blue at most.
- Shapes: Outlined shapes with white fill. No shading. Shared edges drawn once.
- Lines and arrows: One stroke weight everywhere, 1 pt at print size. Arrows use the same weight with small heads.
- Text: Light or regular sans-serif, same black.
- Avoid: Varying line weights, fills, hatching, shadows.

### Icons
**Fine line** (`i-fine`)
- Feel: Light and precise.
- Color: One dark gray.
- Shapes: Open outlines with little interior detail.
- Lines: 1.1 units on a 24-unit grid, round ends.
- Size and padding: Live area 20 of 24 units. Show at 10 mm or larger.
- Avoid: Fills, double lines, tiny details.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
