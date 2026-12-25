# Geography and GIS

## Study area map

<img src="../img/g-studyarea.webp" width="480" alt="Study area map demo">

The first map in most geography papers.

**Structure for your own material**

- Find: the boundary, key features, sample sites, coordinate system and a wider region for context.
- Arrange: Main map with a locator inset, scale bar, north arrow and a legend of at most six items.

**Demo prompt**

> Draw a study area map of the city with districts, the river, main roads and 16 sensors. Inset locator map at the upper left with a red box around the area. Scale bar, north arrow, short legend. Pale land, few colors, no satellite image behind the labels.

**With blanks**

> Draw a study area map of [place] with [features]. Inset locator map at the upper left with a red box around the area. Scale bar, north arrow, short legend. Pale land, few colors, no satellite image behind the labels.

**Watch out:** State the projection and the data source and year.

## GIS workflow

<img src="../img/g-workflow.webp" width="480" alt="GIS workflow demo">

Methods sections that join several spatial datasets.

**Structure for your own material**

- Find: each dataset with its source and resolution, each processing step, the join and the outputs.
- Arrange: Datasets left, preparation in the middle, join, then outputs. Print the unit or cell size at the join.

**Demo prompt**

> Draw a GIS workflow from left to right. Sources with icons: surface heat raster, census tracts, place visits. Preparation: reproject and resample; clean and rasterize; snap to hexagons. All meet in a spatial join, which feeds a spatial model and an exposure map.

**With blanks**

> Draw a GIS workflow from left to right. Sources with icons: [sources]. Preparation: [steps]. All meet in [the join], which feeds [outputs].

**Watch out:** Write the cell size or unit at the join.

## GeoAI architecture

<img src="../img/g-geoai.webp" width="480" alt="GeoAI architecture demo">

Models that fuse images, movement, text and location.

**Structure for your own material**

- Find: the input types, encoders, fusion method, location encoding, training objective and tasks.
- Arrange: Inputs with icons left, one encoder each, fusion in the middle, tasks right. Mark frozen parts.

**Demo prompt**

> Draw a multimodal GeoAI architecture. Inputs with icons: satellite images, street views, mobility traces, place text. One encoder per input. Fusion block with location encoding. One place vector as colored cells. Heads: population, heat risk, land use.

**With blanks**

> Draw a multimodal GeoAI architecture. Inputs with icons: [inputs]. One encoder per input. Fusion block with [location encoding]. One place vector as colored cells. Heads: [tasks].

**Watch out:** Say which encoders are frozen and which are trained.

## Remote sensing geometry

<img src="../img/g-sensing.webp" width="480" alt="Remote sensing geometry demo">

How a sensor sees the ground.

**Structure for your own material**

- Find: the sensor type, energy source, view angle, swath, resolution and surfaces.
- Arrange: Side view with energy source, atmosphere, ground and sensor. Number the energy path.

**Demo prompt**

> Draw the geometry of passive optical sensing. Sun at the upper left, sensor at the upper right with a translucent view cone and its swath on the ground. Arrows for incoming, scattered, and reflected and emitted energy, through a labeled atmosphere. Ground: trees, buildings, water.

**With blanks**

> Draw the geometry of [passive optical sensing]. Sun at the upper left, sensor at the upper right with a translucent view cone and its swath on the ground. Arrows for incoming, scattered, and reflected and emitted energy, through a labeled atmosphere. Ground: [surfaces].

**Watch out:** For radar or lidar, the energy starts at the sensor.

## Observation platforms

<img src="../img/g-platforms.webp" width="480" alt="Observation platforms demo">

Comparing sensors by height, coverage and timing.

**Structure for your own material**

- Find: the platforms, their heights, coverage, resolution and revisit time.
- Arrange: A vertical height scale with one row per platform and two arrows for the trade-off.

**Demo prompt**

