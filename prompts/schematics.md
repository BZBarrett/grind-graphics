# Schematics

## Method pipeline

<img src="../img/d-pipeline.webp" width="480" alt="Method pipeline demo">

Three to six processing stages in a fixed order.

**Structure for your own material**

- Find: the input, each processing step in order, what passes between steps, and the output. Note which step is new.
- Arrange: Left to right, in three zones: input, processing, output. Show one small example picture for the input and one for the output. Emphasize the new step.

**Demo prompt**

> Draw a left-to-right method pipeline for satellite change detection. Three zones: Input, Processing, Output. Input holds a stack of satellite tiles. Processing holds Cloud mask and Align dates in parallel, both feeding Change model. Output holds a small change map. Right-angle arrows for data flow. Emphasize Change model with a darker fill.

**With blanks**

> Draw a left-to-right method pipeline for [project]. Three zones: [Input, Processing, Output]. Input holds [items]. Processing holds [steps]. Output holds [result]. Right-angle arrows for data flow. Emphasize [the new part] with a darker fill.

**Watch out:** Ask for one small picture per input and output. Boxes alone are hard to remember.

## Neural network architecture

<img src="../img/d-network.webp" width="480" alt="Neural network architecture demo">

Showing tensor shapes, depth and connections.

**Structure for your own material**

- Find: every layer or block, tensor sizes, the direction of the forward pass, and any skip or attention links.
- Arrange: Blocks sized by tensor shape, left to right or as a U. Solid arrows for the forward pass, dashed for skips. Print the sizes I give.

**Demo prompt**

> Draw the architecture of a U-Net as 3D blocks. Block height shows spatial size, width shows channel count. Encoder on the left with channels 64, 128, 256, bottleneck 512, decoder on the right mirrored. Solid arrows for the forward pass, dashed gray arrows for skip connections. Print the channel count under each block.

**With blanks**

> Draw the architecture of [model] as 3D blocks. Block height shows spatial size, width shows channel count. Encoder on the left with channels [64, 128, 256], bottleneck [512], decoder on the right mirrored. Solid arrows for the forward pass, dashed gray arrows for [skip connections]. Print the channel count under each block.

**Watch out:** Verify each number against the code. This is where generated figures fail most.

## Agent workflow

<img src="../img/d-agents.webp" width="480" alt="Agent workflow demo">

LLM and multi-agent papers with roles, messages and loops.

**Structure for your own material**

- Find: each agent or tool, its role, the messages they exchange, their order, and when the loop stops.
- Arrange: One simple character per role, one short message each, solid arrows for handoffs, one dashed arrow for the feedback with its condition.

**Demo prompt**

> Draw a multi-agent workflow with 4 simple robot characters, same design, different colors: Planner, Retriever, Writer, Critic. One short speech bubble each: Split the task / Find 5 papers / Draft answer. Solid arrows for handoffs in order. One dashed red arrow from Critic to Retriever labeled revise if a claim lacks a source.

**With blanks**

> Draw a multi-agent workflow with [4] simple robot characters, same design, different colors: [Planner, Retriever, Writer, Critic]. One short speech bubble each: [messages]. Solid arrows for handoffs in order. One dashed red arrow from [Critic to Retriever] labeled [condition].

**Watch out:** State the loop's exit condition or the figure implies it never ends.

## Graphical model

<img src="../img/d-theory.webp" width="480" alt="Graphical model demo">

Probabilistic models and theory papers.

**Structure for your own material**

- Find: every variable, whether it is observed, the dependencies, and which indices repeat.
- Arrange: Circles for variables, shaded if observed. Arrows for dependencies. Rounded plates for repeats with the index in the corner.

**Demo prompt**

> Write TikZ code for the plate diagram of latent Dirichlet allocation. Nodes: alpha, theta, z, w, beta. Edges: alpha to theta, theta to z, z to w, beta to w. Plates: N around z and w; M around theta and the N plate. Shade w only. Serif italic math, black on white, one accent tint, short gray gloss under each node.

