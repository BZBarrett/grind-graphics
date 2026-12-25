# Network and flow maps

## Street hierarchy map

<img src="../img/m-streets.webp" width="480" alt="Street hierarchy map demo">

Study areas, walkability and network data.

**Structure for your own material**

- Find: street lines with a class field, and water and parks if available.
- Arrange: Width and color by class, important classes on top, pale water and parks, boxed legend, scale bar.

**Demo prompt**

> Street network of a 6 by 4 km city area drawn by class: motorway red 3.6 pt, arterial orange 2.8 pt, collector gray 1.4 pt, local street pale 0.6 pt. Pale water and parks below, no buildings. Boxed legend at the lower left, 1 km scale bar, north arrow.

**With blanks**

> Street network of [the study area] drawn by class: [motorway red 3.6 pt, arterial orange 2.8 pt, collector gray 1.4 pt, local street pale 0.6 pt]. Pale water and parks below, no buildings. Boxed legend at the lower left, 1 km scale bar, north arrow.

**Watch out:** Credit OpenStreetMap if the streets come from it.

## Traffic flow map

<img src="../img/m-traffic.webp" width="480" alt="Traffic flow map demo">

Volume and speed on links.

**Structure for your own material**

- Find: street lines with a volume and a speed or delay for each link.
- Arrange: Width for volume, color for speed, slow links on top, a very light basemap, a legend for both.

**Demo prompt**

> Street network where line width shows vehicles per hour and color shows speed as a percent of free flow, from dark red at 20 through yellow to green at 100. Draw slow links on top. Very light basemap. Legend with a color bar and three width samples.

**With blanks**

> Street network where line width shows [vehicles per hour] and color shows [speed as a percent of free flow], from [dark red at 20 through yellow to green at 100]. Draw slow links on top. Very light basemap. Legend with a color bar and three width samples.

**Watch out:** Red and green alone fail for some readers. Width gives the second cue here.

## Desire line map

<img src="../img/m-desire.webp" width="480" alt="Desire line map demo">

Large origin-destination tables.

**Structure for your own material**

- Find: an origin-destination table and the coordinates of each zone.
- Arrange: Straight lines for the strongest pairs only, width and brightness by volume, strong pairs on top, the cut-off in the caption.

**Demo prompt**

> Straight lines between 172 district centers for the top 1,500 pairs by trips. Dark map, lines from deep blue through teal to pale yellow with width and opacity rising with volume. Draw strong pairs last. Small three-step line legend, 10 km scale bar.

**With blanks**

> Straight lines between [172 district centers] for the top [1,500] pairs by [trips]. Dark map, lines from [deep blue through teal to pale yellow] with width and opacity rising with volume. Draw strong pairs last. Small three-step line legend, 10 km scale bar.

**Watch out:** State the cut-off and the share of trips it keeps.

## Hub-and-spoke network map

<img src="../img/m-air.webp" width="480" alt="Hub-and-spoke network map demo">

Flights, freight, collaboration or supply links.

**Structure for your own material**

- Find: node coordinates, and pairs of nodes with a volume.
- Arrange: Curved translucent links with width by volume, hubs in one accent color, node size by total links, names for hubs only.

**Demo prompt**

> Map of US states in pale gray with 18 airports as dots and curved links between them. Link width shows daily flights, one blue at 40% opacity. 4 hubs in red with bold names, dot size by number of links. Name only the hubs and a few edge cities.

**With blanks**

> Map of [US states] in pale gray with [18 airports] as dots and curved links between them. Link width shows [daily flights], one blue at 40% opacity. [4 hubs] in red with bold names, dot size by number of links. Name only the hubs and a few edge cities.

**Watch out:** Overlapping links look like one strong link. Keep them transparent and drop weak ones.

## Network community map

<img src="../img/m-community.webp" width="480" alt="Network community map demo">

Functional regions from trips, calls or trade.

**Structure for your own material**

- Find: an origin-destination table, zone boundaries and the clustering method with its settings.
- Arrange: One color for each community as pale fill and outline, node dots by total volume, strong inside links only.

**Demo prompt**

> Map of 8 travel communities found with modularity clustering on trips between districts. Pale fill and a solid outline in one color for each community. Dots at district centers sized by total trips. Thin lines for strong links inside a community only.

**With blanks**

> Map of [8 travel communities] found with [modularity clustering] on [trips between districts]. Pale fill and a solid outline in one color for each community. Dots at district centers sized by total trips. Thin lines for strong links inside a community only.

**Watch out:** Results change with the resolution setting. Report it, and test other values.

## Directional flow map

<img src="../img/m-migration.webp" width="480" alt="Directional flow map demo">

Who sends to whom, and how much.

**Structure for your own material**

- Find: pairs of places with a volume for each direction.
- Arrange: Tapered curved arrows that all bend to the same side, width by volume, color by origin or destination, small flows left out under a stated limit.

**Demo prompt**