> Draw a vertical scale of observation platforms with badge icons: satellite 700 km, aircraft 1 to 5 km, drone 100 m, street images 2.5 m, wearable on the body. Beside each: what it covers and how often. Two opposite arrows: wider view, finer detail.

**With blanks**

> Draw a vertical scale of observation platforms with badge icons: [platforms]. Beside each: what it covers and how often. Two opposite arrows: wider view, finer detail.

**Watch out:** Heights are typical values. Give yours.

## Raster and vector

<img src="../img/g-rastervector.webp" width="480" alt="Raster and vector demo">

Teaching, and explaining a conversion step.

**Structure for your own material**

- Find: the features to show, their geometry type, and the cell size.
- Arrange: The same extent twice with shared colors. Derive the raster from the vector.

**Demo prompt**

> Draw the same small landscape twice: a river, a forest, a road, an L-shaped building and one well. Left as vector shapes with visible vertices. Right as an 18 by 18 raster grid. Same extent, same colors, one legend.

**With blanks**

> Draw the same small landscape twice: [features]. Left as vector shapes with visible vertices. Right as an [18 by 18] raster grid. Same extent, same colors, one legend.

**Watch out:** Compute the raster from the vector, do not redraw it.

## Resolution comparison

<img src="../img/g-resolution.webp" width="480" alt="Resolution comparison demo">

What is lost when cells get larger.

**Structure for your own material**

- Find: the finest dataset and the cell sizes to compare.
- Arrange: Same extent side by side, resampled from the finest one, with cell counts and what is lost.

**Demo prompt**

> Show one scene at 1 m, 5 m and 15 m, side by side, same extent. Average the finest version to make the others. Under each: number of cells and what can still be seen. Arrow from more detail to less.

**With blanks**

> Show one scene at [three cell sizes], side by side, same extent. Average the finest version to make the others. Under each: number of cells and [what disappears]. Arrow from more detail to less.

**Watch out:** Use the resampling method of your study.

## Zoning effect (MAUP)

<img src="../img/g-maup.webp" width="480" alt="Zoning effect (MAUP) demo">

Results that change with the units of analysis.

**Structure for your own material**

- Find: point or fine-unit data and at least two zonings of the same area.
- Arrange: The same data under each zoning with one shared color scale and the range of rates printed.

**Demo prompt**

> Draw the same 90 points, some ill under three zonings: 4 squares, 4 strips, 16 squares. Shade zones by computed rate on one shared scale. Print the lowest and highest rate under each map.

**With blanks**

> Draw the same [90 people] under three zonings: [zonings]. Shade zones by computed rate on one shared scale. Print the lowest and highest rate under each map.

**Watch out:** Tiny zones give unstable rates. Show the counts.

## Spatial autocorrelation

<img src="../img/g-autocorr.webp" width="480" alt="Spatial autocorrelation demo">

Explaining what Moran's I measures.

**Structure for your own material**

- Find: a variable on areas or a grid and the neighbor definition.
- Arrange: The observed map beside clustered and random references, with Moran's I computed for each.

**Demo prompt**

> Draw three 8 by 8 grids: clustered, random and dispersed. Compute Moran's I for each with rook neighbors and print it. Mark the three values on a line from +1 to −1.

**With blanks**

> Draw three [8 by 8] grids: clustered, random and dispersed. Compute Moran's I for each with [rook] neighbors and print it. Mark the three values on a line from +1 to −1.

**Watch out:** Name the neighbor rule. The value depends on it.

## Spatial cross-validation

<img src="../img/g-spatialcv.webp" width="480" alt="Spatial cross-validation demo">

Why a random split overstates accuracy.

**Structure for your own material**

- Find: sample locations, the split method, block size and scores under both splits.
- Arrange: Two maps with the same points. Put my measured scores below each.

**Demo prompt**

> Draw the same map points twice. Left: random split with test points among training points. Right: 4 by 4 blocks with whole blocks held out. Same colors, one legend, one plain sentence under each on what the score means.