**With blanks**

> Write TikZ code for the plate diagram of [model]. Nodes: [variables]. Edges: [edges]. Plates: [plates]. Shade [observed nodes] only. Serif italic math, black on white, one accent tint, short gray gloss under each node.

**Watch out:** Give the edge list. Do not let the model recall the structure for you.

## 3D geometry

<img src="../img/d-geometry.webp" width="480" alt="3D geometry demo">

Cameras, rays, poses and point clouds.

**Structure for your own material**

- Find: the viewpoints or sensors, the target, the rays or distances, and the coordinate frame.
- Arrange: Viewpoints below, target above, dashed rays between them, a small axis triad. Compute the positions so that lines meet.

**Demo prompt**

> Draw the geometry of three-view triangulation. 3 camera frustums in different colors below, a point cloud colored by horizontal position above, one dashed ray from each camera center to 3D point X. Add a small x, y, z axis triad. White background, thin lines, labels next to cameras.

**With blanks**

> Draw the geometry of [setup]. [3] camera frustums in different colors below, a point cloud colored by [depth] above, one dashed ray from each camera center to [the target]. Add a small x, y, z axis triad. White background, thin lines, labels next to cameras.

**Watch out:** Compute ray endpoints in code so they really meet.

## Mechanism pathway

<img src="../img/d-pathway.webp" width="480" alt="Mechanism pathway demo">

Cell signaling, regulation and causal chains in biology.

**Structure for your own material**

- Find: the entities, their location, the order of events, and whether each link activates, inhibits, converts or moves something.
- Arrange: Top to bottom through labeled compartments. A different arrowhead for each kind of link, with a small key.

**Demo prompt**

> Draw a signaling pathway from top to bottom. A lipid bilayer separates outside cell from cytoplasm; the nucleus is at the bottom. Sequence: Ligand binds Receptor, activates Kinase A, activates Kinase B, activates TF, which moves to the target gene. Inhibitor blocks Kinase B. Pointed arrow means activates, flat bar means inhibits, dotted arrow means moves to. Include that key.

**With blanks**

> Draw a signaling pathway from top to bottom. A lipid bilayer separates [outside from cytoplasm]; the nucleus is at the bottom. Sequence: [chain]. [Inhibitor] blocks [target]. Pointed arrow means activates, flat bar means inhibits, dotted arrow means moves to. Include that key.

**Watch out:** Check every arrowhead. Activation and inhibition get swapped.

## Experimental setup

<img src="../img/d-apparatus.webp" width="480" alt="Experimental setup demo">

Optics, benches, field sites and hardware.

**Structure for your own material**

- Find: the parts, the path of the signal or sample, what moves, and what is recorded.
- Arrange: Top view. Follow the path in order from source to detector. Show the readout beside the detector.

**Demo prompt**

> Draw a top-view schematic of a Michelson interferometer. Parts: laser, beam splitter at 45 degrees, fixed mirror 1, movable mirror 2, detector. Path: laser to splitter, one arm to each mirror, both arms return to the splitter and on to the detector. Show mirror 2 moving by delta d with a double arrow and the fringe pattern beside the detector.

**With blanks**

> Draw a top-view schematic of [instrument]. Parts: [list]. Path: [path]. Show [motion] with a double arrow and [readout] beside the detector.

**Watch out:** Describe the path in order. A parts list is not enough.

## Participant flow

<img src="../img/d-consort.webp" width="480" alt="Participant flow demo">

Trials (CONSORT), reviews (PRISMA) and any study with exclusions.

**Structure for your own material**

- Find: the number of people or records at each step and the reason for every exclusion.
- Arrange: Top to bottom. Exclusions branch right, study arms split evenly. Check that each split adds up and report mismatches.

**Demo prompt**

> Write code for a CONSORT-style flow diagram with these counts: assessed 240; excluded 40 (not eligible 28, declined 12); randomized 200; 100 per arm; lost 6 and 4; analyzed 94 and 96. Exclusions branch to the right. Plain black boxes on white. Before drawing, check that every split adds up and report any mismatch.

