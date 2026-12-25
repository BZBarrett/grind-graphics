# Diagram types

Examples describe demos with invented content. Take their structure, never their content.

## Contents

**Schematics:** Method pipeline (d-pipeline), Neural network architecture (d-network), Agent workflow (d-agents), Graphical model (d-theory), 3D geometry (d-geometry), Mechanism pathway (d-pathway), Experimental setup (d-apparatus), Participant flow (d-consort), Graphical abstract (d-abstract), Conceptual framework (d-framework), Causal graph (DAG) (d-dag), Layered system (d-layers), Study timeline (d-timeline), Taxonomy tree (d-taxonomy), Exploded view (d-exploded), Cross-section (d-crosssection), Sequence diagram (d-sequence), Cycle (d-cycle), Side-by-side comparison (d-comparison), Cover art (d-cover)

**Conceptual diagrams:** Nested levels (k-nested), Iceberg (k-iceberg), Overlap (Venn) (k-venn), Two-by-two typology (k-typology), Causal loop (k-causalloop), Theory of change (k-theorychange), Stability landscape (k-landscape), Spectrum (k-spectrum), Hierarchy pyramid (k-pyramid), Research gap bridge (k-gap), Multi-scale zoom (k-zoom), Space-time path and prism (k-prism), Driver-to-response chain (k-dpsir), Layer stack (k-layerstack), Stock and flow (k-stockflow), Hypothesized shapes (k-curves), Concept map (k-conceptmap), Shift in view (k-shift), Mixed-methods design (k-mixed), Coupled systems (k-coupled)

**Conceptual diagrams with icons:** Hub and spokes (n-hub), Causal chain (n-exposure), Shared-space overlap (n-onehealth), Stakeholder map (n-stakeholders), Research journey (n-journey), Icon matrix (n-matrix), Scenario branches (n-scenarios), Trade-off balance (n-tradeoff), Dimension wheel (n-wheel), Human and AI roles (n-humanai), Pillars (n-pillars), Opening the black box (n-blackbox)

**Geography and GIS diagrams:** GIS workflow (g-workflow), GeoAI architecture (g-geoai), Remote sensing geometry (g-sensing), Observation platforms (g-platforms), Raster and vector (g-rastervector), Resolution comparison (g-resolution), Zoning effect (MAUP) (g-maup), Spatial autocorrelation (g-autocorr), Spatial cross-validation (g-spatialcv), Local regression idea (g-localreg), Buffer and network access (g-access), From GPS points to activity space (g-trajectory), Gravity and distance decay (g-gravity), Types of spatial diffusion (g-diffusion), Central place pattern (g-centralplace), Classic city models (g-citymodels), Urban heat profile (g-heatprofile), Landscape process section (g-watercycle), Street view analysis (g-streetview), Digital twin (g-digitaltwin), Spectral signatures (g-spectral), Vegetation time series (g-ndvi), Origin-destination matrix (g-odmatrix)

## Schematics

### Method pipeline `d-pipeline`
- Use: Three to six processing stages in a fixed order.
- Find: the input, each processing step in order, what passes between steps, and the output. Note which step is new.
- Arrange: Left to right, in three zones: input, processing, output. Show one small example picture for the input and one for the output. Emphasize the new step.
- Watch: Ask for one small picture per input and output. Boxes alone are hard to remember.
- Example: Draw a left-to-right method pipeline for satellite change detection. Three zones: Input, Processing, Output. Input holds a stack of satellite tiles. Processing holds Cloud mask and Align dates in parallel, both feeding Change model. Output holds a small change map. Right-angle arrows for data flow. Emphasize Change model with a darker fill.

### Neural network architecture `d-network`
- Use: Showing tensor shapes, depth and connections.
- Find: every layer or block, tensor sizes, the direction of the forward pass, and any skip or attention links.
- Arrange: Blocks sized by tensor shape, left to right or as a U. Solid arrows for the forward pass, dashed for skips. Print the sizes I give.
- Watch: Verify each number against the code. This is where generated figures fail most.
- Example: Draw the architecture of a U-Net as 3D blocks. Block height shows spatial size, width shows channel count. Encoder on the left with channels 64, 128, 256, bottleneck 512, decoder on the right mirrored. Solid arrows for the forward pass, dashed gray arrows for skip connections. Print the channel count under each block.

### Agent workflow `d-agents`
- Use: LLM and multi-agent papers with roles, messages and loops.
- Find: each agent or tool, its role, the messages they exchange, their order, and when the loop stops.
- Arrange: One simple character per role, one short message each, solid arrows for handoffs, one dashed arrow for the feedback with its condition.
- Watch: State the loop's exit condition or the figure implies it never ends.
- Example: Draw a multi-agent workflow with 4 simple robot characters, same design, different colors: Planner, Retriever, Writer, Critic. One short speech bubble each: Split the task / Find 5 papers / Draft answer. Solid arrows for handoffs in order. One dashed red arrow from Critic to Retriever labeled revise if a claim lacks a source.

### Graphical model `d-theory`
- Use: Probabilistic models and theory papers.
- Find: every variable, whether it is observed, the dependencies, and which indices repeat.
- Arrange: Circles for variables, shaded if observed. Arrows for dependencies. Rounded plates for repeats with the index in the corner.
- Watch: Give the edge list. Do not let the model recall the structure for you.
- Example: Write TikZ code for the plate diagram of latent Dirichlet allocation. Nodes: alpha, theta, z, w, beta. Edges: alpha to theta, theta to z, z to w, beta to w. Plates: N around z and w; M around theta and the N plate. Shade w only. Serif italic math, black on white, one accent tint, short gray gloss under each node.

