# Plot looks

Examples describe demos with invented content. Take their structure, never their content.

## Contents

**Plot looks:** Compact journal (p-journal), Conference pastel (p-mlconf), Black-and-white safe (p-print), Minimal ink (p-tufte), Color-vision safe (p-cvd), Gray panel (p-grey), Dark slide (p-dark), Newsroom (p-news), LaTeX native (p-latex), Physics journal (p-physics), Clinical journal (p-medical), One line in focus (p-focus), Single hue (p-mono), Warm paper (p-paper), Hand-drawn chart (p-handdrawn), Graph paper (p-graphpaper), Large type (p-poster)

## Plot looks

### Compact journal `p-journal`
- Use: Single-column figures in general science journals.
- Feel: Compact and neutral, for one journal column.
- Color: #1F4E9E, #D1603D and #6B7280, then darker or lighter steps.
- Frame and grid: Left and bottom axes only, 0.8 pt, short outward ticks, no grid.
- Marks: Lines 1 to 1.2 pt, markers 3.5 pt, uncertainty bands at 15% opacity. Bars without outlines.
- Text and legend: Arial or Helvetica, 7 to 8 pt. No title. Frameless legend in an empty corner.
- Avoid: Background color, bold text, decorative markers.
- Watch: The caption carries the finding, so write that too.
- Example: Plot accuracy against training examples for 3 methods. 89 mm wide, Arial or Helvetica, 7 to 8 pt text. Left and bottom axes only, outward ticks, 1 pt lines, small markers, pale bands for one standard deviation, frameless legend in an empty corner. No title, no grid.

### Conference pastel `p-mlconf`
- Use: Machine-learning papers with many small plots.
- Feel: Friendly and dense, for conference papers.
- Color: Muted #5B8DB8, #E39A6F and #8DB38B.
- Frame and grid: Thin gray frame on all sides, fine dashed light-gray grid behind the data.
- Marks: Lines 2 to 2.5 pt, a different marker per series, dashed for baselines, bands at 22% opacity.
- Text and legend: Sans-serif, 9 to 10 pt. Legend in one row above the plot.
- Avoid: Jet or rainbow maps, thin lines, legends over data.
- Watch: Muted colors look alike in grayscale. Keep the markers.
- Example: Plot accuracy against training examples for 3 methods. Full thin gray frame, fine dashed light grid behind the data, thick lines in muted blue, orange and green, a different marker for each method, baseline dashed, translucent bands, one-row legend above the plot.

### Black-and-white safe `p-print`
- Use: Print-first journals and theses.
- Feel: Works in pure black and white.
- Color: Black, white and one mid gray.
- Frame and grid: Full thin black frame, no grid.
- Marks: Series differ by dash pattern and by filled or open marker. Bars differ by solid, hatched and dotted fill. Capped error bars.
- Text and legend: Sans-serif, 8 to 9 pt. Legend in a thin box.
- Avoid: Color, gray bands, more than four series.
- Watch: More than four series need small multiples.
- Example: Plot accuracy against training examples for 3 methods in pure black. Separate series by dash pattern and marker: solid with filled circle, dashed with open square, dotted with gray triangle. Capped error bars, full frame, boxed legend.

### Minimal ink `p-tufte`
- Use: Simple trends in essays, books and reviews.
- Feel: Spare and literary.
- Color: Warm black and grays, one dark red #7A1F1F.
- Frame and grid: No box, no grid. Each axis spans only the range of the data and is labeled at its ends.
- Marks: Thin 1 pt lines, tiny markers.
- Text and legend: Old-style serif, about 10 to 11 pt. Names beside the data, no legend.
- Avoid: Fills, bold type, any mark that carries no data.
- Watch: Uncertainty is easy to drop here. Add it if it matters.
- Example: Plot accuracy against training examples for 3 methods with as little ink as possible. Old-style serif type, thin lines, axes that span only the data range and are labeled at the minimum and maximum, names at line ends in place of a legend. No grid, no box, one dark red accent.

### Color-vision safe `p-cvd`
- Use: Any figure that relies on color.
- Feel: Readable for every kind of color vision.
- Color: Okabe-Ito colors in this order: #0072B2, #D55E00, #009E73, #CC79A7, #E69F00, #56B4E9.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Each series also has its own marker and dash pattern. Bars get direct labels or a hatch.
- Text and legend: Sans-serif, 8 to 9 pt. Names beside the data in a darker shade of the series color.
- Avoid: Red against green as the only cue, yellow text.
- Watch: Safe colors alone are not enough. Keep the second cue.
- Example: Plot accuracy against training examples for 3 methods using the Okabe-Ito colors #0072B2, #D55E00 and #009E73. Give each series its own marker and dash pattern too. Label lines directly in a darker shade of the same color. Then simulate deuteranopia and grayscale and report any pair that merges.

