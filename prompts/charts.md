# Charts

## Bars with raw points

<img src="../img/c-bars.webp" width="480" alt="Bars with raw points demo">

Comparing a few groups when the mean is the message.

**Structure for your own material**

- Find: one numeric outcome, one or two grouping columns, and the unit of replication.
- Arrange: Grouped bars from zero, raw points on top, and an interval that you name. Gray for the reference group.

**Demo prompt**

> Grouped bar chart of daily active minutes for control and treated in 3 cities. Bars start at zero. Overlay all 9 raw values as small dots beside a 95% confidence interval. Gray for control, blue for treated.

**With blanks**

> Grouped bar chart of [measure] for [conditions] in [groups]. Bars start at zero. Overlay all [9] raw values as small dots beside a [95% confidence interval]. Gray for [control], blue for [treated].

**Watch out:** Say what the error bars are, every time.

## Raincloud

<img src="../img/c-raincloud.webp" width="480" alt="Raincloud demo">

Showing the full shape of small to medium samples.

**Structure for your own material**

- Find: one numeric outcome and one grouping column with at least 20 values per group.
- Arrange: Half density, median with quartiles, and raw points for each group on a shared axis.

**Demo prompt**

> Horizontal raincloud plot of response score for baseline, low dose and high dose. For each group stack a half density, an interquartile bar with a median dot, and jittered raw points. Shared x-axis, group names on the left.

**With blanks**

> Horizontal raincloud plot of [score] for [groups]. For each group stack a half density, an interquartile bar with a median dot, and jittered raw points. Shared x-axis, group names on the left.

**Watch out:** Report the density bandwidth if a bump matters.

## Ridgeline

<img src="../img/c-ridge.webp" width="480" alt="Ridgeline demo">

Many overlapping distributions in a natural order.

**Structure for your own material**

- Find: one numeric variable and an ordered group with many levels.
- Arrange: One density per group, same bandwidth, in natural order, colored by the group mean.

**Demo prompt**

> Ridgeline plot of daily mean temperature by month. Same bandwidth and height scale for every row, slight overlap, white edges, fill colored by the group mean on a sequential map.

**With blanks**

> Ridgeline plot of [variable] by [ordered group]. Same bandwidth and height scale for every row, slight overlap, white edges, fill colored by [the group mean] on a sequential map.

**Watch out:** The y-axis is relative. Do not read heights across rows as counts.

## Annotated matrix

<img src="../img/c-heatmap.webp" width="480" alt="Annotated matrix demo">

Correlations, confusion matrices and small tables.

**Structure for your own material**

- Find: a matrix, or two categories and one value.
- Arrange: Square cells with printed values, a diverging map if there is a meaningful center, rows ordered by meaning.

**Demo prompt**

> Lower-triangle heatmap of Pearson correlations among 6 variables. Diverging map centered on 0 with limits -1 to 1. Print each value to two decimals in black or white for contrast. Square cells, no cell borders.

**With blanks**

> Lower-triangle heatmap of [statistic] among [6 variables]. Diverging map centered on [0] with limits [-1 to 1]. Print each value to two decimals in black or white for contrast. Square cells, no cell borders.

**Watch out:** Center the map on the meaningful zero, not the data midpoint.

## Scatter with margins

<img src="../img/c-scatter.webp" width="480" alt="Scatter with margins demo">

A relationship between two measured variables.

**Structure for your own material**

- Find: two numeric variables, and a group if there is one.
- Arrange: Points with a fitted line and its 95% band, marginal histograms, and the slope with units and n.

**Demo prompt**

> Scatter plot of surface temperature against tree canopy percent with a linear fit and its 95% confidence band. Add marginal histograms on the top and right. Print the slope with units and n = 120 in an empty corner. Semi-transparent points.

**With blanks**

> Scatter plot of [y] against [x] with a [linear] fit and its 95% confidence band. Add marginal histograms on the top and right. Print the slope with units and n = [120] in an empty corner. Semi-transparent points.