**With blanks**

> Write code for a [CONSORT]-style flow diagram with these counts: [counts]. Exclusions branch to the right. Plain black boxes on white. Before drawing, check that every split adds up and report any mismatch.

**Watch out:** Follow the current official template for your study type.

## Graphical abstract

<img src="../img/d-abstract.webp" width="480" alt="Graphical abstract demo">

The one-glance summary next to the title.

**Structure for your own material**

- Find: the problem, what was done, the main finding, and the one number that matters, if I give one.
- Arrange: Three panels from left to right with one picture and at most six words each. The question runs along the bottom.

**Demo prompt**

> Create a landscape graphical abstract with three panels: Problem, Approach, Finding. Problem: dense blocks run hot in summer. Approach: street sensors linked to tree inventories. Finding: shaded blocks stay cooler. One picture and at most 6 words per panel, large arrows between panels, question along the bottom: Can shade cut street heat?.

**With blanks**

> Create a landscape graphical abstract with three panels: Problem, Approach, Finding. Problem: [scene]. Approach: [scene]. Finding: [scene]. One picture and at most [6] words per panel, large arrows between panels, question along the bottom: [question].

**Watch out:** Some publishers restrict AI image tools here. See the venue rules below.

## Conceptual framework

<img src="../img/d-framework.webp" width="480" alt="Conceptual framework demo">

Social science models with hypotheses.

**Structure for your own material**

- Find: the independent, mediating, moderating, control and outcome variables, and the hypotheses with their expected signs.
- Arrange: Predictors left, mediators in the middle, outcome right. A moderator's arrow ends on a path. Label the hypotheses.

**Demo prompt**

> Draw a conceptual framework. Predictors on the left: perceived safety, street greenery, access to transit. Mediator in the middle: intention to walk. Outcome on the right: walking trips. Label paths H1 to H4 with + signs. Weather moderates H4 with a dashed arrow that ends on the path, not on a box. Show the direct path from transit dotted.

**With blanks**

> Draw a conceptual framework. Predictors on the left: [list]. Mediator in the middle: [name]. Outcome on the right: [name]. Label paths [H1 to H4 with + signs]. [Weather] moderates [H4] with a dashed arrow that ends on the path, not on a box. Show [the controlled direct path] dotted.

**Watch out:** A moderator points at an arrow. Models often point it at a box.

## Causal graph (DAG)

<img src="../img/d-dag.webp" width="480" alt="Causal graph (DAG) demo">

Stating identification assumptions.

**Structure for your own material**

- Find: the exposure, outcome, confounders, mediators and colliders, and the causal claims I make.
- Arrange: Left to right from exposure to outcome. Box the variables I adjust for. No cycles. List the arrows that are missing on purpose.

**Demo prompt**

> Write code for a causal DAG. Exposure Shade, outcome Walking, mediator Heat, confounder Income, collider Visits. Edges: Income to Shade, Income to Walking, Shade to Heat, Heat to Walking, Shade to Visits, Walking to Visits. Draw a box around variables I adjust for: Income. Put the role beside each node. No cycles.

**With blanks**

> Write code for a causal DAG. Exposure [X], outcome [Y], mediator [M], confounder [C], collider [S]. Edges: [edges]. Draw a box around variables I adjust for: [list]. Put the role beside each node. No cycles.

**Watch out:** The missing arrows are the assumptions. Read them out loud.

## Layered system

<img src="../img/d-layers.webp" width="480" alt="Layered system demo">

Software, data platforms and infrastructure.

**Structure for your own material**

- Find: the components, the layer each belongs to, and which component calls which.
- Arrange: Horizontal bands from interface to storage. Draw only the calls I describe.

**Demo prompt**

> Draw a layered architecture diagram with 4 horizontal bands from top to bottom: Interface, Services, Models, Storage. Put 3 components in each: Web app, Mobile app, Notebook; Auth, Query API, Job queue; Forecast, Matching, Explainer; Raw files, Feature store, Results DB. Use cylinders for storage. Draw only these calls: each interface to services, services to models, models to storage.

