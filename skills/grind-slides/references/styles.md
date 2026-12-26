# The 24 styles

Pick by talk and audience, then use `themes/<id>.json`.

| Style | id | Best for |
|---|---|---|
| Assertion and evidence | `evidence` | conference talk, seminar or invited talk, thesis defense |
| Quiet white | `quiet` | seminar or invited talk, job talk, keynote |
| LaTeX talk | `latex` | conference talk, seminar or invited talk, lecture |
| Swiss grid | `swiss` | keynote, job talk, lightning talk |
| Dark stage | `stage` | keynote, conference talk |
| Large type | `bigtype` | keynote, lightning talk, public talk |
| Thesis defense | `defense` | thesis defense, seminar or invited talk |
| Editorial | `editorial` | seminar or invited talk, public talk, keynote |
| Chalkboard | `chalk` | lecture, workshop or tutorial |
| Field notebook | `notebook` | workshop or tutorial, lab meeting, lecture |
| Map atlas | `atlas` | conference talk, seminar or invited talk, lecture |
| Image first | `imagefirst` | keynote, public talk, seminar or invited talk |
| Blueprint | `blueprint` | conference talk, lecture |
| Clinical conference | `clinical` | conference talk, grant or panel briefing |
| ML conference | `mlconf` | conference talk, lightning talk, lab meeting |
| Data newsroom | `newsroom` | public talk, grant or panel briefing, conference talk |
| Humanities reading | `reading` | seminar or invited talk, lecture, job talk |
| High contrast | `access` | lecture, public talk, conference talk |
| Bento cards | `bento` | lab meeting, grant or panel briefing, lightning talk |
| Two-ink print | `twoink` | workshop or tutorial, public talk, lecture |
| Grant briefing | `grant` | grant or panel briefing, job talk |
| Lightning talk | `lightning` | lightning talk, conference talk |
| Print handout | `handout` | lecture, thesis defense |
| Earth and ecology | `ecology` | conference talk, public talk, workshop or tutorial |

## Assertion and evidence `evidence`

The default for results talks. One claim per slide, one picture that proves it.

- Feel: Direct and calm. The headline speaks, the picture shows.
- Color: White, near-black #1C2430 text, one teal accent #0B7A75. Everything that is not the point is gray.
- Type: Arial. Headlines are full sentences, bold, 32 pt, at most two lines. Text 20 to 22 pt.
- Layout: Headline at the upper left on every slide. The picture fills the rest. No bullet lists.
- Figures: One highlighted series, others gray, labels on the data. No legend box.
- Avoid: Topic titles such as Results, bullet lists, decoration, logos on every slide.
- Watch: Headlines take longer to write. Write them first, as an outline of the talk.
- Matching figure looks: One line in focus `p-focus`, Light gray journal `t-light`, Gray plus one accent `s-grayaccent`, Line `i-line`

## Quiet white `quiet`

Invited talks and small rooms where the speaker carries the story.

- Feel: Airy and restrained. Much empty space.
- Color: White, soft black #22262B, cool gray #6E7681 and one muted blue #3E6C94, used only on data.
- Type: Calibri, regular weight, titles 34 pt without bold. Few words.
- Layout: Wide 1.1 inch margins, small title, one object in the middle, nothing boxed.
- Figures: Thin lines, no gridlines unless needed, values printed next to marks.
- Avoid: Boxes, fills, bold everywhere, more than one accent.
- Watch: Faint grays can vanish on weak projectors. Keep text at #6E7681 or darker.
- Matching figure looks: Minimal ink `p-tufte`, Minimal line `t-minimal`, Thin line art `s-line`, Fine line `i-fine`

## LaTeX talk `latex`

Math, theory and computer science audiences who expect a Beamer look.