**Watch out:** A fitted line is not a cause. Watch the caption verb.

## Predicted vs. observed

<img src="../img/c-parity.webp" width="480" alt="Predicted vs. observed demo">

Judging regression models on many points.

**Structure for your own material**

- Find: observed and predicted values from the held-out set only.
- Arrange: Hexagonal bins, equal axes, a dashed 1:1 line, and R² and RMSE computed from the plotted points.

**Demo prompt**

> Parity plot of predicted against observed PM2.5 for 2,500 test samples. Hexagonal bins on a log color scale, dashed 1:1 line, equal axes and equal limits. Print R² and RMSE computed on the held-out set.

**With blanks**

> Parity plot of predicted against observed [quantity] for [2,500] test samples. Hexagonal bins on a log color scale, dashed 1:1 line, equal axes and equal limits. Print R² and RMSE computed on [the held-out set].

**Watch out:** State how the test set was split, above all for spatial data.

## Coefficient plot

<img src="../img/c-forest.webp" width="480" alt="Coefficient plot demo">

Regression results and meta-analyses.

**Structure for your own material**

- Find: one estimate per row with its interval or standard error.
- Arrange: Points with horizontal intervals and a line at no effect. Group and order rows by theory.

**Demo prompt**

> Coefficient plot of standardized effects for 6 predictors with 95% confidence intervals. Horizontal intervals, zero line, filled squares where the interval excludes zero and open squares where it does not. Order rows by theory.

**With blanks**

> Coefficient plot of [estimates] for [6 predictors] with 95% confidence intervals. Horizontal intervals, zero line, filled squares where the interval excludes zero and open squares where it does not. Order rows by [theory or size].

**Watch out:** Use a log axis for odds or hazard ratios, with the line at 1.

## Event study

<img src="../img/c-event.webp" width="480" alt="Event study demo">

Policy effects before and after a start date.

**Structure for your own material**

- Find: time relative to the event, the estimate, its standard error, and the reference period.
- Arrange: Points with 95% intervals, an open marker at the reference, light shading after the event.

**Demo prompt**

> Event-study plot of change in visits, percent from -5 to 6 months around policy start. Points with 95% intervals, zero line, open marker at the omitted period -1, light shading after the event. Mark the pre-period clearly.

**With blanks**

> Event-study plot of [effect] from [-5 to 6 months] around [event]. Points with 95% intervals, zero line, open marker at the omitted period [-1], light shading after the event. Mark the pre-period clearly.

**Watch out:** Flat pre-trends support the design but do not prove it.

## ROC and precision-recall

<img src="../img/c-roc.webp" width="480" alt="ROC and precision-recall demo">

Binary classifiers, above all with rare positives.

**Structure for your own material**

- Find: true labels and predicted scores for each model on the same test set.
- Arrange: ROC and precision-recall side by side, chance lines, areas in the legend.

**Demo prompt**

> Two panels for our model and the prior method: ROC on the left, precision-recall on the right. Chance line in each, set to 20% prevalence in the second. AUROC in the legend. Same color and dash per model in both panels.

**With blanks**

> Two panels for [models]: ROC on the left, precision-recall on the right. Chance line in each, set to [20%] prevalence in the second. AUROC in the legend. Same color and dash per model in both panels.

**Watch out:** With rare positives, ROC alone flatters the model.

## Survival curves

<img src="../img/c-km.webp" width="480" alt="Survival curves demo">

Time-to-event outcomes.

**Structure for your own material**

- Find: follow-up time, an event flag, and the group.
- Arrange: Step curves with bands, censor ticks, and a numbers-at-risk table under the axis.

**Demo prompt**

> Kaplan-Meier curves for treatment and control over 24 months. Step lines, 95% bands, tick marks for censoring, y-axis from 0 to 1, and a numbers-at-risk table aligned under the x-axis ticks.

