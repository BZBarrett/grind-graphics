# Map looks

## Light gray journal

<img src="../img/t-light.webp" width="480" alt="Light gray journal demo">

The default for data on top of a basemap.

**Style for your own material**

- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

**Demo prompt**

> Map of a riverside city on a light gray basemap: near-white land, white streets with thin gray edges, blue-gray water, very pale green parks. Gray sans-serif names. Five sites as red dots with white edges. 1 km scale bar.

**With blanks**

> Map of [the study area] on a light gray basemap: near-white land, white streets with thin gray edges, blue-gray water, very pale green parks. Gray sans-serif names. [Five sites] as red dots with white edges. 1 km scale bar.

**Watch out:** Too pale for some printers. Test print it.

## Dark basemap

<img src="../img/t-dark.webp" width="480" alt="Dark basemap demo">

Bright data, dense flows and slides.

**Style for your own material**

- Feel: Focused, with data that glows.
- Color: Land #1D232C, water #0E1217, streets #2C3440 to #4A5766. Data from #23405A through #3FA0A8 to #F4F1A1, accent #FFB347.
- Basemap: Streets only slightly lighter than land. Water darker than land. No edges.
- Data layers: High values light, low values dark. Points with a dark edge.
- Labels and legend: Light gray sans-serif with a dark edge around names.
- Avoid: Pure white fills, dark blues in the data, thin red lines.

**Demo prompt**

> Map of a riverside city on a dark basemap: charcoal land, near-black water, streets in slightly lighter grays, light gray names. Five sites as amber dots. 1 km scale bar in light gray.

**With blanks**

> Map of [the study area] on a dark basemap: charcoal land, near-black water, streets in slightly lighter grays, light gray names. [Five sites] as amber dots. 1 km scale bar in light gray.

**Watch out:** Uses a lot of ink and hides dark data colors.

## High-contrast ink

<img src="../img/t-ink.webp" width="480" alt="High-contrast ink demo">

Bold covers, posters and one strong layer.

**Style for your own material**

- Feel: Loud, graphic, two tones.
- Color: Black #111111 and white. One accent, #E4002B.
- Basemap: Black water and streets, white land, dotted parks.
- Data layers: Classes in grays from white to black with black borders. Flows and points in the accent.
- Labels and legend: Heavy sans-serif in black with a white edge. White names on water.
- Avoid: A second color, gradients, thin type.

**Demo prompt**

> Map of a riverside city in pure black and white: black water and streets, white land, dotted parks, heavy sans-serif names with white edges. Five sites as red dots, the only color.

**With blanks**

> Map of [the study area] in pure black and white: black water and streets, white land, dotted parks, heavy sans-serif names with white edges. [Five sites] as red dots, the only color.

**Watch out:** The basemap is loud. Add one data layer at most.

## School atlas

<img src="../img/t-atlas.webp" width="480" alt="School atlas demo">

Teaching and general readers.

**Style for your own material**

- Feel: Warm and familiar, like a classroom atlas.
- Color: Land #FBF3D9, water #A9D6EE, parks #A8D5A0, roads #E8B64C, #D9603B and #B3261E. Data in yellow to brick, accent #7B3FA0.
- Basemap: Two or three fine shore lines inside the water. Roads by class color.
- Data layers: Areas with thin olive-brown borders. Points in purple so that they differ from roads.
- Labels and legend: Humanist sans-serif in dark brown. Water names in blue italic.
- Avoid: Pure white land, neon colors, shadows.

**Demo prompt**

> Map of a riverside city in school atlas style: cream land, blue water with fine shore lines, green parks, main roads in red and orange, dark brown names. Five sites as purple dots.

**With blanks**

> Map of [the study area] in school atlas style: cream land, blue water with fine shore lines, green parks, main roads in red and orange, dark brown names. [Five sites] as purple dots.

**Watch out:** Many colors are in use already. Give the data its own hue.

## Topographic sheet

<img src="../img/t-topo.webp" width="480" alt="Topographic sheet demo">

Fieldwork, hiking and terrain studies.

**Style for your own material**

- Feel: Precise and dense, like an official map sheet.
- Color: Land #FAF8F0, contours #B5763A, buildings #CFC8B8, roads #E08A3C and #C8452E, water #BFE0EE.
- Basemap: Brown contours, gray buildings, fine blue-gray grid, roads by class.
- Data layers: Data in green to brown tints under the line work. Points in red.
- Labels and legend: Clear sans-serif in black. Water names in blue italic. Contour numbers in line.
- Avoid: Heavy fills over contours, decorative type.

**Demo prompt**

> Map of a riverside city like a national topographic sheet: off-white land, brown contours, gray building blocks, orange main roads, red highway, blue water with blue italic names, fine grid.

**With blanks**

> Map of [the study area] like a national topographic sheet: off-white land, brown contours, gray building blocks, orange main roads, red highway, blue water with blue italic names, fine grid.

**Watch out:** Dense. Works at large sizes only.

## Antique engraving

<img src="../img/t-vintage.webp" width="480" alt="Antique engraving demo">

Historical topics, covers and books.

**Style for your own material**

