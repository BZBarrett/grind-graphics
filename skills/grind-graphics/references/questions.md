# Question bank

Ask only what the material does not answer. At most four questions in a round and two rounds. Put the recommended option first. "Default" is what to take when the person skips the question or says "you choose".

## Round 1: the basics

**1. What should a reader take away from this figure?**
Free text. If they are unsure, offer two or three candidate messages based on their material.
Default: the strongest pattern that you can support from the material, stated as a sentence.

**2. What kind of figure is it?** Skip this if it is obvious.
- A chart of my data
- A map, or a network on a map
- A conceptual diagram: an idea, theory or framework
- A schematic: a method, workflow, system or mechanism
- A graphical abstract or cover
- A set of icons
Default: infer it from the material.

**3. Where will it appear?**

| Option | Final width | Smallest text |
|---|---|---|
| Journal, one column | 89 mm | 7 pt |
| Journal, two columns | 183 mm | 7 pt |
| Slide, 16:9 | 13.3 in | 18 pt |
| Poster panel | printed width | 24 pt |
| Thesis or report page | 150 mm | 8 pt |
| Web page or social post | 1,200 px | 14 px |

Default: journal, two columns for multi-panel figures and maps, one column for a single plot. If they name a journal, look up its current figure guide.

**4. What do you want back?**
- The finished figure plus its code (Python, R)
- An editable vector file (SVG, PDF)
- A prompt to use in another tool
- Slides or LaTeX source (TikZ)
Default: figure plus code for data and maps, SVG for diagrams.

## Round 2: type and look

**5. Which of these fits best?** Offer two or three figure types from the library, each with one line on what it shows best and a link to the demo. Include the plain choice, not only the clever one.
Default: your first option.

**6. Which look?** Offer three or four that differ clearly. Good starting sets:

| Kind | Offer |
|---|---|
| Charts | `p-journal`, plus two others from `references/looks-plots.md` that suit the venue |
| Maps | `t-light`, `t-news`, `t-dark`, `t-print` |
| Diagrams | `s-flat`, plus a line look, a bold look and a soft one from `references/looks-illustration.md` |
| Graphical abstract | `s-flat` and two richer looks |
Also ask whether they have brand colors, a house style or an earlier figure to match. If they do, it beats any look in the library: read the colors, fonts and line widths from it.
Default: `p-journal`, `t-light` or `s-flat`.

Then add the one or two questions from the matching list below that would change the figure most.

## Details by kind

### Charts
- What is one independent unit here: a person, an animal, a site, a day? *Changes n and every interval.* No safe default. If you cannot tell from the data, ask.
- What should the interval show: 95% confidence interval, standard deviation, or all raw points? Default: raw points plus a 95% interval when n is small, an interval alone when n is large.
- Is one group the focus, or are all equal? Default: all equal, unless the message names one.
- Any comparison or reference line that must be visible? Default: none.

### Maps
- Where do the boundaries or streets come from: your file, or a public source? Default: their file. Otherwise suggest Natural Earth for countries, national census files for small areas, OpenStreetMap for streets.
- Is the value a count or a rate? If it is a count, is there a population or area to divide by? No safe default. A raw count in areas of unequal size mostly maps the size.
- How should values be classed: round breaks, equal counts per class, natural breaks, or a continuous scale? Default: five classes with round breaks.
- Does the value have a meaningful middle, such as zero change? Default: no, so one light-to-dark ramp. If yes, a two-sided ramp centered there.
- Which places need names? Default: only those in the message.
- For flows: which share of links to keep, and does direction matter? Default: the strongest links that hold about 80% of the volume, without direction.

### Conceptual diagrams
- What are the main concepts? Paste or confirm a list. Default: extract them and show the list before drawing.
- What do the arrows mean: causes, leads to, is part of, flows to? *One meaning for each arrow style.* No safe default when the text is ambiguous.
- Which relations are proposed and which are established? Default: all solid lines. If the text separates them, dashed for proposed.
- Icons, or shapes and words only? Default: icons for a general audience, words only for a theory paper.

### Schematics and workflows
- Where does it start and end, and which steps matter most? Default: from the text.
- What are the inputs and outputs of each step? Default: only those that the text names.
- Do exact names, versions or tensor shapes need to show? Default: names yes, versions in the caption.
- Which part is new in your work? Default: the part the text calls new or proposed. If nothing is marked, treat all parts the same and say so.

### Graphical abstracts
- Who is the reader: specialists, or anyone in the journal? Default: anyone.
- What is the single result to show? Default: the message from question 1.
- What size does the journal ask for, and does it accept images from AI models? Look it up when they name the journal.

### Icon sets
- Which concepts? Default: extract them and propose one concrete object for each.
- Which style? Offer `i-line`, `i-duotone`, `i-badge`, `i-handdrawn`.
- One color, or one color per theme? Default: one color.

### Restyling a figure they already have
- What must stay exactly as it is? Default: all data, labels, scales and layout. Only colors, lines and type change.
- Can they share the code or the vector file? If only a picture exists, redraw it as code, and say that values read off a picture are approximate.

## How to phrase a round

With a question tool, use short option labels with one line each. Without one:

> I can see 3 groups and 24 sites per group in `heat.csv`, with temperature in °C. Before I draw:
>
> 1. **Message.** (a) Shaded streets are cooler at every hour, or (b) the gap is largest at 3 pm? I would go with b.
> 2. **Size.** (a) one column, 89 mm, or (b) two columns, 183 mm
> 3. **Back to you.** (a) figure plus Python, or (b) a prompt for another tool
>
> Something like "1b 2a 3a" is enough, or say "you choose".