**With blanks**

> Kaplan-Meier curves for [groups] over [24 months]. Step lines, 95% bands, tick marks for censoring, y-axis from 0 to 1, and a numbers-at-risk table aligned under the x-axis ticks.

**Watch out:** Do not leave out the at-risk table.

## Volcano plot

<img src="../img/c-volcano.webp" width="480" alt="Volcano plot demo">

Thousands of tests with effect sizes.

**Structure for your own material**

- Find: effect size, p-value and adjusted p-value for each feature.
- Arrange: Effect on x, minus log10 p on y, threshold lines, counts in the legend, and names for the top few.

**Demo prompt**

> Volcano plot of 3,000 genes: log2 fold change against minus log10 p. Highlight features with absolute log2 change above 1 and FDR below 0.05. Upward triangles for higher, downward for lower, gray for the rest. Counts in the legend.

**With blanks**

> Volcano plot of [features]: log2 fold change against minus log10 p. Highlight features with [absolute log2 change above 1 and FDR below 0.05]. Upward triangles for higher, downward for lower, gray for the rest. Counts in the legend.

**Watch out:** Say whether the threshold uses p or adjusted p.

## Embedding map

<img src="../img/c-embed.webp" width="480" alt="Embedding map demo">

Clusters from UMAP, t-SNE or PCA.

**Structure for your own material**

- Find: two embedding coordinates and one label.
- Arrange: Small translucent points, no axis ticks, cluster names on leader lines. Give the method and its settings.

**Demo prompt**

> UMAP scatter of 1,300 places colored by 5 land-use types. No axis ticks, small arrow pair for the two axes in the corner, cluster names on leader lines in empty space in place of a legend. Small translucent points.

**With blanks**

> UMAP scatter of [items] colored by [label]. No axis ticks, small arrow pair for the two axes in the corner, cluster names on leader lines in empty space in place of a legend. Small translucent points.

**Watch out:** Distances between clusters mean little. Give the settings.

## SHAP beeswarm

<img src="../img/c-shap.webp" width="480" alt="SHAP beeswarm demo">

Which features move a model's predictions, and in which direction.

**Structure for your own material**

- Find: a matrix of SHAP values and the matching feature values.
- Arrange: One row per feature sorted by mean absolute SHAP, points colored by feature value, a line at zero.

**Demo prompt**

> SHAP beeswarm for the top 5 features of a model of place visits. One dot per sample, x is the SHAP value, color is the feature value from low blue to high red. Sort rows by mean absolute SHAP. Zero line in gray.

**With blanks**

> SHAP beeswarm for the top [5] features of [model]. One dot per sample, x is the SHAP value, color is the feature value from low blue to high red. Sort rows by mean absolute SHAP. Zero line in gray.

**Watch out:** SHAP explains the model, not the world.

## Partial dependence with ICE

<img src="../img/c-pdp.webp" width="480" alt="Partial dependence with ICE demo">

The shape of one feature's effect, and how much it varies.

**Structure for your own material**

- Find: the fitted model, one feature, and a sample of rows.
- Arrange: Thin individual lines, a thick average, and a rug of observed values. Shade ranges with few data.

**Demo prompt**

> Partial dependence of predicted visits on daily maximum temperature. Draw 50 individual conditional expectation lines in thin pale blue and the average in thick red. Add a rug of observed values along the bottom so sparse ranges are visible.

**With blanks**

> Partial dependence of [prediction] on [feature]. Draw [50] individual conditional expectation lines in thin pale blue and the average in thick red. Add a rug of observed values along the bottom so sparse ranges are visible.

**Watch out:** Correlated features make the curve unreliable. Consider ALE.

## Choropleth map

<img src="../img/c-map.webp" width="480" alt="Choropleth map demo">

Rates or averages by area.

**Structure for your own material**

