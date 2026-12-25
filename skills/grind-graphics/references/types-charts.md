# Chart types

Examples describe demos with invented content. Take their structure, never their content.

## Contents

**Charts:** Bars with raw points (c-bars), Raincloud (c-raincloud), Ridgeline (c-ridge), Annotated matrix (c-heatmap), Scatter with margins (c-scatter), Predicted vs. observed (c-parity), Coefficient plot (c-forest), Event study (c-event), ROC and precision-recall (c-roc), Survival curves (c-km), Volcano plot (c-volcano), Embedding map (c-embed), SHAP beeswarm (c-shap), Partial dependence with ICE (c-pdp), Field with vectors (c-field), 3D surface (c-surface), Alluvial flow (c-sankey), Network (c-network), Small multiples (c-facets), Dumbbell (c-dumbbell), Pareto front (c-pareto), Radar chart (c-radar), Multi-panel figure (c-composite), Hour-by-day heatmap (c-hourday), Qualitative image grid (c-qual), Stacked shares (c-stack), Curves with zoom inset (c-inset), Space-time cube (c-stcube), Wind rose (c-rose), Forecast fan (c-fan), Calibration curve (c-calib), Bland-Altman (c-bland), Waterfall (c-waterfall), UpSet plot (c-upset), Treemap (c-treemap), Lorenz curve (c-lorenz), Rank chart (c-bump)

## Charts

### Bars with raw points `c-bars`
- Use: Comparing a few groups when the mean is the message.
- Find: one numeric outcome, one or two grouping columns, and the unit of replication.
- Arrange: Grouped bars from zero, raw points on top, and an interval that you name. Gray for the reference group.
- Watch: Say what the error bars are, every time.
- Example: Grouped bar chart of daily active minutes for control and treated in 3 cities. Bars start at zero. Overlay all 9 raw values as small dots beside a 95% confidence interval. Gray for control, blue for treated.

### Raincloud `c-raincloud`
- Use: Showing the full shape of small to medium samples.
- Find: one numeric outcome and one grouping column with at least 20 values per group.
- Arrange: Half density, median with quartiles, and raw points for each group on a shared axis.
- Watch: Report the density bandwidth if a bump matters.
- Example: Horizontal raincloud plot of response score for baseline, low dose and high dose. For each group stack a half density, an interquartile bar with a median dot, and jittered raw points. Shared x-axis, group names on the left.

### Ridgeline `c-ridge`
- Use: Many overlapping distributions in a natural order.
- Find: one numeric variable and an ordered group with many levels.
- Arrange: One density per group, same bandwidth, in natural order, colored by the group mean.
- Watch: The y-axis is relative. Do not read heights across rows as counts.
- Example: Ridgeline plot of daily mean temperature by month. Same bandwidth and height scale for every row, slight overlap, white edges, fill colored by the group mean on a sequential map.

### Annotated matrix `c-heatmap`
- Use: Correlations, confusion matrices and small tables.
- Find: a matrix, or two categories and one value.
- Arrange: Square cells with printed values, a diverging map if there is a meaningful center, rows ordered by meaning.
- Watch: Center the map on the meaningful zero, not the data midpoint.
- Example: Lower-triangle heatmap of Pearson correlations among 6 variables. Diverging map centered on 0 with limits -1 to 1. Print each value to two decimals in black or white for contrast. Square cells, no cell borders.

### Scatter with margins `c-scatter`
- Use: A relationship between two measured variables.
- Find: two numeric variables, and a group if there is one.
- Arrange: Points with a fitted line and its 95% band, marginal histograms, and the slope with units and n.
- Watch: A fitted line is not a cause. Watch the caption verb.
- Example: Scatter plot of surface temperature against tree canopy percent with a linear fit and its 95% confidence band. Add marginal histograms on the top and right. Print the slope with units and n = 120 in an empty corner. Semi-transparent points.

