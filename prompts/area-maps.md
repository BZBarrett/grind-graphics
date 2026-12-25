# Area maps

## Choropleth map

<img src="../img/m-choro.webp" width="480" alt="Choropleth map demo">

Rates, shares or averages by area.

**Structure for your own material**

- Find: area boundaries, one rate, share or average for each area, the join key and the coordinate system.
- Arrange: Five classes with round breaks on one light-to-dark ramp, thin borders, an equal-area projection and a stepped color bar with units. Missing areas in gray.

**Demo prompt**

> Choropleth of the rate per 1,000 people by US county. 5 classes on one light-to-dark yellow to dark red ramp with round breaks at 15, 30, 45 and 60. Hairline white county borders, thin dark state borders on top. Albers equal-area projection, Alaska and Hawaii as insets. Stepped color bar with the breaks labeled below the map.

**With blanks**

> Choropleth of [rate] by [area unit]. [5] classes on one light-to-dark [yellow to dark red] ramp with round breaks at [15, 30, 45 and 60]. Hairline white [county] borders, thin dark [state] borders on top. Albers equal-area projection, Alaska and Hawaii as insets. Stepped color bar with the breaks labeled below the map.

**Watch out:** Map rates, not raw counts. Say how you classed the data and which year the boundaries are from.

## Change map

<img src="../img/m-diverge.webp" width="480" alt="Change map demo">

Increase and decrease, or above and below a reference.

**Structure for your own material**

- Find: area boundaries and a signed change, or a value and its reference.
- Arrange: A two-sided ramp centered on zero or on the reference, a neutral middle class, equal class widths on both sides, signed labels.

**Demo prompt**

> Map of change in tree cover in percent by US state. Diverging ramp from brown through near-white to teal, centered on zero, with a neutral middle class from -2 to +2. Print the signed value inside areas that are large enough. Thin gray borders, stepped color bar with signed labels.

**With blanks**

> Map of [change in tree cover in percent] by [US state]. Diverging ramp from [brown] through near-white to [teal], centered on zero, with a neutral middle class from [-2 to +2]. Print the signed value inside areas that are large enough. Thin gray borders, stepped color bar with signed labels.

**Watch out:** Keep the two sides symmetric. An off-center midpoint makes a small change look large.

## Bivariate map

<img src="../img/c-bivar.webp" width="480" alt="Bivariate map demo">

Two variables and where they coincide.

**Structure for your own material**

- Find: area boundaries and two variables for each area.
- Arrange: Tertiles of both in a 3 by 3 palette with a square legend and labeled directions.

**Demo prompt**

> Bivariate choropleth of surface heat and income by census tract. Tertiles of each, 3 by 3 palette mixing pink and teal, white borders. Square legend with arrows for the increasing direction of each variable.

**With blanks**

> Bivariate choropleth of [variable A] and [variable B] by [area unit]. Tertiles of each, 3 by 3 palette mixing [pink and teal], white borders. Square legend with arrows for the increasing direction of each variable.

**Watch out:** Readers need help. Name two or three key areas in the text.

## Typology map

<img src="../img/m-types.webp" width="480" alt="Typology map demo">

Clusters, land types or dominant categories.

**Structure for your own material**

- Find: area boundaries and one category for each area, with a short definition of each category.
- Arrange: One muted color for each type, thin white borders, a legend with name, count and a short description.

**Demo prompt**

> Map of 5 neighborhood types for districts in New York City. One distinct muted color per type, thin white borders, darker outline for boroughs. Legend on the left with a bold name, the count in brackets and a two- or three-word description for each type. 10 km scale bar.

**With blanks**

> Map of [5 neighborhood types] for [districts in New York City]. One distinct muted color per type, thin white borders, darker outline for [boroughs]. Legend on the left with a bold name, the count in brackets and a two- or three-word description for each type. 10 km scale bar.

**Watch out:** Use at most seven colors. Name types by what defines them, not by a judgment.

## Maps by group

<img src="../img/m-multiples.webp" width="480" alt="Maps by group demo">

One place compared across groups, hours or scenarios.

**Structure for your own material**

- Find: area boundaries and one variable for each group, hour or scenario.
- Arrange: Small maps of the same extent in a grid, one set of classes, one shared color bar, a short label on each.

**Demo prompt**

> Six small choropleths of visits per 100 people in New York City: children, adults, older adults, morning, midday, evening. Two rows of three, same extent, same 5 classes, one shared color bar below. Bold short label at the upper left of each. No borders between districts, thin borough outline.

**With blanks**

> Six small choropleths of [visits per 100 people] in [New York City]: [children, adults, older adults, morning, midday, evening]. Two rows of three, same extent, same 5 classes, one shared color bar below. Bold short label at the upper left of each. No borders between districts, thin [borough] outline.

