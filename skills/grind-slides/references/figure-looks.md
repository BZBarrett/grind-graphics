# Looks for figures inside slides

**Round badge** (`i-badge`)
- Feel: Clear nodes that stand out.
- Color: Solid mid or dark color per theme, white icon.
- Shapes: Perfect circle, line icon inside.
- Lines: White line, 2.3 units before scaling.
- Size and padding: Icon fills 60% of the circle. All circles equal.
- Avoid: Pale circles, shadows, borders.

**Color spot** (`i-blob`)
- Feel: Light and editorial.
- Color: Dark line with one pale spot of the theme color.
- Shapes: Outline icon with a soft irregular spot behind, lower right.
- Lines: 1.6-unit line, round ends.
- Size and padding: Spot about 70% of the icon, same place each time.
- Avoid: Several spots, saturated spots, outlines on the spot.

**Bold line** (`i-bold`)
- Feel: Strong and simple.
- Color: Near black or one deep color.
- Shapes: Only the shapes needed to recognize the object.
- Lines: 2.6 units on a 24-unit grid, round ends, gaps of at least 2.5 units.
- Size and padding: Live area 20 of 24 units.
- Avoid: Fine details, thin accents, fills.

**Chalk** (`i-chalk`)
- Feel: Like a teacher's board.
- Color: White, pale yellow, pale blue, coral and mint on #2A4038.
- Shapes: Single-line drawings, no fill.
- Lines: 1.7 units, slightly soft edges.
- Size and padding: Live area 20 of 24 units.
- Avoid: White backgrounds, neon, smudges over lines.

**Two-tone** (`i-duotone`)
- Feel: Friendly and organized.
- Color: One hue per theme: outline in full color, fill in a 30% tint.
- Shapes: Closed shapes take the tint, open lines stay empty.
- Lines: 1.7-unit outline in the full color.
- Size and padding: Live area 20 of 24 units.
- Avoid: Two hues in one icon, gradients, black outlines.

**Fine line** (`i-fine`)
- Feel: Light and precise.
- Color: One dark gray.
- Shapes: Open outlines with little interior detail.
- Lines: 1.1 units on a 24-unit grid, round ends.
- Size and padding: Live area 20 of 24 units. Show at 10 mm or larger.
- Avoid: Fills, double lines, tiny details.

**Gradient tile** (`i-gradient`)
- Feel: Polished, like software.
- Color: One hue per tile, lighter at the upper left, darker at the lower right. White icon.
- Shapes: Rounded square, thin light edge on top, faint shadow below.
- Lines: White bold line.
- Size and padding: Icon fills 60% of the tile.
- Avoid: Two-hue gradients, glass effects, glow.

**Hand-drawn** (`i-handdrawn`)
- Feel: Informal and warm.
- Color: Dark pen, pale fill, warm white paper.
- Shapes: Slightly uneven outlines, fill a little off register.
- Lines: About 1.6 units with small, even wobble.
- Size and padding: Live area 19 of 24 units.
- Avoid: Scribbles, different pens, messy overlaps.

**Line** (`i-line`)
- Feel: Plain and exact.
- Color: One dark color, #1E2A36, or one theme color.
- Shapes: Simple recognizable outlines, no fill, about 2-unit corner radius.
- Lines: 1.7 units on a 24-unit grid, round ends and joins, gaps of at least 2 units.
- Size and padding: Live area 20 of 24 units, optically centered, equal visual weight.
- Avoid: Fills, shadows, perspective, text, mixed stroke widths.

**Solid with cut lines** (`i-solid`)
- Feel: Compact and high in contrast.
- Color: One solid color per icon, inner lines in white.
- Shapes: Filled silhouettes with softened corners.
- Lines: White cut lines of 1 unit, all equal.
- Size and padding: Live area 21 of 24 units.
- Avoid: Outlines around the silhouette, more than three cut lines.