### Predicted vs. observed `c-parity`
- Use: Judging regression models on many points.
- Find: observed and predicted values from the held-out set only.
- Arrange: Hexagonal bins, equal axes, a dashed 1:1 line, and R² and RMSE computed from the plotted points.
- Watch: State how the test set was split, above all for spatial data.
- Example: Parity plot of predicted against observed PM2.5 for 2,500 test samples. Hexagonal bins on a log color scale, dashed 1:1 line, equal axes and equal limits. Print R² and RMSE computed on the held-out set.

### Coefficient plot `c-forest`
- Use: Regression results and meta-analyses.
- Find: one estimate per row with its interval or standard error.
- Arrange: Points with horizontal intervals and a line at no effect. Group and order rows by theory.
- Watch: Use a log axis for odds or hazard ratios, with the line at 1.
- Example: Coefficient plot of standardized effects for 6 predictors with 95% confidence intervals. Horizontal intervals, zero line, filled squares where the interval excludes zero and open squares where it does not. Order rows by theory.

### Event study `c-event`
- Use: Policy effects before and after a start date.
- Find: time relative to the event, the estimate, its standard error, and the reference period.
- Arrange: Points with 95% intervals, an open marker at the reference, light shading after the event.
- Watch: Flat pre-trends support the design but do not prove it.
- Example: Event-study plot of change in visits, percent from -5 to 6 months around policy start. Points with 95% intervals, zero line, open marker at the omitted period -1, light shading after the event. Mark the pre-period clearly.

### ROC and precision-recall `c-roc`
- Use: Binary classifiers, above all with rare positives.
- Find: true labels and predicted scores for each model on the same test set.
- Arrange: ROC and precision-recall side by side, chance lines, areas in the legend.
- Watch: With rare positives, ROC alone flatters the model.
- Example: Two panels for our model and the prior method: ROC on the left, precision-recall on the right. Chance line in each, set to 20% prevalence in the second. AUROC in the legend. Same color and dash per model in both panels.

### Survival curves `c-km`
- Use: Time-to-event outcomes.
- Find: follow-up time, an event flag, and the group.
- Arrange: Step curves with bands, censor ticks, and a numbers-at-risk table under the axis.
- Watch: Do not leave out the at-risk table.
- Example: Kaplan-Meier curves for treatment and control over 24 months. Step lines, 95% bands, tick marks for censoring, y-axis from 0 to 1, and a numbers-at-risk table aligned under the x-axis ticks.

### Volcano plot `c-volcano`
- Use: Thousands of tests with effect sizes.
- Find: effect size, p-value and adjusted p-value for each feature.
- Arrange: Effect on x, minus log10 p on y, threshold lines, counts in the legend, and names for the top few.
- Watch: Say whether the threshold uses p or adjusted p.
- Example: Volcano plot of 3,000 genes: log2 fold change against minus log10 p. Highlight features with absolute log2 change above 1 and FDR below 0.05. Upward triangles for higher, downward for lower, gray for the rest. Counts in the legend.

### Embedding map `c-embed`
- Use: Clusters from UMAP, t-SNE or PCA.
- Find: two embedding coordinates and one label.
- Arrange: Small translucent points, no axis ticks, cluster names on leader lines. Give the method and its settings.
- Watch: Distances between clusters mean little. Give the settings.
- Example: UMAP scatter of 1,300 places colored by 5 land-use types. No axis ticks, small arrow pair for the two axes in the corner, cluster names on leader lines in empty space in place of a legend. Small translucent points.

### SHAP beeswarm `c-shap`
- Use: Which features move a model's predictions, and in which direction.
- Find: a matrix of SHAP values and the matching feature values.
- Arrange: One row per feature sorted by mean absolute SHAP, points colored by feature value, a line at zero.
- Watch: SHAP explains the model, not the world.
- Example: SHAP beeswarm for the top 5 features of a model of place visits. One dot per sample, x is the SHAP value, color is the feature value from low blue to high red. Sort rows by mean absolute SHAP. Zero line in gray.

