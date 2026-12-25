# Map types

Examples describe demos with invented content. Take their structure, never their content.

## Contents

**Area maps:** Choropleth map (m-choro), Change map (m-diverge), Bivariate map (c-bivar), Typology map (m-types), Maps by group (m-multiples), World map (m-world), Class break comparison (m-classes), Map with uncertainty (m-uncertain), Case area map (m-highlight), Dasymetric map (m-dasymetric), Counts and rates in hexagons (g-hexrate), Cartogram pair (g-cartogram), Tile grid map (m-tilegrid), 3D prism map (m-prism), Map time slices (g-timeslices), Local clusters (LISA) (g-lisa), Local coefficient maps (g-gwrmap)

**Network and flow maps:** Street hierarchy map (m-streets), Traffic flow map (m-traffic), Desire line map (m-desire), Hub-and-spoke network map (m-air), Network community map (m-community), Directional flow map (m-migration), Flow map (c-flowmap), Transit schematic (m-transit), Street network centrality (g-centrality), Isochrones on a network (g-isochrone), Network service areas (m-service), Route comparison map (m-routes), Network at risk (m-exposure), River network and basin (m-rivers)

**Point, surface and context maps:** Dot density map (m-dots), Proportional symbol map (m-symbols), Points to density (g-kde), Surface temperature map (m-raster), Three-step locator map (m-locator), Contour map (m-contour), Study area map (g-studyarea), Sampling site map (m-sites), Chart symbol map (m-pies), Spike map (m-spikes), Interpolation with uncertainty (g-kriging), Terrain and profile (g-hillshade), Terrain line map (m-terrainlines), Wind and flow field map (m-wind), Hazard zone map (m-flood), Land-cover change (g-landcover), Land use map (m-landuse), Figure-ground map (m-footprints), 3D city model (g-city3d), Suitability map (m-suitability), Space-time cube map (m-stcube), Globe with links (m-globe), Projection comparison (m-projections)

## Area maps

### Choropleth map `m-choro`
- Use: Rates, shares or averages by area.
- Find: area boundaries, one rate, share or average for each area, the join key and the coordinate system.
- Arrange: Five classes with round breaks on one light-to-dark ramp, thin borders, an equal-area projection and a stepped color bar with units. Missing areas in gray.
- Watch: Map rates, not raw counts. Say how you classed the data and which year the boundaries are from.
- Example: Choropleth of the rate per 1,000 people by US county. 5 classes on one light-to-dark yellow to dark red ramp with round breaks at 15, 30, 45 and 60. Hairline white county borders, thin dark state borders on top. Albers equal-area projection, Alaska and Hawaii as insets. Stepped color bar with the breaks labeled below the map.

### Change map `m-diverge`
- Use: Increase and decrease, or above and below a reference.
- Find: area boundaries and a signed change, or a value and its reference.
- Arrange: A two-sided ramp centered on zero or on the reference, a neutral middle class, equal class widths on both sides, signed labels.
- Watch: Keep the two sides symmetric. An off-center midpoint makes a small change look large.
- Example: Map of change in tree cover in percent by US state. Diverging ramp from brown through near-white to teal, centered on zero, with a neutral middle class from -2 to +2. Print the signed value inside areas that are large enough. Thin gray borders, stepped color bar with signed labels.

### Bivariate map `c-bivar`
- Use: Two variables and where they coincide.
- Find: area boundaries and two variables for each area.
- Arrange: Tertiles of both in a 3 by 3 palette with a square legend and labeled directions.
- Watch: Readers need help. Name two or three key areas in the text.
- Example: Bivariate choropleth of surface heat and income by census tract. Tertiles of each, 3 by 3 palette mixing pink and teal, white borders. Square legend with arrows for the increasing direction of each variable.

### Typology map `m-types`
- Use: Clusters, land types or dominant categories.
- Find: area boundaries and one category for each area, with a short definition of each category.
- Arrange: One muted color for each type, thin white borders, a legend with name, count and a short description.
- Watch: Use at most seven colors. Name types by what defines them, not by a judgment.
- Example: Map of 5 neighborhood types for districts in New York City. One distinct muted color per type, thin white borders, darker outline for boroughs. Legend on the left with a bold name, the count in brackets and a two- or three-word description for each type. 10 km scale bar.