### Gray panel `p-grey`
- Use: Drafts and fields where the ggplot2 default is familiar.
- Feel: The familiar ggplot2 default.
- Color: Evenly spaced hues: #F8766D, #00BA38, #619CFF.
- Frame and grid: Panel #EBEBEB, white grid lines, no axis lines.
- Marks: Medium lines, simple markers, no outlines on bars.
- Text and legend: Sans-serif, dark gray #4D4D4D. Legend with a title at the right.
- Avoid: Heavy black frames, custom fonts.
- Watch: The default hues are not color-vision safe.
- Example: Plot accuracy against training examples for 3 methods in the ggplot2 theme_gray look: light gray panel, white grid lines, no axis lines, evenly spaced hues, titled legend on the right.

### Dark slide `p-dark`
- Use: Talks and screens in dim rooms.
- Feel: High contrast for a dim room.
- Color: Background #10151F, text #F2F4F8. Highlight #FFC857, then #6EC6FF and #A7B0C0.
- Frame and grid: Thin gray-blue left and bottom axes, no grid.
- Marks: Lines 3 pt, no markers, faint bands.
- Text and legend: Sans-serif, at least 18 pt on the slide. A title that states the finding. Names at line ends.
- Avoid: Pure black, saturated red or blue text.
- Watch: Do not reuse it in the paper.
- Example: Plot accuracy against training examples for 3 methods for a dark slide. Background #10151F, near-white text at least 18 pt on the slide, thick lines, no markers, highlight our method in yellow and keep others cool or gray. Names at line ends. Title states the finding: Ours leads at every data size.

### Newsroom `p-news`
- Use: Policy reports, blogs and broad audiences.
- Feel: Plain-spoken, like a newspaper graphic.
- Color: One strong red #C8102E, others #6F7C85 and #A9B2B8.
- Frame and grid: Horizontal grid lines only, a base line, no vertical axis line.
- Marks: Lines 2.5 pt, no markers.
- Text and legend: Bold headline that states the finding, gray subtitle with the unit, names at line ends, source line at the bottom.
- Avoid: A headline the data do not support, rotated text.
- Watch: Test the headline against every point before you use it.
- Example: Plot accuracy against training examples for 3 methods like a newspaper chart. Bold headline that states the finding: Pretraining lifts accuracy at every data size. Gray subtitle with the unit. Horizontal grid lines only, one strong red line, others gray, names at line ends, x-axis label on the left.

### LaTeX native `p-latex`
- Use: Mathematics, physics and engineering papers set in LaTeX.
- Feel: At home in a LaTeX article.
- Color: Blue, red and brown, each with a paler fill: #0000C8, #C80000, #7A4A1E.
- Frame and grid: Full frame, inward ticks on all sides, faint gray grid.
- Marks: Thin 0.9 pt lines with filled, outlined markers. Bars with a thin darker outline.
- Text and legend: Computer Modern, same size as the text. Axis labels in math notation. Legend in a thin box.
- Avoid: Sans-serif type, thick lines, shadows.
- Watch: Set the width in the document so the font size matches.
- Example: Write pgfplots code for accuracy against training examples for 3 methods. Computer Modern type to match the text, full frame, inward ticks on all four sides, thin lines with filled markers, faint grid, boxed legend, axis labels in math notation such as a script A of n.

### Physics journal `p-physics`
- Use: Physics, chemistry and engineering journals.
- Feel: Exact and formal.
- Color: Black first, then #C21E1E and #1F45C4.
- Frame and grid: Full 1.2 pt black frame, inward ticks on all four sides, no grid.
- Marks: Filled and open markers, thin lines, capped error bars. Bars filled or hatched.
- Text and legend: Helvetica or Arial, 8 to 9 pt. Panel tags (a), (b) inside the frame. Units in brackets.
- Avoid: Pastels, titles inside the plot, colored backgrounds.
- Watch: Open markers vanish over dense data. Fill them with white.
- Example: Plot accuracy against training examples for 3 methods. Full 1.2 pt black frame, ticks pointing inward on all four sides, Helvetica or Arial, filled and open markers, capped error bars, frameless legend, panel tag (a) inside the upper left corner.

### Clinical journal `p-medical`
- Use: Clinical and public-health journals.
- Feel: Sober and trustworthy.
- Color: Navy #00468B, rose #AD5F6B, slate #7C8B99.
- Frame and grid: Light horizontal grid, left and bottom axes.
- Marks: Lines 1.8 pt with small markers, thin bands or error bars, numbers at risk where time-to-event data are shown.
- Text and legend: Arial, 8 pt. The y-axis title sits flat above the axis. Group names beside the data. Give n and intervals.
- Avoid: Bright colors, 3D, effects without intervals.
- Watch: The title bar is usually added by the journal. Drop it for submission.
- Example: Plot accuracy against training examples for 3 methods like a clinical journal figure. Dark blue title bar, y-axis title set flat above the axis, light horizontal grid, restrained navy, rose and slate, thin uncertainty bands, group names at line ends.