- Find: area boundaries, one rate or average for each area, and the coordinate system.
- Arrange: Five classes with round breaks, thin borders, scale bar, north arrow, legend with units, equal-area projection. Show missing areas in gray.

**Demo prompt**

> Choropleth of mean surface temperature by census tract. 5 classes on a sequential map with round breaks, thin gray borders, no basemap. Scale bar, north arrow, legend with units. Use an equal-area projection suited to the study city.

**With blanks**

> Choropleth of [rate] by [area unit]. [5] classes on a sequential map with round breaks, thin gray borders, no basemap. Scale bar, north arrow, legend with units. Use an equal-area projection suited to [region].

**Watch out:** Map rates, not raw counts. Say how you classed the data.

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

## Field with vectors

<img src="../img/c-field.webp" width="480" alt="Field with vectors demo">

Potentials, wind, flow and other gridded fields.

**Structure for your own material**

- Find: gridded x, y and value, and vector components if there are any.
- Arrange: Filled contours with thinned arrows, equal aspect, axes in real units. Center the map on zero if values change sign.

**Demo prompt**

> Filled contours of potential on a 6 by 4 km grid, diverging map centered on zero, thin contour lines, and a thinned arrow layer for the downhill gradient. Equal aspect ratio, axes in km, color bar with units.

**With blanks**

> Filled contours of [scalar field] on a [6 by 4 km] grid, diverging map centered on zero, thin contour lines, and a thinned arrow layer for [vector field]. Equal aspect ratio, axes in km, color bar with units.

**Watch out:** Thin the arrows, or they cover the field.

## 3D surface

<img src="../img/c-surface.webp" width="480" alt="3D surface demo">

Loss landscapes and smooth functions of two inputs.

**Structure for your own material**

- Find: z on a regular grid of x and y.
- Arrange: A surface with contours on the floor, and the same data as a flat contour plot next to it.

**Demo prompt**

> 3D surface of loss over two weights, viridis map, with its contour lines projected on the floor. Light panes, few ticks, camera at elevation 28, azimuth -55. Also draw the 2D contour version so I can compare.

**With blanks**

> 3D surface of [z] over [x and y], viridis map, with its contour lines projected on the floor. Light panes, few ticks, camera at [elevation 28, azimuth -55]. Also draw the 2D contour version so I can compare.

**Watch out:** Values cannot be read off it. The 2D contour is often better.

## Alluvial flow

<img src="../img/c-sankey.webp" width="480" alt="Alluvial flow demo">

How people or categories move between states.

**Structure for your own material**

- Find: the state of each unit at two or more times, and weights if any.
- Arrange: Bands scaled to flow and colored by origin, totals on each block, both sides adding to the same sum.

**Demo prompt**

> Alluvial diagram from 2015 to 2025 for car, transit and walk. Band width is proportional to share of commuters. Color bands by their origin. Print the total for each block. Check that both sides sum to 100%.

**With blanks**

> Alluvial diagram from [time 1] to [time 2] for [categories]. Band width is proportional to [share]. Color bands by their origin. Print the total for each block. Check that both sides sum to 100%.

**Watch out:** Keep it to about five categories per side.

## Network

<img src="../img/c-network.webp" width="480" alt="Network demo">

Citations, contacts, trade and interactions.

**Structure for your own material**

- Find: a list of links with weights, and node attributes.
- Arrange: Force layout with a fixed seed, size by degree, color by group, cluster names only.

**Demo prompt**

> Network graph of 64 papers and their citations. Force-directed layout with a fixed seed. Node size is degree, color is topic cluster. Thin translucent edges, gray between clusters. Label clusters, not nodes.

**With blanks**

> Network graph of [nodes and edges]. Force-directed layout with a fixed seed. Node size is degree, color is [community]. Thin translucent edges, gray between clusters. Label clusters, not nodes.

**Watch out:** Layout distance is not data. Show a matrix if it is dense.

## Small multiples

<img src="../img/c-facets.webp" width="480" alt="Small multiples demo">