### 3D geometry `d-geometry`
- Use: Cameras, rays, poses and point clouds.
- Find: the viewpoints or sensors, the target, the rays or distances, and the coordinate frame.
- Arrange: Viewpoints below, target above, dashed rays between them, a small axis triad. Compute the positions so that lines meet.
- Watch: Compute ray endpoints in code so they really meet.
- Example: Draw the geometry of three-view triangulation. 3 camera frustums in different colors below, a point cloud colored by horizontal position above, one dashed ray from each camera center to 3D point X. Add a small x, y, z axis triad. White background, thin lines, labels next to cameras.

### Mechanism pathway `d-pathway`
- Use: Cell signaling, regulation and causal chains in biology.
- Find: the entities, their location, the order of events, and whether each link activates, inhibits, converts or moves something.
- Arrange: Top to bottom through labeled compartments. A different arrowhead for each kind of link, with a small key.
- Watch: Check every arrowhead. Activation and inhibition get swapped.
- Example: Draw a signaling pathway from top to bottom. A lipid bilayer separates outside cell from cytoplasm; the nucleus is at the bottom. Sequence: Ligand binds Receptor, activates Kinase A, activates Kinase B, activates TF, which moves to the target gene. Inhibitor blocks Kinase B. Pointed arrow means activates, flat bar means inhibits, dotted arrow means moves to. Include that key.

### Experimental setup `d-apparatus`
- Use: Optics, benches, field sites and hardware.
- Find: the parts, the path of the signal or sample, what moves, and what is recorded.
- Arrange: Top view. Follow the path in order from source to detector. Show the readout beside the detector.
- Watch: Describe the path in order. A parts list is not enough.
- Example: Draw a top-view schematic of a Michelson interferometer. Parts: laser, beam splitter at 45 degrees, fixed mirror 1, movable mirror 2, detector. Path: laser to splitter, one arm to each mirror, both arms return to the splitter and on to the detector. Show mirror 2 moving by delta d with a double arrow and the fringe pattern beside the detector.

### Participant flow `d-consort`
- Use: Trials (CONSORT), reviews (PRISMA) and any study with exclusions.
- Find: the number of people or records at each step and the reason for every exclusion.
- Arrange: Top to bottom. Exclusions branch right, study arms split evenly. Check that each split adds up and report mismatches.
- Watch: Follow the current official template for your study type.
- Example: Write code for a CONSORT-style flow diagram with these counts: assessed 240; excluded 40 (not eligible 28, declined 12); randomized 200; 100 per arm; lost 6 and 4; analyzed 94 and 96. Exclusions branch to the right. Plain black boxes on white. Before drawing, check that every split adds up and report any mismatch.

### Graphical abstract `d-abstract`
- Use: The one-glance summary next to the title.
- Find: the problem, what was done, the main finding, and the one number that matters, if I give one.
- Arrange: Three panels from left to right with one picture and at most six words each. The question runs along the bottom.
- Watch: Some publishers restrict AI image tools here. See the venue rules below.
- Example: Create a landscape graphical abstract with three panels: Problem, Approach, Finding. Problem: dense blocks run hot in summer. Approach: street sensors linked to tree inventories. Finding: shaded blocks stay cooler. One picture and at most 6 words per panel, large arrows between panels, question along the bottom: Can shade cut street heat?.

### Conceptual framework `d-framework`
- Use: Social science models with hypotheses.
- Find: the independent, mediating, moderating, control and outcome variables, and the hypotheses with their expected signs.
- Arrange: Predictors left, mediators in the middle, outcome right. A moderator's arrow ends on a path. Label the hypotheses.
- Watch: A moderator points at an arrow. Models often point it at a box.
- Example: Draw a conceptual framework. Predictors on the left: perceived safety, street greenery, access to transit. Mediator in the middle: intention to walk. Outcome on the right: walking trips. Label paths H1 to H4 with + signs. Weather moderates H4 with a dashed arrow that ends on the path, not on a box. Show the direct path from transit dotted.

### Causal graph (DAG) `d-dag`
- Use: Stating identification assumptions.
- Find: the exposure, outcome, confounders, mediators and colliders, and the causal claims I make.
- Arrange: Left to right from exposure to outcome. Box the variables I adjust for. No cycles. List the arrows that are missing on purpose.
- Watch: The missing arrows are the assumptions. Read them out loud.
- Example: Write code for a causal DAG. Exposure Shade, outcome Walking, mediator Heat, confounder Income, collider Visits. Edges: Income to Shade, Income to Walking, Shade to Heat, Heat to Walking, Shade to Visits, Walking to Visits. Draw a box around variables I adjust for: Income. Put the role beside each node. No cycles.

### Layered system `d-layers`
- Use: Software, data platforms and infrastructure.
- Find: the components, the layer each belongs to, and which component calls which.
- Arrange: Horizontal bands from interface to storage. Draw only the calls I describe.
- Watch: Ask for real calls only. Decorative arrows mislead readers.
- Example: Draw a layered architecture diagram with 4 horizontal bands from top to bottom: Interface, Services, Models, Storage. Put 3 components in each: Web app, Mobile app, Notebook; Auth, Query API, Job queue; Forecast, Matching, Explainer; Raw files, Feature store, Results DB. Use cylinders for storage. Draw only these calls: each interface to services, services to models, models to storage.

