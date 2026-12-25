# Grind Graphics

Prompts, styles and icons for research figures. **Website: https://bzbarrett.github.io/grind-graphics/**

![Conceptual diagram with icons](img/n-hub.webp)

## What is here

| Group | Entries | Prompts |
|---|---|---|
| Illustration looks | 29 | [prompts/illustration-looks.md](prompts/illustration-looks.md) |
| Schematics | 20 | [prompts/schematics.md](prompts/schematics.md) |
| Conceptual diagrams | 20 | [prompts/conceptual-diagrams.md](prompts/conceptual-diagrams.md) |
| Conceptual diagrams with icons | 12 | [prompts/icon-diagrams.md](prompts/icon-diagrams.md) |
| Icon styles | 16 | [prompts/icon-styles.md](prompts/icon-styles.md) |
| Geography and GIS | 36 | [prompts/geography-and-gis.md](prompts/geography-and-gis.md) |
| Plot looks | 17 | [prompts/plot-looks.md](prompts/plot-looks.md) |
| Charts | 40 | [prompts/charts.md](prompts/charts.md) |
| Working prompts | 15 | [prompts/workflow.md](prompts/workflow.md) |

There are also 171 matching SVG icons in [icons/](icons/).

Each entry has a demo, a prompt that takes its content from your own data or text, and the prompt that describes the demo.

## Use it

1. Open the website and choose a figure type, a style and, if you want, an icon style.
2. Attach your data, notes or draft to your AI tool.
3. Paste the prompt. Check every label, number and arrow in the result.

Check the journal's rules before you submit a figure made by an image model. The website has a short summary.

## About the demos

All demos were drawn with code. None is the output of an image model, and the prompts have not been tested on every tool. All data, places and studies in them are invented.

## Files

- `index.html`, `data.js`, `more.js`, `style.js`, `geo.js`, `icons.js`: the website, with no build step
- `img/`: demo pictures
- `icons/`: SVG files
- `src/`: the Python and C code that drew the demos. Paths in it point to the machine where it ran, so adjust them first.
- `tools/build.js`: rebuilds `prompts/` and `icons/` from the website data. Run `node tools/build.js` in the main folder.

## Credits

135 icons are from [Tabler Icons](https://tabler.io/icons), MIT License. See `icons/TABLER-LICENSE.txt`. Sources that informed the prompts are listed at the end of the website.