- Feel: Aged and scholarly.
- Color: Paper #EADCBD, land #EEE1C3, water #C9CDB4, ink #4A351E, accent #8C2F1B. Data in cream to dark brown.
- Basemap: Sepia line work, repeated shore lines, double frame, light paper grain.
- Data layers: Classes in brown tints with thin ink borders. Points in dark red.
- Labels and legend: Old-style serif, larger names for larger features.
- Avoid: White, bright blue, sans-serif type, fake dates or signatures.

**Demo prompt**

> Map of a riverside city as an antique engraving: aged paper, sepia lines, sage water with repeated shore lines, old-style serif names, double frame line. Five sites as dark red dots.

**With blanks**

> Map of [the study area] as an antique engraving: aged paper, sepia lines, sage water with repeated shore lines, old-style serif names, double frame line. [Five sites] as dark red dots.

**Watch out:** Do not let it pass as a real historical source. Say it is modern.

## Blueprint

<img src="../img/t-blueprint.webp" width="480" alt="Blueprint demo">

Infrastructure, planning and methods.

**Style for your own material**

- Feel: Technical and exact.
- Color: Ground #143D73, water #1B4C8C, lines #6F97C9 to white, accent #FFD84D.
- Basemap: Fine grid, thin white outlines, hatched parks, no solid fills except water.
- Data layers: Classes from dark to light blue. Flows and points in yellow.
- Labels and legend: Monospaced capitals in white.
- Avoid: Warm fills, thick lines, shadows.

**Demo prompt**

> Map of a riverside city as a blueprint: deep blue ground, white and pale blue lines, hatched parks, fine grid, monospaced capitals. Five sites in yellow.

**With blanks**

> Map of [the study area] as a blueprint: deep blue ground, white and pale blue lines, hatched parks, fine grid, monospaced capitals. [Five sites] in yellow.

**Watch out:** Thin white lines can break up in print.

## Newsroom

<img src="../img/t-news.webp" width="480" alt="Newsroom demo">

Policy briefs, press and clear single messages.

**Style for your own material**

- Feel: Clear, editorial, one message.
- Color: Land #EFEDE8, water and streets white, highway #C9C4B8, accent #BE2F2A. Data in pale peach to dark red.
- Basemap: Only the main features. Water is white, not blue.
- Data layers: One highlighted layer in red, the rest in warm gray.
- Labels and legend: Bold black sans-serif, few names, a short legend title.
- Avoid: Minor streets with color, many symbols, long legends.

**Demo prompt**

> Map of a riverside city in newsroom style: warm light gray land, white water and streets, almost no detail, few bold black names. Five sites in one strong red.

**With blanks**

> Map of [the study area] in newsroom style: warm light gray land, white water and streets, almost no detail, few bold black names. [Five sites] in one strong red.

**Watch out:** Leaves out context on purpose. Name the landmarks readers need.

## Watercolor

<img src="../img/t-watercolor.webp" width="480" alt="Watercolor demo">

Graphical abstracts and community work.

**Style for your own material**

- Feel: Soft and handmade.
- Color: Paper #FCFAF5, water #8FC3D8, parks #A9C98C, roads #D98C6A and #C96A54, ink #4B4038.
- Basemap: Wet, uneven edges, darker pigment at the borders, light paper grain.
- Data layers: Classes in cream to plum washes with clean borders. Points as crisp dots.
- Labels and legend: Old-style serif as clean type on top, never painted.
- Avoid: Hard outlines, pure black, painted letters.

**Demo prompt**

> Map of a riverside city as a watercolor: soft wet edges, slight pigment pooling, blue water, sap green parks, terracotta roads on cream paper, old-style serif names added as clean type.

**With blanks**

> Map of [the study area] as a watercolor: soft wet edges, slight pigment pooling, blue water, sap green parks, terracotta roads on cream paper, old-style serif names added as clean type.

**Watch out:** Edges shift. Never use it where position matters.

## Satellite overlay

<img src="../img/t-satellite.webp" width="480" alt="Satellite overlay demo">

Remote sensing and site context.

**Style for your own material**

- Feel: Real ground, with thin graphics on top.
- Color: Imagery darkened by about 20%. Roads #F4F1E4, highway #FFE9A8, accent #00E5FF. Data in yellow to dark red.
- Basemap: Imagery below, thin roads, no fills for water or parks.
- Data layers: Classes at 60% opacity with white borders. Points in cyan with a dark edge.
- Labels and legend: White bold sans-serif with a dark edge.
- Avoid: Green or brown data colors, thin dark lines, small gray text.

**Demo prompt**

> Map of a riverside city on satellite imagery darkened by 20%, thin cream roads, white bold names with a dark edge, sites as cyan dots with dark edges, white scale bar.

**With blanks**

> Map of [the study area] on [satellite imagery] darkened by 20%, thin cream roads, white bold names with a dark edge, [sites] as cyan dots with dark edges, white scale bar.

**Watch out:** Imagery has a license and a date. Credit both.

## Minimal line

<img src="../img/t-minimal.webp" width="480" alt="Minimal line demo">

Small panels and maps beside text.

