# Point, surface and context maps

## Dot density map

<img src="../img/m-dots.webp" width="480" alt="Dot density map demo">

Counts and mixing of groups.

**Structure for your own material**

- Find: counts by group and area, and a mask for places where nobody lives.
- Arrange: One dot for a round number of people, random positions inside the masked area, mixed drawing order, the dot value in the title.

**Demo prompt**

> Dot density map of 4 groups in New York City. One dot is 1,000 people, placed at random inside each district. Four clearly different colors, dots of equal size with no outline, drawn in mixed order. Pale land with a thin outline. State the dot value in the title.

**With blanks**

> Dot density map of [4 groups] in [New York City]. One dot is [1,000 people], placed at random inside [each district]. Four clearly different colors, dots of equal size with no outline, drawn in mixed order. Pale land with a thin outline. State the dot value in the title.

**Watch out:** Dots are not addresses. Mask parks and water so that no one appears to live there.

## Proportional symbol map

<img src="../img/m-symbols.webp" width="480" alt="Proportional symbol map demo">

Totals at points or for areas.

**Structure for your own material**

- Find: point coordinates or area centers, and one total for each.
- Arrange: Circles with area proportional to the value, translucent, large ones at the back, a nested circle legend.

**Demo prompt**

> Map of Europe with a circle on each of 23 cities. Circle area is proportional to visitors in millions. One orange at 70% opacity with a white edge, large circles at the back. Name the largest cities. Nested circle legend for 100, 50 and 10.

**With blanks**

> Map of [Europe] with a circle on each of [23 cities]. Circle area is proportional to [visitors in millions]. One orange at 70% opacity with a white edge, large circles at the back. Name the largest cities. Nested circle legend for [100, 50 and 10].

**Watch out:** Scale area, not radius. Check that small circles stay visible.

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

## Surface temperature map

<img src="../img/m-raster.webp" width="480" alt="Surface temperature map demo">

Continuous raster data such as heat, air quality or rain.

**Structure for your own material**

- Find: a single-band raster with its unit, date, cell size and coordinate system.
- Arrange: An even color map with limits at stated percentiles, masked water or clouds, sparse reference lines, a color bar with units.

**Demo prompt**

> Raster map of surface temperature in °C at 30 m cells with the inferno color map, limits at the 1st and 99th percentile, pointed ends on the color bar. Mask water in pale gray. Thin translucent main streets, a short white name for the park, 1 km scale bar.

**With blanks**

> Raster map of [surface temperature in °C] at [30 m] cells with the [inferno] color map, limits at the 1st and 99th percentile, pointed ends on the color bar. Mask water in pale gray. Thin translucent main streets, a short white name for [the park], 1 km scale bar.

**Watch out:** Surface temperature is not air temperature. Give the date and the time of overpass.

## Three-step locator map

<img src="../img/m-locator.webp" width="480" alt="Three-step locator map demo">

Showing where the study is, from country to sites.

**Structure for your own material**

- Find: the country, region and study area boundaries, and the site coordinates.
- Arrange: Three linked panels from large to small, one accent for the next extent, frames that match exactly, a scale bar in the last.

**Demo prompt**

> Locator figure with three linked panels: a, the United States with New York State in blue; b, the state with New York City in blue; c, Brooklyn in orange with 14 sites as red dots. Red frames and thin red lines link each extent to the next panel. Scale bar in c.

**With blanks**

> Locator figure with three linked panels: a, [the United States] with [New York State] in blue; b, [the state] with [New York City] in blue; c, [the study area] in orange with [14 sites] as red dots. Red frames and thin red lines link each extent to the next panel. Scale bar in c.

**Watch out:** Each frame must match the extent of the next panel exactly.

## Contour map

<img src="../img/m-contour.webp" width="480" alt="Contour map demo">

Terrain, pressure and other smooth surfaces.

**Structure for your own material**

- Find: an elevation or other smooth raster.
- Arrange: Thin lines at a fixed interval, thicker labeled lines at every fifth step, spot heights, the interval in the legend.

**Demo prompt**

> Topographic contour map. Thin brown lines every 20 m, thicker labeled lines every 100 m, labels in line with the contour. Cream background, pale green below 560 m. Peaks as black triangles with height. Boxed legend and 1 km scale bar.

**With blanks**

> Topographic contour map. Thin brown lines every [20 m], thicker labeled lines every [100 m], labels in line with the contour. Cream background, pale green below [560 m]. Peaks as black triangles with height. Boxed legend and 1 km scale bar.

**Watch out:** Do not smooth contours until they no longer match the spot heights.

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

## Sampling site map

<img src="../img/m-sites.webp" width="480" alt="Sampling site map demo">

Field studies and sensor networks.

**Structure for your own material**

- Find: site coordinates, codes and one or two attributes, plus relief or a base map.
- Arrange: Colored dots on soft relief, leader lines to label columns, scale bar.

**Demo prompt**

