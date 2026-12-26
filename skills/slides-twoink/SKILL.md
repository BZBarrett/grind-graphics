---
name: slides-twoink
description: "Makes academic talk slides in the Two-ink print style (playful, like a risograph poster) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: workshop or tutorial, public talk, lecture."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Two-ink print slides

Turn research material into a talk in one consistent style. Culture, design, teaching and events with character. Best for: workshop or tutorial, public talk, lecture.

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

**Feel:** Playful, like a risograph poster.

**Color:** White, blue #2A4BD7 and pink #FF5C7A that overlap to purple. Navy text #1B1F4B.

**Type:** Trebuchet MS, titles 34 pt bold.

**Layout:** Large overlapping circles on the cover, flat shapes inside, generous white.

**Figures:** Two colors only. Tints for the rest.

**Avoid:** A third ink, photos in full color, thin gray lines.

**Watch:** Pink text fails on white. Use pink for shapes and blue for words.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#FFFFFF` | Background of content slides |  |
| Text | `#1B1F4B` | Titles and text | 15.6 to 1 |
| Quiet text | `#5B5F86` | Sources, captions, axis labels | 6.1 to 1 |
| Panel | `#EEF0FC` | Boxes behind text |  |
| Line | `#C5CBEF` | Rules, axes, outlines |  |
| Accent | `#2A4BD7` | The one point on each slide | 6.8 to 1 |
| Second accent | `#FF5C7A` | Only for a second group | 3.0 to 1 |

Series colors for charts, in this order: `#2A4BD7`, `#FF5C7A`, `#7A3FB0`, `#9AA3D8`. Highlight one series with the accent and set the others to gray whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Trebuchet MS, bold | 34 pt, at most two lines |
| Cover title | Trebuchet MS | 46 pt, smaller if it needs three lines |
| One-sentence slide | Trebuchet MS | 46 pt |
| Item name and text | Trebuchet MS | 22 and 22 pt |
| Large number | Trebuchet MS | up to 72 pt |
| Source and axis labels | Trebuchet MS | 14 pt, never smaller |
| Slide number | Trebuchet MS | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: Rounded boxes, each in a pale tint of its own color.
- Icons: White icons on a filled circle. Each item may have its own color from the series.
- At the edge: Slide number at the lower right, nothing else.

### Slide by slide

- **Cover:** Two overlapping circles at the right, the title at the left.
- **Question or key sentence:** One sentence on a page in the accent color.
- **Steps:** Boxes in a row with a large number in each.
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** Up to three numbered columns.

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
**Single hue** (`p-mono`)
- Feel: Calm and ordered.
- Color: One hue from dark to light: #08306B, #3F86C1, #9CC3E0. The darkest marks the main or largest group.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Same line weight for all, a different marker for each, matching pale bands.
- Text and legend: Sans-serif, 9 pt. Names beside the data in a readable dark shade.
- Avoid: More than four steps, use for unordered groups.

### Maps
**Minimal line** (`t-minimal`)
- Feel: Bare and light.
- Color: White land, water #EEF1F3, streets #DDDDDD to #888888, accent #E63946. Data in light to dark slate.
- Basemap: Hairline streets, no fills except water, no parks.
- Data layers: Classes without outlines or with white gaps. Points small and red.
- Labels and legend: Light sans-serif in near black, few names.
- Avoid: Boxes, shadows, colored basemap features.

### Diagrams
**Two-ink duotone** (`s-duotone`)
- Feel: Graphic, warm and memorable.
- Color: Warm white paper #F8F3E7 and two inks only: #FF5A4E and #1B3FA0. Overprints make the third tone.
- Shapes: Flat areas and halftone dots at two densities. Slight misregistration and grain.
- Lines and arrows: Thick arrows, one ink each.
- Text: Extra-bold sans-serif in the darker ink.
- Avoid: A third ink, fine lines, categories beyond four.

### Icons
**Color spot** (`i-blob`)
- Feel: Light and editorial.
- Color: Dark line with one pale spot of the theme color.
- Shapes: Outline icon with a soft irregular spot behind, lower right.
- Lines: 1.6-unit line, round ends.
- Size and padding: Spot about 70% of the icon, same place each time.
- Avoid: Several spots, saturated spots, outlines on the spot.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