- Feel: Formal, compact and familiar.
- Color: Pale gray page #FAFAFA, dark slate band #23373B, orange #C5571B for alerts, teal #1B7F79 for examples.
- Type: Cambria for titles and text, Cambria Math for equations. Titles 30 pt in the band.
- Layout: Title band across the top. Content below in one or two columns. Slide number at the lower right.
- Figures: Serif labels that match the text, thin axes, booktabs tables.
- Avoid: Blue shaded boxes, navigation symbols, rows of tiny section names.
- Watch: Numbered equations help only if you refer back to them.
- Matching figure looks: LaTeX native `p-latex`, Light gray journal `t-light`, Thin line art `s-line`, Line `i-line`

## Swiss grid `swiss`

Design-aware audiences and bold single messages.

- Feel: Strict, confident, typographic.
- Color: White, black #111111 and red #D7261E. No tints.
- Type: Arial bold. Titles 32 pt, tight, left. Very large numbers.
- Layout: Two columns on every slide: a narrow one for the title, a wide one for the content. Everything hangs from one top line.
- Figures: Flat black and red marks, thick axes, no gridlines.
- Avoid: Rounded corners, shadows, centered text, a third color.
- Watch: The narrow title column needs short titles, about eight words.
- Matching figure looks: Single hue `p-mono`, High-contrast ink `t-ink`, Geometric modernist `s-bauhaus`, Solid with cut lines `i-solid`

## Dark stage `stage`

Large dark rooms, recorded talks and bright imagery.

- Feel: Cinematic and focused.
- Color: Blue-black #10151E, text #EEF2F7, amber #FFB347 for the point, soft blue #6FB3E0 for the rest.
- Type: Calibri, titles 36 pt bold, text 20 pt or more.
- Layout: Dark on every slide. One bright object at a time. Panels only slightly lighter than the page.
- Figures: Thick bright lines on dark, thin gray gridlines, dark maps with glowing data.
- Avoid: Pure black, thin gray text, red on black, white figure boxes.
- Watch: Figures with white backgrounds must be redrawn. Check the room light, because dark slides wash out in bright rooms.
- Matching figure looks: Dark slide `p-dark`, Dark basemap `t-dark`, Dark background `s-dark`, Gradient tile `i-gradient`

## Large type `bigtype`

Back rows, big halls and talks with few slides.

- Feel: Loud and simple. Six words or fewer.
- Color: White content slides, yellow #FFD21F message slides, black text.
- Type: Arial Black for titles at 36 pt and up, Arial for the rest at 22 pt.
- Layout: One statement or one number for each slide. Yellow slides mark turning points.
- Figures: One chart form, thick marks, labels in 20 pt.
- Avoid: Paragraphs, tables with more than four rows, small captions.
- Watch: Slides alone make a poor handout. Put the detail in the notes.
- Matching figure looks: Large type `p-poster`, High-contrast ink `t-ink`, Bold editorial `s-editorial`, Bold line `i-bold`

## Thesis defense `defense`

Defenses and committee meetings with several chapters.

- Feel: Composed, complete and easy to follow.
- Color: White, navy #1D2F4F, muted gold #B5892E, gray-blue panels.
- Type: Cambria for titles at 32 pt, Calibri for text at 20 pt.
- Layout: Section names at the top with the current one marked. A roadmap slide, then one block for each chapter.
- Figures: The same colors for the same group in every chapter.
- Avoid: Crowded chapter summaries, changing color meanings, university crests on every slide.
- Watch: Number the backup slides so that you can jump to them in questions.
- Matching figure looks: Compact journal `p-journal`, Light gray journal `t-light`, Flat vector `s-flat`, Round badge `i-badge`

## Editorial `editorial`

Interdisciplinary talks, essays and policy audiences.

- Feel: Magazine-like, with a voice.
- Color: White, ink #20201F, brick #A63D2F, a pale rose panel #F7EFEC.
- Type: Georgia for titles at 36 pt, Calibri for text at 20 pt. Italic for the subtitle.
- Layout: Large serif headline, wide gutters, one strong picture or number, sources in small gray type.
- Figures: Few marks, direct labels, one brick highlight, a source line below.
- Avoid: Centered titles, clip art, heavy boxes, more than three type sizes.
- Watch: Georgia is wide. Keep headlines under 12 words.
- Matching figure looks: Newsroom `p-news`, Newsroom `t-news`, Bold editorial `s-editorial`, Line `i-line`

