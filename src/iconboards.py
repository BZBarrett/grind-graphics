"""Icon style demos: a 12-icon sheet (i-*) and the same style inside a small conceptual diagram (j-*)."""
import io, base64
import iconlib as L
from playwright.sync_api import sync_playwright
from PIL import Image
OUT = {}; OUT2 = {}
F = "Inter,Arial,sans-serif"
SUB = [("satellite", "#2F5DA8"), ("map-pin", "#C9502F"), ("trees", "#2F8A57"), ("droplet", "#2476B8"), ("building-community", "#6F54A0"), ("bus", "#D98A14"), ("users", "#1F7A78"), ("database", "#4A5568"), ("chart-bar", "#C9502F"), ("brain", "#B8447A"), ("sun", "#D98A14"), ("flask", "#2F8A57")]
FLOW = [("satellite", "Observe", "#2F5DA8"), ("database", "Combine", "#1F7A78"), ("brain", "Learn", "#6F54A0"), ("map-pin", "Decide", "#C9502F")]
BG = {"chalk": "#2A4038", "stamp": "#FBF6EA", "handdrawn": "#FDFBF5", "sticker": "#E9EEF4"}
CH = ["#F4F4EE", "#FFE27A", "#9AD4FF", "#FFB3A4", "#A8E0A2"]
def px(names):
    r = {}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 24, "height": 24})
        for n in names:
            pg.set_content(f'<body style="margin:0"><svg width="24" height="24" viewBox="0 0 24 24">{L.g(n, "line", ink="#000000").replace("1.7", "1.9")}</svg>'); im = Image.open(io.BytesIO(pg.screenshot())).convert("L"); r[n] = [(x, y) for y in range(24) for x in range(24) if im.getpixel((x, y)) < 128]
        b.close()
    return r
PX = px({n for n, _ in SUB} | {n for n, *_ in FLOW})
def icon(n, x, y, z, s, c, i=0):
    if s == "pixel": k = z/24; return f'<g transform="translate({x-z/2} {y-z/2}) scale({k})" shape-rendering="crispEdges">'+"".join(f'<rect x="{a+1}" y="{b+1}" width="1.02" height="1.02" fill="{L.mixw(c, .6)}"/>' for a, b in PX[n])+"".join(f'<rect x="{a}" y="{b}" width="1.02" height="1.02" fill="{L.mixk(c, .25)}"/>' for a, b in PX[n])+"</g>"
    return L.at(n, x, y, z, s, CH[i % 5] if s == "chalk" else c)
for s in L.STY+["solid", "chalk", "stamp", "pixel"]:
    bg = BG.get(s, "#fff"); tx = "#F4F4EE" if s == "chalk" else "#1E2A36"
    one = "#A33A2A" if s == "stamp" else None
    b = "".join(icon(n, 132+(i % 4)*232, 112+(i//4)*208, 128, s, one or c, i) for i, (n, c) in enumerate(SUB))
    H = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {{h}}" width="960" height="{{h}}"><defs>{L.DEFS}<marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs><rect width="960" height="{{h}}" fill="{bg}"/>'
    OUT[s] = H.format(h=640)+b+"</svg>"
    d = "".join(icon(n, 130+i*233, 142, 118, s, one or c, i)+f'<text x="{130+i*233}" y="262" font-family="{"Patrick Hand" if s in ("chalk", "handdrawn") else F}" font-size="{32 if s in ("chalk", "handdrawn") else 27}" font-weight="600" text-anchor="middle" fill="{tx}">{t}</text>' for i, (n, t, c) in enumerate(FLOW))+"".join(f'<path d="M{208+i*233} 142H{280+i*233}" stroke="{"#F4F4EE" if s == "chalk" else "#7B8794"}" stroke-width="4" stroke-linecap="round" marker-end="url(#a)"/>' for i in range(3))
    OUT2[s] = H.format(h=360)+d+"</svg>"