The same curve across many groups.

**Structure for your own material**

- Find: one x, one y and a group with 4 to 20 levels.
- Arrange: One panel per group on shared axes, the focal group in color over the others in gray.

**Demo prompt**

> Small multiples of visits by hour for 6 place types, 2 rows by 3 columns. Shared axes. In each panel draw the focal group in thick blue and all the others in pale gray behind it. Panel names on the upper left, one shared label per axis.

**With blanks**

> Small multiples of [curve] for [groups], [2 rows by 3 columns]. Shared axes. In each panel draw the focal group in thick blue and all the others in pale gray behind it. Panel names on the upper left, one shared label per axis.

**Watch out:** Order the panels by meaning, not by alphabet.

## Dumbbell

<img src="../img/c-dumbbell.webp" width="480" alt="Dumbbell demo">

Change between two points for many items.

**Structure for your own material**

- Find: one value per item at two times or in two conditions.
- Arrange: Two dots joined by a bar, change printed at the right, sorted by change.

**Demo prompt**

> Dumbbell chart of mean commute for 6 occupations, 2015 to 2025. Open dot for the first year, filled dot for the second, gray bar between them, change printed at the right. Sort by size of change.

**With blanks**

> Dumbbell chart of [measure] for [items], [2015] to [2025]. Open dot for the first year, filled dot for the second, gray bar between them, change printed at the right. Sort by [size of change].

**Watch out:** Use one time direction only, and show it in the legend.

## Pareto front

<img src="../img/c-pareto.webp" width="480" alt="Pareto front demo">

Trade-offs such as accuracy against cost.

**Structure for your own material**

- Find: one cost and one benefit for each option.
- Arrange: A scatter plot with a step line through the options that nothing beats. Name those. Say which way is better.

**Demo prompt**

> Scatter plot of accuracy against compute in GFLOPs on a log x-axis for 26 models. Join the Pareto-optimal points with a step line, use red diamonds for them and gray dots for the rest. Say which direction is better on each axis.

**With blanks**

> Scatter plot of [benefit] against [cost] on a log x-axis for [26 models]. Join the Pareto-optimal points with a step line, use red diamonds for them and gray dots for the rest. Say which direction is better on each axis.

**Watch out:** Compare models trained under the same conditions.

## Radar chart

<img src="../img/c-radar.webp" width="480" alt="Radar chart demo">

A quick profile of two items on a few scores.

**Structure for your own material**

- Find: three or fewer items scored on 5 to 8 comparable scales.
- Arrange: Outlines with light fills on a circular grid, all scales the same way up. Offer a dot plot as well.

**Demo prompt**

> Radar chart comparing our method and the prior one on accuracy, speed, memory, robustness, fairness and interpretability, all scaled 0 to 1 with higher better. Solid and dashed outlines, light fills, circular grid.

**With blanks**

> Radar chart comparing [items] on [6 scores], all scaled 0 to 1 with higher better. Solid and dashed outlines, light fills, circular grid.

**Watch out:** Area depends on axis order. A dot plot is usually clearer.

## Multi-panel figure

<img src="../img/c-composite.webp" width="480" alt="Multi-panel figure demo">

One claim supported by several views.

**Structure for your own material**

- Find: the one claim, and the variables that show the setting, the pattern, the mechanism and a check.
- Arrange: Two to six panels in reading order, one color per variable throughout, bold letters outside the axes.

**Demo prompt**

> Compose a 4-panel figure for the claim: heat follows missing canopy, and visits fall with heat. a: map of surface heat. b: temperature against canopy. c: feature importance. d: visits against temperature. Bold lowercase letters outside the top left of each panel, aligned axes, one color per variable throughout.

**With blanks**

> Compose a [4]-panel figure for the claim: [claim]. a: [map]. b: [scatter]. c: [bars]. d: [curve]. Bold lowercase letters outside the top left of each panel, aligned axes, one color per variable throughout.