### Maps by group `m-multiples`
- Use: One place compared across groups, hours or scenarios.
- Find: area boundaries and one variable for each group, hour or scenario.
- Arrange: Small maps of the same extent in a grid, one set of classes, one shared color bar, a short label on each.
- Watch: Never let each panel have its own color scale.
- Example: Six small choropleths of visits per 100 people in New York City: children, adults, older adults, morning, midday, evening. Two rows of three, same extent, same 5 classes, one shared color bar below. Bold short label at the upper left of each. No borders between districts, thin borough outline.

### World map `m-world`
- Use: Global comparisons by country.
- Find: country codes and one value for each country.
- Arrange: An equal-area world projection, five classes, gray for no data, light graticule, one-row legend.
- Watch: Use an equal-area projection. Check your journal's policy on borders and place names.
- Example: World choropleth of index score by country in the Equal Earth projection, without Antarctica. 5 yellow to dark green classes, countries without data in gray, thin white borders, pale blue ocean with a light graticule. One-row legend below.

### Class break comparison `m-classes`
- Use: Showing that the message does not depend on the class method.
- Find: area boundaries and one variable.
- Arrange: The same map under four class methods in a row, the same colors, and a histogram with the breaks under each.
- Watch: Pick the final method for a reason and state it. Do not pick the most dramatic map.
- Example: Four small choropleths of the same variable for California counties, side by side. Class breaks: equal steps, quantiles, natural breaks, standard deviation. Same 5-color ramp. Under each map, a histogram colored by class with red lines at the breaks.

### Map with uncertainty `m-uncertain`
- Use: Survey estimates and model output.
- Find: area boundaries, an estimate and its standard error, interval or coefficient of variation.
- Arrange: The estimate as color, thin hatching where uncertainty passes a stated limit, and a legend for both.
- Watch: Hatching marks low reliability, not a high or low value. Say so in the caption.
- Example: Choropleth of rate per 1,000 by county in New York State in 5 blue classes. Overlay thin diagonal hatching where the coefficient of variation is above 22%. Legend with the classes and one hatched key that states the threshold and the count.

### Case area map `m-highlight`
- Use: Introducing the places that a study compares.
- Find: area boundaries, the names of the case areas and a reason for each.
- Arrange: All areas in pale gray, case areas in distinct colors, leader lines to a label column with name and reason.
- Watch: Leaders must not cross. Order the labels from north to south.
- Example: Map of California counties in pale gray with 5 case counties filled in five distinct colors. A thin leader line from each to a label column on the right: bold name in the same color and a short gray note on why it was chosen. No other labels.

### Dasymetric map `m-dasymetric`
- Use: Densities where large parts of an area are empty.
- Find: totals by area, and a finer layer that shows where people or activity can be.
- Arrange: Two maps with the same classes: the plain area average, and the total spread over the usable cells only.
- Watch: State the layer that defined the lived-in cells and check that totals still match.
- Example: Two maps of population density for New York City. Left: one average for each borough. Right: the same totals spread only over lived-in grid cells, empty cells in light gray. Same color classes, one legend, short bold titles.

### Counts and rates in hexagons `g-hexrate`
- Use: Showing why the denominator matters.
- Find: event and exposure points or counts.
- Arrange: Two maps on one hexagon grid, count and rate, with a minimum count for the rate.
- Watch: Say how small cells were handled.
- Example: Two hexagon maps on the same grid. Left: count of crashes. Right: crashes per 100 trips. Hide cells with fewer than 8 trips. A plain title over each.

### Cartogram pair `g-cartogram`
- Use: Elections, health and other results about people.
- Find: boundaries, a size variable and a value to color.
- Arrange: The ordinary map and the cartogram side by side with the same colors.
- Watch: Readers need the ordinary map beside it.
- Example: Two panels, same colors. Left: ordinary map of support for the plan. Right: Dorling cartogram with circles sized by population and kept near their true place.