**With blanks**

> Draw the same map points twice. Left: random split with test points among training points. Right: [4 by 4] blocks with whole blocks held out. Same colors, one legend, one plain sentence under each on what the score means.

**Watch out:** Choose the block size from the range of autocorrelation.

## Local regression idea

<img src="../img/g-localreg.webp" width="480" alt="Local regression idea demo">

Introducing GWR and other local models.

**Structure for your own material**

- Find: the variables, bandwidth or kernel, and two places with different slopes.
- Arrange: A map with two kernels linked to two scatter plots on the same axes.

**Demo prompt**

> Draw a point map with two circular kernels, points inside scaled by weight. Dashed arrows lead to two small scatter plots with fitted lines: West: canopy cools a lot; East: canopy cools little. Same axes in both.

**With blanks**

> Draw a point map with two circular kernels, points inside scaled by weight. Dashed arrows lead to two small scatter plots with fitted lines: [places]. Same axes in both.

**Watch out:** Explain how the bandwidth was chosen.

## Buffer and network access

<img src="../img/g-access.webp" width="480" alt="Buffer and network access demo">

Straight-line distance against real travel.

**Structure for your own material**

- Find: the origins, services, street network, barriers, mode and limit.
- Arrange: Buffer and network reach side by side with the same limit. Print how many services each counts.

**Demo prompt**

> Draw a street grid with a river and two bridges twice. Left: a circle of five blocks around home. Right: streets reachable within the same distance, computed on the network. Fill the parks that count as near and print both totals.

**With blanks**

> Draw a street grid with [a barrier] twice. Left: a circle of [five blocks] around home. Right: streets reachable within the same distance, computed on the network. Fill the [parks] that count as near and print both totals.

**Watch out:** Name the travel mode and speed.

## From GPS points to activity space

<img src="../img/g-trajectory.webp" width="480" alt="From GPS points to activity space demo">

Mobility methods.

**Structure for your own material**

- Find: timestamped points and the rules for stays, trips and home.
- Arrange: Four stages from one simulated trace, with the rule printed under each stage.

**Demo prompt**

> Draw four panels from one trace: raw GPS points, stay points, trips, activity space. Icons mark home, work, shop. State the rule for a stay: 20 minutes within 100 m. Ellipse for the activity space.

**With blanks**

> Draw four panels from one trace: [stages]. Icons mark [places]. State the rule for a stay: [rule]. Ellipse for the activity space.

**Watch out:** Never plot a real person's home. Simulate the trace.

## Gravity and distance decay

<img src="../img/g-gravity.webp" width="480" alt="Gravity and distance decay demo">

Spatial interaction theory.

**Structure for your own material**

- Find: places with sizes, distances or costs, and observed flows if there are any.
- Arrange: A network with scaled links, and the decay curve fitted to my data.

**Demo prompt**

> Two panels. Left: three places sized by population, link width by expected flow. Right: distance decay curves for flights, commuting, walking, bare axes named Distance and Interaction, one dash pattern each.

**With blanks**

> Two panels. Left: [three towns] sized by population, link width by expected flow. Right: distance decay curves for [modes], bare axes named Distance and Interaction, one dash pattern each.

**Watch out:** Give the decay function if you estimate it.

## Types of spatial diffusion

<img src="../img/g-diffusion.webp" width="480" alt="Types of spatial diffusion demo">

How ideas, diseases or innovations spread.

**Structure for your own material**

- Find: what spreads, where it starts, when it arrives and by which channel.
- Arrange: One panel per type that applies, dots shaded by time, arrows for direction.

**Demo prompt**

> Three panels: expansion, relocation and hierarchical diffusion. Dots shaded by time, arrows for direction. One example each: a rumor, a migrating group, a fashion.

**With blanks**