**Soft tile** (`i-tile`)
- Feel: Calm and tidy.
- Color: Tile in a 16% tint, icon in the full color.
- Shapes: Rounded square, corner radius a quarter of the side.
- Lines: About 1.4-unit line after scaling.
- Size and padding: Icon fills 60% of the tile.
- Avoid: Borders, shadows, dark tiles.

**Color-vision safe** (`p-cvd`)
- Feel: Readable for every kind of color vision.
- Color: Okabe-Ito colors in this order: #0072B2, #D55E00, #009E73, #CC79A7, #E69F00, #56B4E9.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Each series also has its own marker and dash pattern. Bars get direct labels or a hatch.
- Text and legend: Sans-serif, 8 to 9 pt. Names beside the data in a darker shade of the series color.
- Avoid: Red against green as the only cue, yellow text.

**Dark slide** (`p-dark`)
- Feel: High contrast for a dim room.
- Color: Background #10151F, text #F2F4F8. Highlight #FFC857, then #6EC6FF and #A7B0C0.
- Frame and grid: Thin gray-blue left and bottom axes, no grid.
- Marks: Lines 3 pt, no markers, faint bands.
- Text and legend: Sans-serif, at least 18 pt on the slide. A title that states the finding. Names at line ends.
- Avoid: Pure black, saturated red or blue text.

**One line in focus** (`p-focus`)
- Feel: One story, everything else as context.
- Color: Highlight #E4572E. All others #C4C8CE with names in #6B7280.
- Frame and grid: Left and bottom axes, no grid.
- Marks: The key series is about 60% thicker and ends in a dot with its value. Others are thin and have no markers.
- Text and legend: Sans-serif, 9 pt. The key name is bold.
- Avoid: A second highlight, a legend, graying out a result that contradicts the claim.

**Graph paper** (`p-graphpaper`)
- Feel: Hands-on, like a lab notebook.
- Color: Panel #F7FBF5, green grid #A9CFB2 and #D8EBDC. Red, blue and dark green series.
- Frame and grid: Full green frame with major and minor grid lines at round values.
- Marks: Thin lines, open markers filled white.
- Text and legend: Sans-serif, 9 pt, names beside the data.
- Avoid: Dense scatter, filled bands, dark fills.

**Hand-drawn chart** (`p-handdrawn`)
- Feel: Casual, a sketch of an idea.
- Color: Simple blue, red and green on white.
- Frame and grid: Wobbly left and bottom axes, no grid.
- Marks: Slightly wavy 2.4 pt lines with a white halo where they cross. Data positions stay correct.
- Text and legend: Comic-style hand lettering, names at line ends.
- Avoid: Use for final results, wobble so strong that values shift.

**Compact journal** (`p-journal`)
- Feel: Compact and neutral, for one journal column.
- Color: #1F4E9E, #D1603D and #6B7280, then darker or lighter steps.
- Frame and grid: Left and bottom axes only, 0.8 pt, short outward ticks, no grid.
- Marks: Lines 1 to 1.2 pt, markers 3.5 pt, uncertainty bands at 15% opacity. Bars without outlines.
- Text and legend: Arial or Helvetica, 7 to 8 pt. No title. Frameless legend in an empty corner.
- Avoid: Background color, bold text, decorative markers.

**LaTeX native** (`p-latex`)
- Feel: At home in a LaTeX article.
- Color: Blue, red and brown, each with a paler fill: #0000C8, #C80000, #7A4A1E.
- Frame and grid: Full frame, inward ticks on all sides, faint gray grid.
- Marks: Thin 0.9 pt lines with filled, outlined markers. Bars with a thin darker outline.
- Text and legend: Computer Modern, same size as the text. Axis labels in math notation. Legend in a thin box.
- Avoid: Sans-serif type, thick lines, shadows.

**Clinical journal** (`p-medical`)
- Feel: Sober and trustworthy.
- Color: Navy #00468B, rose #AD5F6B, slate #7C8B99.
- Frame and grid: Light horizontal grid, left and bottom axes.
- Marks: Lines 1.8 pt with small markers, thin bands or error bars, numbers at risk where time-to-event data are shown.
- Text and legend: Arial, 8 pt. The y-axis title sits flat above the axis. Group names beside the data. Give n and intervals.
- Avoid: Bright colors, 3D, effects without intervals.

