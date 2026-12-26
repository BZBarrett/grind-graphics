---
name: slides-editorial
description: "Makes academic talk slides in the Editorial style (magazine-like, with a voice) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: seminar or invited talk, public talk, keynote."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Editorial slides

Turn research material into a talk in one consistent style. Interdisciplinary talks, essays and policy audiences. Best for: seminar or invited talk, public talk, keynote.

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

**Feel:** Magazine-like, with a voice.

**Color:** White, ink #20201F, brick #A63D2F, a pale rose panel #F7EFEC.

**Type:** Georgia for titles at 36 pt, Calibri for text at 20 pt. Italic for the subtitle.

**Layout:** Large serif headline, wide gutters, one strong picture or number, sources in small gray type.

**Figures:** Few marks, direct labels, one brick highlight, a source line below.

**Avoid:** Centered titles, clip art, heavy boxes, more than three type sizes.

**Watch:** Georgia is wide. Keep headlines under 12 words.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#20201F` | Titles and text | 16.3 to 1 |
| Quiet text | `#66625E` | Sources, captions, axis labels | 6.0 to 1 |
| Panel | `#F7EFEC` | Boxes behind text |  |
| Line | `#D9CFCA` | Rules, axes, outlines |  |
| Accent | `#A63D2F` | The one point on each slide | 6.3 to 1 |
| Second accent | `#2F5D62` | Only for a second group | 7.3 to 1 |

Series colors for charts, in this order: `#A63D2F`, `#2F5D62`, `#C99A3B`, `#8A8580`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Georgia, regular | 36 pt, at most two lines |
| Cover title | Georgia | 46 pt, smaller if it needs three lines |
| One-sentence slide | Georgia | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Georgia | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.85 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: Line icons without a background. One color for all.
- At the edge: Short title and number in small gray type at the bottom.

### Slide by slide

- **Cover:** A block in the accent color holds the title. A picture fills the rest.
- **Question or key sentence:** One sentence on the normal page, at the left.
- **Steps:** Boxes in a row with a large number in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Newsroom** (`p-news`)
- Feel: Plain-spoken, like a newspaper graphic.
- Color: One strong red #C8102E, others #6F7C85 and #A9B2B8.
- Frame and grid: Horizontal grid lines only, a base line, no vertical axis line.
- Marks: Lines 2.5 pt, no markers.
- Text and legend: Bold headline that states the finding, gray subtitle with the unit, names at line ends, source line at the bottom.
- Avoid: A headline the data do not support, rotated text.

### Maps
**Newsroom** (`t-news`)
- Feel: Clear, editorial, one message.
- Color: Land #EFEDE8, water and streets white, highway #C9C4B8, accent #BE2F2A. Data in pale peach to dark red.
- Basemap: Only the main features. Water is white, not blue.
- Data layers: One highlighted layer in red, the rest in warm gray.
- Labels and legend: Bold black sans-serif, few names, a short legend title.
- Avoid: Minor streets with color, many symbols, long legends.

### Diagrams
**Bold editorial** (`s-editorial`)
- Feel: Bold and direct, readable across a room.
- Color: White, black, #D7D7D2 and three strong flat colors: #E4281B, #1553D6, #0B7A4B. Each has one meaning.
- Shapes: Large simple silhouettes. No detail that does not change the message.
- Lines and arrows: Very thick arrows, 8 to 10 px, large heads.
- Text: Extra-bold sans-serif, one to three plain words per label.
- Avoid: Gradients, thin lines, long labels, soft tints.

### Icons
**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