### Study timeline `d-timeline`
- Use: Protocols, grant plans and longitudinal designs.
- Find: each phase with start and end, the measurement points, and the milestones.
- Arrange: One row per phase on a shared time axis. Dashed vertical lines for milestones. Show overlaps as they are.
- Watch: Overlapping phases are easy to miss. Give exact dates.
- Example: Draw a study timeline from January to August. Rows with start and end: Recruit Jan to Feb; Baseline mid-Feb to mid-Mar; Intervention mid-Mar to Jun; Follow-up Jul; Analysis mid-Jul to Aug. Vertical dashed lines with diamonds for Randomize and Primary outcome. One color per phase type, month grid behind, row names on the left.

### Taxonomy tree `d-taxonomy`
- Use: Survey papers and method reviews.
- Find: the categories, their subcategories, and examples or references for each.
- Arrange: A left-to-right tree, one color per branch, equal leaf spacing. Point out any item that fits two branches.
- Watch: Leaves should be the same kind of thing. Fix the list first.
- Example: Draw a left-to-right taxonomy tree. Root: Explainable models. Branches and leaves: Built in: linear model, decision tree. Feature-based: SHAP, permutation importance, partial dependence. Example-based: counterfactual, prototype. One color per branch, darker for the branch, pale for its leaves. Right-angle connectors, equal leaf spacing.

### Exploded view `d-exploded`
- Use: Devices, sensors, wearables and layered materials.
- Find: the parts, their assembly order, and what each does.
- Arrange: Parts float along one axis in order. Same viewing angle for all. Numbered callouts in one column.
- Watch: Order and orientation drift. Compare with a photo or CAD view.
- Example: Draw an exploded view of a low-cost air sensor. 5 parts float along one vertical axis in assembly order, top to bottom: rain cap, intake fan, sensor board, battery, base. Same three-quarter viewing angle for all parts, thin outlines, flat colors, dashed axis line. Numbered callouts on the right, aligned in one column.

### Cross-section `d-crosssection`
- Use: Tissue, soil, geology, materials and buildings.
- Find: the layers from top to bottom, their relative thickness, and what flows through them.
- Arrange: A cut view with labels in one column on the right. Add a scale bar only if I give dimensions. Otherwise write "not to scale".
- Watch: Add a scale bar only if you have real dimensions.
- Example: Draw a labeled cross-section of a leaf. Layers from top to bottom: cuticle, upper epidermis, tall palisade cells, loose spongy cells with air gaps, lower epidermis with one stoma and guard cells. Flat textbook colors, thin outlines. Labels in one column on the right with horizontal leader lines. Add a carbon dioxide arrow entering the stoma. Write "not to scale".

### Sequence diagram `d-sequence`
- Use: Protocols, data collection and who-sends-what.
- Find: the actors, the messages in order, what repeats, and where personal data are changed or stored.
- Arrange: One lane per actor, time running downward, a shaded block around what repeats.
- Watch: Show where personal data stops. Reviewers look for it.
- Example: Write Mermaid or SVG code for a sequence diagram. Lanes: Participant, Phone app, Server, Researcher. Messages in order: consent, create ID, send survey, answers, encrypted upload, de-identified data. Shade the block that repeats daily for 14 days. Solid arrows for sends, dashed for prompts. Time runs downward.

### Cycle `d-cycle`
- Use: Feedback loops, life cycles and iterative methods.
- Find: the stages and whether the last one truly leads back to the first.
- Arrange: Equal nodes clockwise from the top, curved arrows between neighbors, the topic in the center. If it is not a cycle, tell me.
- Watch: Use it only if the last step truly feeds the first.
- Example: Draw a circular diagram with 5 equal nodes, clockwise from the top: Collect, Clean, Model, Publish, Reuse. Thick curved arrows between neighbors, one color per node, Research data life cycle in the center. No extra icons.

### Side-by-side comparison `d-comparison`
- Use: Prior method against yours, or before and after.
- Find: what the two approaches share, what differs, and the consequence of the difference.
- Arrange: Two panels with the same layout. Shared parts stay in place and stay gray. Only the difference is colored.
- Watch: If the layouts differ, readers cannot spot the change.
- Example: Draw two panels with the same layout. Left, gray: each stage has its own loss. Right, one accent color: one shared loss with gradients to every stage. Keep Encoder, Matcher, Decoder in the same positions in both. Color only the difference red. One plain sentence under each panel on how errors or gradients travel.

### Cover art `d-cover`
- Use: Journal cover proposals, talks and lab websites.
- Find: the central idea in one sentence and one physical image that could stand for it.
- Arrange: One large shape that reads at thumbnail size. No text. Suggest two metaphors first if I have not chosen one.
- Watch: Covers usually need the editor's permission for AI images.
- Example: Abstract cover image about flow inside a bounded system. Hundreds of fine colored streamlines sweeping through a circle marked like a dial. Deep blue background, coral, amber, teal and pale blue strokes. Strong single shape that reads at thumbnail size. Keep the top fifth quiet for a masthead. No text, no logos.

## Conceptual diagrams

### Nested levels `k-nested`
- Use: Influence at several levels, from the person out to policy.
- Find: the levels or contexts, from the narrowest to the widest, and an example of each.
- Arrange: Nested ovals sharing a base, darkest in the center, one name at the top of each ring.
- Watch: Nesting means "inside of". Do not use it for a simple list.
- Example: Draw nested ovals that share one base point, from inside out: Person, Family and friends, Workplace and school, Neighborhood, Policy and climate. One hue, darkest in the center. Put each name at the top of its ring.