> Shaded relief of the basin with streams and 6 sampling sites as colored dots with white edges. Leader lines to two label columns, each with a bold site code and name and a gray second line for elevation and land cover. 5 km scale bar.

**With blanks**

> Shaded relief of [the basin] with streams and [6 sampling sites] as colored dots with white edges. Leader lines to two label columns, each with a bold [site code and name] and a gray second line for [elevation and land cover]. 5 km scale bar.

**Watch out:** Blur or shift locations of protected species and private homes.

## Chart symbol map

<img src="../img/m-pies.webp" width="480" alt="Chart symbol map demo">

Composition at a few places.

**Structure for your own material**

- Find: at most ten places with a total and shares for up to four categories.
- Arrange: Pies with area by total, the same slice order and colors, place names below, leaders where pies do not fit.

**Demo prompt**

> Map of the 5 boroughs in pale gray with one pie on each. Slices: transit, car, walk or cycle, other. Pie area shows commuters. Same slice order and colors everywhere, white gaps, bold place names below.

**With blanks**

> Map of [the 5 boroughs] in pale gray with one pie on each. Slices: [transit, car, walk or cycle, other]. Pie area shows [commuters]. Same slice order and colors everywhere, white gaps, bold place names below.

**Watch out:** Use it for at most about ten places and four slices. Otherwise use small bars.

## Spike map

<img src="../img/m-spikes.webp" width="480" alt="Spike map demo">

Very uneven counts at many places.

**Structure for your own material**

- Find: many points or area centers with very uneven counts.
- Arrange: Narrow triangles with height by count, drawn from north to south, a pale base map, a three-spike legend.

**Demo prompt**

> Spike map of events by US county. A narrow triangle on each county center, height proportional to the count in thousands, red outline with a pale red fill. Draw from north to south so that southern spikes sit in front. Pale state shapes, legend with three spikes.

**With blanks**

> Spike map of [events by US county]. A narrow triangle on each county center, height proportional to [the count in thousands], red outline with a pale red fill. Draw from north to south so that southern spikes sit in front. Pale state shapes, legend with three spikes.

**Watch out:** Tall spikes cover places to the north. Say that height carries the value.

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

## Terrain line map

<img src="../img/m-terrainlines.webp" width="480" alt="Terrain line map demo">

Covers, posters and overview of relief.

**Structure for your own material**

- Find: an elevation raster.
- Arrange: Evenly spaced profiles from north to south, each hiding those behind, color by elevation, a small color bar.

**Demo prompt**

> Stacked elevation profiles from north to south across the region, 46 lines, each hiding the ones behind it. Color along the line by elevation from teal through yellow to dark red. White background, no axes, small color bar with the lowest and highest elevation.

**With blanks**

> Stacked elevation profiles from north to south across [the region], [46] lines, each hiding the ones behind it. Color along the line by elevation from [teal through yellow to dark red]. White background, no axes, small color bar with the lowest and highest elevation.

**Watch out:** Decorative. Values cannot be read off.

## Wind and flow field map

<img src="../img/m-wind.webp" width="480" alt="Wind and flow field map demo">

Wind, currents and other vector fields.

**Structure for your own material**

- Find: eastward and northward components on a grid, with height and time.
- Arrange: Streamlines with width and color by speed, pale land, a color bar with units. Use arrows on a grid if values must be read.

**Demo prompt**

> Streamline map of wind over the United States. Lines follow direction with small arrowheads. Width and color show speed in m/s from pale blue to purple. Pale state shapes below, bold H and L at pressure centers, horizontal color bar.

**With blanks**

> Streamline map of [wind] over [the United States]. Lines follow direction with small arrowheads. Width and color show [speed in m/s] from pale blue to purple. Pale state shapes below, bold H and L at pressure centers, horizontal color bar.

**Watch out:** Line spacing comes from the plotting method and has no meaning. Give height and time.

## Hazard zone map

<img src="../img/m-flood.webp" width="480" alt="Hazard zone map demo">

Flood, fire, noise or landslide exposure.

**Structure for your own material**

- Find: hazard polygons or a depth raster, and the exposed buildings, people or roads.
- Arrange: Three to five classes from pale to dark, exposed objects in one accent color, counts in the legend.

**Demo prompt**

> Flood map with 4 depth classes from pale to dark blue: under 0.5, 0.5 to 1, 1 to 2, over 2 m. Buildings inside the zone in red, others in light gray, streets in white. Boxed legend that also gives the number of buildings hit.

**With blanks**

> Flood map with [4 depth classes] from pale to dark blue: [under 0.5, 0.5 to 1, 1 to 2, over 2 m]. Buildings inside the zone in red, others in light gray, streets in white. Boxed legend that also gives the [number of buildings hit].

**Watch out:** State the return period and the model. Modeled depth at one building is uncertain.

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

## Land use map

<img src="../img/m-landuse.webp" width="480" alt="Land use map demo">

Planning, zoning and urban structure.

**Structure for your own material**