### One line in focus `p-focus`
- Use: One series matters and the others are context.
- Feel: One story, everything else as context.
- Color: Highlight #E4572E. All others #C4C8CE with names in #6B7280.
- Frame and grid: Left and bottom axes, no grid.
- Marks: The key series is about 60% thicker and ends in a dot with its value. Others are thin and have no markers.
- Text and legend: Sans-serif, 9 pt. The key name is bold.
- Avoid: A second highlight, a legend, graying out a result that contradicts the claim.
- Watch: Do not hide a rival that beats you by graying it out.
- Example: Plot accuracy against training examples for 3 methods. Draw our method thick and orange with its last value printed. Everything else is thin light gray with darker gray names. No legend, no grid, no markers.

### Single hue `p-mono`
- Use: Ordered groups, and figures that must stay calm.
- Feel: Calm and ordered.
- Color: One hue from dark to light: #08306B, #3F86C1, #9CC3E0. The darkest marks the main or largest group.
- Frame and grid: Left and bottom axes, no grid.
- Marks: Same line weight for all, a different marker for each, matching pale bands.
- Text and legend: Sans-serif, 9 pt. Names beside the data in a readable dark shade.
- Avoid: More than four steps, use for unordered groups.
- Watch: Shades imply an order. Use separate hues if there is none.
- Example: Plot accuracy against training examples for 3 methods in shades of one hue, darkest for our method: #08306B, #3F86C1, #9CC3E0. Different marker per group, thin matching bands, names at line ends.

### Warm paper `p-paper`
- Use: Essays, reports and long reads.
- Feel: Warm, for reading at length.
- Color: Cream #FBF1E3. Teal #0F5F73, brick #B3413A, olive-brown #7B6F5B. Text #33291C.
- Frame and grid: Thin tan horizontal lines and a base line only.
- Marks: Lines 2.2 pt, soft bands, no markers.
- Text and legend: Book-style serif. A plain headline that states the finding and one subtitle with the unit.
- Avoid: Pure white panels, bright color, heavy rules.
- Watch: The tint prints as gray. Use white for journals.
- Example: Plot accuracy against training examples for 3 methods on a cream background (#FBF1E3). Book-style serif type, a plain headline that states the finding: More data, smaller gains, thin tan horizontal lines, muted teal, brick and olive-brown lines, soft bands.

### Hand-drawn chart `p-handdrawn`
- Use: Talks, blog posts and ideas that are not final.
- Feel: Casual, a sketch of an idea.
- Color: Simple blue, red and green on white.
- Frame and grid: Wobbly left and bottom axes, no grid.
- Marks: Slightly wavy 2.4 pt lines with a white halo where they cross. Data positions stay correct.
- Text and legend: Comic-style hand lettering, names at line ends.
- Avoid: Use for final results, wobble so strong that values shift.
- Watch: It signals a rough idea. Never use it for final results.
- Example: Plot accuracy against training examples for 3 methods with matplotlib's sketch effect: slightly wobbly axes and lines, comic-style lettering, white halo where lines cross, bright simple colors, names at line ends.

### Graph paper `p-graphpaper`
- Use: Teaching, methods notes and calibration charts read by hand.
- Feel: Hands-on, like a lab notebook.
- Color: Panel #F7FBF5, green grid #A9CFB2 and #D8EBDC. Red, blue and dark green series.
- Frame and grid: Full green frame with major and minor grid lines at round values.
- Marks: Thin lines, open markers filled white.
- Text and legend: Sans-serif, 9 pt, names beside the data.
- Avoid: Dense scatter, filled bands, dark fills.
- Watch: The grid competes with dense data.
- Example: Plot accuracy against training examples for 3 methods on engineering graph paper: pale green panel, major and minor green grid lines, full frame, thin lines, open markers with white fill, names at line ends.

### Large type `p-poster`
- Use: Conference posters read from two meters away.
- Feel: Loud, brief and legible at two meters.
- Color: #D7263D, #1B4DD8 and #1A1A1A on white.
- Frame and grid: Thick 2.4 pt left and bottom axes, three ticks each, no grid.
- Marks: Lines 5 pt, no markers. Wide bars.
- Text and legend: Bold sans-serif, at least 24 pt in print. One-word names beside the data.
- Avoid: Small notes, legends, more than four series.
- Watch: Cut words before you cut type size.
- Example: Plot accuracy against training examples for 3 methods for a poster. Bold type at least 24 pt in print, 5 pt lines, no markers, only three ticks per axis, strong red, blue and black, one-word names at line ends.