### Iceberg `k-iceberg`
- Use: What data show against what they hide.
- Find: what is directly observed or reported, and what lies behind it according to my argument.
- Arrange: A small part above the waterline and a larger part below. Order the hidden items from near the surface to deep.
- Watch: The hidden part is a claim. Cite evidence for it.
- Example: Draw an iceberg. Above the water: Trips we count. Below, larger: Trips never made: fear of traffic or harassment, cost and time, social norms. Label the two zones Visible in data and Hidden. Flat facets, two shades of ice.

### Overlap (Venn) `k-venn`
- Use: Where two or three ideas meet.
- Find: the two or three core ideas, what each pair shares, and what sits where all of them meet.
- Arrange: Equal circles with blended overlaps. Name every region or tell me which one is empty.
- Watch: Every region needs a meaning. If one is empty, use another form.
- Example: Draw three equal overlapping circles: Accurate, Explainable, Affordable. Name each pairwise overlap: audit, scale, teach. Put Usable model in a dark circle at the center. Blend the colors where circles overlap.

### Two-by-two typology `k-typology`
- Use: Sorting cases by two dimensions.
- Find: the two dimensions that separate my cases, the cut points, and the cases themselves.
- Arrange: A 2 by 2 grid with an arrow on each axis, a short name and gloss per quadrant, and my cases as dots.
- Watch: Say where you cut each axis, and why.
- Example: Draw a 2 by 2 grid. Horizontal axis: fewer resources to adapt. Vertical axis: more heat exposure. Name the quadrants Coping, At risk, Secure, Latent risk with a four-word gloss each. Scatter 30 neighborhoods as dots.

### Causal loop `k-causalloop`
- Use: Feedback that grows or settles.
- Find: the variables that change over time and each cause-and-effect link with its direction, plus or minus.
- Arrange: Curved arrows with signs at the heads. Mark every closed loop as reinforcing or balancing after counting its minus signs.
- Watch: Count the minus signs. An odd number makes the loop balancing.
- Example: Draw a causal loop diagram. Reinforcing loop: Outdoor heat + Air conditioning + Waste heat + Outdoor heat. Balancing loop: Outdoor heat + Tree planting + Shade − Outdoor heat. Curved arrows, a plus or minus sign at each arrowhead, R and B marks inside the loops.

### Theory of change `k-theorychange`
- Use: Programs, interventions and evaluation.
- Find: inputs, activities, outputs, outcomes and impact, and every assumption between them.
- Arrange: Five columns from left to right. Dashed boxes below hold assumptions, tied to the step they affect.
- Watch: The assumptions are the useful part. Do not skip them.
- Example: Draw a theory of change in five columns: Inputs, Activities, Outputs, Outcomes, Impact. Fill them with funding and tree crews; plant trees and train residents; 2,000 trees and 40 stewards; cooler streets and more walking; better health. Hang dashed boxes for assumptions: residents have time to join; trees survive the first summers.

### Stability landscape `k-landscape`
- Use: Tipping points, resilience and alternative states.
- Find: the stable states, what separates them, what pushes the system, and what makes return hard.
- Arrange: A curve with one valley per state. A ball shows where the system is now. An arrow shows the push. No numbers.
- Watch: It is a metaphor. Do not put numbers on the axes.
- Example: Draw a curve with two valleys and a ridge. Ball in the left valley, Clear lake. Dashed ball in the right valley, Cloudy lake. Mark the ridge as the tipping point. A red arrow shows how a nutrient pulse moves the system over.

### Spectrum `k-spectrum`
- Use: Positions between two poles.
- Find: the two poles and where each case, theory or system falls between them.
- Arrange: One horizontal bar with labeled ends. Place the stops in order and write a short gloss for each.
- Watch: Even spacing implies equal steps. Say if they are not.
- Example: Draw a horizontal gradient bar from Person decides to Machine decides. Place five evenly spaced stops: Manual, Assist, Shared, Supervised, Automatic, with a short gloss each, alternating above and below.

### Hierarchy pyramid `k-pyramid`
- Use: Ranked layers where the base supports the top.
- Find: the ranked levels, the ranking rule, and how many items are in each, if I say.
- Arrange: Layers with the base widest. A side arrow names the ranking rule.
- Watch: Readers assume a ranking. Use a list if there is none.
- Example: Draw a pyramid with five layers from top to bottom: Reviews; Randomized trials; Cohort studies; Case-control studies; Case reports and expert opinion. One hue from dark at the top to pale at the base. Side arrow for less risk of bias.

### Research gap bridge `k-gap`
- Use: The introduction figure that shows why the study exists.
- Find: what is known on each side, the exact question left open, and what my study adds.
- Arrange: Two cliffs, a labeled gap, and a bridge that names my study's link in one line.
- Watch: Check that the gap is real. Someone may have filled it.
- Example: Draw two cliffs with a gap. Left, known: heat varies block by block. Right, known: heat harms health. The gap: who is exposed, where and when?. A bridge named This study crosses it: links each person to street-level heat.

### Multi-scale zoom `k-zoom`
- Use: Linking a phenomenon across scales.
- Find: the scales I work at, the object at each, and the data and resolution used there.
- Arrange: Framed views in order of scale, joined by zoom wedges from a marked source area. Data and resolution below.
- Watch: Keep the same object in all views, or the zoom means nothing.
- Example: Draw three framed views linked by zoom wedges: City, Block, Person. Box the source area in each view before zooming in. Under each view, name the data and resolution: satellite, 30 m; street sensors, 1 m; wearable, 1 minute.

