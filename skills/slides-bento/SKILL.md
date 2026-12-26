---
name: slides-bento
description: "Makes academic talk slides in the Bento cards style (modern and organized) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: lab meeting, grant or panel briefing, lightning talk."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Bento cards slides

Turn research material into a talk in one consistent style. Project overviews, lab updates and results at a glance. Best for: lab meeting, grant or panel briefing, lightning talk.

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

**Feel:** Modern and organized.

**Color:** Light gray page #EEF0F4, white cards, indigo #3D43B8 hero card, coral #F0725C.

**Type:** Calibri, titles 36 pt bold, one large number for each card.

**Layout:** Cards of different size on one grid with equal gaps. One card is the hero.

**Figures:** One small chart in one card, no axis titles if the card title says it.

**Avoid:** More than six cards, cards inside cards, borders and shadows together.

**Watch:** Cards make everything look equal. Size the main one clearly larger.

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
| Page | `#EEF0F4` | Background of content slides |  |
| Text | `#1D2033` | Titles and text | 14.1 to 1 |
| Quiet text | `#5D6278` | Sources, captions, axis labels | 5.3 to 1 |
| Panel | `#FFFFFF` | Boxes behind text |  |
| Line | `#CDD2DF` | Rules, axes, outlines |  |
| Accent | `#3D43B8` | The one point on each slide | 6.8 to 1 |
| Second accent | `#F0725C` | Only for a second group | 2.5 to 1 |

Series colors for charts, in this order: `#3D43B8`, `#F0725C`, `#2AA198`, `#9AA0B5`. Highlight one series with the accent and set the others to gray `#B9BECF` whenever the title is about one group.
The accent is dark enough for large and small text.

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | Calibri, bold | 36 pt, at most two lines |
| Cover title | Calibri | 50 pt, smaller if it needs three lines |
| One-sentence slide | Calibri | 48 pt |
| Item name and text | Calibri | 22 and 22 pt |
| Large number | Calibri | up to 72 pt |
| Source and axis labels | Calibri | 14 pt, never smaller |
| Slide number | Calibri | 12 pt |

### Layout

- Margins: 0.7 inch at the sides. Title at the top left, starting 0.5 inch from the top, in the same place on every slide.
- Boxes: White cards with a soft shadow.
- Icons: Line icons on a pale rounded tile. One color for all.
- At the edge: One dot for each section at the lower left, the current one filled.

### Slide by slide

- **Cover:** Three cards: a large one for the title, one for a picture, one for the event.
- **Question or key sentence:** One sentence on a page in the accent color.
- **Steps:** Cards in a row, an icon in each.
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
**Soft gradient** (`s-softgradient`)
- Feel: Fresh, modern and calm.
- Color: White background with large blurred pastel fields. Two-stop gradients in teal, amber, blue and coral.
- Shapes: Generously rounded cards and circles with wide, faint shadows. Lots of space.
- Lines and arrows: Thick rounded arrows in one blue.
- Text: Semi-bold sans-serif, dark slate #24344A.
- Avoid: Purple neon, glass reflections, slogans, crowded cards.

### Icons
**Soft tile** (`i-tile`)
- Feel: Calm and tidy.
- Color: Tile in a 16% tint, icon in the full color.
- Shapes: Rounded square, corner radius a quarter of the side.
- Lines: About 1.4-unit line after scaling.
- Size and padding: Icon fills 60% of the tile.
- Avoid: Borders, shadows, dark tiles.

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/.
