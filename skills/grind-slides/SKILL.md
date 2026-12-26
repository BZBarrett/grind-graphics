---
name: grind-slides
description: "Makes academic talk slides as an editable PowerPoint deck in one of 24 styles, such as assertion and evidence, LaTeX talk, Swiss grid, dark stage, thesis defense, map atlas, clinical, grant briefing and lightning talk. Asks about message, audience, time and style, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants research slides, a deck, a PPT, a conference talk, a defense, a lecture or a lab meeting presentation, wants a paper turned into a talk, or wants a deck restyled or critiqued."
license: CC-BY-4.0 for the skill, MIT for the Tabler icons
compatibility: Works as plain instructions anywhere. The scripts need Python 3.8+ and python-pptx. LibreOffice helps to render and check.
metadata:
  author: BZBarrett
  version: "1.0"
  homepage: https://github.com/BZBarrett/grind-graphics
---

# Grind Slides

Turn research material into a talk in one of 24 styles. Each style is a theme file, so the same outline can be shown in several looks.

## How to work

1. **Read first.** Go through the paper, draft, data, figures or old deck. Note the main claim, the numbers with their n and intervals, and the figures worth showing.
2. **Ask a few questions.** Use `references/questions.md`: at most two rounds of four, skipping what the material answers. If the person says "just make it", take the defaults and say which.
3. **Write the titles.** Pick a plan from `references/talk-plans.md` for the time slot. Write one full-sentence title for each slide and read them in order. They should tell the talk on their own. This is the step that decides whether the talk works, so do it before any design.
4. **Choose the evidence.** For each title pick the slide kind that proves it, from `references/layouts.md`. Most slides should show a figure, a map, a diagram or a number, not a list.
5. **Build.** Write `outline.json` and run the builder:
   ```bash
   pip install python-pptx
   python3 scripts/build_deck.py outline.json -o talk.pptx --theme themes/evidence.json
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

## Choosing the style

Read the table at the top of `references/styles.md`. Match the talk first, then the room (dark styles need a dark room), then the taste of the field. When unsure take `evidence`. Offer two or three, not all 24.

To let people compare, build the first three slides of their own outline in two themes and show both. That says more than any description.

Keep one theme for the whole deck. To adapt it to a university, change `accent` and the fonts in a copy of the theme file and keep text contrast at 4.5 to 1 or more.

## Figures that match

Charts from the builder follow the theme. For error bars, small multiples, maps, networks and diagrams, draw the figure in code with the looks named for the style. Their specifications are in `references/figure-looks.md`. 171 icons are in `assets/icons.json`.