**Watch out:** If a panel does not support the claim, move it to the supplement.

## Hour-by-day heatmap

<img src="../img/c-hourday.webp" width="480" alt="Hour-by-day heatmap demo">

Weekly rhythms in activity data.

**Structure for your own material**

- Find: a timestamp and a count or value.
- Arrange: Hours across and days down in local time, a sequential map, a line between weekdays and weekend.

**Demo prompt**

> Heatmap of visits per hour with 24 hours across and 7 days down. Sequential dark-to-light map, white line between weekdays and weekend, tick every 6 hours, color bar with units. Use local time.

**With blanks**

> Heatmap of [measure] with [24 hours] across and [7 days] down. Sequential dark-to-light map, white line between weekdays and weekend, tick every 6 hours, color bar with units. Use local time.

**Watch out:** State the time zone and how holidays were handled.

## Qualitative image grid

<img src="../img/c-qual.webp" width="480" alt="Qualitative image grid demo">

Vision, remote sensing and imaging results.

**Structure for your own material**

- Find: matched images for each method and the rule used to choose the scenes.
- Arrange: Methods as columns, scenes as rows, the same crop enlarged in each. Include one failure. Do not alter the images.

**Demo prompt**

> Image grid with columns Input, Prior method, Ours, Ground truth and one row per scene. Mark the same crop with a yellow box in every image and show it enlarged in the lower right corner. Identical size, contrast and color scale across a row. No image edits.

**With blanks**

> Image grid with columns [columns] and one row per scene. Mark the same crop with a yellow box in every image and show it enlarged in the lower right corner. Identical size, contrast and color scale across a row. No image edits.

**Watch out:** Pick scenes by a stated rule and include a failure case.

## Stacked shares

<img src="../img/c-stack.webp" width="480" alt="Stacked shares demo">

Parts of a whole over a few periods.

**Structure for your own material**

- Find: parts that add to a whole for a few periods or groups.
- Arrange: 100% horizontal bars, values inside, a fixed order, the most important part at the baseline.

**Demo prompt**

> Horizontal 100% stacked bars of energy use by sector for 2010, 2015, 2020 and 2025. Print each share inside its segment. One hue from dark to pale in a fixed order, category names above the top bar in place of a legend.

**With blanks**

> Horizontal 100% stacked bars of [composition] for [periods]. Print each share inside its segment. One hue from dark to pale in a fixed order, category names above the top bar in place of a legend.

**Watch out:** Only the first segment shares a baseline. Put the key one there.

## Curves with zoom inset

<img src="../img/c-inset.webp" width="480" alt="Curves with zoom inset demo">

Training runs that differ only near the end.

**Structure for your own material**

- Find: step, metric, method and seed.
- Arrange: Mean with a band over seeds, and an inset linked to the range where the curves are close.

**Demo prompt**

> Plot validation loss over 200 epochs for 2 methods, mean and one SD over 5 seeds. Add an inset that enlarges epochs 140 to 199, linked to its source box by thin lines. The inset has its own tick labels.

**With blanks**

> Plot [loss] over [200 epochs] for [methods], mean and one SD over [5] seeds. Add an inset that enlarges [epochs 140 to 199], linked to its source box by thin lines. The inset has its own tick labels.

**Watch out:** Say how many runs, and how you picked the final epoch.

## Flow map

<img src="../img/c-flowmap.webp" width="480" alt="Flow map demo">

Movement between places.

**Structure for your own material**

- Find: origin and destination coordinates and a volume for each pair.
- Arrange: Curved lines with width scaled to volume, a width key, a simple base map. Drop flows below a stated threshold.

**Demo prompt**

> Flow map from 8 districts to the main station. Curved lines, width proportional to trips, semi-transparent, small open dots at origins, red dot at the destination, simple boundary, line-width key with three sizes.

**With blanks**