**Conference pastel** (`p-mlconf`)
- Feel: Friendly and dense, for conference papers.
- Color: Muted #5B8DB8, #E39A6F and #8DB38B.
- Frame and grid: Thin gray frame on all sides, fine dashed light-gray grid behind the data.
- Marks: Lines 2 to 2.5 pt, a different marker per series, dashed for baselines, bands at 22% opacity.
- Text and legend: Sans-serif, 9 to 10 pt. Legend in one row above the plot.
- Avoid: Jet or rainbow maps, thin lines, legends over data.

**Single hue** (`p-mono`)
- Feel: Calm and ordered.
- Color: One hue from dark to light: #08306B, #3F86C1, #9CC3E0. The darkest marks the main or largest group.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Same line weight for all, a different marker for each, matching pale bands.
- Text and legend: Sans-serif, 9 pt. Names beside the data in a readable dark shade.
- Avoid: More than four steps, use for unordered groups.

**Newsroom** (`p-news`)
- Feel: Plain-spoken, like a newspaper graphic.
- Color: One strong red #C8102E, others #6F7C85 and #A9B2B8.
- Frame and grid: Horizontal grid lines only, a base line, no vertical axis line.
- Marks: Lines 2.5 pt, no markers.
- Text and legend: Bold headline that states the finding, gray subtitle with the unit, names at line ends, source line at the bottom.
- Avoid: A headline the data do not support, rotated text.

**Warm paper** (`p-paper`)
- Feel: Warm, for reading at length.
- Color: Cream #FBF1E3. Teal #0F5F73, brick #B3413A, olive-brown #7B6F5B. Text #33291C.
- Frame and grid: Thin tan horizontal lines and a base line only.
- Marks: Lines 2.2 pt, soft bands, no markers.
- Text and legend: Book-style serif. A plain headline that states the finding and one subtitle with the unit.
- Avoid: Pure white panels, bright color, heavy rules.

**Large type** (`p-poster`)
- Feel: Loud, brief and legible at two meters.
- Color: #D7263D, #1B4DD8 and #1A1A1A on white.
- Frame and grid: Thick 2.4 pt left and bottom axes, three ticks each, no grid.
- Marks: Lines 5 pt, no markers. Wide bars.
- Text and legend: Bold sans-serif, at least 24 pt in print. One-word names beside the data.
- Avoid: Small notes, legends, more than four series.

**Black-and-white safe** (`p-print`)
- Feel: Works in pure black and white.
- Color: Black, white and one mid gray.
- Frame and grid: Full thin black frame, no grid.
- Marks: Series differ by dash pattern and by filled or open marker. Bars differ by solid, hatched and dotted fill. Capped error bars.
- Text and legend: Sans-serif, 8 to 9 pt. Legend in a thin box.
- Avoid: Color, gray bands, more than four series.

**Minimal ink** (`p-tufte`)
- Feel: Spare and literary.
- Color: Warm black and grays, one dark red #7A1F1F.
- Frame and grid: No box, no grid. Each axis spans only the range of the data and is labeled at its ends.
- Marks: Thin 1 pt lines, tiny markers.
- Text and legend: Old-style serif, about 10 to 11 pt. Names beside the data, no legend.
- Avoid: Fills, bold type, any mark that carries no data.

**Geometric modernist** (`s-bauhaus`)
- Feel: Constructed, rhythmic and playful.
- Color: Warm off-white #F3EBDB with #D8301F, #1F4FA3, #F2B517 and #161616.
- Shapes: Only circles, semicircles, quarter circles, rectangles and straight lines. Shapes align on a visible grid.
- Lines and arrows: Thick straight lines with square ends.
- Text: Geometric sans-serif such as Jost, bold.
- Avoid: Freeform curves, outlines, shading, realistic detail.

