# Grind Graphics

Prompts, styles, icons and agent skills for research figures and academic slides.

**Website: [Figures](https://bzbarrett.github.io/grind-graphics/) | [Slides](https://bzbarrett.github.io/grind-graphics/#slides)**

| ![County choropleth](img/m-choro.webp) | ![Street traffic map](img/m-traffic.webp) | ![Conceptual diagram with icons](img/n-hub.webp) |
|---|---|---|

## What is here

| Group | Entries | Prompts |
|---|---|---|
| Illustration looks | 29 | [prompts/illustration-looks.md](prompts/illustration-looks.md) |
| Area maps | 17 | [prompts/area-maps.md](prompts/area-maps.md) |
| Network and flow maps | 14 | [prompts/network-and-flow-maps.md](prompts/network-and-flow-maps.md) |
| Point, surface and context maps | 23 | [prompts/point-surface-and-context-maps.md](prompts/point-surface-and-context-maps.md) |
| Map looks | 15 | [prompts/map-looks.md](prompts/map-looks.md) |
| Schematics | 20 | [prompts/schematics.md](prompts/schematics.md) |
| Conceptual diagrams | 20 | [prompts/conceptual-diagrams.md](prompts/conceptual-diagrams.md) |
| Conceptual diagrams with icons | 12 | [prompts/icon-diagrams.md](prompts/icon-diagrams.md) |
| Icon styles | 16 | [prompts/icon-styles.md](prompts/icon-styles.md) |
| Geography and GIS diagrams | 23 | [prompts/geography-and-gis.md](prompts/geography-and-gis.md) |
| Plot looks | 17 | [prompts/plot-looks.md](prompts/plot-looks.md) |
| Charts | 37 | [prompts/charts.md](prompts/charts.md) |
| Working prompts | 19 | [prompts/workflow.md](prompts/workflow.md) |

There are also 171 matching SVG icons in [icons/](icons/).

Each entry has a demo, a prompt that takes its content from your own data or text, and the prompt that describes the demo.

## Academic slides

| ![Map atlas style](img/sl-atlas-7.webp) | ![Thesis defense style](img/sl-defense-6.webp) | ![Two-ink style](img/sl-twoink-1.webp) |
|---|---|---|

24 slide styles, each shown on the same 16 slides. For every style there is:

- a short prompt that describes only the look: [prompts/slide-styles.md](prompts/slide-styles.md)
- a skill with exact values, a deck builder and checks: `skills/slides-<style>/`, with ZIPs in [downloads/](downloads/)
- an editable demo deck: `skills/slides-<style>/assets/demo.pptx`

[skills/grind-slides](skills/grind-slides/SKILL.md) has all 24 styles in one skill ([ZIP](https://github.com/BZBarrett/grind-graphics/raw/main/downloads/grind-slides.zip)). There are also prompts for [26 slide types](prompts/slide-types.md) and [15 working prompts for talks](prompts/slide-workflow.md).

To build a deck without an agent, write an outline and run:

```bash
pip install python-pptx
cd skills/slides-evidence
python3 scripts/build_deck.py assets/demo.json -o talk.pptx
python3 scripts/check_deck.py talk.pptx --minutes 12
```

## Agent skill for figures

[Download the skill (ZIP)](https://github.com/BZBarrett/grind-graphics/raw/main/downloads/grind-graphics.zip) or read it in [skills/grind-graphics](skills/grind-graphics/SKILL.md).

It gives an AI agent this library and a way of working: read the material, ask a few short questions (message, figure type, look, final size), draw, check the picture, revise.

- **Claude app:** Plugins, Add, Upload plugin, then choose the ZIP.
- **Claude Code:** unzip it into `~/.claude/skills/`, then type `/grind-graphics` or ask for a figure.
- **Other agents** that read the [Agent Skills](https://agentskills.io) format: unzip it into their skills folder.

## Use it

1. Open the website and choose a figure type, a style and, if you want, an icon style.
2. Attach your data, notes or draft to your AI tool.
3. Paste the prompt. Check every label, number and arrow in the result.

Check the journal's rules before you submit a figure made by an image model. The website has a short summary.

## About the demos

All demos were drawn with code. None is the output of an image model, and the prompts have not been tested on every tool. All values and studies in them are invented. Country, state, county and borough outlines on the maps are real, but the values mapped on them are not.

## Files

- `index.html`, `data.js`, `more.js`, `style.js`, `geo.js`, `maps.js`, `icons.js`: the website, with no build step
- `slides.js`, `talks.js`, `slides-view.js`: the Slides view
- `img/`: demo pictures. `sl-*` are the slides
- `src/slides/`: slide styles, the demo talk and the deck builder. `python3 tools/build_slides.py` rebuilds the slide skills, ZIPs, pictures and prompt files from them
- `icons/`: SVG files
- `src/`: the Python and C code that drew the demos. Paths in it point to the machine where it ran, so adjust them first.
- `skills/grind-graphics/`: the agent skill, and `downloads/` with its ZIP
- `tools/build-skill.js`: rebuilds the skill's references and the ZIP from the website data
- `tools/build.js`: rebuilds `prompts/` and `icons/` from the website data. Run `node tools/build.js` in the main folder.

## License

Prompts, demo pictures, text, code and the 36 geospatial icons are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them, also commercially, if you give credit and say what you changed. The full text is in [LICENSE](LICENSE).

Suggested credit: Grind Graphics by BZBarrett, https://github.com/BZBarrett/grind-graphics, CC BY 4.0.

The 135 Tabler icons are not covered by this. They stay under the MIT License.

## Credits

Map outlines come from the US Census Bureau and [Natural Earth](https://www.naturalearthdata.com/), through the us-atlas and world-atlas packages, and from the New York City Department of City Planning.

135 icons are from [Tabler Icons](https://tabler.io/icons), MIT License. See `icons/TABLER-LICENSE.txt`. Sources that informed the prompts are listed at the end of the website.