> Flow map of movers between US states with 9 curved arrows. Arrow width shows volume, color shows the origin, arrowheads clear and in proportion, all curves bend to the same side so that opposite flows separate. Pale gray states, bold origin names in the arrow color.

**With blanks**

> Flow map of [movers between US states] with [9] curved arrows. Arrow width shows volume, color shows [the origin], arrowheads clear and in proportion, all curves bend to the same side so that opposite flows separate. Pale gray states, bold origin names in the arrow color.

**Watch out:** More than about 15 arrows needs a matrix or small multiples.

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

## Transit schematic

<img src="../img/m-transit.webp" width="480" alt="Transit schematic demo">

Line structure and transfers.

**Structure for your own material**

- Find: the stops in order for each line, and where lines meet.
- Arrange: Horizontal, vertical and 45-degree segments, even stop spacing, transfers as larger dots, horizontal names. Stop order must match the data.

**Demo prompt**

> Schematic transit map with 4 lines named 1 to 4. Only horizontal, vertical and 45-degree segments, rounded corners, 6 pt lines in red, blue, green, orange. White dots with a black outline for stations, larger ones for transfers. Horizontal station names clear of the lines. River as a pale blue band with 45-degree bends.

**With blanks**

> Schematic transit map with [4 lines] named [1 to 4]. Only horizontal, vertical and 45-degree segments, rounded corners, 6 pt lines in [red, blue, green, orange]. White dots with a black outline for stations, larger ones for transfers. Horizontal station names clear of the lines. [River] as a pale blue band with 45-degree bends.

**Watch out:** Distances are distorted. Do not measure on it, and do not copy a real agency's design.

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

## Network service areas

<img src="../img/m-service.webp" width="480" alt="Network service areas demo">

Who is closest to which facility.

**Structure for your own material**

- Find: a street network, facility locations and a distance or time limit.
- Arrange: Streets colored by the nearest facility along the network, thinner with distance, gray beyond the limit, lettered facilities.

**Demo prompt**

> Street network colored by the nearest of 5 clinics along streets, not in a straight line. Lines get thinner with distance. Streets beyond 1 km in gray. Facilities as large lettered dots in the same colors. Boxed two-row legend.

**With blanks**

> Street network colored by the nearest of [5 clinics] along streets, not in a straight line. Lines get thinner with distance. Streets beyond [1 km] in gray. Facilities as large lettered dots in the same colors. Boxed two-row legend.

**Watch out:** State the distance or time limit, the travel mode and the street data.

## Route comparison map

<img src="../img/m-routes.webp" width="480" alt="Route comparison map demo">

Shortest against safest, greenest or coolest.

**Structure for your own material**

- Find: a street network with length and one quality value for each link, and start and end points.
- Arrange: The quality as a pale street color, two routes in contrasting colors and line types, length and quality for each in the legend.

**Demo prompt**

> Two routes between Start and End on a street network colored by shade share from sand to green. Shortest as a dashed red line, shadiest as a solid blue line, white edge around both. Boxed legend with length and percent shade for each route.

**With blanks**

> Two routes between [Start and End] on a street network colored by [shade share] from sand to green. [Shortest] as a dashed red line, [shadiest] as a solid blue line, white edge around both. Boxed legend with length and [percent shade] for each route.

**Watch out:** Give the cost function. The trade-off depends on the weight you chose.

## Network at risk

<img src="../img/m-exposure.webp" width="480" alt="Network at risk demo">

Flooding, closures and resilience.

**Structure for your own material**

- Find: a street or utility network and a hazard zone.
- Arrange: Links inside the zone in thick red, others thin and gray, the zone in a pale tint, affected length in the legend.

**Demo prompt**

> Street network over a flood zone. Streets inside the zone in thick red, open streets in thin gray, zone in pale blue, water in mid blue. Boxed legend with the length in km of flooded streets. No basemap labels.

**With blanks**

> Street network over a [flood zone]. Streets inside the zone in thick red, open streets in thin gray, zone in pale blue, water in mid blue. Boxed legend with the [length in km] of flooded streets. No basemap labels.

**Watch out:** Bridges cross the zone without flooding. Check them by hand.

## River network and basin

<img src="../img/m-rivers.webp" width="480" alt="River network and basin demo">

Catchments and stream order.

**Structure for your own material**

- Find: an elevation raster or stream lines with an order field, and the outlet.
- Arrange: Soft relief, streams with width and darkness by order, a basin outline and a marked outlet.

**Demo prompt**

> Drainage basin with a soft hillshade in green to brown. Streams in blue, line width and darkness rising with Strahler order 1 to 5. Dark basin outline, red triangle at the outlet, order legend at the left.

**With blanks**

> Drainage basin with a soft hillshade in [green to brown]. Streams in blue, line width and darkness rising with [Strahler order 1 to 5]. Dark basin outline, red triangle at the outlet, order legend at the left.

**Watch out:** Give the elevation data, the cell size and the area threshold for a stream.