### Partial dependence with ICE `c-pdp`
- Use: The shape of one feature's effect, and how much it varies.
- Find: the fitted model, one feature, and a sample of rows.
- Arrange: Thin individual lines, a thick average, and a rug of observed values. Shade ranges with few data.
- Watch: Correlated features make the curve unreliable. Consider ALE.
- Example: Partial dependence of predicted visits on daily maximum temperature. Draw 50 individual conditional expectation lines in thin pale blue and the average in thick red. Add a rug of observed values along the bottom so sparse ranges are visible.

### Field with vectors `c-field`
- Use: Potentials, wind, flow and other gridded fields.
- Find: gridded x, y and value, and vector components if there are any.
- Arrange: Filled contours with thinned arrows, equal aspect, axes in real units. Center the map on zero if values change sign.
- Watch: Thin the arrows, or they cover the field.
- Example: Filled contours of potential on a 6 by 4 km grid, diverging map centered on zero, thin contour lines, and a thinned arrow layer for the downhill gradient. Equal aspect ratio, axes in km, color bar with units.

### 3D surface `c-surface`
- Use: Loss landscapes and smooth functions of two inputs.
- Find: z on a regular grid of x and y.
- Arrange: A surface with contours on the floor, and the same data as a flat contour plot next to it.
- Watch: Values cannot be read off it. The 2D contour is often better.
- Example: 3D surface of loss over two weights, viridis map, with its contour lines projected on the floor. Light panes, few ticks, camera at elevation 28, azimuth -55. Also draw the 2D contour version so I can compare.

### Alluvial flow `c-sankey`
- Use: How people or categories move between states.
- Find: the state of each unit at two or more times, and weights if any.
- Arrange: Bands scaled to flow and colored by origin, totals on each block, both sides adding to the same sum.
- Watch: Keep it to about five categories per side.
- Example: Alluvial diagram from 2015 to 2025 for car, transit and walk. Band width is proportional to share of commuters. Color bands by their origin. Print the total for each block. Check that both sides sum to 100%.

### Network `c-network`
- Use: Citations, contacts, trade and interactions.
- Find: a list of links with weights, and node attributes.
- Arrange: Force layout with a fixed seed, size by degree, color by group, cluster names only.
- Watch: Layout distance is not data. Show a matrix if it is dense.
- Example: Network graph of 64 papers and their citations. Force-directed layout with a fixed seed. Node size is degree, color is topic cluster. Thin translucent edges, gray between clusters. Label clusters, not nodes.

### Small multiples `c-facets`
- Use: The same curve across many groups.
- Find: one x, one y and a group with 4 to 20 levels.
- Arrange: One panel per group on shared axes, the focal group in color over the others in gray.
- Watch: Order the panels by meaning, not by alphabet.
- Example: Small multiples of visits by hour for 6 place types, 2 rows by 3 columns. Shared axes. In each panel draw the focal group in thick blue and all the others in pale gray behind it. Panel names on the upper left, one shared label per axis.

### Dumbbell `c-dumbbell`
- Use: Change between two points for many items.
- Find: one value per item at two times or in two conditions.
- Arrange: Two dots joined by a bar, change printed at the right, sorted by change.
- Watch: Use one time direction only, and show it in the legend.
- Example: Dumbbell chart of mean commute for 6 occupations, 2015 to 2025. Open dot for the first year, filled dot for the second, gray bar between them, change printed at the right. Sort by size of change.

### Pareto front `c-pareto`
- Use: Trade-offs such as accuracy against cost.
- Find: one cost and one benefit for each option.
- Arrange: A scatter plot with a step line through the options that nothing beats. Name those. Say which way is better.
- Watch: Compare models trained under the same conditions.
- Example: Scatter plot of accuracy against compute in GFLOPs on a log x-axis for 26 models. Join the Pareto-optimal points with a step line, use red diamonds for them and gray dots for the rest. Say which direction is better on each axis.

