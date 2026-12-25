# Plot looks

## Compact journal

<img src="../img/p-journal.webp" width="480" alt="Compact journal demo">

Single-column figures in general science journals.

**Style for your own material**

- Feel: Compact and neutral, for one journal column.
- Color: #1F4E9E, #D1603D and #6B7280, then darker or lighter steps.
- Frame and grid: Left and bottom axes only, 0.8 pt, short outward ticks, no grid.
- Marks: Lines 1 to 1.2 pt, markers 3.5 pt, uncertainty bands at 15% opacity. Bars without outlines.
- Text and legend: Arial or Helvetica, 7 to 8 pt. No title. Frameless legend in an empty corner.
- Avoid: Background color, bold text, decorative markers.

**Demo prompt**

> Plot accuracy against training examples for 3 methods. 89 mm wide, Arial or Helvetica, 7 to 8 pt text. Left and bottom axes only, outward ticks, 1 pt lines, small markers, pale bands for one standard deviation, frameless legend in an empty corner. No title, no grid.

**With blanks**

> Plot [metric] against [x] for [groups]. [89 mm] wide, Arial or Helvetica, 7 to 8 pt text. Left and bottom axes only, outward ticks, 1 pt lines, small markers, pale bands for [uncertainty], frameless legend in an empty corner. No title, no grid.

**Watch out:** The caption carries the finding, so write that too.

## Conference pastel

<img src="../img/p-mlconf.webp" width="480" alt="Conference pastel demo">

Machine-learning papers with many small plots.

**Style for your own material**

- Feel: Friendly and dense, for conference papers.
- Color: Muted #5B8DB8, #E39A6F and #8DB38B.
- Frame and grid: Thin gray frame on all sides, fine dashed light-gray grid behind the data.
- Marks: Lines 2 to 2.5 pt, a different marker per series, dashed for baselines, bands at 22% opacity.
- Text and legend: Sans-serif, 9 to 10 pt. Legend in one row above the plot.
- Avoid: Jet or rainbow maps, thin lines, legends over data.

**Demo prompt**

> Plot accuracy against training examples for 3 methods. Full thin gray frame, fine dashed light grid behind the data, thick lines in muted blue, orange and green, a different marker for each method, baseline dashed, translucent bands, one-row legend above the plot.

**With blanks**

> Plot [metric] against [x] for [groups]. Full thin gray frame, fine dashed light grid behind the data, thick lines in muted [blue, orange and green], a different marker for each method, baseline dashed, translucent bands, one-row legend above the plot.

**Watch out:** Muted colors look alike in grayscale. Keep the markers.

## Black-and-white safe

<img src="../img/p-print.webp" width="480" alt="Black-and-white safe demo">

Print-first journals and theses.

**Style for your own material**

- Feel: Works in pure black and white.
- Color: Black, white and one mid gray.
- Frame and grid: Full thin black frame, no grid.
- Marks: Series differ by dash pattern and by filled or open marker. Bars differ by solid, hatched and dotted fill. Capped error bars.
- Text and legend: Sans-serif, 8 to 9 pt. Legend in a thin box.
- Avoid: Color, gray bands, more than four series.

**Demo prompt**

> Plot accuracy against training examples for 3 methods in pure black. Separate series by dash pattern and marker: solid with filled circle, dashed with open square, dotted with gray triangle. Capped error bars, full frame, boxed legend.

**With blanks**

> Plot [metric] against [x] for [groups] in pure black. Separate series by dash pattern and marker: [solid with filled circle, dashed with open square, dotted with gray triangle]. Capped error bars, full frame, boxed legend.

**Watch out:** More than four series need small multiples.

## Minimal ink

<img src="../img/p-tufte.webp" width="480" alt="Minimal ink demo">

Simple trends in essays, books and reviews.

**Style for your own material**

- Feel: Spare and literary.
- Color: Warm black and grays, one dark red #7A1F1F.
- Frame and grid: No box, no grid. Each axis spans only the range of the data and is labeled at its ends.
- Marks: Thin 1 pt lines, tiny markers.
- Text and legend: Old-style serif, about 10 to 11 pt. Names beside the data, no legend.
- Avoid: Fills, bold type, any mark that carries no data.

**Demo prompt**

> Plot accuracy against training examples for 3 methods with as little ink as possible. Old-style serif type, thin lines, axes that span only the data range and are labeled at the minimum and maximum, names at line ends in place of a legend. No grid, no box, one dark red accent.

**With blanks**

> Plot [metric] against [x] for [groups] with as little ink as possible. Old-style serif type, thin lines, axes that span only the data range and are labeled at the [minimum and maximum], names at line ends in place of a legend. No grid, no box, one dark red accent.

**Watch out:** Uncertainty is easy to drop here. Add it if it matters.

## Color-vision safe