### Space-time path and prism `k-prism`
- Use: Time geography, activity spaces and access.
- Find: the anchor places, the fixed times, the time budget and the travel speed.
- Arrange: A map floor with time going up. A solid path for observed movement. A translucent double cone for what is reachable.
- Watch: Compute the prism from speed and time budget if you report results.
- Example: Draw a space-time diagram. A gridded map as the floor, time going up. A solid path through Home, Work, Home. At work around lunch, a translucent double cone that shows every place within reach. Mark the shop and one possible trip inside it.

### Driver-to-response chain `k-dpsir`
- Use: Environmental assessment and policy (the DPSIR scheme).
- Find: the drivers, pressures, state changes, impacts and responses in my case.
- Arrange: Five boxes in a ring, one example each. Dashed arrows from responses to the steps they act on.
- Watch: People confuse pressure with state. Define both in the caption.
- Example: Draw five linked boxes: Drivers, Pressures, State, Impact, Responses, with city growth, paved land, hotter nights, heat illness, cool roofs. Solid arrows run around the chain. Dashed green arrows go from Responses back to Drivers, Pressures and State.

### Layer stack `k-layerstack`
- Use: Data overlays, composite scores and layered systems.
- Find: the input layers, their order, and the rule that combines them.
- Arrange: Tilted sheets with the same outline, inputs below, result on top, a dashed line through one place. State the rule beside the top sheet.
- Watch: Show how the layers combine, in words or a formula.
- Example: Draw a stack of five tilted map sheets in the same outline, bottom to top: Streets, Buildings, Trees, Heat, Exposure score. A dashed vertical line passes through the same place on every sheet. Names on the right. Note that the top sheet is computed from the rest.

### Stock and flow `k-stockflow`
- Use: System dynamics and compartment models.
- Find: the stocks, the flows between them, the parameters, and what each flow depends on.
- Arrange: Boxes for stocks, valves for flows, circles for parameters, dashed arrows for information. Give units.
- Watch: Each flow needs a unit per time. Check it against the equations.
- Example: Draw a stock-and-flow diagram. Stocks as boxes: Susceptible, Infected, Recovered. Flows as double lines with valves: infection, recovery. Parameters as circles: contact rate beta, recovery rate gamma. Dashed arrows carry information to the valves.

### Hypothesized shapes `k-curves`
- Use: Showing what you expect before you show data.
- Find: the relation I expect, the rival shapes, and which theory predicts each.
- Arrange: Small panels with bare axes, one shape each, the theory's name above and one plain sentence below.
- Watch: Without ticks it reads as theory. Keep it that way.
- Example: Draw four small conceptual curves with bare axes: Linear, Saturating, Threshold, Inverted U. X: more shade. Y: more walking. No ticks, no numbers. One plain sentence under each: each step adds the same; gains fade; little, then a jump; best in the middle.

### Concept map `k-conceptmap`
- Use: How ideas relate, with the relation spelled out.
- Find: the key concepts and a verb for every relation between them.
- Arrange: The broadest concept on top. Each link reads as a sentence: concept, verb, concept.
- Watch: Node, verb, node should read as a true sentence.
- Example: Draw a concept map with 6 rounded nodes: Street trees, Shade, Water, Heat stress, Drought, Walking. Every arrow carries a verb: trees provide shade; trees need water; shade lowers heat stress; shade invites walking; drought limits water; drought worsens heat stress; heat stress discourages walking.

### Shift in view `k-shift`
- Use: Arguing for a new way to see a problem.
- Find: how the topic is usually seen, how I propose to see it, and what changes in measurement.
- Arrange: Two panels of equal size with an arrow. Gray for the old view, color for the new one. State both fairly.
- Watch: Describe the old view fairly. Its authors will review you.
- Example: Draw two panels joined by a thick arrow. Old view, gray: Places hold people, boxes with dots inside. New view, blue: People link places, nodes joined by curved flows. Same area and scale in both. One line under each on what gets measured: who lives there; who meets whom.

### Mixed-methods design `k-mixed`
- Use: Studies that join numbers and interviews.
- Find: the strands, their order, sample sizes, methods, and the point where they are combined.
- Arrange: One row per strand. Show clearly whether they run in parallel or one after the other, and where they merge.
- Watch: Show where they merge. That is what makes it mixed.
- Example: Draw a convergent mixed-methods design. Top strand: Survey n = 800, then regression. Bottom strand: Interviews n = 30, then themes. Both arrows meet at Merge, then lead to a joint reading. Mark what the strands share: same months, same places.

### Coupled systems `k-coupled`
- Use: Two systems that change each other.
- Find: the parts of each system, the links inside them, and what passes between the two.
- Arrange: Two framed systems side by side. Thin arrows inside, bold labeled arrows between them. Note delays.
- Watch: Name the delay or the scale if the two sides differ.
- Example: Draw two large rounded frames: Human system: Policy, Land use, Well-being and Natural system: Vegetation, Water cycle, Local climate. Arrows inside each frame, plus two bold arrows between them with verbs: clears or plants; cools or heats.

## Conceptual diagrams with icons

### Hub and spokes `n-hub`
- Use: One idea and its parts.
- Find: the central concept and the parts that define it, with one word or two for each.
- Arrange: Hub in the middle, parts evenly around it, one badge icon per part. Same distance for all.
- Watch: Spokes imply equal weight. Say so if they are not.
- Example: Draw a hub-and-spoke diagram with icons. Hub: Healthy street, road icon. Six spokes: Shade, Safe walking, Social life, Local shops, Transit, Low noise. Round badge icons, one color each, short bold labels under the badges.