**With blanks**

> Draw a layered architecture diagram with [4] horizontal bands from top to bottom: [bands]. Put [3] components in each: [components]. Use cylinders for storage. Draw only these calls: [calls].

**Watch out:** Ask for real calls only. Decorative arrows mislead readers.

## Study timeline

<img src="../img/d-timeline.webp" width="480" alt="Study timeline demo">

Protocols, grant plans and longitudinal designs.

**Structure for your own material**

- Find: each phase with start and end, the measurement points, and the milestones.
- Arrange: One row per phase on a shared time axis. Dashed vertical lines for milestones. Show overlaps as they are.

**Demo prompt**

> Draw a study timeline from January to August. Rows with start and end: Recruit Jan to Feb; Baseline mid-Feb to mid-Mar; Intervention mid-Mar to Jun; Follow-up Jul; Analysis mid-Jul to Aug. Vertical dashed lines with diamonds for Randomize and Primary outcome. One color per phase type, month grid behind, row names on the left.

**With blanks**

> Draw a study timeline from [January to August]. Rows with start and end: [rows]. Vertical dashed lines with diamonds for [milestones]. One color per phase type, month grid behind, row names on the left.

**Watch out:** Overlapping phases are easy to miss. Give exact dates.

## Taxonomy tree

<img src="../img/d-taxonomy.webp" width="480" alt="Taxonomy tree demo">

Survey papers and method reviews.

**Structure for your own material**

- Find: the categories, their subcategories, and examples or references for each.
- Arrange: A left-to-right tree, one color per branch, equal leaf spacing. Point out any item that fits two branches.

**Demo prompt**

> Draw a left-to-right taxonomy tree. Root: Explainable models. Branches and leaves: Built in: linear model, decision tree. Feature-based: SHAP, permutation importance, partial dependence. Example-based: counterfactual, prototype. One color per branch, darker for the branch, pale for its leaves. Right-angle connectors, equal leaf spacing.

**With blanks**

> Draw a left-to-right taxonomy tree. Root: [name]. Branches and leaves: [tree]. One color per branch, darker for the branch, pale for its leaves. Right-angle connectors, equal leaf spacing.

**Watch out:** Leaves should be the same kind of thing. Fix the list first.

## Exploded view

<img src="../img/d-exploded.webp" width="480" alt="Exploded view demo">

Devices, sensors, wearables and layered materials.

**Structure for your own material**

- Find: the parts, their assembly order, and what each does.
- Arrange: Parts float along one axis in order. Same viewing angle for all. Numbered callouts in one column.

**Demo prompt**

> Draw an exploded view of a low-cost air sensor. 5 parts float along one vertical axis in assembly order, top to bottom: rain cap, intake fan, sensor board, battery, base. Same three-quarter viewing angle for all parts, thin outlines, flat colors, dashed axis line. Numbered callouts on the right, aligned in one column.

**With blanks**

> Draw an exploded view of [device]. [5] parts float along one vertical axis in assembly order, top to bottom: [parts]. Same three-quarter viewing angle for all parts, thin outlines, flat colors, dashed axis line. Numbered callouts on the right, aligned in one column.

**Watch out:** Order and orientation drift. Compare with a photo or CAD view.

## Cross-section

<img src="../img/d-crosssection.webp" width="480" alt="Cross-section demo">

Tissue, soil, geology, materials and buildings.

**Structure for your own material**

- Find: the layers from top to bottom, their relative thickness, and what flows through them.
- Arrange: A cut view with labels in one column on the right. Add a scale bar only if I give dimensions. Otherwise write "not to scale".

**Demo prompt**

> Draw a labeled cross-section of a leaf. Layers from top to bottom: cuticle, upper epidermis, tall palisade cells, loose spongy cells with air gaps, lower epidermis with one stoma and guard cells. Flat textbook colors, thin outlines. Labels in one column on the right with horizontal leader lines. Add a carbon dioxide arrow entering the stoma. Write "not to scale".