> Flow map from [origins] to [destination]. Curved lines, width proportional to [volume], semi-transparent, small open dots at origins, red dot at the destination, simple boundary, line-width key with three sizes.

**Watch out:** Many origins and destinations turn to spaghetti. Filter or group.

## Space-time cube

<img src="../img/c-stcube.webp" width="480" alt="Space-time cube demo">

Events with a place and a time.

**Structure for your own material**

- Find: x, y and a timestamp for each event.
- Arrange: Position on the floor, time going up, color by time, density projected on the floor. Add two or three time-slice maps.

**Demo prompt**

> Space-time cube of visits. East and north on the floor, time of day going up, points colored by time, gray density of all points projected on the floor. Few ticks, light panes, camera low enough to separate the morning and evening clusters.

**With blanks**

> Space-time cube of [events]. East and north on the floor, [time of day] going up, points colored by time, gray density of all points projected on the floor. Few ticks, light panes, camera low enough to separate [the two peaks].

**Watch out:** Depth is hard to judge. Pair it with maps by time slice.

## Wind rose

<img src="../img/c-rose.webp" width="480" alt="Wind rose demo">

Direction and strength together.

**Structure for your own material**

- Find: direction in degrees and speed or strength.
- Arrange: 16 directions with north at the top, stacked speed classes, radial axis in percent of time.

**Demo prompt**

> Wind rose with 16 directions, north at the top, clockwise. Stack four speed classes from pale to dark blue. Radial axis in percent of time. Legend with units on the right.

**With blanks**

> Wind rose with [16] directions, north at the top, clockwise. Stack [four speed classes] from pale to dark blue. Radial axis in percent of time. Legend with units on the right.

**Watch out:** Outer rings look larger than they are.

## Forecast fan

<img src="../img/c-fan.webp" width="480" alt="Forecast fan demo">

Projections with growing uncertainty.

**Structure for your own material**

- Find: the observed series, the forecast, and its quantiles.
- Arrange: Observed in black, forecast in color after a dotted line, nested 50, 80 and 95% bands.

**Demo prompt**

> Plot monthly visits: observed in black, forecast in blue after a dotted line at month 41. Nested bands for 50, 80 and 95% prediction intervals, darkest inside. Name both periods above the lines.

**With blanks**

> Plot [monthly visits]: observed in black, forecast in blue after a dotted line at [month 41]. Nested bands for 50, 80 and 95% prediction intervals, darkest inside. Name both periods above the lines.

**Watch out:** Say prediction interval, not confidence interval.

## Calibration curve

<img src="../img/c-calib.webp" width="480" alt="Calibration curve demo">

Whether predicted probabilities can be trusted.

**Structure for your own material**

- Find: predicted probabilities and true outcomes on held-out data.
- Arrange: Observed share by bin with intervals, a dashed diagonal, and a histogram of predictions below.

**Demo prompt**

> Calibration plot for the raw and the calibrated model: observed share against mean predicted probability in 10 bins with 95% intervals, dashed diagonal, and a histogram of predictions in a strip below.

**With blanks**

> Calibration plot for [models]: observed share against mean predicted probability in [10] bins with 95% intervals, dashed diagonal, and a histogram of predictions in a strip below.

**Watch out:** Report the bin rule. Few cases per bin give a noisy curve.

## Bland-Altman

<img src="../img/c-bland.webp" width="480" alt="Bland-Altman demo">

Agreement between two measuring methods.

**Structure for your own material**

- Find: paired measurements from two methods on the same units.
- Arrange: Difference against mean, with lines at the bias and at the limits of agreement, each labeled.

**Demo prompt**

> Bland-Altman plot for a low-cost and a reference sensor. X is the mean of the two, y is their difference. Solid line at the mean difference, dashed lines at plus and minus 1.96 SD, each labeled with its value at the right edge, thin zero line.

**With blanks**