**Blueprint** (`s-blueprint`)
- Feel: Technical and exact.
- Color: Blueprint blue #174A8C, white and pale blue lines #DCEBFF, fine grid at 16 px and stronger grid at 80 px.
- Shapes: White outlines with no fill. Diagonal hatching where something is cut through.
- Lines and arrows: Thin uniform lines, dimension lines with end ticks, small arrowheads.
- Text: Monospaced capitals in white. Dimensions only if I supply them.
- Avoid: Perspective, color coding, invented measurements.

**Chalkboard** (`s-chalk`)
- Feel: A clear explanation on a classroom board.
- Color: Dark green board #2A4038 with faint smudges. White chalk plus pale yellow, pale blue and pale coral.
- Shapes: Dry, broken chalk outlines. Fills are loose parallel strokes.
- Lines and arrows: Chalk arrows in the color of the thing they describe.
- Text: Neat hand lettering in white or a pale chalk color, large enough for the back row.
- Avoid: Neon colors, glossy effects, small text.

**Contour lines** (`s-contour`)
- Feel: Analytical, like a map of influence.
- Color: Pale paper #FBFAF5. One line color per theme, for example #2F7F4F, #D2553F, #4F79C0, #B87B0E.
- Shapes: Forms appear only as evenly spaced nested lines. The outer line is thicker than the inner ones. No fills.
- Lines and arrows: Thin arrows, 3 px, in the theme color.
- Text: Small semi-bold sans-serif with a paper-colored halo.
- Avoid: Fills, uneven spacing, numbers on the lines unless I supply them.

**Dark background** (`s-dark`)
- Feel: Focused, made for a projector.
- Color: Background #0E1422. Text #F2F5FA. Amber #FFC24B, cyan #4CC3FF, coral #FF6A55 and teal #35C29A.
- Shapes: Flat shapes in dark navy with one or two lit accents. Thin lighter borders where shapes touch.
- Lines and arrows: Light gray arrows. Key arrows in an accent.
- Text: Semi-bold sans-serif, larger than in print.
- Avoid: Glow, neon, gradients, dark blue on black.

**Two-ink duotone** (`s-duotone`)
- Feel: Graphic, warm and memorable.
- Color: Warm white paper #F8F3E7 and two inks only: #FF5A4E and #1B3FA0. Overprints make the third tone.
- Shapes: Flat areas and halftone dots at two densities. Slight misregistration and grain.
- Lines and arrows: Thick arrows, one ink each.
- Text: Extra-bold sans-serif in the darker ink.
- Avoid: A third ink, fine lines, categories beyond four.

**Bold editorial** (`s-editorial`)
- Feel: Bold and direct, readable across a room.
- Color: White, black, #D7D7D2 and three strong flat colors: #E4281B, #1553D6, #0B7A4B. Each has one meaning.
- Shapes: Large simple silhouettes. No detail that does not change the message.
- Lines and arrows: Very thick arrows, 8 to 10 px, large heads.
- Text: Extra-bold sans-serif, one to three plain words per label.
- Avoid: Gradients, thin lines, long labels, soft tints.

**Engraving** (`s-engrave`)
- Feel: Historical and scholarly, like an old atlas plate.
- Color: Cream paper #F4ECDA, dark brown ink #2A211A only.
- Shapes: Tone from parallel lines, cross-hatching and stipple. Lines follow the form. Closer lines make darker areas.
- Lines and arrows: Fine tapered lines. Thin arrows with small heads.
- Text: Italic old-style serif, spelled exactly as given.
- Avoid: Invented Latin, gray fills, modern sans-serif type, decorative frames.