**Watch out:** Never let each panel have its own color scale.

## World map

<img src="../img/m-world.webp" width="480" alt="World map demo">

Global comparisons by country.

**Structure for your own material**

- Find: country codes and one value for each country.
- Arrange: An equal-area world projection, five classes, gray for no data, light graticule, one-row legend.

**Demo prompt**

> World choropleth of index score by country in the Equal Earth projection, without Antarctica. 5 yellow to dark green classes, countries without data in gray, thin white borders, pale blue ocean with a light graticule. One-row legend below.

**With blanks**

> World choropleth of [index score] by country in the [Equal Earth] projection, without Antarctica. 5 [yellow to dark green] classes, countries without data in gray, thin white borders, pale blue ocean with a light graticule. One-row legend below.

**Watch out:** Use an equal-area projection. Check your journal's policy on borders and place names.

## Class break comparison

<img src="../img/m-classes.webp" width="480" alt="Class break comparison demo">

Showing that the message does not depend on the class method.

**Structure for your own material**

- Find: area boundaries and one variable.
- Arrange: The same map under four class methods in a row, the same colors, and a histogram with the breaks under each.

**Demo prompt**

> Four small choropleths of the same variable for California counties, side by side. Class breaks: equal steps, quantiles, natural breaks, standard deviation. Same 5-color ramp. Under each map, a histogram colored by class with red lines at the breaks.

**With blanks**

> Four small choropleths of the same [variable] for [California counties], side by side. Class breaks: [equal steps, quantiles, natural breaks, standard deviation]. Same 5-color ramp. Under each map, a histogram colored by class with red lines at the breaks.

**Watch out:** Pick the final method for a reason and state it. Do not pick the most dramatic map.

## Map with uncertainty

<img src="../img/m-uncertain.webp" width="480" alt="Map with uncertainty demo">

Survey estimates and model output.

**Structure for your own material**

- Find: area boundaries, an estimate and its standard error, interval or coefficient of variation.
- Arrange: The estimate as color, thin hatching where uncertainty passes a stated limit, and a legend for both.

**Demo prompt**

> Choropleth of rate per 1,000 by county in New York State in 5 blue classes. Overlay thin diagonal hatching where the coefficient of variation is above 22%. Legend with the classes and one hatched key that states the threshold and the count.

**With blanks**

> Choropleth of [rate per 1,000] by [county in New York State] in 5 blue classes. Overlay thin diagonal hatching where [the coefficient of variation is above 22%]. Legend with the classes and one hatched key that states the threshold and the count.

**Watch out:** Hatching marks low reliability, not a high or low value. Say so in the caption.

## Case area map

<img src="../img/m-highlight.webp" width="480" alt="Case area map demo">

Introducing the places that a study compares.

**Structure for your own material**

- Find: area boundaries, the names of the case areas and a reason for each.
- Arrange: All areas in pale gray, case areas in distinct colors, leader lines to a label column with name and reason.

**Demo prompt**

> Map of California counties in pale gray with 5 case counties filled in five distinct colors. A thin leader line from each to a label column on the right: bold name in the same color and a short gray note on why it was chosen. No other labels.

**With blanks**

> Map of [California counties] in pale gray with [5 case counties] filled in five distinct colors. A thin leader line from each to a label column on the right: bold name in the same color and a short gray note on [why it was chosen]. No other labels.

**Watch out:** Leaders must not cross. Order the labels from north to south.

## Dasymetric map

<img src="../img/m-dasymetric.webp" width="480" alt="Dasymetric map demo">

Densities where large parts of an area are empty.

**Structure for your own material**

- Find: totals by area, and a finer layer that shows where people or activity can be.
- Arrange: Two maps with the same classes: the plain area average, and the total spread over the usable cells only.

**Demo prompt**

> Two maps of population density for New York City. Left: one average for each borough. Right: the same totals spread only over lived-in grid cells, empty cells in light gray. Same color classes, one legend, short bold titles.

**With blanks**

> Two maps of [population density] for [New York City]. Left: one average for each [borough]. Right: the same totals spread only over [lived-in grid cells], empty cells in light gray. Same color classes, one legend, short bold titles.

**Watch out:** State the layer that defined the lived-in cells and check that totals still match.

## Counts and rates in hexagons

<img src="../img/g-hexrate.webp" width="480" alt="Counts and rates in hexagons demo">

Showing why the denominator matters.

**Structure for your own material**

- Find: event and exposure points or counts.
- Arrange: Two maps on one hexagon grid, count and rate, with a minimum count for the rate.

**Demo prompt**

> Two hexagon maps on the same grid. Left: count of crashes. Right: crashes per 100 trips. Hide cells with fewer than 8 trips. A plain title over each.

