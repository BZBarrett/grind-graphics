---
name: slides-reading
description: "Makes academic talk slides in the Humanities reading style (slow, bookish and exact) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: seminar or invited talk, lecture, job talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Humanities reading slides

Turn research material into a talk in one consistent style. History, literature, law and close reading of texts. Best for: seminar or invited talk, lecture, job talk.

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

**Feel:** Slow, bookish and exact.

**Color:** Soft paper #FBF7EF, brown-black #2E251C, oxblood #7A2E2A, olive #6B6B3A.

**Type:** Bookman Old Style for titles at 32 pt, Cambria for text at 22 pt.

**Layout:** Centered titles, long quotations in large type, wide margins, page references on every quote.

**Figures:** Archival images with a caption and a shelf mark. Few charts.

**Avoid:** Bullet summaries of quotations, icons for ideas, bright colors.

**Watch:** Read the quotation aloud and leave it up. Do not talk over it.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FBF7EF` | Background of content slides |  |
| Text | `#2E251C` | Titles and text | 14.1 to 1 |
| Quiet text | `#6E6154` | Sources, captions, axis labels | 5.6 to 1 |
| Panel | `#F1E9DA` | Boxes behind text |  |
| Line | `#CDBFA8` | Rules, axes, outlines |  |
| Accent | `#7A2E2A` | The one point on each slide | 8.7 to 1 |
| Second accent | `#6B6B3A` | Only for a second group | 5.2 to 1 |

Series colors for charts, in this order: `#7A2E2A`, `#6B6B3A`, `#B08A4A`, `#8A7F73`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Bookman Old Style, regular | 32 pt, at most two lines |
| Cover title | Bookman Old Style | 38 pt, smaller if it needs three lines |
| One-sentence slide | Bookman Old Style | 40 pt |
| Item name and text | Cambria | 22 and 22 pt |
| Large number | Bookman Old Style | up to 72 pt |
| Source and axis labels | Cambria | 14 pt, never smaller |
| Slide number | Cambria | 12 pt |

### Layout

- Margins: 1.2 inch at the sides. Title at the top, centered, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: No boxes. Space and thin rules separate things.
- Icons: Line icons inside a thin circle. One color for all.
- At the edge: Short title and number in small gray type at the bottom.

### Slide by slide

- **Cover:** Title inside a framed box in the middle.
- **Question or key sentence:** One sentence in the middle, with a small icon above it.
- **Steps:** Round icons on one line with short arrows.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered rows.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Warm paper** (`p-paper`)
- Feel: Warm, for reading at length.
- Color: Cream #FBF1E3. Teal #0F5F73, brick #B3413A, olive-brown #7B6F5B. Text #33291C.
- Frame and grid: Thin tan horizontal lines and a base line only.
- Marks: Lines 2.2 pt, soft bands, no markers.
- Text and legend: Book-style serif. A plain headline that states the finding and one subtitle with the unit.
- Avoid: Pure white panels, bright color, heavy rules.

### Maps
**Antique engraving** (`t-vintage`)
- Feel: Aged and scholarly.
- Color: Paper #EADCBD, land #EEE1C3, water #C9CDB4, ink #4A351E, accent #8C2F1B. Data in cream to dark brown.
- Basemap: Sepia line work, repeated shore lines, double frame, light paper grain.
- Data layers: Classes in brown tints with thin ink borders. Points in dark red.
- Labels and legend: Old-style serif, larger names for larger features.
- Avoid: White, bright blue, sans-serif type, fake dates or signatures.

### Diagrams
**Engraving** (`s-engrave`)
- Feel: Historical and scholarly, like an old atlas plate.
- Color: Cream paper #F4ECDA, dark brown ink #2A211A only.
- Shapes: Tone from parallel lines, cross-hatching and stipple. Lines follow the form. Closer lines make darker areas.
- Lines and arrows: Fine tapered lines. Thin arrows with small heads.
- Text: Italic old-style serif, spelled exactly as given.
- Avoid: Invented Latin, gray fills, modern sans-serif type, decorative frames.

### Icons
**Fine line** (`i-fine`)
- Feel: Light and precise.
- Color: One dark gray.
- Shapes: Open outlines with little interior detail.
- Lines: 1.1 units on a 24-unit grid, round ends.
- Size and padding: Live area 20 of 24 units. Show at 10 mm or larger.
- Avoid: Fills, double lines, tiny details.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