**Flat vector** (`s-flat`)
- Feel: Neutral, tidy and quick to read.
- Color: White or very pale blue background. Muted fills such as #4C9F5D, #E5A019, #2476B8, #80573A and #6C7480. At most eight colors. One warm and one cool accent carry meaning.
- Shapes: Simple solid shapes, corners rounded by about 8 px. Two flat tones per object, the lighter one on the lit side. No outline.
- Lines and arrows: Solid arrows of even weight, about 5 px on a 960 px canvas, small filled heads.
- Text: Sans-serif such as Inter or Arial, semi-bold, dark gray #1E2A36, sentence case.
- Avoid: Gradients, textures, shadows, black outlines.

**Gray plus one accent** (`s-grayaccent`)
- Feel: Quiet, with one clear point.
- Color: White background. Neutral grays #6E747C, #8A8F96, #B4B9BF, #D3D6DA and #E4E5E7. One accent, #0F7FBF, only on the single element or path that carries the message.
- Shapes: Flat solid shapes. Darker gray for what is nearer or more important.
- Lines and arrows: Gray arrows. Arrows on the key path take the accent and are slightly thicker.
- Text: Sans-serif, dark gray. Labels on the key path are bold and in the accent.
- Avoid: A second accent, colored backgrounds, decorative icons.

**Thin line art** (`s-line`)
- Feel: Precise and minimal, ready for editing.
- Color: White background, black lines #1B1F24. Color only on arrows or one highlighted part, one red and one blue at most.
- Shapes: Outlined shapes with white fill. No shading. Shared edges drawn once.
- Lines and arrows: One stroke weight everywhere, 1 pt at print size. Arrows use the same weight with small heads.
- Text: Light or regular sans-serif, same black.
- Avoid: Varying line weights, fills, hatching, shadows.

**Soft pastel modules** (`s-pastel`)
- Feel: Light, organized and approachable, like a machine-learning method figure.
- Color: White background. Zone fills #FFF4E3, #EDF7EF and #EEF2FB. Objects in soft green, amber, blue and coral at medium saturation. Strong color only for the new part.
- Shapes: Related parts sit inside large rounded zones (about 20 px corners) with 2 px dashed borders. Objects are flat with rounded corners.
- Lines and arrows: Thin gray-blue arrows, 3 to 4 px. Solid for the main flow, dashed for auxiliary flow.
- Text: Sans-serif, semi-bold, #3B4552. Labels sit in small white rounded tags. Zone names at the top.
- Avoid: Pale text, heavy black outlines, more than four zones.

**Black-and-white print** (`s-print`)
- Feel: Sturdy and unambiguous after photocopying.
- Color: Black and white only.
- Shapes: Bold 2.5 px outlines. Each category has its own coarse pattern: solid black, diagonal hatch, dots, horizontal lines, white.
- Lines and arrows: Solid black arrows. Dashed or dotted for other relations.
- Text: Bold sans-serif in black with a white halo over patterns.
- Avoid: Gray fills, fine patterns, meaning that depends on color.

**Soft 3D render** (`s-render3d`)
- Feel: Friendly, tangible and polished.
- Color: White or light gray background. Matte green, amber, sky blue, coral and slate.
- Shapes: Rounded clay-like solids, one key light from the upper left, soft shadows on a plain floor, slightly raised camera.
- Lines and arrows: Arrows as thick rounded 3D rods with cone heads.
- Text: Leave clear space for labels and add them later as flat text.
- Avoid: Glossy reflections, busy backgrounds, tiny parts, text on the objects.

**Shaded textbook** (`s-shaded`)
- Feel: Clear and lifelike, like a good textbook.
- Color: Very light background. Natural colors with controlled saturation.
- Shapes: Smooth gradients, light from the upper left, small highlights, soft contact shadows. Realistic proportions, simplified detail.
- Lines and arrows: Medium arrows with a faint shadow, one color per process.
- Text: Semi-bold sans-serif, near black.
- Avoid: Photorealism, glossy plastic, drama in the lighting.