## Chalkboard `chalk`

Teaching, tutorials and step-by-step derivations.

- Feel: Warm, informal and patient.
- Color: Board green #22382F, chalk white #F3F1E6, yellow #F6D76B, soft blue #9CCBE0.
- Type: Comic Sans MS for titles and text, because it is on most computers and reads as handwriting.
- Layout: Dashed outlines, open space for you to write in, one step for each slide.
- Figures: Hand-drawn look, thick lines, no fills.
- Avoid: Pure white boxes, photographs with hard edges, dense tables.
- Watch: Casual by design. Not for a job talk.
- Matching figure looks: Hand-drawn chart `p-handdrawn`, Hand-drawn map `t-hand`, Chalkboard `s-chalk`, Chalk `i-chalk`

## Field notebook `notebook`

Fieldwork, methods stories, workshops and early ideas.

- Feel: Curious and in progress.
- Color: White paper with a pale blue grid, ink blue #27408B, orange #E2703A for marks.
- Type: Comic Sans MS titles at 34 pt, Calibri text at 20 pt.
- Layout: Grid page, white cards with thin outlines, sketches and photos placed like cut-outs.
- Figures: Hand-drawn charts and maps, visible dots for single observations.
- Avoid: Glossy pictures, gradients, formal logos.
- Watch: Mark preliminary results as preliminary. The look alone does not say it.
- Matching figure looks: Graph paper `p-graphpaper`, Hand-drawn map `t-hand`, Hand-drawn sketch `s-sketch`, Hand-drawn `i-handdrawn`

## Map atlas `atlas`

Geography, planning and field sciences with many maps.

- Feel: Like a page from a good atlas.
- Color: White, deep green #21483F, river blue #3C7FA6, ochre #B9792B, map frame in gray-green.
- Type: Cambria for titles at 30 pt, Calibri for text. Italic for water names.
- Layout: Double frame with tick marks at the edge, as on a printed map. Maps get two thirds of the slide.
- Figures: Maps in atlas colors, one legend style, scale bar on every local map.
- Avoid: Screenshots of web maps, rainbow ramps, north arrows as decoration.
- Watch: The frame needs room. Keep content 0.7 inch from the edge.
- Matching figure looks: Compact journal `p-journal`, School atlas `t-atlas`, Contour lines `s-contour`, Two-tone `i-duotone`

## Image first `imagefirst`

Field photos, satellite scenes, architecture and design.

- Feel: Immersive. The picture is the slide.
- Color: White text panels on full pictures, black #14171A text, one burnt orange accent #C8401C.
- Type: Calibri bold, titles 36 pt, text 20 pt and up in short lines.
- Layout: Full-page picture with one text panel at the lower left. Chart slides stay plain white.
- Figures: One large image or map, never a collage.
- Avoid: Text straight on a busy picture, stretched or pixelated images, stock photos.
- Watch: Pictures need at least 1,920 pixels in width, a credit and permission.
- Matching figure looks: One line in focus `p-focus`, Satellite overlay `t-satellite`, Soft 3D render `s-render3d`, Round badge `i-badge`

## Blueprint `blueprint`

Methods, systems, engineering and infrastructure.

- Feel: Technical, exact and planned.
- Color: Blue #153E75, white lines, pale blue #A9C6E8, yellow #FFD84D for the one point.
- Type: Courier New for titles in capitals at 28 pt, Arial for text at 20 pt.
- Layout: Fine grid, outlined boxes, numbered parts, everything aligned to the grid.
- Figures: White line drawings with labels, exploded views, dimension lines.
- Avoid: Filled shapes, photos without treatment, warm colors other than the accent.
- Watch: Printing costs a lot of ink. Export a white version for handouts.
- Matching figure looks: Dark slide `p-dark`, Blueprint `t-blueprint`, Blueprint `s-blueprint`, Line `i-line`

## Clinical conference `clinical`

Medicine, public health and trials.

