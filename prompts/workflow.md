# Working prompts

## Turn a figure you like into a reusable style prompt

```text
Look at the attached figure. Describe only its style, not its content, so that I can reuse it on other material. Give: feel in one sentence; background and palette with hex codes and what each color does; shapes and surfaces; line weights and arrowheads; typeface class, sizes and weights; spacing and alignment; three things to avoid. Do not name an artist, a brand or the paper.
```

## Restyle a figure you already have

```text
The attached figure has the right content. Redraw it in the style below. Keep every element, label, number, position and arrow direction. Afterward, list anything you moved or could not keep.

[paste a style prompt]
```

## Choose a style for a venue

```text
I am submitting to [venue]. My figure shows [content] and will print at [width]. From this list, suggest two styles: [style names]. For each, say how it fits the venue's recent figures, what it would make harder to read, and what to change for print.
```

## Turn a methods section into a figure brief

```text
Read the methods text below. List, in this order: the figure's one-sentence message; every component I name; every connection as "A → B: what passes"; the exact label for each component; anything a reader might expect that the text does not state. Do not add steps. Wait for my corrections before you draw.

[paste methods]
```

## Pick the right chart

```text
I want to show [comparison] with [n] observations of [variables and types]. Suggest two chart types. For each, say what a reader would see first, what it hides, and which one you would submit to [venue].
```

## Correct one thing only

```text
Keep the layout, colors, line weights and every other label exactly as they are. Change only this: [replace "Segmentaton" with "Segmentation"]. If you cannot change it alone, tell me.
```

## Match a figure set

```text
Use figure 1 as the style reference. Copy its palette, line weights, corner radius, arrowheads and label size. Take nothing from its content. Now draw figure 2: [content].
```

## Rebuild as editable vector

```text
Redraw this image as clean SVG. Real text elements, one group per component with a readable id, no embedded bitmaps, no traced outlines. List every place where you had to guess.
```

## Review it like a skeptical referee

```text
Compare this figure with the methods text. List any wrong, missing or extra component, arrow direction, label or number. Then list anything unreadable at [89 mm] wide. Do not comment on taste.
```

## Make it accessible

```text
Check this figure for color-vision deficiency, grayscale printing and text contrast of at least 4.5:1. Add a second cue where color alone separates groups. Then write alt text of at most 60 words that states the finding.
```

## Write the caption

```text
Write a caption for this figure. First sentence: the finding. Then: what each panel shows, n and what it counts, what intervals mean, the test used, and abbreviations. Only use facts I gave you. Mark gaps as [missing].
```

## Choose icons for my concepts

```text
Read the text I attached and list the concepts that would appear in a figure. For each, suggest one icon as a concrete object, a backup, and a reason in five words. Avoid icons that carry other meanings, such as a skull for risk. Prefer names that exist in [Tabler Icons]. Return a table: concept, icon, backup, reason.
```

## Generate a matching icon set

```text
Draw [12] icons for: [concept = object, one per line]. One set, one style: [paste an icon style prompt]. Draw all icons in a single image on a [4 by 3] grid with equal cells, so that weight, corners and detail stay the same. No text. White background.
```

## Add icons to an existing set

```text
The attached image is my current icon set. Draw these new icons: [list]. Match its grid, stroke width, corner radius, line ends, fill rule, level of detail and padding. Place one old icon beside the new ones as a check. List anything you could not match.
```

## Turn icons into clean SVG

```text
Redraw each attached icon as SVG with viewBox 0 0 24 24, stroke currentColor, stroke-width [1.7], round caps and joins, no fill. At most [6] paths each, coordinates to one decimal. Name each file after its concept.
```

## Choose the right map

```text
I attached [data file, column names and a short description]. My message is [one sentence]. Suggest three map types for it, best first. For each: what is encoded by color, size and position, the class method, the projection, and what a reader could misread. Say if a chart would work better than a map. Do not draw yet.
```

## Make a map in code

```text
Write runnable [Python with geopandas and matplotlib] code that maps [column] from [boundary file] joined to [data file] on [key]. Print the number of unmatched rows on both sides and stop if any key fails. Reproject to [EPSG code or name]. Classes at [breaks]. Missing areas in gray with a legend entry. Add a scale bar in km and the data source line. Take all shapes from my files. Never draw boundaries from memory.
```

## Restyle a map I already have

```text
The attached image and code make my current map. Change its appearance to this style: [paste a map look]. Keep the boundaries, coordinates, projection, classes, values and names exactly as they are. List every visual change you made. If the new colors make two classes hard to tell apart, say so.
```

## Check a map before I submit

```text
Review the attached map as a careful cartographer. Check: rate or raw count, class breaks, color order, contrast between neighboring classes, missing data, projection for the task, scale bar, legend units, text of at least 7 pt, clipped or overlapping names, border and place-name issues, and data credit. Return a table: issue, where, fix. Do not redraw.
```