### Radar chart `c-radar`
- Use: A quick profile of two items on a few scores.
- Find: three or fewer items scored on 5 to 8 comparable scales.
- Arrange: Outlines with light fills on a circular grid, all scales the same way up. Offer a dot plot as well.
- Watch: Area depends on axis order. A dot plot is usually clearer.
- Example: Radar chart comparing our method and the prior one on accuracy, speed, memory, robustness, fairness and interpretability, all scaled 0 to 1 with higher better. Solid and dashed outlines, light fills, circular grid.

### Multi-panel figure `c-composite`
- Use: One claim supported by several views.
- Find: the one claim, and the variables that show the setting, the pattern, the mechanism and a check.
- Arrange: Two to six panels in reading order, one color per variable throughout, bold letters outside the axes.
- Watch: If a panel does not support the claim, move it to the supplement.
- Example: Compose a 4-panel figure for the claim: heat follows missing canopy, and visits fall with heat. a: map of surface heat. b: temperature against canopy. c: feature importance. d: visits against temperature. Bold lowercase letters outside the top left of each panel, aligned axes, one color per variable throughout.

### Hour-by-day heatmap `c-hourday`
- Use: Weekly rhythms in activity data.
- Find: a timestamp and a count or value.
- Arrange: Hours across and days down in local time, a sequential map, a line between weekdays and weekend.
- Watch: State the time zone and how holidays were handled.
- Example: Heatmap of visits per hour with 24 hours across and 7 days down. Sequential dark-to-light map, white line between weekdays and weekend, tick every 6 hours, color bar with units. Use local time.

### Qualitative image grid `c-qual`
- Use: Vision, remote sensing and imaging results.
- Find: matched images for each method and the rule used to choose the scenes.
- Arrange: Methods as columns, scenes as rows, the same crop enlarged in each. Include one failure. Do not alter the images.
- Watch: Pick scenes by a stated rule and include a failure case.
- Example: Image grid with columns Input, Prior method, Ours, Ground truth and one row per scene. Mark the same crop with a yellow box in every image and show it enlarged in the lower right corner. Identical size, contrast and color scale across a row. No image edits.

### Stacked shares `c-stack`
- Use: Parts of a whole over a few periods.
- Find: parts that add to a whole for a few periods or groups.
- Arrange: 100% horizontal bars, values inside, a fixed order, the most important part at the baseline.
- Watch: Only the first segment shares a baseline. Put the key one there.
- Example: Horizontal 100% stacked bars of energy use by sector for 2010, 2015, 2020 and 2025. Print each share inside its segment. One hue from dark to pale in a fixed order, category names above the top bar in place of a legend.

### Curves with zoom inset `c-inset`
- Use: Training runs that differ only near the end.
- Find: step, metric, method and seed.
- Arrange: Mean with a band over seeds, and an inset linked to the range where the curves are close.
- Watch: Say how many runs, and how you picked the final epoch.
- Example: Plot validation loss over 200 epochs for 2 methods, mean and one SD over 5 seeds. Add an inset that enlarges epochs 140 to 199, linked to its source box by thin lines. The inset has its own tick labels.

### Space-time cube `c-stcube`
- Use: Events with a place and a time.
- Find: x, y and a timestamp for each event.
- Arrange: Position on the floor, time going up, color by time, density projected on the floor. Add two or three time-slice maps.
- Watch: Depth is hard to judge. Pair it with maps by time slice.
- Example: Space-time cube of visits. East and north on the floor, time of day going up, points colored by time, gray density of all points projected on the floor. Few ticks, light panes, camera low enough to separate the morning and evening clusters.

### Wind rose `c-rose`
- Use: Direction and strength together.
- Find: direction in degrees and speed or strength.
- Arrange: 16 directions with north at the top, stacked speed classes, radial axis in percent of time.
- Watch: Outer rings look larger than they are.
- Example: Wind rose with 16 directions, north at the top, clockwise. Stack four speed classes from pale to dark blue. Radial axis in percent of time. Legend with units on the right.