### Tile grid map `m-tilegrid`
- Use: Every region needs equal visual weight.
- Find: one value for each region and a published tile layout for these regions.
- Arrange: Equal squares near real positions, short codes in the middle, five classes, a stepped color bar.
- Watch: Positions are approximate. Do not use it for questions about distance or borders.
- Example: Tile grid map of US states: one equal square for each, placed near its real position, two-letter code in the middle. Fill in 5 blue classes of share in percent. White gaps, white text on dark tiles, stepped color bar below.

### 3D prism map `m-prism`
- Use: Strong peaks in a talk or a graphical abstract.
- Find: area boundaries and one non-negative density.
- Arrange: An oblique view with height and color for the same value, darker side walls, a small color bar, a view angle that hides the least.
- Watch: Tall areas hide what is behind them. Add a flat map if exact reading matters.
- Example: Oblique 3D map of New York City districts. Extrude each district by jobs per hectare and color it by the same value from cream to dark red. Side walls one shade darker, thin white top edges, no ground texture. Small horizontal color bar at the upper left.

### Map time slices `g-timeslices`
- Use: Patterns that move through the day or year.
- Find: areas or a grid with values at several times.
- Arrange: Maps in time order on one color scale, with the time above each.
- Watch: Use one scale for all, or the change is lost.
- Example: Small-multiple maps of visitors per hectare at 06:00, 09:00, 12:00, 15:00, 18:00 and 21:00. One shared color scale, time above each map, thin borders.

### Local clusters (LISA) `g-lisa`
- Use: Hot spots, cold spots and spatial outliers.
- Find: area boundaries, one variable, the neighbor rule and the permutation count.
- Arrange: Cluster map and Moran scatter plot in the same four colors, with gray for not significant.
- Watch: Correct for many tests or say that you did not.
- Example: Left: map of local Moran clusters for the variable: high near high, low near low, outliers, not significant in gray. Right: Moran scatter plot with the global value. Use 499 permutations and p below 0.05.

### Local coefficient maps `g-gwrmap`
- Use: Where a relation is strong, weak or reversed.
- Find: local coefficients, their standard errors or p-values, and boundaries.
- Arrange: One map per predictor on a shared diverging scale, hatching where not significant.
- Watch: Local estimates overlap. Neighbors are not independent.
- Example: Small-multiple maps of local coefficients for tree canopy and building height. One shared diverging scale centered on zero. Hatch areas that are not significant.

## Network and flow maps

### Street hierarchy map `m-streets`
- Use: Study areas, walkability and network data.
- Find: street lines with a class field, and water and parks if available.
- Arrange: Width and color by class, important classes on top, pale water and parks, boxed legend, scale bar.
- Watch: Credit OpenStreetMap if the streets come from it.
- Example: Street network of a 6 by 4 km city area drawn by class: motorway red 3.6 pt, arterial orange 2.8 pt, collector gray 1.4 pt, local street pale 0.6 pt. Pale water and parks below, no buildings. Boxed legend at the lower left, 1 km scale bar, north arrow.

### Traffic flow map `m-traffic`
- Use: Volume and speed on links.
- Find: street lines with a volume and a speed or delay for each link.
- Arrange: Width for volume, color for speed, slow links on top, a very light basemap, a legend for both.
- Watch: Red and green alone fail for some readers. Width gives the second cue here.
- Example: Street network where line width shows vehicles per hour and color shows speed as a percent of free flow, from dark red at 20 through yellow to green at 100. Draw slow links on top. Very light basemap. Legend with a color bar and three width samples.

### Desire line map `m-desire`
- Use: Large origin-destination tables.
- Find: an origin-destination table and the coordinates of each zone.
- Arrange: Straight lines for the strongest pairs only, width and brightness by volume, strong pairs on top, the cut-off in the caption.
- Watch: State the cut-off and the share of trips it keeps.
- Example: Straight lines between 172 district centers for the top 1,500 pairs by trips. Dark map, lines from deep blue through teal to pale yellow with width and opacity rising with volume. Draw strong pairs last. Small three-step line legend, 10 km scale bar.

### Hub-and-spoke network map `m-air`
- Use: Flights, freight, collaboration or supply links.
- Find: node coordinates, and pairs of nodes with a volume.
- Arrange: Curved translucent links with width by volume, hubs in one accent color, node size by total links, names for hubs only.
- Watch: Overlapping links look like one strong link. Keep them transparent and drop weak ones.
- Example: Map of US states in pale gray with 18 airports as dots and curved links between them. Link width shows daily flights, one blue at 40% opacity. 4 hubs in red with bold names, dot size by number of links. Name only the hubs and a few edge cities.