**With blanks**

> Draw a labeled cross-section of [object]. Layers from top to bottom: [layers]. Flat textbook colors, thin outlines. Labels in one column on the right with horizontal leader lines. Add [flow]. Write "not to scale".

**Watch out:** Add a scale bar only if you have real dimensions.

## Sequence diagram

<img src="../img/d-sequence.webp" width="480" alt="Sequence diagram demo">

Protocols, data collection and who-sends-what.

**Structure for your own material**

- Find: the actors, the messages in order, what repeats, and where personal data are changed or stored.
- Arrange: One lane per actor, time running downward, a shaded block around what repeats.

**Demo prompt**

> Write Mermaid or SVG code for a sequence diagram. Lanes: Participant, Phone app, Server, Researcher. Messages in order: consent, create ID, send survey, answers, encrypted upload, de-identified data. Shade the block that repeats daily for 14 days. Solid arrows for sends, dashed for prompts. Time runs downward.

**With blanks**

> Write Mermaid or SVG code for a sequence diagram. Lanes: [lanes]. Messages in order: [messages]. Shade the block that [repeats daily for 14 days]. Solid arrows for sends, dashed for prompts. Time runs downward.

**Watch out:** Show where personal data stops. Reviewers look for it.

## Cycle

<img src="../img/d-cycle.webp" width="480" alt="Cycle demo">

Feedback loops, life cycles and iterative methods.

**Structure for your own material**

- Find: the stages and whether the last one truly leads back to the first.
- Arrange: Equal nodes clockwise from the top, curved arrows between neighbors, the topic in the center. If it is not a cycle, tell me.

**Demo prompt**

> Draw a circular diagram with 5 equal nodes, clockwise from the top: Collect, Clean, Model, Publish, Reuse. Thick curved arrows between neighbors, one color per node, Research data life cycle in the center. No extra icons.

**With blanks**

> Draw a circular diagram with [5] equal nodes, clockwise from the top: [nodes]. Thick curved arrows between neighbors, one color per node, [title] in the center. No extra icons.

**Watch out:** Use it only if the last step truly feeds the first.

## Side-by-side comparison

<img src="../img/d-comparison.webp" width="480" alt="Side-by-side comparison demo">

Prior method against yours, or before and after.

**Structure for your own material**

- Find: what the two approaches share, what differs, and the consequence of the difference.
- Arrange: Two panels with the same layout. Shared parts stay in place and stay gray. Only the difference is colored.

**Demo prompt**

> Draw two panels with the same layout. Left, gray: each stage has its own loss. Right, one accent color: one shared loss with gradients to every stage. Keep Encoder, Matcher, Decoder in the same positions in both. Color only the difference red. One plain sentence under each panel on how errors or gradients travel.

**With blanks**

> Draw two panels with the same layout. Left, gray: [prior]. Right, one accent color: [ours]. Keep [shared parts] in the same positions in both. Color only the difference red. One plain sentence under each panel on [consequence].

**Watch out:** If the layouts differ, readers cannot spot the change.

## Cover art

<img src="../img/d-cover.webp" width="480" alt="Cover art demo">

Journal cover proposals, talks and lab websites.

**Structure for your own material**

- Find: the central idea in one sentence and one physical image that could stand for it.
- Arrange: One large shape that reads at thumbnail size. No text. Suggest two metaphors first if I have not chosen one.

**Demo prompt**

> Abstract cover image about flow inside a bounded system. Hundreds of fine colored streamlines sweeping through a circle marked like a dial. Deep blue background, coral, amber, teal and pale blue strokes. Strong single shape that reads at thumbnail size. Keep the top fifth quiet for a masthead. No text, no logos.

**With blanks**

> Abstract cover image about [idea]. [Metaphor]. Deep blue background, [coral, amber, teal and pale blue] strokes. Strong single shape that reads at thumbnail size. Keep the top fifth quiet for a masthead. No text, no logos.

**Watch out:** Covers usually need the editor's permission for AI images.
