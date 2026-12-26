#!/usr/bin/env python3
"""Check a .pptx talk for the usual problems. Needs python-pptx.

  check_deck.py talk.pptx [--minutes 12] [--min-font 14]

Reports, slide by slide: missing or repeated titles, titles that are topics and not messages, too many words, small text,
shapes outside the slide, pictures without alt text or with low resolution, and missing speaker notes. It also estimates
the length from the notes at 130 words a minute. It cannot judge design, so render the slides and look at each one too.
"""
import argparse, re, sys

try:
    from pptx import Presentation
    from pptx.util import Emu
except ImportError:
    sys.exit("python-pptx is missing. Install it with: pip install python-pptx")

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("deck"); ap.add_argument("--minutes", type=float); ap.add_argument("--min-font", type=float, default=14)
a = ap.parse_args()
try:
    prs = Presentation(a.deck)
except Exception as e:
    sys.exit("Cannot open %s (%s)." % (a.deck, e.__class__.__name__))
W, H = prs.slide_width, prs.slide_height
TOPICS = {"introduction", "background", "motivation", "method", "methods", "methodology", "results", "result", "discussion", "conclusion", "conclusions", "outline", "agenda", "overview", "summary", "data", "analysis", "future work", "limitations", "thank you", "questions"}
words = lambda s: len(re.findall(r"[^\W_]+(?:[-'’.,][^\W_]+)*", s)) + len(re.findall(r"[\u4e00-\u9fff]", s)) // 2
seen, total, spoken, bad = {}, 0, 0, 0


def walk(shapes):
    for s in shapes:
        if s.shape_type == 6:
            yield from walk(s.shapes)
        else:
            yield s


for n, sl in enumerate(prs.slides, 1):
    out = []; title = sl.shapes.title.text_frame.text.strip() if sl.shapes.title is not None else ""; count = 0; small = {}
    if not title:
        out.append("no title. Screen readers and the outline view need one")
    else:
        if title.lower().strip(" .:?") in TOPICS and n > 1:
            out.append("title %r names a topic. Say what the audience should learn" % title)
        if title in seen:
            out.append("same title as slide %d" % seen[title])
        seen.setdefault(title, n)
        if words(title) > 15:
            out.append("title has %d words. Aim for 12 or fewer" % words(title))
    for s in walk(sl.shapes):
        texts = []
        if s.has_text_frame:
            texts.append(s.text_frame)
        if getattr(s, "has_table", False) and s.has_table:
            texts += [c.text_frame for r in s.table.rows for c in r.cells]
        for tf in texts:
            count += words(tf.text)
            for p in tf.paragraphs:
                for r in p.runs:
                    if r.font.size and r.text.strip() and r.font.size.pt < a.min_font:
                        small[r.font.size.pt] = r.text.strip()[:30]
        if s.left is not None and s.shape_type != 9 and (s.left < -Emu(9525) or s.top < -Emu(9525) or s.left + s.width > W + 9525 or s.top + s.height > H + 9525) and s.has_text_frame and s.text_frame.text.strip():
            out.append("text %r runs off the slide" % s.text_frame.text[:30])
        if s.shape_type == 13:
            if not (s._element.nvPicPr.cNvPr.get("descr") or "").strip():
                out.append("picture %r has no alt text" % s.name)
            px = s.image.size[0] * (1 - s.crop_left - s.crop_right); need = s.width / W * 1920
            if px < need * .5:
                out.append("picture %r is only %d px wide where %d would be sharp" % (s.name, px, need))
    if small:
        out.append("text under %g pt: %s" % (a.min_font, ", ".join("%g pt %r" % kv for kv in sorted(small.items())[:3])))
    if count > 75:
        out.append("%d words. Move detail to the notes or split the slide" % count)
    notes = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide and sl.notes_slide.notes_text_frame is not None else ""
    if not notes:
        out.append("no speaker notes")
    spoken += words(notes); total += count; bad += len(out)
    print("%2d  %-52s %3d words  %s" % (n, (title or "(no title)")[:52], count, "ok" if not out else ""))
    for q in out:
        print("      - " + q)
N = len(prs.slides); mins = spoken / 130
print("\n%d slides, %d words on slides, about %.1f minutes of notes, %d things to check." % (N, total, mins, bad))
if a.minutes:
    if N > a.minutes * 1.3:
        print("%d slides for %g minutes is a lot. About one a minute is a safe start." % (N, a.minutes))
    if mins > a.minutes * .95:
        print("The notes are too long for %g minutes. Leave time for pauses." % a.minutes)