### Network community map `m-community`
- Use: Functional regions from trips, calls or trade.
- Find: an origin-destination table, zone boundaries and the clustering method with its settings.
- Arrange: One color for each community as pale fill and outline, node dots by total volume, strong inside links only.
- Watch: Results change with the resolution setting. Report it, and test other values.
- Example: Map of 8 travel communities found with modularity clustering on trips between districts. Pale fill and a solid outline in one color for each community. Dots at district centers sized by total trips. Thin lines for strong links inside a community only.

### Directional flow map `m-migration`
- Use: Who sends to whom, and how much.
- Find: pairs of places with a volume for each direction.
- Arrange: Tapered curved arrows that all bend to the same side, width by volume, color by origin or destination, small flows left out under a stated limit.
- Watch: More than about 15 arrows needs a matrix or small multiples.
- Example: Flow map of movers between US states with 9 curved arrows. Arrow width shows volume, color shows the origin, arrowheads clear and in proportion, all curves bend to the same side so that opposite flows separate. Pale gray states, bold origin names in the arrow color.

### Flow map `c-flowmap`
- Use: Movement between places.
- Find: origin and destination coordinates and a volume for each pair.
- Arrange: Curved lines with width scaled to volume, a width key, a simple base map. Drop flows below a stated threshold.
- Watch: Many origins and destinations turn to spaghetti. Filter or group.
- Example: Flow map from 8 districts to the main station. Curved lines, width proportional to trips, semi-transparent, small open dots at origins, red dot at the destination, simple boundary, line-width key with three sizes.

### Transit schematic `m-transit`
- Use: Line structure and transfers.
- Find: the stops in order for each line, and where lines meet.
- Arrange: Horizontal, vertical and 45-degree segments, even stop spacing, transfers as larger dots, horizontal names. Stop order must match the data.
- Watch: Distances are distorted. Do not measure on it, and do not copy a real agency's design.
- Example: Schematic transit map with 4 lines named 1 to 4. Only horizontal, vertical and 45-degree segments, rounded corners, 6 pt lines in red, blue, green, orange. White dots with a black outline for stations, larger ones for transfers. Horizontal station names clear of the lines. River as a pale blue band with 45-degree bends.

### Street network centrality `g-centrality`
- Use: Urban form and movement potential.
- Find: a cleaned street network that extends beyond the study area.
- Arrange: Line width and color by centrality, highest on top, no basemap.
- Watch: Edge effects are strong. Compute on a larger area.
- Example: Street network with line width and color by betweenness centrality, highest on top, dark for high. No basemap. Relative scale from 0 to 1.

### Isochrones on a network `g-isochrone`
- Use: Access to services.
- Find: the street network with speeds, and service locations.
- Arrange: Streets colored by time class from the nearest service, thin gray beyond the limit.
- Watch: State speed, barriers and time of day.
- Example: Street network colored by travel time to a clinic in 5-minute classes, computed by shortest path. Reachable streets thick, others thin gray. Large marker for the service, legend with minutes.

### Network service areas `m-service`
- Use: Who is closest to which facility.
- Find: a street network, facility locations and a distance or time limit.
- Arrange: Streets colored by the nearest facility along the network, thinner with distance, gray beyond the limit, lettered facilities.
- Watch: State the distance or time limit, the travel mode and the street data.
- Example: Street network colored by the nearest of 5 clinics along streets, not in a straight line. Lines get thinner with distance. Streets beyond 1 km in gray. Facilities as large lettered dots in the same colors. Boxed two-row legend.

### Route comparison map `m-routes`
- Use: Shortest against safest, greenest or coolest.
- Find: a street network with length and one quality value for each link, and start and end points.
- Arrange: The quality as a pale street color, two routes in contrasting colors and line types, length and quality for each in the legend.
- Watch: Give the cost function. The trade-off depends on the weight you chose.
- Example: Two routes between Start and End on a street network colored by shade share from sand to green. Shortest as a dashed red line, shadiest as a solid blue line, white edge around both. Boxed legend with length and percent shade for each route.