### Causal chain `n-exposure`
- Use: Pathways where each step depends on the one before.
- Find: each step from cause to outcome, in order, and where someone can step in.
- Arrange: Left to right with one icon per step. Put possible interventions under the step they affect.
- Watch: Each arrow is a causal claim. Be ready to cite it.
- Example: Draw a five-step chain with two-tone icons: Source (factory), Transport (wind), Exposure (walker), Dose (heartbeat), Health effect (stethoscope). Arrows between them. Under the first three, green arrows show cut emissions, add green barriers, choose other routes.

### Shared-space overlap `n-onehealth`
- Use: Fields or systems that meet.
- Find: the two or three fields or systems, what each pair shares, and the shared core.
- Arrange: Overlapping circles, a two-tone icon in each, a line icon in each overlap, a badge at the center.
- Watch: Do not leave an overlap without a label.
- Example: Draw three overlapping circles with an icon and name in each: People, Animals, Ecosystems. Put a line icon in each pairwise overlap: shared infections, food, water. Red badge at the center for health.

### Stakeholder map `n-stakeholders`
- Use: Who decides, who is consulted, who is affected.
- Find: every actor, what they want, and whether they decide, advise or are affected.
- Arrange: Rings by influence with the decision in the center. One ring badge per actor. Leave no group out silently.
- Watch: Ask the people on it whether they agree with their place.
- Example: Draw nested ovals around a street plan. Inner ring, decide: City council, Residents, Shop owners, Transit agency. Outer ring, consulted: Local press, Schools, Funders, Researchers. Ring badge icons, one per actor.

### Research journey `n-journey`
- Use: Showing a project's path to a broad audience.
- Find: the stages of the project in order and one lesson or rule for each.
- Arrange: A winding path with evenly spaced badges, names in bold, one short line each.
- Watch: Real projects loop back. Add a return path if yours does.
- Example: Draw a winding road with six stops: Ask, Collect, Clean, Model, Explain, Act. A round badge icon sits on the road at each stop, with a bold name and a short reminder: a clear question; with consent; and document; and test; limits included; then review.

### Icon matrix `n-matrix`
- Use: Comparing sources, methods or cases on a few criteria.
- Find: the items to compare, up to six criteria, and the evidence for each rating.
- Arrange: Icons for rows and columns, filled, half or empty circles in the cells, and a key with the rating rule.
- Watch: State the rule for full, half and empty.
- Example: Draw a matrix. Rows with icons: Satellite, Phone GPS, Street images, Survey, Interview. Columns with icons: Where, When, Who, Why. Cells are filled, half or empty circles for strong, partial and none. Key below.

### Scenario branches `n-scenarios`
- Use: Futures that split from one present.
- Find: the present state, the decision point, the scenarios, and what each assumes.
- Arrange: One path that splits at the decision point. Equal visual weight for each branch. Outcomes at the ends.
- Watch: These are not forecasts. Say what each one assumes.
- Example: Draw one path that splits into three: Green city, Small steps, As usual. Badge icons at both ends. Two short lines per scenario on what is done and what happens to heat days. Mark the point where choices are made before 2030.

### Trade-off balance `n-tradeoff`
- Use: Two goals that pull against each other.
- Find: the two goals in tension and what each gains and costs.
- Arrange: A balance with one goal per pan and up to three short points under each. Keep it level unless the evidence tips it.
- Watch: The tilt says which side wins. Set it on purpose.
- Example: Draw a tilted balance scale. Left pan: Privacy, shield icon, with coarser grid, fewer days, no home points. Right pan: Detail, target icon, with exact routes, rare groups, local effects. One plain sentence below.

### Dimension wheel `n-wheel`
- Use: A concept with many equal dimensions.
- Find: the concept and its dimensions, all at the same level.
- Arrange: Equal segments around the concept, one icon and one word each, related dimensions side by side.
- Watch: More than ten segments will not fit readable labels.
- Example: Draw a wheel with eight equal segments around Urban vitality: Movement, People, Services, Nature, Economy, Culture, Safety, Access. Pale tint per segment, strong color on the outer rim, one line icon and one word in each.

### Human and AI roles `n-humanai`
- Use: Who does what in a workflow with a model.
- Find: what people do, what the model does, the handoffs, and who approves.
- Arrange: One lane per role, steps in order, dashed line for the loop. End in the lane that is accountable.
- Watch: Show who has the last word.
- Example: Draw two swimlanes: Planner and AI model. Steps with icons: Sets goal, Finds sites, Checks, Revises, Decides. Solid arrows for the order, one dashed red loop between Checks and Revises labeled until good enough.

### Pillars `n-pillars`
- Use: A goal that rests on a few activities and a shared base.
- Find: the goal, the main activities, and what they all depend on.
- Arrange: Roof for the goal, one pillar per activity with an icon, base steps for shared foundations.
- Watch: It says all pillars are needed. Drop any that is not.
- Example: Draw a temple. Roof: Fair access to cool places. Four pillars with icons: Map, Listen, Plant, Measure, one short line each. Two base steps: open data and shared standards; trust between city and residents.

### Opening the black box `n-blackbox`
- Use: Explainable AI and interpretation papers.
- Find: the inputs, the model, the prediction, and the kind of explanation used.
- Arrange: Inputs left, dark model box in the middle with a magnifier, prediction and explanation right. Repeat the input colors inside the lens.
- Watch: An explanation of the model is not proof about the world.
- Example: Draw a dark box labeled Model with three icon inputs: Heat, Canopy, Transit. A large magnifier over the box shows a small network in the input colors. Outputs: predicted visits and fewer visits because it is hot.