**Hand-drawn sketch** (`s-sketch`)
- Feel: Informal and thoughtful, an idea in progress.
- Color: Off-white paper #FDFBF5, dark marker #2B2B2B, four marker colors: green, amber, blue, coral.
- Shapes: Slightly wobbly closed outlines. Fills are loose diagonal strokes that show the paper.
- Lines and arrows: Uneven marker strokes, open arrowheads, as if drawn in one go.
- Text: Clear handwriting, large, dark, spelled exactly as given.
- Avoid: Perfect geometry, messy letters, more than four colors.

**Soft gradient** (`s-softgradient`)
- Feel: Fresh, modern and calm.
- Color: White background with large blurred pastel fields. Two-stop gradients in teal, amber, blue and coral.
- Shapes: Generously rounded cards and circles with wide, faint shadows. Lots of space.
- Lines and arrows: Thick rounded arrows in one blue.
- Text: Semi-bold sans-serif, dark slate #24344A.
- Avoid: Purple neon, glass reflections, slogans, crowded cards.

**Watercolor field guide** (`s-watercolor`)
- Feel: Warm and observational, like a field guide.
- Color: Warm white paper #FCF9F1. Natural transparent pigments: leaf green, ochre, sky blue, brick, umber.
- Shapes: Layered washes with soft pigment edges and slight blooms. Paper grain shows through. No outlines.
- Lines and arrows: Arrows as single brush strokes with tapered ends.
- Text: Italic serif, dark brown, printed cleanly on top.
- Avoid: Opaque color, black lines, soft edges on anything that encodes a value.

**School atlas** (`t-atlas`)
- Feel: Warm and familiar, like a classroom atlas.
- Color: Land #FBF3D9, water #A9D6EE, parks #A8D5A0, roads #E8B64C, #D9603B and #B3261E. Data in yellow to brick, accent #7B3FA0.
- Basemap: Two or three fine shore lines inside the water. Roads by class color.
- Data layers: Areas with thin olive-brown borders. Points in purple so that they differ from roads.
- Labels and legend: Humanist sans-serif in dark brown. Water names in blue italic.
- Avoid: Pure white land, neon colors, shadows.

**Blueprint** (`t-blueprint`)
- Feel: Technical and exact.
- Color: Ground #143D73, water #1B4C8C, lines #6F97C9 to white, accent #FFD84D.
- Basemap: Fine grid, thin white outlines, hatched parks, no solid fills except water.
- Data layers: Classes from dark to light blue. Flows and points in yellow.
- Labels and legend: Monospaced capitals in white.
- Avoid: Warm fills, thick lines, shadows.

**Dark basemap** (`t-dark`)
- Feel: Focused, with data that glows.
- Color: Land #1D232C, water #0E1217, streets #2C3440 to #4A5766. Data from #23405A through #3FA0A8 to #F4F1A1, accent #FFB347.
- Basemap: Streets only slightly lighter than land. Water darker than land. No edges.
- Data layers: High values light, low values dark. Points with a dark edge.
- Labels and legend: Light gray sans-serif with a dark edge around names.
- Avoid: Pure white fills, dark blues in the data, thin red lines.

**Hand-drawn map** (`t-hand`)
- Feel: Informal and open to change.
- Color: Paper #FFFDF6, ink #4A463E, water #BFDDEB, parks #CFE5B8, highway #D9793B, accent #C8385A.
- Basemap: Slightly wavy pen lines, flat fills with dark outlines, one pen width for each road class.
- Data layers: Classes in warm yellows to brick with pen borders. Points as filled dots.
- Labels and legend: Neat handwriting, larger than usual.
- Avoid: Perfect straight lines, gradients, small print type.

**High-contrast ink** (`t-ink`)
- Feel: Loud, graphic, two tones.
- Color: Black #111111 and white. One accent, #E4002B.
- Basemap: Black water and streets, white land, dotted parks.
- Data layers: Classes in grays from white to black with black borders. Flows and points in the accent.
- Labels and legend: Heavy sans-serif in black with a white edge. White names on water.
- Avoid: A second color, gradients, thin type.