### Network at risk `m-exposure`
- Use: Flooding, closures and resilience.
- Find: a street or utility network and a hazard zone.
- Arrange: Links inside the zone in thick red, others thin and gray, the zone in a pale tint, affected length in the legend.
- Watch: Bridges cross the zone without flooding. Check them by hand.
- Example: Street network over a flood zone. Streets inside the zone in thick red, open streets in thin gray, zone in pale blue, water in mid blue. Boxed legend with the length in km of flooded streets. No basemap labels.

### River network and basin `m-rivers`
- Use: Catchments and stream order.
- Find: an elevation raster or stream lines with an order field, and the outlet.
- Arrange: Soft relief, streams with width and darkness by order, a basin outline and a marked outlet.
- Watch: Give the elevation data, the cell size and the area threshold for a stream.
- Example: Drainage basin with a soft hillshade in green to brown. Streams in blue, line width and darkness rising with Strahler order 1 to 5. Dark basin outline, red triangle at the outlet, order legend at the left.

## Point, surface and context maps

### Dot density map `m-dots`
- Use: Counts and mixing of groups.
- Find: counts by group and area, and a mask for places where nobody lives.
- Arrange: One dot for a round number of people, random positions inside the masked area, mixed drawing order, the dot value in the title.
- Watch: Dots are not addresses. Mask parks and water so that no one appears to live there.
- Example: Dot density map of 4 groups in New York City. One dot is 1,000 people, placed at random inside each district. Four clearly different colors, dots of equal size with no outline, drawn in mixed order. Pale land with a thin outline. State the dot value in the title.

### Proportional symbol map `m-symbols`
- Use: Totals at points or for areas.
- Find: point coordinates or area centers, and one total for each.
- Arrange: Circles with area proportional to the value, translucent, large ones at the back, a nested circle legend.
- Watch: Scale area, not radius. Check that small circles stay visible.
- Example: Map of Europe with a circle on each of 23 cities. Circle area is proportional to visitors in millions. One orange at 70% opacity with a white edge, large circles at the back. Name the largest cities. Nested circle legend for 100, 50 and 10.

### Points to density `g-kde`
- Use: Crime, crashes, sightings and visits.
- Find: event coordinates, the study boundary and the bandwidth.
- Arrange: Points and density side by side, same extent, units per area.
- Watch: Density follows population. Compare with a baseline.
- Example: Two panels, same extent. Left: event points. Right: kernel density with units per km², outline around the top 5% of the area. State the bandwidth.

### Surface temperature map `m-raster`
- Use: Continuous raster data such as heat, air quality or rain.
- Find: a single-band raster with its unit, date, cell size and coordinate system.
- Arrange: An even color map with limits at stated percentiles, masked water or clouds, sparse reference lines, a color bar with units.
- Watch: Surface temperature is not air temperature. Give the date and the time of overpass.
- Example: Raster map of surface temperature in °C at 30 m cells with the inferno color map, limits at the 1st and 99th percentile, pointed ends on the color bar. Mask water in pale gray. Thin translucent main streets, a short white name for the park, 1 km scale bar.

### Three-step locator map `m-locator`
- Use: Showing where the study is, from country to sites.
- Find: the country, region and study area boundaries, and the site coordinates.
- Arrange: Three linked panels from large to small, one accent for the next extent, frames that match exactly, a scale bar in the last.
- Watch: Each frame must match the extent of the next panel exactly.
- Example: Locator figure with three linked panels: a, the United States with New York State in blue; b, the state with New York City in blue; c, Brooklyn in orange with 14 sites as red dots. Red frames and thin red lines link each extent to the next panel. Scale bar in c.

### Contour map `m-contour`
- Use: Terrain, pressure and other smooth surfaces.
- Find: an elevation or other smooth raster.
- Arrange: Thin lines at a fixed interval, thicker labeled lines at every fifth step, spot heights, the interval in the legend.
- Watch: Do not smooth contours until they no longer match the spot heights.
- Example: Topographic contour map. Thin brown lines every 20 m, thicker labeled lines every 100 m, labels in line with the contour. Cream background, pale green below 560 m. Peaks as black triangles with height. Boxed legend and 1 km scale bar.