> Three panels: expansion, relocation and hierarchical diffusion. Dots shaded by time, arrows for direction. One example each: [examples].

**Watch out:** Real cases mix the types.

## Central place pattern

<img src="../img/g-centralplace.webp" width="480" alt="Central place pattern demo">

Settlement and service hierarchies.

**Structure for your own material**

- Find: settlements by rank, their services and market areas.
- Arrange: A regular lattice, or my real places with Voronoi market areas. Dot size by rank.

**Demo prompt**

> Draw a central place lattice. Small hexagons around villages, larger ones around towns, one bold hexagon for the city. Dot size by rank. Short note: higher places offer more and serve a wider market.

**With blanks**

> Draw a central place lattice. Small hexagons around villages, larger ones around towns, one bold hexagon for the city. Dot size by rank. Short note: [note].

**Watch out:** It assumes a flat, uniform plain.

## Classic city models

<img src="../img/g-citymodels.webp" width="480" alt="Classic city models demo">

Urban geography teaching and reviews.

**Structure for your own material**

- Find: the zones in my city and which model they resemble.
- Arrange: The classic models in a row and my city beside them, in the same colors.

**Demo prompt**

> Draw three schematic city models side by side: concentric zones (Burgess, 1925), sectors (Hoyt, 1939), multiple nuclei (Harris and Ullman, 1945). Same five land uses and colors in all, one legend.

**With blanks**

> Draw three schematic city models side by side: concentric zones (Burgess, 1925), sectors (Hoyt, 1939), multiple nuclei (Harris and Ullman, 1945). Same five land uses and colors in all, one legend.

**Watch out:** They describe US cities of their time. Say so.

## Urban heat profile

<img src="../img/g-heatprofile.webp" width="480" alt="Urban heat profile demo">

Heat islands and other transects.

**Structure for your own material**

- Find: values along a line and the land use under each part.
- Arrange: Skyline or land-use strip below, measured curve with its range above, shared horizontal axis.

**Demo prompt**

> Draw a transect from rural, suburb, downtown, park, business, rural. Skyline below, evening air temperature curve above on the same horizontal axis. Dip over the park. Label it as illustrative.

**With blanks**

> Draw a transect from [rural to downtown to rural]. Skyline below, evening air temperature curve above on the same horizontal axis. Dip over the park. Label it as [illustrative].

**Watch out:** Replace the curve with measurements when you have them.

## Landscape process section

<img src="../img/g-watercycle.webp" width="480" alt="Landscape process section demo">

Hydrology and Earth science processes.

**Structure for your own material**

- Find: the stores, the flows between them, and amounts if I give any.
- Arrange: A landscape section with labeled arrows. Scale the arrow width only if I give amounts.

**Demo prompt**

> Draw a landscape cross-section of the water cycle from mountain to lake. Arrows and labels for rain and snow, runoff, soaking in, groundwater flow, evaporation, transpiration, moving clouds. Dashed arrows below ground, solid above.

**With blanks**

> Draw a landscape cross-section of [the water cycle] from mountain to lake. Arrows and labels for [processes]. Dashed arrows below ground, solid above.

**Watch out:** Arrow width suggests amount. Keep it equal or scale it.

## Street view analysis

<img src="../img/g-streetview.webp" width="480" alt="Street view analysis demo">

Turning street images into variables.

**Structure for your own material**

- Find: example images, class labels and the shares per class.
- Arrange: Image, mask and stacked bar in the same colors. Use an image I may publish.

**Demo prompt**

> Draw three parts. Left: a street image. Middle: the same scene as class colors. Below: one stacked bar with the share of building, trees, sky, road, sidewalk, cars and people. Same colors in mask and bar.

**With blanks**

> Draw three parts. Left: a street image. Middle: the same scene as class colors. Below: one stacked bar with the share of [classes]. Same colors in mask and bar.

**Watch out:** Blur faces and plates in real images.

## Digital twin