> Bland-Altman plot for [methods]. X is the mean of the two, y is their difference. Solid line at the mean difference, dashed lines at plus and minus 1.96 SD, each labeled with its value at the right edge, thin zero line.

**Watch out:** Correlation is not agreement. Do not swap in a scatter plot.

## Waterfall

<img src="../img/c-waterfall.webp" width="480" alt="Waterfall demo">

Explaining one prediction or a budget step by step.

**Structure for your own material**

- Find: a starting value, signed steps, and the final value.
- Arrange: Floating bars joined by thin lines, signed labels, dark totals. Stop if the steps do not add up.

**Demo prompt**

> Waterfall chart from base value 60 to the prediction through heat −14, canopy +9, transit +6, income −2. Green up, red down, thin connectors, signed values above the bars, dark final bar. Check that the steps add up.

**With blanks**

> Waterfall chart from [base value 60] to [prediction] through [contributions]. Green up, red down, thin connectors, signed values above the bars, dark final bar. Check that the steps add up.

**Watch out:** The order changes how it reads. Sort by size or by logic.

## UpSet plot

<img src="../img/c-upset.webp" width="480" alt="UpSet plot demo">

Overlaps among four or more sets.

**Structure for your own material**

- Find: membership of each unit in four or more sets.
- Arrange: Exclusive combinations sorted by size, a dot matrix below, set totals at the left.

**Demo prompt**

> UpSet plot of GPS, Survey, Wearable, Clinic. Bars on top for the size of each combination, sorted. Dot matrix below with linked dots, set totals at the left. Highlight the combination of all four in red.

**With blanks**

> UpSet plot of [sets]. Bars on top for the size of each combination, sorted. Dot matrix below with linked dots, set totals at the left. Highlight [the combination of all four] in red.

**Watch out:** State whether combinations are exclusive.

## Treemap

<img src="../img/c-treemap.webp" width="480" alt="Treemap demo">

Shares with many or very uneven parts.

**Structure for your own material**

- Find: one category, and a subcategory if any, with a size.
- Arrange: Squarified tiles with name and share, related hues for related groups, small ones merged as Other.

**Demo prompt**

> Treemap of land-use shares for 7 categories. Squarified layout, largest at the upper left, name and percent inside each tile, white gaps, related categories in related hues.

**With blanks**

> Treemap of [shares] for [7 categories]. Squarified layout, largest at the upper left, name and percent inside each tile, white gaps, related categories in related hues.

**Watch out:** People judge area poorly. Print the numbers.

## Lorenz curve

<img src="../img/c-lorenz.webp" width="480" alt="Lorenz curve demo">

Inequality in income, access or exposure.

**Structure for your own material**

- Find: one non-negative quantity per person or area, and weights if any.
- Arrange: Cumulative shares on equal axes, a diagonal for perfect equality, the Gini value beside each name.

**Demo prompt**

> Lorenz curves for income and park access. Share of residents from poorest on x, share held on y, equal axes, gray diagonal labeled perfect equality, Gini value beside each name.

**With blanks**

> Lorenz curves for [quantities]. Share of residents from poorest on x, share held on y, equal axes, gray diagonal labeled perfect equality, Gini value beside each name.

**Watch out:** Say how you ranked the residents.

## Rank chart

<img src="../img/c-bump.webp" width="480" alt="Rank chart demo">

Changing order over time.

**Structure for your own material**

- Find: a rank for each item at each time.
- Arrange: Smooth lines with rank numbers in the dots, first place on top, one or two items highlighted.

**Demo prompt**

> Bump chart of travel modes by satisfaction in 5 surveys. Smooth lines, rank number inside each dot, first place at the top. Highlight Cycle and Bus, all others gray, names at the right.

**With blanks**

> Bump chart of [ranks] in [5 surveys]. Smooth lines, rank number inside each dot, first place at the top. Highlight [two stories], all others gray, names at the right.

**Watch out:** Ranks hide the size of the gap.