### Forecast fan `c-fan`
- Use: Projections with growing uncertainty.
- Find: the observed series, the forecast, and its quantiles.
- Arrange: Observed in black, forecast in color after a dotted line, nested 50, 80 and 95% bands.
- Watch: Say prediction interval, not confidence interval.
- Example: Plot monthly visits: observed in black, forecast in blue after a dotted line at month 41. Nested bands for 50, 80 and 95% prediction intervals, darkest inside. Name both periods above the lines.

### Calibration curve `c-calib`
- Use: Whether predicted probabilities can be trusted.
- Find: predicted probabilities and true outcomes on held-out data.
- Arrange: Observed share by bin with intervals, a dashed diagonal, and a histogram of predictions below.
- Watch: Report the bin rule. Few cases per bin give a noisy curve.
- Example: Calibration plot for the raw and the calibrated model: observed share against mean predicted probability in 10 bins with 95% intervals, dashed diagonal, and a histogram of predictions in a strip below.

### Bland-Altman `c-bland`
- Use: Agreement between two measuring methods.
- Find: paired measurements from two methods on the same units.
- Arrange: Difference against mean, with lines at the bias and at the limits of agreement, each labeled.
- Watch: Correlation is not agreement. Do not swap in a scatter plot.
- Example: Bland-Altman plot for a low-cost and a reference sensor. X is the mean of the two, y is their difference. Solid line at the mean difference, dashed lines at plus and minus 1.96 SD, each labeled with its value at the right edge, thin zero line.

### Waterfall `c-waterfall`
- Use: Explaining one prediction or a budget step by step.
- Find: a starting value, signed steps, and the final value.
- Arrange: Floating bars joined by thin lines, signed labels, dark totals. Stop if the steps do not add up.
- Watch: The order changes how it reads. Sort by size or by logic.
- Example: Waterfall chart from base value 60 to the prediction through heat −14, canopy +9, transit +6, income −2. Green up, red down, thin connectors, signed values above the bars, dark final bar. Check that the steps add up.

### UpSet plot `c-upset`
- Use: Overlaps among four or more sets.
- Find: membership of each unit in four or more sets.
- Arrange: Exclusive combinations sorted by size, a dot matrix below, set totals at the left.
- Watch: State whether combinations are exclusive.
- Example: UpSet plot of GPS, Survey, Wearable, Clinic. Bars on top for the size of each combination, sorted. Dot matrix below with linked dots, set totals at the left. Highlight the combination of all four in red.

### Treemap `c-treemap`
- Use: Shares with many or very uneven parts.
- Find: one category, and a subcategory if any, with a size.
- Arrange: Squarified tiles with name and share, related hues for related groups, small ones merged as Other.
- Watch: People judge area poorly. Print the numbers.
- Example: Treemap of land-use shares for 7 categories. Squarified layout, largest at the upper left, name and percent inside each tile, white gaps, related categories in related hues.

### Lorenz curve `c-lorenz`
- Use: Inequality in income, access or exposure.
- Find: one non-negative quantity per person or area, and weights if any.
- Arrange: Cumulative shares on equal axes, a diagonal for perfect equality, the Gini value beside each name.
- Watch: Say how you ranked the residents.
- Example: Lorenz curves for income and park access. Share of residents from poorest on x, share held on y, equal axes, gray diagonal labeled perfect equality, Gini value beside each name.

### Rank chart `c-bump`
- Use: Changing order over time.
- Find: a rank for each item at each time.
- Arrange: Smooth lines with rank numbers in the dots, first place on top, one or two items highlighted.
- Watch: Ranks hide the size of the gap.
- Example: Bump chart of travel modes by satisfaction in 5 surveys. Smooth lines, rank number inside each dot, first place at the top. Highlight Cycle and Bus, all others gray, names at the right.