## Geography and GIS diagrams

### GIS workflow `g-workflow`
- Use: Methods sections that join several spatial datasets.
- Find: each dataset with its source and resolution, each processing step, the join and the outputs.
- Arrange: Datasets left, preparation in the middle, join, then outputs. Print the unit or cell size at the join.
- Watch: Write the cell size or unit at the join.
- Example: Draw a GIS workflow from left to right. Sources with icons: surface heat raster, census tracts, place visits. Preparation: reproject and resample; clean and rasterize; snap to hexagons. All meet in a spatial join, which feeds a spatial model and an exposure map.

### GeoAI architecture `g-geoai`
- Use: Models that fuse images, movement, text and location.
- Find: the input types, encoders, fusion method, location encoding, training objective and tasks.
- Arrange: Inputs with icons left, one encoder each, fusion in the middle, tasks right. Mark frozen parts.
- Watch: Say which encoders are frozen and which are trained.
- Example: Draw a multimodal GeoAI architecture. Inputs with icons: satellite images, street views, mobility traces, place text. One encoder per input. Fusion block with location encoding. One place vector as colored cells. Heads: population, heat risk, land use.

### Remote sensing geometry `g-sensing`
- Use: How a sensor sees the ground.
- Find: the sensor type, energy source, view angle, swath, resolution and surfaces.
- Arrange: Side view with energy source, atmosphere, ground and sensor. Number the energy path.
- Watch: For radar or lidar, the energy starts at the sensor.
- Example: Draw the geometry of passive optical sensing. Sun at the upper left, sensor at the upper right with a translucent view cone and its swath on the ground. Arrows for incoming, scattered, and reflected and emitted energy, through a labeled atmosphere. Ground: trees, buildings, water.

### Observation platforms `g-platforms`
- Use: Comparing sensors by height, coverage and timing.
- Find: the platforms, their heights, coverage, resolution and revisit time.
- Arrange: A vertical height scale with one row per platform and two arrows for the trade-off.
- Watch: Heights are typical values. Give yours.
- Example: Draw a vertical scale of observation platforms with badge icons: satellite 700 km, aircraft 1 to 5 km, drone 100 m, street images 2.5 m, wearable on the body. Beside each: what it covers and how often. Two opposite arrows: wider view, finer detail.

### Raster and vector `g-rastervector`
- Use: Teaching, and explaining a conversion step.
- Find: the features to show, their geometry type, and the cell size.
- Arrange: The same extent twice with shared colors. Derive the raster from the vector.
- Watch: Compute the raster from the vector, do not redraw it.
- Example: Draw the same small landscape twice: a river, a forest, a road, an L-shaped building and one well. Left as vector shapes with visible vertices. Right as an 18 by 18 raster grid. Same extent, same colors, one legend.

### Resolution comparison `g-resolution`
- Use: What is lost when cells get larger.
- Find: the finest dataset and the cell sizes to compare.
- Arrange: Same extent side by side, resampled from the finest one, with cell counts and what is lost.
- Watch: Use the resampling method of your study.
- Example: Show one scene at 1 m, 5 m and 15 m, side by side, same extent. Average the finest version to make the others. Under each: number of cells and what can still be seen. Arrow from more detail to less.

### Zoning effect (MAUP) `g-maup`
- Use: Results that change with the units of analysis.
- Find: point or fine-unit data and at least two zonings of the same area.
- Arrange: The same data under each zoning with one shared color scale and the range of rates printed.
- Watch: Tiny zones give unstable rates. Show the counts.
- Example: Draw the same 90 points, some ill under three zonings: 4 squares, 4 strips, 16 squares. Shade zones by computed rate on one shared scale. Print the lowest and highest rate under each map.

### Spatial autocorrelation `g-autocorr`
- Use: Explaining what Moran's I measures.
- Find: a variable on areas or a grid and the neighbor definition.
- Arrange: The observed map beside clustered and random references, with Moran's I computed for each.
- Watch: Name the neighbor rule. The value depends on it.
- Example: Draw three 8 by 8 grids: clustered, random and dispersed. Compute Moran's I for each with rook neighbors and print it. Mark the three values on a line from +1 to −1.

### Spatial cross-validation `g-spatialcv`
- Use: Why a random split overstates accuracy.
- Find: sample locations, the split method, block size and scores under both splits.
- Arrange: Two maps with the same points. Put my measured scores below each.
- Watch: Choose the block size from the range of autocorrelation.
- Example: Draw the same map points twice. Left: random split with test points among training points. Right: 4 by 4 blocks with whole blocks held out. Same colors, one legend, one plain sentence under each on what the score means.

### Local regression idea `g-localreg`
- Use: Introducing GWR and other local models.
- Find: the variables, bandwidth or kernel, and two places with different slopes.
- Arrange: A map with two kernels linked to two scatter plots on the same axes.
- Watch: Explain how the bandwidth was chosen.
- Example: Draw a point map with two circular kernels, points inside scaled by weight. Dashed arrows lead to two small scatter plots with fitted lines: West: canopy cools a lot; East: canopy cools little. Same axes in both.

### Buffer and network access `g-access`
- Use: Straight-line distance against real travel.
- Find: the origins, services, street network, barriers, mode and limit.
- Arrange: Buffer and network reach side by side with the same limit. Print how many services each counts.
- Watch: Name the travel mode and speed.
- Example: Draw a street grid with a river and two bridges twice. Left: a circle of five blocks around home. Right: streets reachable within the same distance, computed on the network. Fill the parks that count as near and print both totals.