<img src="../img/g-digitaltwin.webp" width="480" alt="Digital twin demo">

City models linked to live data.

**Structure for your own material**

- Find: the real system, the sensors, the model, the update rate and what comes back.
- Arrange: The real place and its wireframe side by side with one arrow each way.

**Demo prompt**

> Draw an isometric city block next to its wireframe twin. Orange arrow to the twin: sensors stream. Green arrow back: tested actions return. Small line icons under each: heat, traffic, water; forecast, what if, alerts.

**With blanks**

> Draw an isometric city block next to its wireframe twin. Orange arrow to the twin: [data in]. Green arrow back: [actions out]. Small line icons under each: [topics].

**Watch out:** Without the return arrow it is only a 3D model.

## Terrain and profile

<img src="../img/g-hillshade.webp" width="480" alt="Terrain and profile demo">

Elevation, slope and cross-sections.

**Structure for your own material**

- Find: an elevation raster with units and a line for the profile.
- Arrange: Hillshade with colors and contours, profile below, A and B marked on both.

**Demo prompt**

> Hillshade of the DEM blended with an elevation color map, light from the northwest, contour every 200 m. Red line from A to B on the map, elevation profile below with the same colors and km on the x-axis.

**With blanks**

> Hillshade of [the DEM] blended with an elevation color map, light from the northwest, contour every [200 m]. Red line from A to B on the map, elevation profile below with the same colors and km on the x-axis.

**Watch out:** State the vertical exaggeration.

## Spectral signatures

<img src="../img/g-spectral.webp" width="480" alt="Spectral signatures demo">

Why bands separate surfaces.

**Structure for your own material**

- Find: wavelength and reflectance for each surface, and the sensor's bands.
- Arrange: Curves with direct names over pale band bars. Give the source of the spectra.

**Demo prompt**

> Reflectance against wavelength from 400 to 2,400 nm for leaves, dry soil, pavement, water. Pale vertical bars for blue, green, red, NIR, SWIR 1, SWIR 2. Names on the curves, one dash pattern each.

**With blanks**

> Reflectance against wavelength from [400 to 2,400 nm] for [surfaces]. Pale vertical bars for [sensor bands]. Names on the curves, one dash pattern each.

**Watch out:** The demo curves are schematic. Use a spectral library.

## Vegetation time series

<img src="../img/g-ndvi.webp" width="480" alt="Vegetation time series demo">

Phenology, drought, fire and recovery.

**Structure for your own material**

- Find: dates, index values, quality flags and events.
- Arrange: Dots for clear dates, a smoothed line, shaded seasons, dashed lines for events.

**Demo prompt**

> NDVI from 2019 to 2024 for one site. Clear observations as dots, cloudy ones as gray crosses, smoothed line on top, growing seasons shaded. Dashed red line at the fire.

**With blanks**

> NDVI from [2019 to 2024] for [one site]. Clear observations as dots, cloudy ones as gray crosses, smoothed line on top, growing seasons shaded. Dashed red line at [event].

**Watch out:** Name the sensor, the filter and the smoothing.

## Land-cover change

<img src="../img/g-landcover.webp" width="480" alt="Land-cover change demo">

Change between two dates.

**Structure for your own material**

- Find: two classified rasters with the same classes and their accuracy.
- Arrange: Two maps and one bar chart of change in points, same class colors throughout.

**Demo prompt**

> Two classified maps of the same area, 2000 and 2025, same colors. Below, a bar per class with the change in percentage points and the start and end shares in the row name.

**With blanks**

> Two classified maps of the same area, [2000 and 2025], same colors. Below, a bar per class with the change in percentage points and the start and end shares in the row name.

**Watch out:** Report accuracy. Small changes may be error.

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

## Points to density

<img src="../img/g-kde.webp" width="480" alt="Points to density demo">

Crime, crashes, sightings and visits.

**Structure for your own material**