**With blanks**

> Two hexagon maps on the same grid. Left: count of [events]. Right: [rate]. Hide cells with fewer than [8] trips. A plain title over each.

**Watch out:** Say how small cells were handled.

## Cartogram pair

<img src="../img/g-cartogram.webp" width="480" alt="Cartogram pair demo">

Elections, health and other results about people.

**Structure for your own material**

- Find: boundaries, a size variable and a value to color.
- Arrange: The ordinary map and the cartogram side by side with the same colors.

**Demo prompt**

> Two panels, same colors. Left: ordinary map of support for the plan. Right: Dorling cartogram with circles sized by population and kept near their true place.

**With blanks**

> Two panels, same colors. Left: ordinary map of [variable]. Right: Dorling cartogram with circles sized by [population] and kept near their true place.

**Watch out:** Readers need the ordinary map beside it.

## Tile grid map

<img src="../img/m-tilegrid.webp" width="480" alt="Tile grid map demo">

Every region needs equal visual weight.

**Structure for your own material**

- Find: one value for each region and a published tile layout for these regions.
- Arrange: Equal squares near real positions, short codes in the middle, five classes, a stepped color bar.

**Demo prompt**

> Tile grid map of US states: one equal square for each, placed near its real position, two-letter code in the middle. Fill in 5 blue classes of share in percent. White gaps, white text on dark tiles, stepped color bar below.

**With blanks**

> Tile grid map of [US states]: one equal square for each, placed near its real position, two-letter code in the middle. Fill in 5 [blue] classes of [share in percent]. White gaps, white text on dark tiles, stepped color bar below.

**Watch out:** Positions are approximate. Do not use it for questions about distance or borders.

## 3D prism map

<img src="../img/m-prism.webp" width="480" alt="3D prism map demo">

Strong peaks in a talk or a graphical abstract.

**Structure for your own material**

- Find: area boundaries and one non-negative density.
- Arrange: An oblique view with height and color for the same value, darker side walls, a small color bar, a view angle that hides the least.

**Demo prompt**

> Oblique 3D map of New York City districts. Extrude each district by jobs per hectare and color it by the same value from cream to dark red. Side walls one shade darker, thin white top edges, no ground texture. Small horizontal color bar at the upper left.

**With blanks**

> Oblique 3D map of [New York City districts]. Extrude each district by [jobs per hectare] and color it by the same value from [cream to dark red]. Side walls one shade darker, thin white top edges, no ground texture. Small horizontal color bar at the upper left.

**Watch out:** Tall areas hide what is behind them. Add a flat map if exact reading matters.

## Map time slices

<img src="../img/g-timeslices.webp" width="480" alt="Map time slices demo">

Patterns that move through the day or year.

**Structure for your own material**

- Find: areas or a grid with values at several times.
- Arrange: Maps in time order on one color scale, with the time above each.

**Demo prompt**

> Small-multiple maps of visitors per hectare at 06:00, 09:00, 12:00, 15:00, 18:00 and 21:00. One shared color scale, time above each map, thin borders.

**With blanks**

> Small-multiple maps of [visitors per hectare] at [six times]. One shared color scale, time above each map, thin borders.

**Watch out:** Use one scale for all, or the change is lost.

## Local clusters (LISA)

<img src="../img/g-lisa.webp" width="480" alt="Local clusters (LISA) demo">

Hot spots, cold spots and spatial outliers.

**Structure for your own material**

- Find: area boundaries, one variable, the neighbor rule and the permutation count.
- Arrange: Cluster map and Moran scatter plot in the same four colors, with gray for not significant.

**Demo prompt**

> Left: map of local Moran clusters for the variable: high near high, low near low, outliers, not significant in gray. Right: Moran scatter plot with the global value. Use 499 permutations and p below 0.05.

**With blanks**

> Left: map of local Moran clusters for [variable]: high near high, low near low, outliers, not significant in gray. Right: Moran scatter plot with the global value. Use [499] permutations and p below [0.05].

**Watch out:** Correct for many tests or say that you did not.

## Local coefficient maps

<img src="../img/g-gwrmap.webp" width="480" alt="Local coefficient maps demo">

Where a relation is strong, weak or reversed.

**Structure for your own material**

- Find: local coefficients, their standard errors or p-values, and boundaries.
- Arrange: One map per predictor on a shared diverging scale, hatching where not significant.

**Demo prompt**

> Small-multiple maps of local coefficients for tree canopy and building height. One shared diverging scale centered on zero. Hatch areas that are not significant.

**With blanks**

> Small-multiple maps of local coefficients for [predictors]. One shared diverging scale centered on zero. Hatch areas that are not significant.

**Watch out:** Local estimates overlap. Neighbors are not independent.