### From GPS points to activity space `g-trajectory`
- Use: Mobility methods.
- Find: timestamped points and the rules for stays, trips and home.
- Arrange: Four stages from one simulated trace, with the rule printed under each stage.
- Watch: Never plot a real person's home. Simulate the trace.
- Example: Draw four panels from one trace: raw GPS points, stay points, trips, activity space. Icons mark home, work, shop. State the rule for a stay: 20 minutes within 100 m. Ellipse for the activity space.

### Gravity and distance decay `g-gravity`
- Use: Spatial interaction theory.
- Find: places with sizes, distances or costs, and observed flows if there are any.
- Arrange: A network with scaled links, and the decay curve fitted to my data.
- Watch: Give the decay function if you estimate it.
- Example: Two panels. Left: three places sized by population, link width by expected flow. Right: distance decay curves for flights, commuting, walking, bare axes named Distance and Interaction, one dash pattern each.

### Types of spatial diffusion `g-diffusion`
- Use: How ideas, diseases or innovations spread.
- Find: what spreads, where it starts, when it arrives and by which channel.
- Arrange: One panel per type that applies, dots shaded by time, arrows for direction.
- Watch: Real cases mix the types.
- Example: Three panels: expansion, relocation and hierarchical diffusion. Dots shaded by time, arrows for direction. One example each: a rumor, a migrating group, a fashion.

### Central place pattern `g-centralplace`
- Use: Settlement and service hierarchies.
- Find: settlements by rank, their services and market areas.
- Arrange: A regular lattice, or my real places with Voronoi market areas. Dot size by rank.
- Watch: It assumes a flat, uniform plain.
- Example: Draw a central place lattice. Small hexagons around villages, larger ones around towns, one bold hexagon for the city. Dot size by rank. Short note: higher places offer more and serve a wider market.

### Classic city models `g-citymodels`
- Use: Urban geography teaching and reviews.
- Find: the zones in my city and which model they resemble.
- Arrange: The classic models in a row and my city beside them, in the same colors.
- Watch: They describe US cities of their time. Say so.
- Example: Draw three schematic city models side by side: concentric zones (Burgess, 1925), sectors (Hoyt, 1939), multiple nuclei (Harris and Ullman, 1945). Same five land uses and colors in all, one legend.

### Urban heat profile `g-heatprofile`
- Use: Heat islands and other transects.
- Find: values along a line and the land use under each part.
- Arrange: Skyline or land-use strip below, measured curve with its range above, shared horizontal axis.
- Watch: Replace the curve with measurements when you have them.
- Example: Draw a transect from rural, suburb, downtown, park, business, rural. Skyline below, evening air temperature curve above on the same horizontal axis. Dip over the park. Label it as illustrative.

### Landscape process section `g-watercycle`
- Use: Hydrology and Earth science processes.
- Find: the stores, the flows between them, and amounts if I give any.
- Arrange: A landscape section with labeled arrows. Scale the arrow width only if I give amounts.
- Watch: Arrow width suggests amount. Keep it equal or scale it.
- Example: Draw a landscape cross-section of the water cycle from mountain to lake. Arrows and labels for rain and snow, runoff, soaking in, groundwater flow, evaporation, transpiration, moving clouds. Dashed arrows below ground, solid above.

### Street view analysis `g-streetview`
- Use: Turning street images into variables.
- Find: example images, class labels and the shares per class.
- Arrange: Image, mask and stacked bar in the same colors. Use an image I may publish.
- Watch: Blur faces and plates in real images.
- Example: Draw three parts. Left: a street image. Middle: the same scene as class colors. Below: one stacked bar with the share of building, trees, sky, road, sidewalk, cars and people. Same colors in mask and bar.

### Digital twin `g-digitaltwin`
- Use: City models linked to live data.
- Find: the real system, the sensors, the model, the update rate and what comes back.
- Arrange: The real place and its wireframe side by side with one arrow each way.
- Watch: Without the return arrow it is only a 3D model.
- Example: Draw an isometric city block next to its wireframe twin. Orange arrow to the twin: sensors stream. Green arrow back: tested actions return. Small line icons under each: heat, traffic, water; forecast, what if, alerts.

### Spectral signatures `g-spectral`
- Use: Why bands separate surfaces.
- Find: wavelength and reflectance for each surface, and the sensor's bands.
- Arrange: Curves with direct names over pale band bars. Give the source of the spectra.
- Watch: The demo curves are schematic. Use a spectral library.
- Example: Reflectance against wavelength from 400 to 2,400 nm for leaves, dry soil, pavement, water. Pale vertical bars for blue, green, red, NIR, SWIR 1, SWIR 2. Names on the curves, one dash pattern each.

### Vegetation time series `g-ndvi`
- Use: Phenology, drought, fire and recovery.
- Find: dates, index values, quality flags and events.
- Arrange: Dots for clear dates, a smoothed line, shaded seasons, dashed lines for events.
- Watch: Name the sensor, the filter and the smoothing.
- Example: NDVI from 2019 to 2024 for one site. Clear observations as dots, cloudy ones as gray crosses, smoothed line on top, growing seasons shaded. Dashed red line at the fire.

### Origin-destination matrix `g-odmatrix`
- Use: Flows among a limited number of zones.
- Find: origin, destination and volume for each pair.
- Arrange: A matrix ordered by geography, values in the cells, square-root color scale.
- Watch: Within-zone trips dominate. Consider hiding the diagonal.
- Example: Matrix of trip shares between 6 zones, origins down, destinations across. Sequential colors on a square-root scale, value in each cell, zones ordered from the center outward.

