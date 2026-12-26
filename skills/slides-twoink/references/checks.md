# Checks before you hand over the deck

Run `python3 scripts/check_deck.py talk.pptx --minutes 12`. Then render every slide and look at each one at full size:

```bash
soffice --headless --convert-to pdf talk.pptx
pdftoppm -png -r 100 talk.pdf slide
```

## Every slide
- The title states the message in one sentence. The content proves it.
- One idea. If you say "and" in the title, consider two slides.
- Text is at least 18 pt, and 14 pt for sources. Nothing overlaps, wraps badly or touches the edge.
- The eye finds the main thing within three seconds.
- Color has the same meaning on all slides.

## Charts, maps and pictures
- Units, n and the meaning of every interval are on the slide.
- The highlighted item is the one in the title.
- Figures are redrawn for the slide, not copied from the paper with 6 pt labels.
- Maps have a legend, a source and, for local maps, a scale bar.
- Every picture has alt text, a credit and permission.

## The talk
- Titles read in order tell the story.
- Numbers on slides match the paper. Placeholder numbers are marked as simulated.
- The deck fits the time with 10% to spare. You timed it aloud.
- Slides work without animation and as a PDF.
- Fonts exist on the presenting computer, or the PDF is ready as a fallback.
- Contact and link stay visible during questions.

## Accessibility
- Text contrast is at least 4.5 to 1. Color is never the only cue.
- Reading order is right, titles are unique, and slides are shared before the talk if people ask.
