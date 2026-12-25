#!/usr/bin/env python3
"""Check a rendered figure at its final width. Needs Pillow.

  check_figure.py FIGURE.png --width-mm 89 [--out sheet.png]

Prints the resolution at that width and any side where content touches the edge.
Saves a sheet: the figure at 100 dpi true size, in grayscale, and with simulated deuteranopia.
"""
import argparse, os, sys

try:
    from PIL import Image, ImageChops, ImageDraw
except ImportError:
    sys.exit("Pillow is missing. Install it with: pip install pillow. Or check the picture by eye with references/checks.md.")

M = ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881))  # Machado et al. 2009, linear RGB
LIN = [(c / 255 / 12.92 if c / 255 <= 0.04045 else ((c / 255 + 0.055) / 1.055) ** 2.4) for c in range(256)]


def srgb(v):
    v = min(1, max(0, v))
    return round(255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))


def deuter(im):
    # quantize first, so that only a few hundred colors need converting
    q = im.quantize(256, dither=Image.Dither.NONE)
    p = q.getpalette()
    out = []
    for i in range(0, len(p), 3):
        c = [LIN[x] for x in p[i:i + 3]]
        out += [srgb(sum(m * x for m, x in zip(row, c))) for row in M]
    q.putpalette(out)
    return q.convert("RGB")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("figure"); ap.add_argument("--width-mm", type=float, default=183); ap.add_argument("--out")
a = ap.parse_args()
if a.width_mm <= 0:
    sys.exit("--width-mm must be more than 0")
try:
    src = Image.open(a.figure); src.load()
except (OSError, ValueError) as e:
    sys.exit("Cannot open %s as a picture (%s). For SVG or PDF, render a PNG first." % (a.figure, e))
im = Image.new("RGB", src.size, "white"); rgba = src.convert("RGBA"); im.paste(rgba, mask=rgba.split()[3])
w, h = im.size
dpi = w / (a.width_mm / 25.4)
print("Size: %d x %d px. At %g mm wide: %.0f dpi, %.0f mm high." % (w, h, a.width_mm, dpi, h / w * a.width_mm))
if dpi < 300:
    print("LOW RESOLUTION: journals usually ask for 300 dpi or more. Render at %d px wide." % round(300 * a.width_mm / 25.4))
bg = im.getpixel((0, 0)); diff = ImageChops.difference(im, Image.new("RGB", im.size, bg)).convert("L").point(lambda v: 255 if v > 24 else 0)
box = diff.getbbox()
if box is None:
    print("EMPTY: the picture has one color only.")
else:
    pad = max(1, round(w * 0.004)); side = [n for n, t in zip(("left", "top", "right", "bottom"), (box[0] < pad, box[1] < pad, w - box[2] < pad, h - box[3] < pad)) if t]
    print("Touches the edge: %s. Fine for a full-bleed map or picture, otherwise check for cut-off text." % ", ".join(side) if side else "Margins: content is clear of all four edges.")
tw = max(1, round(a.width_mm / 25.4 * 100)); th = max(1, round(h * tw / w)); s = im.resize((tw, th), Image.LANCZOS)
sheet = Image.new("RGB", (tw * 3 + 40, th + 34), "white"); d = ImageDraw.Draw(sheet)
for i, (t, x) in enumerate((("True size at 100 dpi", s), ("Grayscale", s.convert("L").convert("RGB")), ("Red-green color blindness", deuter(s)))):
    d.text((10 + i * (tw + 10), 10), t, fill="black"); sheet.paste(x, (10 + i * (tw + 10), 28))
out = a.out or os.path.splitext(a.figure)[0] + "-check.png"; sheet.save(out)
print("Look at: " + out)