- Find: event coordinates, the study boundary and the bandwidth.
- Arrange: Points and density side by side, same extent, units per area.

**Demo prompt**

> Two panels, same extent. Left: event points. Right: kernel density with units per km², outline around the top 5% of the area. State the bandwidth.

**With blanks**

> Two panels, same extent. Left: [events] points. Right: kernel density with units per km², outline around the top [5%] of the area. State the bandwidth.

**Watch out:** Density follows population. Compare with a baseline.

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

## Interpolation with uncertainty

<img src="../img/g-kriging.webp" width="480" alt="Interpolation with uncertainty demo">

Surfaces from sample points.

**Structure for your own material**

- Find: sample points with values, and the variogram model.
- Arrange: Variogram, prediction and standard error in a row, with the sample points on both maps.

**Demo prompt**

> Three panels for air temperature: variogram with fitted model, kriged surface with sample points, and its standard error in gray. Square panels, units on every scale.

**With blanks**

> Three panels for [variable]: variogram with fitted model, kriged surface with sample points, and its standard error in gray. Square panels, units on every scale.

**Watch out:** Never show the surface without its error.

## Origin-destination matrix

<img src="../img/g-odmatrix.webp" width="480" alt="Origin-destination matrix demo">

Flows among a limited number of zones.

**Structure for your own material**

- Find: origin, destination and volume for each pair.
- Arrange: A matrix ordered by geography, values in the cells, square-root color scale.

**Demo prompt**

> Matrix of trip shares between 6 zones, origins down, destinations across. Sequential colors on a square-root scale, value in each cell, zones ordered from the center outward.

**With blanks**

> Matrix of [trip shares] between [6 zones], origins down, destinations across. Sequential colors on a square-root scale, value in each cell, zones ordered from the center outward.

**Watch out:** Within-zone trips dominate. Consider hiding the diagonal.

## Isochrones on a network

<img src="../img/g-isochrone.webp" width="480" alt="Isochrones on a network demo">

Access to services.

**Structure for your own material**

- Find: the street network with speeds, and service locations.
- Arrange: Streets colored by time class from the nearest service, thin gray beyond the limit.

**Demo prompt**

> Street network colored by travel time to a clinic in 5-minute classes, computed by shortest path. Reachable streets thick, others thin gray. Large marker for the service, legend with minutes.

**With blanks**

> Street network colored by travel time to [a clinic] in [5-minute] classes, computed by shortest path. Reachable streets thick, others thin gray. Large marker for the service, legend with minutes.

**Watch out:** State speed, barriers and time of day.

## Street network centrality

<img src="../img/g-centrality.webp" width="480" alt="Street network centrality demo">

Urban form and movement potential.

**Structure for your own material**

- Find: a cleaned street network that extends beyond the study area.
- Arrange: Line width and color by centrality, highest on top, no basemap.

**Demo prompt**

> Street network with line width and color by betweenness centrality, highest on top, dark for high. No basemap. Relative scale from 0 to 1.

**With blanks**

> Street network with line width and color by [betweenness] centrality, highest on top, dark for high. No basemap. Relative scale from 0 to 1.

**Watch out:** Edge effects are strong. Compute on a larger area.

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

## 3D city model

<img src="../img/g-city3d.webp" width="480" alt="3D city model demo">

Values that belong to buildings.

**Structure for your own material**

- Find: building footprints, heights and one value per building.
- Arrange: Extruded buildings with a color scale, and a plan view beside it if tall ones hide others.

**Demo prompt**

> 3D view of extruded buildings colored by roof temperature. Heights to scale, light from one side, pale ground, camera at 34 degrees. Color bar with units, no labels on buildings.

**With blanks**

> 3D view of extruded buildings colored by [value]. Heights to scale, light from one side, pale ground, camera at [34 degrees]. Color bar with units, no labels on buildings.

**Watch out:** Tall buildings hide others. Add a plan view.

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