**Style for your own material**

- Feel: Bare and light.
- Color: White land, water #EEF1F3, streets #DDDDDD to #888888, accent #E63946. Data in light to dark slate.
- Basemap: Hairline streets, no fills except water, no parks.
- Data layers: Classes without outlines or with white gaps. Points small and red.
- Labels and legend: Light sans-serif in near black, few names.
- Avoid: Boxes, shadows, colored basemap features.

**Demo prompt**

> Map of a riverside city with hairline gray streets on white, pale gray water, no parks and no fills, thin sans-serif names. Five sites as red dots.

**With blanks**

> Map of [the study area] with hairline gray streets on white, pale gray water, no parks and no fills, thin sans-serif names. [Five sites] as red dots.

**Watch out:** Hairlines vanish below 0.25 pt in print.

## Night glow

<img src="../img/t-neon.webp" width="480" alt="Night glow demo">

Mobility, energy and talk openers.

**Style for your own material**

- Feel: Night, energy, movement.
- Color: Ground #0B0A18, streets #2A2160, #5B3FC4 and #FF4FA3, highway #FFD166, accent #37F0E0.
- Basemap: Main streets with a soft glow, local streets dim, water almost black.
- Data layers: Classes from deep violet through pink to yellow. Flows and points in cyan.
- Labels and legend: Thin sans-serif capitals in pale lilac.
- Avoid: White land, serif type, more than two glowing hues for data.

**Demo prompt**

> Map of a riverside city at night: near-black ground, local streets in dim violet, main streets in glowing pink, highway in glowing yellow, thin capitals, sites in cyan.

**With blanks**

> Map of [the study area] at night: near-black ground, local streets in dim violet, main streets in glowing pink, highway in glowing yellow, thin capitals, [sites] in cyan.

**Watch out:** Glow widens lines. Do not use width for data at the same time.

## Planning pastel

<img src="../img/t-planning.webp" width="480" alt="Planning pastel demo">

Urban design and public meetings.

**Style for your own material**

- Feel: Friendly and tidy, like a public planning board.
- Color: Ground #FFFDF8, buildings #F1DDC2, water #CDE8F2, parks #BFE3B4, highway #F6B8A4, accent #EF7F63.
- Basemap: White streets with beige edges, building blocks, small round trees in parks.
- Data layers: Classes in peach to mauve with white borders. Proposals in coral.
- Labels and legend: Rounded sans-serif in warm dark gray.
- Avoid: Black, saturated red, hatching, technical symbols.

**Demo prompt**

> Map of a riverside city in planning board pastels: warm white ground, peach buildings, white streets with beige edges, mint parks with small round trees, pale blue water, rounded sans-serif names. Sites in coral.

**With blanks**

> Map of [the study area] in planning board pastels: warm white ground, peach buildings, white streets with beige edges, mint parks with small round trees, pale blue water, rounded sans-serif names. [Sites] in coral.

**Watch out:** Friendly tone can hide conflict. State what is proposed and what exists.

## Hand-drawn map

<img src="../img/t-hand.webp" width="480" alt="Hand-drawn map demo">

Workshops, field notes and early ideas.

**Style for your own material**

- Feel: Informal and open to change.
- Color: Paper #FFFDF6, ink #4A463E, water #BFDDEB, parks #CFE5B8, highway #D9793B, accent #C8385A.
- Basemap: Slightly wavy pen lines, flat fills with dark outlines, one pen width for each road class.
- Data layers: Classes in warm yellows to brick with pen borders. Points as filled dots.
- Labels and legend: Neat handwriting, larger than usual.
- Avoid: Perfect straight lines, gradients, small print type.

**Demo prompt**

> Hand-drawn map of a riverside city: slightly wavy dark pen lines, flat pale blue water and green parks, orange highway, handwritten names, off-white paper. Sites as crimson dots.

**With blanks**

> Hand-drawn map of [the study area]: slightly wavy dark pen lines, flat pale blue water and green parks, orange highway, handwritten names, off-white paper. [Sites] as crimson dots.

**Watch out:** Say that it is not to scale if you redraw it by hand.

## Grayscale print

<img src="../img/t-print.webp" width="480" alt="Grayscale print demo">

Print without color, and accessible copies.

**Style for your own material**

- Feel: Sober and safe in black and white.
- Color: White land, water #E2E2E2 with a #444444 outline, streets #BDBDBD to black.
- Basemap: Dotted parks, three road grays, black highway.
- Data layers: Classes in white, dots on light gray, hatching on mid gray, dark gray and near black.
- Labels and legend: Serif in black, italic for water.
- Avoid: Color, transparency, more than five classes.

**Demo prompt**

> Map of a riverside city in black, white and gray: light gray water with a thin outline, dotted parks, three road grays, black highway, serif names. Sites as black dots with white edges. Data classes use gray plus dots and hatching.

**With blanks**

> Map of [the study area] in black, white and gray: light gray water with a thin outline, dotted parks, three road grays, black highway, serif names. [Sites] as black dots with white edges. Data classes use gray plus dots and hatching.

**Watch out:** Four grays is the practical limit. Add patterns beyond that.