### Study area map `g-studyarea`
- Use: The first map in most geography papers.
- Find: the boundary, key features, sample sites, coordinate system and a wider region for context.
- Arrange: Main map with a locator inset, scale bar, north arrow and a legend of at most six items.
- Watch: State the projection and the data source and year.
- Example: Draw a study area map of the city with districts, the river, main roads and 16 sensors. Inset locator map at the upper left with a red box around the area. Scale bar, north arrow, short legend. Pale land, few colors, no satellite image behind the labels.

### Sampling site map `m-sites`
- Use: Field studies and sensor networks.
- Find: site coordinates, codes and one or two attributes, plus relief or a base map.
- Arrange: Colored dots on soft relief, leader lines to label columns, scale bar.
- Watch: Blur or shift locations of protected species and private homes.
- Example: Shaded relief of the basin with streams and 6 sampling sites as colored dots with white edges. Leader lines to two label columns, each with a bold site code and name and a gray second line for elevation and land cover. 5 km scale bar.

### Chart symbol map `m-pies`
- Use: Composition at a few places.
- Find: at most ten places with a total and shares for up to four categories.
- Arrange: Pies with area by total, the same slice order and colors, place names below, leaders where pies do not fit.
- Watch: Use it for at most about ten places and four slices. Otherwise use small bars.
- Example: Map of the 5 boroughs in pale gray with one pie on each. Slices: transit, car, walk or cycle, other. Pie area shows commuters. Same slice order and colors everywhere, white gaps, bold place names below.

### Spike map `m-spikes`
- Use: Very uneven counts at many places.
- Find: many points or area centers with very uneven counts.
- Arrange: Narrow triangles with height by count, drawn from north to south, a pale base map, a three-spike legend.
- Watch: Tall spikes cover places to the north. Say that height carries the value.
- Example: Spike map of events by US county. A narrow triangle on each county center, height proportional to the count in thousands, red outline with a pale red fill. Draw from north to south so that southern spikes sit in front. Pale state shapes, legend with three spikes.

### Interpolation with uncertainty `g-kriging`
- Use: Surfaces from sample points.
- Find: sample points with values, and the variogram model.
- Arrange: Variogram, prediction and standard error in a row, with the sample points on both maps.
- Watch: Never show the surface without its error.
- Example: Three panels for air temperature: variogram with fitted model, kriged surface with sample points, and its standard error in gray. Square panels, units on every scale.

### Terrain and profile `g-hillshade`
- Use: Elevation, slope and cross-sections.
- Find: an elevation raster with units and a line for the profile.
- Arrange: Hillshade with colors and contours, profile below, A and B marked on both.
- Watch: State the vertical exaggeration.
- Example: Hillshade of the DEM blended with an elevation color map, light from the northwest, contour every 200 m. Red line from A to B on the map, elevation profile below with the same colors and km on the x-axis.

### Terrain line map `m-terrainlines`
- Use: Covers, posters and overview of relief.
- Find: an elevation raster.
- Arrange: Evenly spaced profiles from north to south, each hiding those behind, color by elevation, a small color bar.
- Watch: Decorative. Values cannot be read off.
- Example: Stacked elevation profiles from north to south across the region, 46 lines, each hiding the ones behind it. Color along the line by elevation from teal through yellow to dark red. White background, no axes, small color bar with the lowest and highest elevation.

### Wind and flow field map `m-wind`
- Use: Wind, currents and other vector fields.
- Find: eastward and northward components on a grid, with height and time.
- Arrange: Streamlines with width and color by speed, pale land, a color bar with units. Use arrows on a grid if values must be read.
- Watch: Line spacing comes from the plotting method and has no meaning. Give height and time.
- Example: Streamline map of wind over the United States. Lines follow direction with small arrowheads. Width and color show speed in m/s from pale blue to purple. Pale state shapes below, bold H and L at pressure centers, horizontal color bar.

### Hazard zone map `m-flood`
- Use: Flood, fire, noise or landslide exposure.
- Find: hazard polygons or a depth raster, and the exposed buildings, people or roads.
- Arrange: Three to five classes from pale to dark, exposed objects in one accent color, counts in the legend.
- Watch: State the return period and the model. Modeled depth at one building is uncertain.
- Example: Flood map with 4 depth classes from pale to dark blue: under 0.5, 0.5 to 1, 1 to 2, over 2 m. Buildings inside the zone in red, others in light gray, streets in white. Boxed legend that also gives the number of buildings hit.