- Feel: Clean, careful and complete.
- Color: White, dark blue #16324F, clinical blue #1F77B4, orange #D9702B for harm or risk.
- Type: Arial, titles 30 pt bold, tables 16 to 18 pt.
- Layout: Fixed order: question, design, participants, primary result, harms, limits. Key numbers in blue panels.
- Figures: Estimates with intervals, numbers at risk, flow diagram for participants.
- Avoid: Relative risks without absolute numbers, 3D charts, red and green as the only cue.
- Watch: Add a disclosure slide, and no patient detail that could identify someone.
- Matching figure looks: Clinical journal `p-medical`, Light gray journal `t-light`, Shaded textbook `s-shaded`, Round badge `i-badge`

## ML conference `mlconf`

Machine-learning talks, spotlights and project pages.

- Feel: Friendly and modular.
- Color: White, violet #6750C9, teal #1C9C8A, peach #EF8354, pale tints of each for boxes.
- Type: Calibri, titles 36 pt bold, model names in the same case as in the paper.
- Layout: Rounded tinted cards, one color for each module, the same color for that module on every later slide.
- Figures: Ablations as short tables, your method in bold and in the accent color.
- Avoid: Rainbow gradients, robot pictures, logos of every library.
- Watch: Pastels are weak on projectors. Keep text dark and lines strong.
- Matching figure looks: Conference pastel `p-mlconf`, Planning pastel `t-planning`, Soft pastel modules `s-pastel`, Soft tile `i-tile`

## Data newsroom `newsroom`

Policy briefings, public talks and one strong finding.

- Feel: Quick to read, sure of its point.
- Color: White, black #121212, news red #C4161C, warm grays.
- Type: Arial, headline 34 pt bold as in a newspaper, deck line 18 pt gray.
- Layout: Headline that states the news, chart directly below, source at the bottom of every slide.
- Figures: One red series, all others gray, numbers on the marks, no legend.
- Avoid: Neutral titles, dual axes, unlabeled lines.
- Watch: A strong headline must match the size of the effect. Add the uncertainty.
- Matching figure looks: Newsroom `p-news`, Newsroom `t-news`, Bold editorial `s-editorial`, Solid with cut lines `i-solid`

## Humanities reading `reading`

History, literature, law and close reading of texts.

- Feel: Slow, bookish and exact.
- Color: Soft paper #FBF7EF, brown-black #2E251C, oxblood #7A2E2A, olive #6B6B3A.
- Type: Bookman Old Style for titles at 32 pt, Cambria for text at 22 pt.
- Layout: Centered titles, long quotations in large type, wide margins, page references on every quote.
- Figures: Archival images with a caption and a shelf mark. Few charts.
- Avoid: Bullet summaries of quotations, icons for ideas, bright colors.
- Watch: Read the quotation aloud and leave it up. Do not talk over it.
- Matching figure looks: Warm paper `p-paper`, Antique engraving `t-vintage`, Engraving `s-engrave`, Fine line `i-fine`

## High contrast `access`

Mixed audiences, bright rooms, live captions and accessibility rules.

- Feel: Plain, large and safe.
- Color: White, black #000000, blue #0B5CAD, orange #B34700. All text pairs pass 7 to 1 or come close.
- Type: Verdana, titles 30 pt bold, text 20 pt or more. No italics, no all capitals.
- Layout: One column, large gaps, titles in the same place. The bottom of the slide stays free for captions.
- Figures: Different markers and dashes for each series, labels on the lines, alt text on every picture.
- Avoid: Color as the only cue, text in pictures, fast animation, light gray.
- Watch: Send the slides before the talk so that people can use their own tools.
- Matching figure looks: Color-vision safe `p-cvd`, High-contrast ink `t-ink`, Flat vector `s-flat`, Bold line `i-bold`

## Bento cards `bento`

Project overviews, lab updates and results at a glance.