- Find: parcel or block polygons with a land use code.
- Arrange: At most eight classes in the local planning colors, white street gaps, a legend with the share of area.

**Demo prompt**

> Block-level land use map with 7 classes: commercial red, mixed use orange, low-rise homes yellow, apartments brown, industrial purple, civic blue, park green. White gaps for streets, pale water. Legend at the right with one stacked bar for the share of area.

**With blanks**

> Block-level land use map with [7 classes]: [commercial red, mixed use orange, low-rise homes yellow, apartments brown, industrial purple, civic blue, park green]. White gaps for streets, pale water. Legend at the right with one stacked bar for the share of area.

**Watch out:** These colors follow planning habits. Check the local standard first.

## Figure-ground map

<img src="../img/m-footprints.webp" width="480" alt="Figure-ground map demo">

Urban form and density.

**Structure for your own material**

- Find: building polygons, and water if available.
- Arrange: Solid black buildings on white, nothing else, one frame for the area of interest, scale bar.

**Demo prompt**

> Figure-ground map of a 6 by 4 km city area. Buildings solid black, everything else white, water in very pale gray. No streets, no names. One red frame around the study blocks with a small label and a 1 km scale bar.

**With blanks**

> Figure-ground map of [the district]. Buildings solid black, everything else white, water in very pale gray. No streets, no names. One red frame around [the study blocks] with a small label and a 1 km scale bar.

**Watch out:** It shows coverage only, not height or use.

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

## Suitability map

<img src="../img/m-suitability.webp" width="480" alt="Suitability map demo">

Multi-criteria site selection.

**Structure for your own material**

- Find: the input layers, their direction and weights, and excluded land.
- Arrange: Small input maps with weights, an arrow, one large result map from low to high, an outline for the chosen top share.

**Demo prompt**

> Left: three small input layers, heat × 0.5, density × 0.3, need × 0.2, each with its own ramp. Arrow to a large result map from low to high in pale to dark green. Red outline around the top 5% of area. Excluded land in gray.

**With blanks**

> Left: three small input layers, [heat × 0.5, density × 0.3, need × 0.2], each with its own ramp. Arrow to a large result map from low to high in [pale to dark green]. Red outline around [the top 5% of area]. Excluded land in gray.

**Watch out:** Weights drive the result. Show a second set of weights in the supplement.

## Space-time cube map

<img src="../img/m-stcube.webp" width="480" alt="Space-time cube map demo">

Event clusters that move or appear at set hours.

**Structure for your own material**

- Find: event coordinates with a time stamp, and a cluster label if any.
- Arrange: A street map as the base, time as height, clusters in distinct colors, noise in gray, shadows on the base.

**Demo prompt**

> 3D cube over a street map. The base is a 6 by 4 km city area, the vertical axis is time of day from 0:00 to 24:00. Events as small dots, 3 clusters in distinct colors and scattered events in gray. Faint shadows of the dots on the base map. Thin cube edges, time labels on one edge.

**With blanks**

> 3D cube over a street map. The base is [the study area], the vertical axis is [time of day from 0:00 to 24:00]. Events as small dots, [3 clusters] in distinct colors and scattered events in gray. Faint shadows of the dots on the base map. Thin cube edges, time labels on one edge.

**Watch out:** 3D hides points. Add a map and a timeline beside it for exact reading.

## Globe with links

<img src="../img/m-globe.webp" width="480" alt="Globe with links demo">

Global networks and partner sites.

**Structure for your own material**

- Find: place coordinates, and pairs with a volume if any.
- Arrange: An orthographic view centered on the main region, muted land, lifted arcs with width by volume, names at the dots.

**Demo prompt**

> Orthographic globe centered on 35° W, 22° N. Muted green land, pale blue ocean, white graticule. Red arcs lifted slightly off the surface between 7 cities, width by number of projects. White dots with black edges and bold names. Line legend at the right.

**With blanks**

> Orthographic globe centered on [35° W, 22° N]. Muted green land, pale blue ocean, white graticule. Red arcs lifted slightly off the surface between [7 cities], width by [number of projects]. White dots with black edges and bold names. Line legend at the right.

**Watch out:** Half the world is hidden. Use a flat map if every site must show.

## Projection comparison

<img src="../img/m-projections.webp" width="480" alt="Projection comparison demo">

Teaching, or defending a projection choice.

**Structure for your own material**

- Find: world land polygons and the projections to compare.
- Arrange: Small world maps with equal circles from the globe on each, and one line on what each projection keeps.

**Demo prompt**

> Four small world maps in gray: Mercator, Equal Earth, Robinson, plate carrée. Equal circles on the globe drawn on each map in translucent orange, so that distortion shows. Bold name and one gray line on what each keeps or loses.

**With blanks**

> Four small world maps in gray: [Mercator, Equal Earth, Robinson, plate carrée]. Equal circles on the globe drawn on each map in translucent orange, so that distortion shows. Bold name and one gray line on what each keeps or loses.

**Watch out:** The circles must have equal size on the globe, not on the page.