### Land-cover change `g-landcover`
- Use: Change between two dates.
- Find: two classified rasters with the same classes and their accuracy.
- Arrange: Two maps and one bar chart of change in points, same class colors throughout.
- Watch: Report accuracy. Small changes may be error.
- Example: Two classified maps of the same area, 2000 and 2025, same colors. Below, a bar per class with the change in percentage points and the start and end shares in the row name.

### Land use map `m-landuse`
- Use: Planning, zoning and urban structure.
- Find: parcel or block polygons with a land use code.
- Arrange: At most eight classes in the local planning colors, white street gaps, a legend with the share of area.
- Watch: These colors follow planning habits. Check the local standard first.
- Example: Block-level land use map with 7 classes: commercial red, mixed use orange, low-rise homes yellow, apartments brown, industrial purple, civic blue, park green. White gaps for streets, pale water. Legend at the right with one stacked bar for the share of area.

### Figure-ground map `m-footprints`
- Use: Urban form and density.
- Find: building polygons, and water if available.
- Arrange: Solid black buildings on white, nothing else, one frame for the area of interest, scale bar.
- Watch: It shows coverage only, not height or use.
- Example: Figure-ground map of a 6 by 4 km city area. Buildings solid black, everything else white, water in very pale gray. No streets, no names. One red frame around the study blocks with a small label and a 1 km scale bar.

### 3D city model `g-city3d`
- Use: Values that belong to buildings.
- Find: building footprints, heights and one value per building.
- Arrange: Extruded buildings with a color scale, and a plan view beside it if tall ones hide others.
- Watch: Tall buildings hide others. Add a plan view.
- Example: 3D view of extruded buildings colored by roof temperature. Heights to scale, light from one side, pale ground, camera at 34 degrees. Color bar with units, no labels on buildings.

### Suitability map `m-suitability`
- Use: Multi-criteria site selection.
- Find: the input layers, their direction and weights, and excluded land.
- Arrange: Small input maps with weights, an arrow, one large result map from low to high, an outline for the chosen top share.
- Watch: Weights drive the result. Show a second set of weights in the supplement.
- Example: Left: three small input layers, heat × 0.5, density × 0.3, need × 0.2, each with its own ramp. Arrow to a large result map from low to high in pale to dark green. Red outline around the top 5% of area. Excluded land in gray.

### Space-time cube map `m-stcube`
- Use: Event clusters that move or appear at set hours.
- Find: event coordinates with a time stamp, and a cluster label if any.
- Arrange: A street map as the base, time as height, clusters in distinct colors, noise in gray, shadows on the base.
- Watch: 3D hides points. Add a map and a timeline beside it for exact reading.
- Example: 3D cube over a street map. The base is a 6 by 4 km city area, the vertical axis is time of day from 0:00 to 24:00. Events as small dots, 3 clusters in distinct colors and scattered events in gray. Faint shadows of the dots on the base map. Thin cube edges, time labels on one edge.

### Globe with links `m-globe`
- Use: Global networks and partner sites.
- Find: place coordinates, and pairs with a volume if any.
- Arrange: An orthographic view centered on the main region, muted land, lifted arcs with width by volume, names at the dots.
- Watch: Half the world is hidden. Use a flat map if every site must show.
- Example: Orthographic globe centered on 35° W, 22° N. Muted green land, pale blue ocean, white graticule. Red arcs lifted slightly off the surface between 7 cities, width by number of projects. White dots with black edges and bold names. Line legend at the right.

### Projection comparison `m-projections`
- Use: Teaching, or defending a projection choice.
- Find: world land polygons and the projections to compare.
- Arrange: Small world maps with equal circles from the globe on each, and one line on what each projection keeps.
- Watch: The circles must have equal size on the globe, not on the page.
- Example: Four small world maps in gray: Mercator, Equal Earth, Robinson, plate carrée. Equal circles on the globe drawn on each map in translucent orange, so that distortion shows. Bold name and one gray line on what each keeps or loses.