- Feel: Modern and organized.
- Color: Light gray page #EEF0F4, white cards, indigo #3D43B8 hero card, coral #F0725C.
- Type: Calibri, titles 36 pt bold, one large number for each card.
- Layout: Cards of different size on one grid with equal gaps. One card is the hero.
- Figures: One small chart in one card, no axis titles if the card title says it.
- Avoid: More than six cards, cards inside cards, borders and shadows together.
- Watch: Cards make everything look equal. Size the main one clearly larger.
- Matching figure looks: Compact journal `p-journal`, Planning pastel `t-planning`, Soft gradient `s-softgradient`, Soft tile `i-tile`

## Two-ink print `twoink`

Culture, design, teaching and events with character.

- Feel: Playful, like a risograph poster.
- Color: White, blue #2A4BD7 and pink #FF5C7A that overlap to purple. Navy text #1B1F4B.
- Type: Trebuchet MS, titles 34 pt bold.
- Layout: Large overlapping circles on the cover, flat shapes inside, generous white.
- Figures: Two colors only. Tints for the rest.
- Avoid: A third ink, photos in full color, thin gray lines.
- Watch: Pink text fails on white. Use pink for shapes and blue for words.
- Matching figure looks: Single hue `p-mono`, Minimal line `t-minimal`, Two-ink duotone `s-duotone`, Color spot `i-blob`

## Grant briefing `grant`

Funding panels, project pitches and progress reports.

- Feel: Purposeful, with aims you can count.
- Color: White, dark green #14453D, green #217A52, amber #E3A02C for risks.
- Type: Calibri, titles 34 pt bold, text 20 pt.
- Layout: Problem, gap, aims, approach, timeline, team, budget. Aims keep their number and color throughout.
- Figures: Timeline with milestones, one figure of early results, one impact number.
- Avoid: Long methods, small Gantt charts, claims without a source.
- Watch: Follow the call. Reviewers score what it asks for, in its order.
- Matching figure looks: Compact journal `p-journal`, Planning pastel `t-planning`, Flat vector `s-flat`, Round badge `i-badge`

## Lightning talk `lightning`

Three to five minutes, poster pitches and spotlights.

- Feel: Fast. One finding, one picture, one link.
- Color: White, coral #D9432F and dark plum #35203B.
- Type: Arial Black headlines at 32 pt, Arial text at 22 pt.
- Layout: Message first, then the picture, then where to find you. Four to six slides.
- Figures: One chart with one highlighted value.
- Avoid: Outline slides, method detail, reading out affiliations.
- Watch: Rehearse with a timer. Cut the slide that you always rush.
- Matching figure looks: One line in focus `p-focus`, Newsroom `t-news`, Bold editorial `s-editorial`, Bold line `i-bold`

## Print handout `handout`

Teaching notes, committees that print, and archives.

- Feel: Useful on paper, with room to write.
- Color: White, black and three grays. No color at all.
- Type: Times New Roman for titles at 28 pt, Arial for text at 20 pt.
- Layout: Content on the left, ruled lines for notes on the right. Every slide makes sense without the speaker.
- Figures: Patterns and line styles in place of color, labels on the data.
- Avoid: Dark fills, full-page pictures, builds that hide content.
- Watch: It is a document as much as a talk. For a live audience, choose another style and print this one.
- Matching figure looks: Black-and-white safe `p-print`, Grayscale print `t-print`, Black-and-white print `s-print`, Line `i-line`

## Earth and ecology `ecology`

Environmental science, conservation and community work.

- Feel: Organic, grounded and hopeful.
- Color: White, forest #234D3C, moss #6F9B4B, clay #C2703D, pale green shapes in the corners.
- Type: Trebuchet MS, titles 32 pt bold, text 20 pt.
- Layout: Soft round shapes at the edges, round pictures, icons for species and places.
- Figures: Natural colors with a clear light-to-dark order, watercolor or relief maps.
- Avoid: Leaf clip art, green for everything, dark photos.
- Watch: Green against red fails for some viewers. Use clay and forest with labels.
- Matching figure looks: Compact journal `p-journal`, Watercolor `t-watercolor`, Watercolor field guide `s-watercolor`, Two-tone `i-duotone`