**Light gray journal** (`t-light`)
- Feel: Quiet and neutral, the data comes first.
- Color: Land #F6F6F4, water #D8E1E8, parks #E7EEE3, street edges #D5D6D8. Data in blues from #EAF2F8 to #1B4B82, accent #D1482F.
- Basemap: White streets with thin gray edges, three widths. No buildings.
- Data layers: Areas with thin white borders. Points as solid dots with a white edge. Flows at 75% opacity.
- Labels and legend: Sans-serif in dark gray, sentence case, pale edge around names. Water names in blue-gray italic.
- Avoid: Colored roads, terrain shading, icons, strong outlines.

**Minimal line** (`t-minimal`)
- Feel: Bare and light.
- Color: White land, water #EEF1F3, streets #DDDDDD to #888888, accent #E63946. Data in light to dark slate.
- Basemap: Hairline streets, no fills except water, no parks.
- Data layers: Classes without outlines or with white gaps. Points small and red.
- Labels and legend: Light sans-serif in near black, few names.
- Avoid: Boxes, shadows, colored basemap features.

**Newsroom** (`t-news`)
- Feel: Clear, editorial, one message.
- Color: Land #EFEDE8, water and streets white, highway #C9C4B8, accent #BE2F2A. Data in pale peach to dark red.
- Basemap: Only the main features. Water is white, not blue.
- Data layers: One highlighted layer in red, the rest in warm gray.
- Labels and legend: Bold black sans-serif, few names, a short legend title.
- Avoid: Minor streets with color, many symbols, long legends.

**Planning pastel** (`t-planning`)
- Feel: Friendly and tidy, like a public planning board.
- Color: Ground #FFFDF8, buildings #F1DDC2, water #CDE8F2, parks #BFE3B4, highway #F6B8A4, accent #EF7F63.
- Basemap: White streets with beige edges, building blocks, small round trees in parks.
- Data layers: Classes in peach to mauve with white borders. Proposals in coral.
- Labels and legend: Rounded sans-serif in warm dark gray.
- Avoid: Black, saturated red, hatching, technical symbols.

**Grayscale print** (`t-print`)
- Feel: Sober and safe in black and white.
- Color: White land, water #E2E2E2 with a #444444 outline, streets #BDBDBD to black.
- Basemap: Dotted parks, three road grays, black highway.
- Data layers: Classes in white, dots on light gray, hatching on mid gray, dark gray and near black.
- Labels and legend: Serif in black, italic for water.
- Avoid: Color, transparency, more than five classes.

**Satellite overlay** (`t-satellite`)
- Feel: Real ground, with thin graphics on top.
- Color: Imagery darkened by about 20%. Roads #F4F1E4, highway #FFE9A8, accent #00E5FF. Data in yellow to dark red.
- Basemap: Imagery below, thin roads, no fills for water or parks.
- Data layers: Classes at 60% opacity with white borders. Points in cyan with a dark edge.
- Labels and legend: White bold sans-serif with a dark edge.
- Avoid: Green or brown data colors, thin dark lines, small gray text.

**Antique engraving** (`t-vintage`)
- Feel: Aged and scholarly.
- Color: Paper #EADCBD, land #EEE1C3, water #C9CDB4, ink #4A351E, accent #8C2F1B. Data in cream to dark brown.
- Basemap: Sepia line work, repeated shore lines, double frame, light paper grain.
- Data layers: Classes in brown tints with thin ink borders. Points in dark red.
- Labels and legend: Old-style serif, larger names for larger features.
- Avoid: White, bright blue, sans-serif type, fake dates or signatures.

**Watercolor** (`t-watercolor`)
- Feel: Soft and handmade.
- Color: Paper #FCFAF5, water #8FC3D8, parks #A9C98C, roads #D98C6A and #C96A54, ink #4B4038.
- Basemap: Wet, uneven edges, darker pigment at the borders, light paper grain.
- Data layers: Classes in cream to plum washes with clean borders. Points as crisp dots.
- Labels and legend: Old-style serif as clean type on top, never painted.
- Avoid: Hard outlines, pure black, painted letters.