<img src="../img/p-cvd.webp" width="480" alt="Color-vision safe demo">

Any figure that relies on color.

**Style for your own material**

- Feel: Readable for every kind of color vision.
- Color: Okabe-Ito colors in this order: #0072B2, #D55E00, #009E73, #CC79A7, #E69F00, #56B4E9.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Each series also has its own marker and dash pattern. Bars get direct labels or a hatch.
- Text and legend: Sans-serif, 8 to 9 pt. Names beside the data in a darker shade of the series color.
- Avoid: Red against green as the only cue, yellow text.

**Demo prompt**

> Plot accuracy against training examples for 3 methods using the Okabe-Ito colors #0072B2, #D55E00 and #009E73. Give each series its own marker and dash pattern too. Label lines directly in a darker shade of the same color. Then simulate deuteranopia and grayscale and report any pair that merges.

**With blanks**

> Plot [metric] against [x] for [groups] using the Okabe-Ito colors [#0072B2, #D55E00 and #009E73]. Give each series its own marker and dash pattern too. Label lines directly in a darker shade of the same color. Then simulate deuteranopia and grayscale and report any pair that merges.

**Watch out:** Safe colors alone are not enough. Keep the second cue.

## Gray panel

<img src="../img/p-grey.webp" width="480" alt="Gray panel demo">

Drafts and fields where the ggplot2 default is familiar.

**Style for your own material**

- Feel: The familiar ggplot2 default.
- Color: Evenly spaced hues: #F8766D, #00BA38, #619CFF.
- Frame and grid: Panel #EBEBEB, white grid lines, no axis lines.
- Marks: Medium lines, simple markers, no outlines on bars.
- Text and legend: Sans-serif, dark gray #4D4D4D. Legend with a title at the right.
- Avoid: Heavy black frames, custom fonts.

**Demo prompt**

> Plot accuracy against training examples for 3 methods in the ggplot2 theme_gray look: light gray panel, white grid lines, no axis lines, evenly spaced hues, titled legend on the right.

**With blanks**

> Plot [metric] against [x] for [groups] in the ggplot2 theme_gray look: light gray panel, white grid lines, no axis lines, evenly spaced hues, titled legend on the right.

**Watch out:** The default hues are not color-vision safe.

## Dark slide

<img src="../img/p-dark.webp" width="480" alt="Dark slide demo">

Talks and screens in dim rooms.

**Style for your own material**

- Feel: High contrast for a dim room.
- Color: Background #10151F, text #F2F4F8. Highlight #FFC857, then #6EC6FF and #A7B0C0.
- Frame and grid: Thin gray-blue left and bottom axes, no grid.
- Marks: Lines 3 pt, no markers, faint bands.
- Text and legend: Sans-serif, at least 18 pt on the slide. A title that states the finding. Names at line ends.
- Avoid: Pure black, saturated red or blue text.

**Demo prompt**

> Plot accuracy against training examples for 3 methods for a dark slide. Background #10151F, near-white text at least 18 pt on the slide, thick lines, no markers, highlight our method in yellow and keep others cool or gray. Names at line ends. Title states the finding: Ours leads at every data size.

**With blanks**

> Plot [metric] against [x] for [groups] for a dark slide. Background [#10151F], near-white text at least 18 pt on the slide, thick lines, no markers, highlight [our method] in yellow and keep others cool or gray. Names at line ends. Title states the finding: [finding].

**Watch out:** Do not reuse it in the paper.

## Newsroom

<img src="../img/p-news.webp" width="480" alt="Newsroom demo">

Policy reports, blogs and broad audiences.

**Style for your own material**

- Feel: Plain-spoken, like a newspaper graphic.
- Color: One strong red #C8102E, others #6F7C85 and #A9B2B8.
- Frame and grid: Horizontal grid lines only, a base line, no vertical axis line.
- Marks: Lines 2.5 pt, no markers.
- Text and legend: Bold headline that states the finding, gray subtitle with the unit, names at line ends, source line at the bottom.
- Avoid: A headline the data do not support, rotated text.

**Demo prompt**

> Plot accuracy against training examples for 3 methods like a newspaper chart. Bold headline that states the finding: Pretraining lifts accuracy at every data size. Gray subtitle with the unit. Horizontal grid lines only, one strong red line, others gray, names at line ends, x-axis label on the left.

**With blanks**

> Plot [metric] against [x] for [groups] like a newspaper chart. Bold headline that states the finding: [headline]. Gray subtitle with the unit. Horizontal grid lines only, one strong [red] line, others gray, names at line ends, x-axis label on the left.

**Watch out:** Test the headline against every point before you use it.

## LaTeX native

<img src="../img/p-latex.webp" width="480" alt="LaTeX native demo">

Mathematics, physics and engineering papers set in LaTeX.

**Style for your own material**

- Feel: At home in a LaTeX article.
- Color: Blue, red and brown, each with a paler fill: #0000C8, #C80000, #7A4A1E.
- Frame and grid: Full frame, inward ticks on all sides, faint gray grid.
- Marks: Thin 0.9 pt lines with filled, outlined markers. Bars with a thin darker outline.
- Text and legend: Computer Modern, same size as the text. Axis labels in math notation. Legend in a thin box.
- Avoid: Sans-serif type, thick lines, shadows.

**Demo prompt**

> Write pgfplots code for accuracy against training examples for 3 methods. Computer Modern type to match the text, full frame, inward ticks on all four sides, thin lines with filled markers, faint grid, boxed legend, axis labels in math notation such as a script A of n.

**With blanks**

> Write pgfplots code for [metric] against [x] for [groups]. Computer Modern type to match the text, full frame, inward ticks on all four sides, thin lines with filled markers, faint grid, boxed legend, axis labels in math notation such as [a script A of n].

**Watch out:** Set the width in the document so the font size matches.

## Physics journal

<img src="../img/p-physics.webp" width="480" alt="Physics journal demo">

Physics, chemistry and engineering journals.

**Style for your own material**

- Feel: Exact and formal.
- Color: Black first, then #C21E1E and #1F45C4.
- Frame and grid: Full 1.2 pt black frame, inward ticks on all four sides, no grid.
- Marks: Filled and open markers, thin lines, capped error bars. Bars filled or hatched.
- Text and legend: Helvetica or Arial, 8 to 9 pt. Panel tags (a), (b) inside the frame. Units in brackets.
- Avoid: Pastels, titles inside the plot, colored backgrounds.

**Demo prompt**

> Plot accuracy against training examples for 3 methods. Full 1.2 pt black frame, ticks pointing inward on all four sides, Helvetica or Arial, filled and open markers, capped error bars, frameless legend, panel tag (a) inside the upper left corner.

**With blanks**

> Plot [metric] against [x] for [groups]. Full 1.2 pt black frame, ticks pointing inward on all four sides, Helvetica or Arial, filled and open markers, capped error bars, frameless legend, panel tag (a) inside the upper left corner.

**Watch out:** Open markers vanish over dense data. Fill them with white.

## Clinical journal

<img src="../img/p-medical.webp" width="480" alt="Clinical journal demo">

Clinical and public-health journals.

**Style for your own material**

- Feel: Sober and trustworthy.
- Color: Navy #00468B, rose #AD5F6B, slate #7C8B99.
- Frame and grid: Light horizontal grid, left and bottom axes.
- Marks: Lines 1.8 pt with small markers, thin bands or error bars, numbers at risk where time-to-event data are shown.
- Text and legend: Arial, 8 pt. The y-axis title sits flat above the axis. Group names beside the data. Give n and intervals.
- Avoid: Bright colors, 3D, effects without intervals.

**Demo prompt**

> Plot accuracy against training examples for 3 methods like a clinical journal figure. Dark blue title bar, y-axis title set flat above the axis, light horizontal grid, restrained navy, rose and slate, thin uncertainty bands, group names at line ends.

**With blanks**

> Plot [metric] against [x] for [groups] like a clinical journal figure. Dark blue title bar, y-axis title set flat above the axis, light horizontal grid, restrained [navy, rose and slate], thin uncertainty bands, group names at line ends.

**Watch out:** The title bar is usually added by the journal. Drop it for submission.

## One line in focus

<img src="../img/p-focus.webp" width="480" alt="One line in focus demo">

One series matters and the others are context.

**Style for your own material**

- Feel: One story, everything else as context.
- Color: Highlight #E4572E. All others #C4C8CE with names in #6B7280.
- Frame and grid: Left and bottom axes, no grid.
- Marks: The key series is about 60% thicker and ends in a dot with its value. Others are thin and have no markers.
- Text and legend: Sans-serif, 9 pt. The key name is bold.
- Avoid: A second highlight, a legend, graying out a result that contradicts the claim.

**Demo prompt**

> Plot accuracy against training examples for 3 methods. Draw our method thick and orange with its last value printed. Everything else is thin light gray with darker gray names. No legend, no grid, no markers.

**With blanks**

> Plot [metric] against [x] for [groups]. Draw [our method] thick and orange with its last value printed. Everything else is thin light gray with darker gray names. No legend, no grid, no markers.

**Watch out:** Do not hide a rival that beats you by graying it out.

## Single hue

<img src="../img/p-mono.webp" width="480" alt="Single hue demo">

Ordered groups, and figures that must stay calm.

**Style for your own material**

- Feel: Calm and ordered.
- Color: One hue from dark to light: #08306B, #3F86C1, #9CC3E0. The darkest marks the main or largest group.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Same line weight for all, a different marker for each, matching pale bands.
- Text and legend: Sans-serif, 9 pt. Names beside the data in a readable dark shade.
- Avoid: More than four steps, use for unordered groups.

**Demo prompt**

> Plot accuracy against training examples for 3 methods in shades of one hue, darkest for our method: #08306B, #3F86C1, #9CC3E0. Different marker per group, thin matching bands, names at line ends.

**With blanks**

> Plot [metric] against [x] for [groups] in shades of one hue, darkest for [the best or largest group]: [#08306B, #3F86C1, #9CC3E0]. Different marker per group, thin matching bands, names at line ends.

**Watch out:** Shades imply an order. Use separate hues if there is none.

## Warm paper

<img src="../img/p-paper.webp" width="480" alt="Warm paper demo">

Essays, reports and long reads.

**Style for your own material**

- Feel: Warm, for reading at length.
- Color: Cream #FBF1E3. Teal #0F5F73, brick #B3413A, olive-brown #7B6F5B. Text #33291C.
- Frame and grid: Thin tan horizontal lines and a base line only.
- Marks: Lines 2.2 pt, soft bands, no markers.
- Text and legend: Book-style serif. A plain headline that states the finding and one subtitle with the unit.
- Avoid: Pure white panels, bright color, heavy rules.

**Demo prompt**

> Plot accuracy against training examples for 3 methods on a cream background (#FBF1E3). Book-style serif type, a plain headline that states the finding: More data, smaller gains, thin tan horizontal lines, muted teal, brick and olive-brown lines, soft bands.

**With blanks**

> Plot [metric] against [x] for [groups] on a cream background (#FBF1E3). Book-style serif type, a plain headline that states the finding: [headline], thin tan horizontal lines, muted teal, brick and olive-brown lines, soft bands.

**Watch out:** The tint prints as gray. Use white for journals.

## Hand-drawn chart

<img src="../img/p-handdrawn.webp" width="480" alt="Hand-drawn chart demo">

Talks, blog posts and ideas that are not final.

**Style for your own material**

- Feel: Casual, a sketch of an idea.
- Color: Simple blue, red and green on white.
- Frame and grid: Wobbly left and bottom axes, no grid.
- Marks: Slightly wavy 2.4 pt lines with a white halo where they cross. Data positions stay correct.
- Text and legend: Comic-style hand lettering, names at line ends.
- Avoid: Use for final results, wobble so strong that values shift.

**Demo prompt**

> Plot accuracy against training examples for 3 methods with matplotlib's sketch effect: slightly wobbly axes and lines, comic-style lettering, white halo where lines cross, bright simple colors, names at line ends.

**With blanks**

> Plot [metric] against [x] for [groups] with matplotlib's sketch effect: slightly wobbly axes and lines, comic-style lettering, white halo where lines cross, bright simple colors, names at line ends.

**Watch out:** It signals a rough idea. Never use it for final results.

## Graph paper

<img src="../img/p-graphpaper.webp" width="480" alt="Graph paper demo">

Teaching, methods notes and calibration charts read by hand.

**Style for your own material**

- Feel: Hands-on, like a lab notebook.
- Color: Panel #F7FBF5, green grid #A9CFB2 and #D8EBDC. Red, blue and dark green series.
- Frame and grid: Full green frame with major and minor grid lines at round values.
- Marks: Thin lines, open markers filled white.
- Text and legend: Sans-serif, 9 pt, names beside the data.
- Avoid: Dense scatter, filled bands, dark fills.

**Demo prompt**

> Plot accuracy against training examples for 3 methods on engineering graph paper: pale green panel, major and minor green grid lines, full frame, thin lines, open markers with white fill, names at line ends.

**With blanks**

> Plot [metric] against [x] for [groups] on engineering graph paper: pale green panel, major and minor green grid lines, full frame, thin lines, open markers with white fill, names at line ends.

**Watch out:** The grid competes with dense data.

## Large type

<img src="../img/p-poster.webp" width="480" alt="Large type demo">

Conference posters read from two meters away.

**Style for your own material**

- Feel: Loud, brief and legible at two meters.
- Color: #D7263D, #1B4DD8 and #1A1A1A on white.
- Frame and grid: Thick 2.4 pt left and bottom axes, three ticks each, no grid.
- Marks: Lines 5 pt, no markers. Wide bars.
- Text and legend: Bold sans-serif, at least 24 pt in print. One-word names beside the data.
- Avoid: Small notes, legends, more than four series.

**Demo prompt**

> Plot accuracy against training examples for 3 methods for a poster. Bold type at least 24 pt in print, 5 pt lines, no markers, only three ticks per axis, strong red, blue and black, one-word names at line ends.

**With blanks**

> Plot [metric] against [x] for [groups] for a poster. Bold type at least 24 pt in print, 5 pt lines, no markers, only three ticks per axis, strong red, blue and black, one-word names at line ends.

**Watch out:** Cut words before you cut type size.
