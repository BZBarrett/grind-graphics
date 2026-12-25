"""Geography and geospatial schematics. Returns OUT {name: svg}."""
import math, random
import numpy as np
import iconlib as L
from iconcepts import svg, E, I, TEAL, AMB, PINK
from diagrams import T, R, B, A, P, C, INK, BLUE, ORG, GRN, RED, PUR, GREY
OUT = {}
mw, mk = L.mixw, L.mixk
# 1 GIS workflow
b = ""
for i, (n, t, c) in enumerate([("satellite", "Surface|heat", BLUE), ("users", "Census|tracts", PUR), ("map-pin", "Place|visits", ORG)]): y = 120+i*200; b += I(n, 74, y, 78, "ring", c)+T(124, y, t, 21, INK, "start", 600)+A(f"M252 {y}H292", INK, 3.4)
for i, (n, t, c) in enumerate([("graticule", "Reproject,|clip, resample", TEAL), ("choropleth", "Clean and|rasterize", TEAL), ("hex-grid", "Snap to|hexagons", TEAL)]): y = 120+i*200; b += R(298, y-62, 170, 124, "#EAF4F3", c, 2.4, 14)+I(n, 383, y-24, 54, "line", c, c)+T(383, y+34, t, 20)
b += A("M470 120Q520 130 536 250", INK, 3.4)+A("M470 320H526", INK, 3.4)+A("M470 520Q520 510 536 390", INK, 3.4)+R(532, 236, 160, 168, TEAL, r=18)+I("spatial-join", 612, 294, 74, "white")+T(612, 362, "Spatial join", 23, "#fff", w=700)
b += A("M694 280Q726 200 748 190", INK, 3.4)+A("M694 360Q726 440 748 450", INK, 3.4)+R(752, 104, 188, 168, "#FFF4E6", ORG, 2.4, 14)+I("local-regression", 846, 164, 74, "line", ORG, "#96501F")+T(846, 236, "Spatial model", 22, INK, w=700)+R(752, 368, 188, 168, "#EEF3FB", BLUE, 2.4, 14)+I("choropleth", 846, 428, 74, "duotone", BLUE)+T(846, 500, "Exposure map", 22, INK, w=700)+A("M846 276V360", INK, 3.4)
OUT["workflow"] = svg(b)
# 2 raster and vector
b = ""; riv = lambda t: 150+70*math.sin(t*2.6+.4)
def cls(u, v):
    if abs(u-(.36+.13*math.sin(v*4.2+.3))) < .045: return "w"
    if (u-.76)**2+(v-.3)**2 < .032: return "f"
    if .58 < u < .92 and .62 < v < .88: return "b"
    if abs(v-.55+.12*u) < .034: return "r"
    return "g"
CO = {"w": "#5AA5D8", "f": "#3F8F57", "b": "#C9825A", "r": "#5B6470", "g": "#DDE8C8"}
for x0, k in [(24, 0), (504, 1)]:
    S = 432; y0 = 96; b += T(x0+S/2, 52, ["Vector: shapes with edges", "Raster: values in cells"][k], 27, INK, w=800)+R(x0, y0, S, S, CO["g"], r=0)
    if k == 0:
        pts = [(x0+S*(.36+.13*math.sin(v*4.2+.3)), y0+S*v) for v in np.linspace(0, 1, 40)]; b += P("M"+"L".join("%.0f %.0f" % q for q in pts), s=CO["w"], w=S*.085, ex='clip-path="url(#rv)"')+E(x0+S*.76, y0+S*.3, S*.18, S*.18, CO["f"], "#1F5E38", 3)+P(f"M{x0+S*.58:.0f} {y0+S*.62:.0f}H{x0+S*.92:.0f}V{y0+S*.88:.0f}H{x0+S*.74:.0f}V{y0+S*.8:.0f}H{x0+S*.58:.0f}Z", CO["b"], "#7D4526", 3)+P(f"M{x0} {y0+S*.55:.0f}L{x0+S} {y0+S*.43:.0f}", s=CO["r"], w=7)+"".join(C(x0+S*u, y0+S*v, 6, "#fff", "#7D4526", 3) for u, v in [(.58, .62), (.92, .62), (.92, .88), (.74, .88), (.74, .8), (.58, .8)])+C(x0+S*.18, y0+S*.78, 9, RED, "#fff", 3)
    else:
        n = 18; b += "".join(R(round(x0+i*S/n, 1), round(y0+j*S/n, 1), S/n, S/n, CO[cls((i+.5)/n, (j+.5)/n)], "#fff", .8, 0) for i in range(n) for j in range(n))+R(round(x0+3*S/n, 1), round(y0+14*S/n, 1), S/n, S/n, RED, "#fff", .8, 0)
    b += R(x0, y0, S, S, "none", INK, 2.4, 0)
for i, (c, t) in enumerate([("w", "River"), ("f", "Forest"), ("b", "Building"), ("r", "Road")]): b += R(146+i*180, 566, 28, 28, CO[c], r=4)+T(184+i*180, 580, t, 23, INK, "start")
OUT["rastervector"] = svg(b, '<clipPath id="rv"><rect x="24" y="96" width="432" height="432"/></clipPath>')
# 3 remote sensing geometry
b = R(0, 0, 960, 640, "url(#sky)", r=0)+C(122, 92, 44, "#FFC93C")+R(0, 300, 960, 70, "#BFD9EE", r=0, ex='opacity=".55"')+T(24, 334, "Atmosphere", 23, "#2B5A7D", "start", 600)
b += P("M0 540H960V640H0Z", "#C9A27A")+P("M560 540H960V566H560Z", "#4E95CC")+R(0, 532, 300, 10, "#7DAA5B", r=0)+"".join(P(f"M{x} 534v-30", s="#80573A", w=7)+C(x, 488, 26, "#4C9F5D") for x in (70, 130, 196, 250))+"".join(R(x, 540-h, 46, h, "#D8C3A5", r=2)+"".join(R(x+8+k*18, 548-h+j*22, 11, 13, "#7F9CB8", r=1) for k in range(2) for j in range(int(h//26))) for x, h in [(350, 96), (404, 62), (458, 118)])
b += P("M628 118L352 540H532Z", "#2F5DA8", ex='opacity=".14"')+P("M628 118L352 540M628 118L532 540", s=BLUE, w=2.4, ex='stroke-dasharray="8 6"')+I("satellite", 660, 84, 118, "duotone", BLUE)+T(740, 66, "Sensor", 27, BLUE, "start", 800)
b += A("M160 128L404 432", "#E08E00", 6)+T(190, 232, "Incoming|sunlight", 23, "#8A5600", "end", 600)+A("M446 416L604 156", RED, 6)+T(616, 262, "Reflected and|emitted signal", 23, RED, "start", 600)+A("M196 172L300 306L404 214", "#7B8FA3", 4, ex='stroke-dasharray="4 7"')+T(416, 190, "scattered", 21, "#4C6075", "start")
b += P("M352 584V600H532V584", s=INK, w=3)+T(442, 622, "Swath", 23, INK, w=700)+"".join(P(f"M{352+i*30} 540V552", s=INK, w=2) for i in range(7))+T(745, 604, "Water: low reflectance", 21, INK)+T(150, 604, "Leaves: high near infrared", 21, INK)
OUT["sensing"] = svg(b, '<linearGradient id="sky" x2="0" y2="1"><stop offset="0" stop-color="#E9F2FB"/><stop offset="1" stop-color="#F9FBFD"/></linearGradient>')
# 4 observation platforms
b = R(0, 0, 960, 640, "url(#s4)", r=0); PL = [("satellite", 92, "Satellite", "700 km", "city to globe, days to weeks", BLUE, 214), ("plane", 208, "Aircraft", "1 to 5 km", "city, on demand", TEAL, 160), ("drone", 318, "Drone", "100 m", "block, minutes", GRN, 112), ("street-view", 424, "Street images", "2.5 m", "street, months to years", ORG, 70), ("device-watch", 526, "Wearable", "body", "person, seconds", PUR, 34)]
b += P("M130 40V560", s=INK, w=3)+T(130, 596, "Height", 23, INK, w=700)
for n, y, t, h, d, c, w in PL: b += P(f"M124 {y}H136", s=INK, w=3)+T(112, y, h, 21, INK, "end")+P(f"M250 {y+24}L{250-w/2.4:.0f} {y+66}H{250+w/2.4:.0f}Z", mw(c, .55), ex='opacity=".6"')+I(n, 250, y, 74, "badge", c)+T(372, y-16, t, 27, mk(c, .15), "start", 800)+T(372, y+18, d, 22, INK, "start")
b += P("M800 90C850 230 850 400 800 540", s=GREY, w=0)+A("M866 540V84", GREY, 4)+T(884, 314, "wider|view", 23, GREY, "start", 700).replace('x="884"', 'x="884"')+A("M800 84V540", GREY, 4)+T(786, 314, "finer|detail", 23, GREY, "end", 700)
OUT["platforms"] = svg(b, '<linearGradient id="s4" x2="0" y2="1"><stop offset="0" stop-color="#E4EEF9"/><stop offset="1" stop-color="#FDFCF8"/></linearGradient>')
# 5 MAUP with computed rates
r = np.random.default_rng(6); n = 90; px = np.concatenate([r.normal(.3, .13, 45), r.uniform(.03, .97, 45)]).clip(.03, .97); py = np.concatenate([r.normal(.34, .15, 45), r.uniform(.03, .97, 45)]).clip(.03, .97); ill = r.random(n) < np.where((px-.3)**2+(py-.34)**2 < .04, .62, .18)
def shade(v): return "#%02x%02x%02x" % tuple(int(a+(c-a)*min(1, v/.7)) for a, c in zip((255, 245, 236), (189, 54, 32)))
b = ""; res = []
for k, (t, zs) in enumerate([("4 zones", [(i/2, j/2, .5, .5) for i in range(2) for j in range(2)]), ("4 zones, shifted", [(i/4, 0, .25, 1) for i in range(4)]), ("16 zones", [(i/4, j/4, .25, .25) for i in range(4) for j in range(4)])]):
    x0, y0, S = 26+k*314, 96, 280; rates = []; b += T(x0+S/2, 54, t, 27, INK, w=800)
    for u, v, w, h in zs:
        m = (px >= u) & (px < u+w) & (py >= v) & (py < v+h); q = ill[m].mean() if m.sum() else 0; rates.append(q); b += R(round(x0+u*S, 1), round(y0+v*S, 1), w*S, h*S, shade(q), "#fff", 3, 0)
    b += "".join(C(round(x0+a*S), round(y0+c*S), 4.4, RED if z else "#fff", "#7A3B2C", 1.4) for a, c, z in zip(px, py, ill))+R(x0, y0, S, S, "none", INK, 2, 0); res.append((min(rates), max(rates)))
    b += T(x0+S/2, 414, f"zone rates {min(rates)*100:.0f}% to {max(rates)*100:.0f}%", 23, INK, w=700)
b += T(480, 500, "Same people, same cases, different maps", 31, INK, w=800)+C(330, 560, 9, RED, "#7A3B2C", 1.4)+T(348, 560, "ill", 22, INK, "start")+C(430, 560, 9, "#fff", "#7A3B2C", 1.4)+T(448, 560, "well", 22, INK, "start")+T(560, 560, "darker = higher rate", 22, INK, "start")
OUT["maup"] = svg(b)
# 6 spatial autocorrelation, Moran's I computed
def moran(g):
    z = g-g.mean(); n = g.size; s = 0; w = 0
    for i in range(g.shape[0]):
        for j in range(g.shape[1]):
            for d, e in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                if 0 <= i+d < g.shape[0] and 0 <= j+e < g.shape[1]: s += z[i, j]*z[i+d, j+e]; w += 1
    return n/w*s/(z**2).sum()
N = 8; yy, xx = np.mgrid[:N, :N]; g1 = ((xx-2)**2+(yy-2)**2 < 11).astype(int)+((xx-7)**2+(yy-7)**2 < 9); r = np.random.default_rng(11); g1 = (g1 > 0).astype(int); k = int(g1.sum()); best = None
for _ in range(400):
    q = np.zeros(64, int); q[r.permutation(64)[:32]] = 1; q = q.reshape(8, 8)
    if best is None or abs(moran(q)) < abs(moran(best)): best = q
b = ""
for i, (g, t, d) in enumerate([(g1, "Clustered", "like near like"), (best, "Random", "no pattern"), ((xx+yy) % 2, "Dispersed", "like avoids like")]):
    x0 = 40+i*310; b += T(x0+130, 60, t, 30, INK, w=800)+"".join(R(x0+a*32.5, 104+c*32.5, 30, 30, BLUE if g[c, a] else "#DCE5F2", r=4) for a in range(8) for c in range(8))+T(x0+130, 412, d, 25, GREY)+T(x0+130, 462, f"Moran’s I = {moran(g):.2f}".replace("-", "−"), 27, INK, w=700)
b += P("M100 548H860", s=INK, w=4)+"".join(P(f"M{x} 538V558", s=INK, w=4)+T(x, 586, t, 22) for x, t in [(100, "+1"), (480, "0"), (860, "−1")])+C(100+(1-moran(g1))*380, 548, 11, RED)+C(100+(1-moran(best))*380, 548, 11, RED)+C(860, 548, 11, RED)
OUT["autocorr"] = svg(b)
# 7 classic city models
Cc = {"C": "#B23A2E", "W": "#8C6BB1", "L": "#F2C777", "M": "#F7E3B5", "H": "#CFE3C4"}; b = ""
x, y = 166, 262; b += "".join(C(x, y, q, Cc[c], "#fff", 3) for q, c in [(138, "H"), (110, "M"), (82, "L"), (52, "W"), (26, "C")])
x = 480; pt = lambda r_, a: f"{x+r_*math.cos(math.radians(a)):.0f} {y+r_*math.sin(math.radians(a)):.0f}"; b += C(x, y, 138, Cc["M"], "#fff", 3)+"".join(P(f"M{x} {y}L{pt(138, a)}A138 138 0 0 1 {pt(138, e_)}Z", Cc[c], "#fff", 3) for a, e_, c in [(-100, -65, "W"), (75, 115, "W"), (-65, -20, "L"), (115, 160, "L"), (-20, 25, "M"), (25, 75, "L"), (160, 205, "H")])+C(x, y, 32, Cc["C"], "#fff", 3)
x = 794; b += P("M664 214Q690 118 800 124Q930 130 932 262Q930 398 800 400Q672 396 664 300Z", Cc["M"], "#fff", 3)+P("M690 170Q760 120 800 172L772 250L690 260Z", Cc["L"], "#fff", 3)+P("M830 130Q920 150 926 226L850 232Z", Cc["H"], "#fff", 3)+P("M700 300L770 286L790 392Q710 390 700 300Z", Cc["W"], "#fff", 3)+P("M840 300L926 290Q916 380 850 394Z", Cc["L"], "#fff", 3)+P("M770 226H838V292H770Z", Cc["C"], "#fff", 3)+C(884, 260, 20, Cc["C"], "#fff", 3)+C(738, 212, 16, Cc["C"], "#fff", 3)
for x, t, d in [(166, "Concentric zones", "Burgess, 1925"), (480, "Sectors", "Hoyt, 1939"), (794, "Multiple nuclei", "Harris and Ullman, 1945")]: b += T(x, 52, t, 28, INK, w=800)+T(x, 88, d, 20, GREY)
for i, (c, t) in enumerate([("C", "Business center"), ("W", "Industry, wholesale"), ("L", "Lower-income housing"), ("M", "Middle-income housing"), ("H", "Higher income, commuters")]): b += R(60+(i % 3)*300, 470+(i//3)*56, 32, 32, Cc[c], r=5)+T(104+(i % 3)*300, 487+(i//3)*56, t, 20, INK, "start")
OUT["citymodels"] = svg(b)
# 8 urban heat profile
f = lambda u: 28+6.2*math.exp(-((u-.5)/.13)**2)+2.4*math.exp(-((u-.26)/.09)**2)+2.2*math.exp(-((u-.8)/.08)**2)-1.5*math.exp(-((u-.665)/.035)**2)
X = np.linspace(0, 1, 160); Y = [f(u) for u in X]; q = lambda u, v: f"{90+u*830:.1f} {330-(v-27)*31:.1f}"
b = P("M"+"L".join(q(u, v) for u, v in zip(X, Y))+"L920 330L90 330Z", "url(#hp)", ex='opacity=".5"')+P("M"+"L".join(q(u, v) for u, v in zip(X, Y)), s=RED, w=6)+P("M90 60V330H920", s=INK, w=3)+"".join(P(f"M82 {330-(v-27)*31}H90", s=INK, w=3)+T(74, 330-(v-27)*31, str(v), 21, INK, "end") for v in (28, 30, 32, 34))+f'<g transform="rotate(-90 26 190)">{T(26, 190, "Evening air (°C)", 23, INK, w=600)}</g>'
b += P("M90 560H920V600H90Z", "#C9A27A")
def tree(x, s=1): return P(f"M{x} 560v{-26*s}", s="#80573A", w=7*s)+C(x, 560-40*s, 22*s, "#4C9F5D")
def bl(x, w, h, c="#A9B6C8"): return R(x, 560-h, w, h, c, r=2)+"".join(R(x+6+i*14, 568-h+j*17, 8, 10, "#EAF1F8", r=1) for i in range(int((w-8)//14)) for j in range(int((h-12)//17)))
b += tree(118)+tree(158, .8)+tree(200, 1.1)+"".join(P(f"M{x} 560v-24l17 -15l17 15v24z", "#D9A77F") for x in (262, 306, 350, 392))+"".join(bl(*z) for z in [(436, 40, 76), (480, 44, 130), (528, 50, 172), (582, 38, 110)])+"".join(tree(x, 1) for x in (636, 664))+E(650, 566, 40, 7, "#5AA5D8")+"".join(bl(*z, "#C3B5CC") for z in [(700, 40, 60), (744, 50, 84), (798, 44, 54)])+tree(872)+tree(904, .8)
b += "".join(T(x, 624, t, 21, INK, w=600) for x, t in [(158, "Rural"), (345, "Suburb"), (530, "Downtown"), (650, "Park"), (770, "Business"), (888, "Rural")])
OUT["heatprofile"] = svg(b, '<linearGradient id="hp" x2="0" y2="1"><stop offset="0" stop-color="#E4572E"/><stop offset="1" stop-color="#FCE9C8"/></linearGradient>')
# 9 buffer and network access (Dijkstra on a street grid with a river)
import heapq
G = {}; nn = 13
def edge(a, c): G.setdefault(a, []).append((c, 1)); G.setdefault(c, []).append((a, 1))
for i in range(nn):
    for j in range(nn):
        if i+1 < nn and not (i == 7 and j not in (2, 10)): edge((i, j), (i+1, j))
        if j+1 < nn: edge((i, j), (i, j+1))
src = (5, 6); D = {src: 0}; h = [(0, src)]
while h:
    d, u = heapq.heappop(h)
    if d > D[u]: continue
    for v, w in G[u]:
        if d+w < D.get(v, 99): D[v] = d+w; heapq.heappush(h, (d+w, v))
b = ""; lim = 5
for k, x0 in enumerate([24, 500]):
    q = lambda p: (x0+22+p[0]*32.6, 104+p[1]*32.6); b += R(x0, 82, 436, 436, "#F7F8FA", r=10)+P(f"M{x0+22+7.5*32.6:.0f} 82V518", s="#A8CDE8", w=20); done = set()
    if k == 0: sx, sy = q(src); b += C(sx, sy, lim*32.6, "#F6C9A0", ORG, 3, 'fill-opacity=".55"')
    for u in G:
        for v, _ in G[u]:
            if (v, u) in done: continue
            done.add((u, v)); (xa, ya), (xb, yb) = q(u), q(v); on = k == 1 and D[u] <= lim and D[v] <= lim; b += P(f"M{xa:.0f} {ya:.0f}L{xb:.0f} {yb:.0f}", s=ORG if on else "#C3CAD4", w=9 if on else 3, ex='stroke-linecap="round"')
    for i, p in enumerate([(9, 5), (3, 3), (6, 10), (10, 8), (2, 8), (9, 8), (5, 2)]):
        xx_, yy_ = q(p); inn = (math.hypot(p[0]-src[0], p[1]-src[1]) <= lim) if k == 0 else D[p] <= lim; b += C(xx_, yy_, 11, GRN if inn else "#fff", GRN, 3.4)
    b += I("home", *q(src), 54, "badge", BLUE)
cnt = lambda fn: sum(fn(p) for p in [(9, 5), (3, 3), (6, 10), (10, 8), (2, 8), (9, 8), (5, 2)])
b += T(242, 46, "Straight-line buffer", 29, INK, w=800)+T(718, 46, "Walking network", 29, INK, w=800)+T(242, 556, f"{cnt(lambda p: math.hypot(p[0]-5, p[1]-6) <= 5)} of 7 parks counted as near", 25, INK)+T(718, 556, f"{cnt(lambda p: D[p] <= 5)} of 7 parks within five blocks", 25, INK)+T(480, 606, "The river has two bridges. The circle ignores it.", 23, GREY)
OUT["access"] = svg(b)
# 10 distance decay and gravity
b = T(240, 50, "Gravity: size attracts, distance resists", 22, INK, w=800)
c_ = [(100, 330, 62, "City A"), (384, 170, 40, "City B"), (380, 480, 26, "Town C")]; b += P("M100 330L384 170", s=mw(BLUE, .35), w=26)+P("M100 330L380 480", s=mw(BLUE, .35), w=9)+P("M384 170L380 480", s=mw(BLUE, .35), w=5)+"".join(C(x, y, q_, BLUE)+T(x, y, t.split()[1], 26, "#fff", w=800) for x, y, q_, t in c_)
b += T(240, 580, "width = expected flow", 23, GREY)+P("M540 90V480H930", s=INK, w=3); u = np.linspace(.4, 10, 100);
for be, c, t, ex, ty in [(.5, GRN, "slow decay: flights", "", 206), (1.2, ORG, "medium: commuting", 'stroke-dasharray="14 8"', 0), (2.2, RED, "fast: walking", 'stroke-dasharray="4 8"', 0)]: b += P("M"+"L".join(f"{540+z*38:.0f} {480-370*math.exp(-be*(z-.4)*.42):.0f}" for z in u), s=c, w=6, ex=ex)
b += "".join(P(f"M716 {y}H768", s=c, w=6, ex=ex)+T(780, y, t, 23, mk(c, .2), "start", 700) for y, c, t, ex in [(116, GRN, "flights", ""), (154, ORG, "commuting", 'stroke-dasharray="14 8"'), (192, RED, "walking", 'stroke-dasharray="4 8"')])+T(735, 520, "Distance", 25, INK, w=700)+f'<g transform="rotate(-90 512 285)">{T(512, 285, "Interaction", 25, INK, w=700)}</g>'+T(735, 50, "Distance decay", 25, INK, w=800)
OUT["gravity"] = svg(b)
# 11 spatial diffusion
b = ""; rn = random.Random(4)
for k, t in enumerate(["Expansion", "Relocation", "Hierarchical"]):
    x0 = 22+k*314; b += R(x0, 90, 288, 380, "#F6F8FB", r=14)+T(x0+144, 48, t, 29, INK, w=800)
    if k == 0:
        for i in range(7):
            for j in range(9): x, y = x0+30+i*38, 124+j*39; d = math.hypot(i-3, j-4); b += C(x, y, 13, RED if d < 1 else "#E58A6B" if d < 2.1 else "#F6CDBB" if d < 3.2 else "#fff", "#C9D0D9", 2)
        b += "".join(A(f"M{x0+144+44*math.cos(a):.0f} {280+44*math.sin(a):.0f}L{x0+144+104*math.cos(a):.0f} {280+104*math.sin(a):.0f}", INK, 4) for a in (.6, 2.2, 3.8, 5.4))
    if k == 1:
        A_ = [(x0+60+rn.random()*70, 140+rn.random()*90) for _ in range(9)]; B_ = [(x+100, y+180) for x, y in A_]; b += "".join(C(x, y, 11, "none", RED, 2.4, 'stroke-dasharray="4 4"') for x, y in A_)+"".join(C(x, y, 11, RED) for x, y in B_)+A(f"M{x0+118} 252Q{x0+112} 330 {x0+150} 356", INK, 5)+T(x0+206, 170, "left", 22, GREY)+T(x0+92, 420, "arrived", 22, INK)
    if k == 2:
        b += C(x0+144, 146, 34, RED); m = [(x0+66, 278), (x0+222, 278)]; s = [(x0+36, 412), (x0+96, 412), (x0+192, 412), (x0+252, 412)]
        b += "".join(A(f"M{x0+144} 184L{x+ (18 if x < x0+144 else -18)} 250", INK, 4)+C(x, y, 25, "#E58A6B") for x, y in m)+"".join(A(f"M{m[i//2][0]} 306L{x} 390", INK, 3)+C(x, y, 15, "#F6CDBB", "#C9826B", 2) for i, (x, y) in enumerate(s))+T(x0+40, 146, "big city", 21, INK)+T(x0+144, 236, "", 1)
for k, t in enumerate(["spreads to neighbors|and stays: a rumor", "moves and leaves:|a migrating group", "jumps by city size:|a fashion"]): b += T(166+k*314, 530, t, 23, INK)
OUT["diffusion"] = svg(b)
# 12 central place
b = ""; s = 58
def hx(x, y, r_, rot=0): return "M"+"L".join(f"{x+r_*math.cos(math.radians(60*i+30+rot)):.1f} {y+r_*math.sin(math.radians(60*i+30+rot)):.1f}" for i in range(6))+"Z"
cen = [(i, j) for i in range(-4, 5) for j in range(-3, 4)]; ox, oy = 360, 318
pos = lambda i, j: (ox+s*math.sqrt(3)*(i+j/2), oy+1.5*s*j)
for i, j in cen: x, y = pos(i, j); b += P(hx(x, y, s), "#F3F6FA", "#C2CCD8", 2) if -60 < x < 760 else ""
for i, j in cen:
    x, y = pos(i, j)
    if (i-j) % 3 == 0 and -60 < x < 760: b += P(hx(x, y, s*math.sqrt(3), 30), mw(TEAL, .8), TEAL, 3.4, 'fill-opacity=".45"')
b += P(hx(ox, oy, s*3), "none", RED, 6)
for i, j in cen: x, y = pos(i, j); b += (C(x, y, 24, RED, "#fff", 3) if (i, j) == (0, 0) else C(x, y, 14, TEAL, "#fff", 3) if (i-j) % 3 == 0 else C(x, y, 6, "#6B7480")) if 0 < x < 730 and 0 < y < 640 else ""
b += R(730, 0, 230, 640, "#fff", r=0)+"".join(C(766, y, q_, c, "#fff", 2)+T(798, y, t, 23, INK, "start", 600) for y, q_, c, t in [(170, 24, RED, "City"), (270, 14, TEAL, "Town"), (360, 7, "#6B7480", "Village")])+T(750, 470, "Higher places|offer more and|serve a wider|market.", 22, GREY, "start")+T(750, 90, "Central places", 25, INK, "start", 800)
OUT["centralplace"] = svg(b)
# 13 GeoAI architecture
b = ""
for i, (n, t, c, e) in enumerate([("satellite", "Satellite|images", BLUE, "Image encoder"), ("street-view", "Street|views", ORG, "Image encoder"), ("trajectory", "Mobility|traces", PUR, "Sequence encoder"), ("map-pin", "Place|text", TEAL, "Text encoder")]):
    y = 92+i*142; b += I(n, 62, y, 78, "badge", c)+T(112, y, t, 22, INK, "start", 600)+A(f"M226 {y}H264", INK, 3.4)+P(f"M270 {y-48}L430 {y-32}V{y+32}L270 {y+48}Z", mw(c, .78), c, 2.6)+T(348, y, e.replace(" ", "|"), 21, mk(c, .3), w=700)+A(f"M434 {y}Q480 {y} 506 {300+(i-1.5)*46:.0f}", INK, 3.4)
b += R(512, 176, 136, 260, INK, r=20)+I("affiliate", 580, 252, 70, "white")+T(580, 344, "Fuse with|location|encoding", 21, "#fff", w=600)+A("M652 306H684", INK, 3.4)+"".join(R(692, 206+i*25, 34, 22, c, r=3) for i, c in enumerate(["#23436F", "#3F7CB5", "#8DB7DB", "#F2C777", "#E58A3C", "#B8344A", "#7A5BA6", "#3C8D7A"]))+T(709, 432, "Place|vector", 21, INK, w=700)
for y, n, t, c in [(130, "users", "Population", GRN), (306, "heat-island", "Heat risk", RED), (482, "land-cover", "Land use", AMB)]: b += A(f"M732 306Q764 {306+(y-306)*.6:.0f} 786 {y}", INK, 3.4)+R(790, y-66, 154, 132, "#fff", c, 2.8, 14)+I(n, 867, y-20, 62, "duotone", c)+T(867, y+42, t, 21, INK, w=700)
OUT["geoai"] = svg(b)
# 14 spatial cross-validation
b = ""; r = np.random.default_rng(3); pts = [(u, v) for u, v in r.uniform(.03, .97, (150, 2))]
for k, (x0, t) in enumerate([(30, "Random split"), (500, "Spatial blocks")]):
    b += R(x0, 90, 430, 380, "#F6F8FB", r=8)
    if k: b += "".join(R(x0+i*107.5, 90+j*95, 107.5, 95, mw(ORG, .78) if (i+2*j) % 5 == 0 else "none", "#C2CCD8", 2, 0) for i in range(4) for j in range(4))
    for u, v in pts: te = (r.random() < .2) if k == 0 else (int(u*4)+2*int(v*4)) % 5 == 0; b += C(round(x0+u*430), round(90+v*380), 7.5, ORG if te else "#8FA9CE", "#fff", 1.6)
    b += T(x0+215, 50, t, 29, INK, w=800)
b += T(245, 516, "Test points sit beside training points.|Scores look better than they are.", 23, INK)+T(715, 516, "Test blocks are held out whole.|Scores show transfer to new areas.", 23, INK)+C(360, 596, 9, "#8FA9CE")+T(378, 596, "training", 22, INK, "start")+C(520, 596, 9, ORG)+T(538, 596, "test", 22, INK, "start")
OUT["spatialcv"] = svg(b)
# 15 local regression
b = ""; r = np.random.default_rng(8); P_ = r.uniform(.04, .96, (110, 2))
b += R(20, 90, 440, 440, "#F6F8FB", r=8)+T(240, 50, "A kernel moves over the map", 26, INK, w=800)
for cx, cy, c in [(.26, .3, BLUE), (.7, .68, RED)]:
    b += C(20+cx*440, 90+cy*440, 104, mw(c, .7), c, 3, 'fill-opacity=".5"')
for u, v in P_:
    d1, d2 = math.hypot(u-.26, v-.3), math.hypot(u-.7, v-.68); c = BLUE if d1 < .236 else RED if d2 < .236 else "#A9B2BE"; d = min(d1, d2); b += C(round(20+u*440), round(90+v*440), 4+7*max(0, 1-d/.236), c, "#fff", 1.4)
for k, (y0, sl, c, t) in enumerate([(90, 1, BLUE, "West: canopy cools a lot"), (330, .18, RED, "East: canopy cools little")]):
    b += P(f"M560 {y0+20}V{y0+180}H920", s=INK, w=3)+T(740, y0-4, t, 23, mk(c, .15), w=700); z = r.uniform(0, 1, 26); b += "".join(C(round(575+q_*330), round(y0+42+q_*sl*118+(1-sl)*50+r.normal(0, 9)), 6, c, "#fff", 1.2) for q_ in z)+P(f"M575 {y0+42+(1-sl)*50:.0f}L905 {y0+42+sl*118+(1-sl)*50:.0f}", s=INK, w=5)
b += T(740, 546, "Tree canopy", 24, INK, w=600)+f'<g transform="rotate(-90 528 300)">{T(528, 300, "Temperature", 24, INK, w=600)}</g>'+P("M356 214Q470 130 548 170", s=BLUE, w=0)+A("M238 214Q410 110 546 150", BLUE, 3, ex='stroke-dasharray="7 6"')+A("M432 408Q490 400 546 416", RED, 3, ex='stroke-dasharray="7 6"')+T(240, 574, "Nearby points weigh more", 23, GREY)
OUT["localreg"] = svg(b)
# 16 trajectory pipeline
b = ""; r = np.random.default_rng(5); H_, W_, S_ = (56, 210), (170, 96), (214, 236);
def seg(a, c, n, j): return [(a[0]+(c[0]-a[0])*t+r.normal(0, j), a[1]+(c[1]-a[1])*t+r.normal(0, j)) for t in np.linspace(0, 1, n)]
raw = [(H_[0]+r.normal(0, 7), H_[1]+r.normal(0, 7)) for _ in range(26)]+seg(H_, W_, 12, 4)+[(W_[0]+r.normal(0, 7), W_[1]+r.normal(0, 7)) for _ in range(26)]+seg(W_, S_, 10, 4)+[(S_[0]+r.normal(0, 6), S_[1]+r.normal(0, 6)) for _ in range(14)]+seg(S_, H_, 10, 4)
for k, (x0, y0, t, d) in enumerate([(26, 76, "1. Raw GPS points", ""), (510, 76, "2. Stay points", ""), (26, 372, "3. Trips", ""), (510, 372, "4. Activity space", "")]):
    q = lambda p: (x0+60+p[0]*1.18, y0-34+p[1]*.98); b += R(x0, y0, 424, 236, "#F6F8FB", r=12)+T(x0+4, y0-24, t, 26, INK, "start", 800)
    base = "".join(C(round(q(p)[0]), round(q(p)[1]), 3.4, "#7F8CA0" if k == 0 else "#CBD2DC") for p in raw);
    if k == 3: b += '<g transform="rotate(-8 %d %d)">'%(x0+234, y0+136)+E(x0+234, y0+136, 146, 98, mw(PUR, .7), PUR, 3)+E(x0+234, y0+136, 72, 48, mw(PUR, .45))+"</g>"
    b += base
    if k in (1, 2, 3): b += "".join(C(*[round(v) for v in q(p)], 25, c, "#fff", 3)+I(n, *q(p), 32, "white") for p, n, c in [(H_, "home", BLUE), (W_, "buildings", ORG), (S_, "building-store", GRN)])
    if k == 2:
        for a, c in [(H_, W_), (W_, S_), (S_, H_)]: (xa, ya), (xb, yb) = q(a), q(c); L_ = math.hypot(xb-xa, yb-ya); ux, uy = (xb-xa)/L_, (yb-ya)/L_; b += A(f"M{xa+ux*32:.0f} {ya+uy*32:.0f}Q{(xa+xb)/2-uy*26:.0f} {(ya+yb)/2+ux*26:.0f} {xb-ux*36:.0f} {yb-uy*36:.0f}", INK, 4)
    if k == 1: b += T(x0+404, y0+28, "20 min within 100 m", 20, GREY, "end")
b += A("M456 194H500", GREY, 5)+A("M700 320L300 340", GREY, 0)+A("M456 490H500", GREY, 5)
OUT["trajectory"] = svg(b.replace('<path d="M700 320L300 340" fill="none" stroke="#6B7480" stroke-width="0" marker-end="url(#a)" />', ""))
# 17 street view segmentation
def street(m):
    c = (lambda a, z: z if m else a); s = R(0, 0, 420, 270, c("#BBD9EE", "#7EB6E8"), r=0)+P("M0 150L150 150L190 158H240L420 150V270H0Z", c("#9A9A98", "#8A6FB0"))+P("M0 60L96 100V190L0 226Z", c("#C9A98A", "#E08A3C"))+P("M96 88L150 112V176L96 190Z", c("#B08E72", "#E08A3C"))+P("M420 30L318 96V188L420 232Z", c("#B8C2CC", "#E08A3C"))+P("M0 226L190 158H200L60 270H0Z", c("#C9C6BF", "#F2D16B"))+P("M420 232L240 158H230L352 270H420Z", c("#C9C6BF", "#F2D16B"))
    if not m: s += "".join(R(x, y, w, h, "#8FA9BF", r=1) for x, y, w, h in [(12, 100, 18, 30), (44, 112, 14, 26), (106, 118, 11, 20), (128, 124, 9, 17), (340, 104, 18, 28), (374, 92, 22, 36), (340, 148, 18, 28), (374, 150, 22, 36)])+P("M208 270L212 162M218 162L222 270", s="#fff", w=2)
    s += "".join(P(f"M{x} {y}v{-h}", s=c("#6F4E37", "#3E9B57"), w=w)+C(x, y-h-r_*.5, r_, c("#4C8F55", "#3E9B57"))+(C(x-r_*.3, y-h-r_*.8, r_*.6, "#6BAE6B") if not m else "") for x, y, h, w, r_ in [(84, 236, 70, 8, 46), (156, 186, 34, 5, 22), (330, 232, 68, 8, 44), (270, 184, 32, 5, 20)])
    return s+P("M250 214h40v-14l-8 -12h-24l-8 12z", c("#C0392B", "#D64545"))+C(120, 214, 5, c("#E0B090", "#D64FA0"))+P("M114 240v-14q6 -9 12 0v14z", c("#2F5DA8", "#D64FA0"))
b = "".join(f'<g transform="translate({x} 86)"><svg x="0" y="0" width="420" height="270" viewBox="0 0 420 270">{street(m)}</svg></g>'+T(x+210, 50, t, 27, INK, w=800) for x, m, t in [(20, 0, "Street image"), (520, 1, "Predicted classes")])+A("M448 220H508", INK, 5)
bars = [("Building", 24, "#E08A3C"), ("Trees", 21, "#3E9B57"), ("Sky", 24, "#7EB6E8"), ("Road", 18, "#8A6FB0"), ("Sidewalk", 10, "#F2D16B"), ("Car, people", 3, "#D64545")]; x = 20; b += T(20, 410, "Share of view becomes a street feature", 26, INK, "start", 800)
for n, v, c in bars: w = v*9.2; b += R(round(x, 1), 442, w-4, 60, c, r=4)+(T(x+w/2-2, 472, f"{v}%", 23, "#fff" if c != "#F2D16B" else INK, w=700) if v > 5 else ""); x += w
x = 20
for i, (n, v, c) in enumerate(bars): b += R(20+i*156, 548, 24, 24, c, r=4)+T(52+i*156, 561, n, 21, INK, "start")
OUT["streetview"] = svg(b+T(20, 616, "Illustrative shares", 19, GREY, "start"))
# 18 water cycle
b = R(0, 0, 960, 640, "url(#wc)", r=0)+P("M0 300L90 210L160 260L250 130L340 250L420 330L620 420L960 430V640H0Z", "#A7B98C")+P("M250 130L214 178L240 190L262 172L290 190Z", "#fff")+P("M0 470C200 420 420 470 620 500L960 520V640H0Z", "#B58A60")+P("M0 560C240 520 460 560 700 570H960V640H0Z", "#6FA9CF")+P("M600 414Q760 420 960 416V520Q760 516 640 492Z", "#4E95CC")+P("M250 170C300 260 330 300 420 340S560 400 612 420", s="#4E95CC", w=9)
b += "".join(P(f"M{x} {y}v-24", s="#6F4E37", w=6)+C(x, y-38, 21, "#3E8F55") for x, y in [(410, 392), (452, 408), (498, 420), (120, 330), (160, 350)])
cl = lambda x, y, s_, c: f'<g transform="translate({x} {y}) scale({s_})">{C(0, 0, 34, c)}{C(38, -14, 42, c)}{C(82, 0, 34, c)}{R(-10, 0, 104, 34, c, r=17)}</g>'
b += cl(300, 74, 1.1, "#D9E4EE")+cl(700, 90, 1.2, "#fff")+"".join(P(f"M{x} 124l-9 26", s=BLUE, w=5, ex='stroke-linecap="round"') for x in (300, 330, 360, 390))+C(890, 70, 38, "#FFC93C")
wv = lambda x, y0, y1: f"M{x} {y0}q-10 {(y1-y0)/6} 0 {(y1-y0)/3}q10 {(y1-y0)/6} 0 {(y1-y0)/3}l0 {(y1-y0)/3}"
b += "".join(A(wv(x, 400, 190), "#fff", 5) for x in (760, 800, 840))+A(wv(456, 340, 230), "#1F6152", 5)+A("M690 84H440", INK, 4)+"".join(A(d, "#1F5E8C", 5, ex='stroke-dasharray="9 7"') for d in ["M300 380V520", "M360 590H600"])
b += "".join(T(x, y, t, 23, c, a, 700) for x, y, t, c, a in [(180, 90, "Rain and|snow", INK, "end"), (560, 58, "Clouds move", INK, "middle"), (866, 300, "Evaporation", "#123E5E", "start") if 0 else (800, 446, "Evaporation", "#fff", "middle"), (480, 268, "Transpiration", "#1F4F38", "start"), (400, 300, "", INK, "start"), (286, 446, "Soaks in", "#fff", "end"), (480, 616, "Groundwater flow", "#0E3350", "middle"), (596, 366, "Runoff", "#123E5E", "start")])
OUT["watercycle"] = svg(b, '<linearGradient id="wc" x2="0" y2="1"><stop offset="0" stop-color="#BFDDF2"/><stop offset="1" stop-color="#EAF4FA"/></linearGradient>')
# 19 digital twin
S30, C30 = .5, math.cos(math.pi/6)
def city(ox, oy, wire):
    q = lambda x, y, z: (ox+(x-y)*C30*34, oy+(x+y)*S30*34-z*34); pl = lambda L_, f_, s_, w=2, ex="": P("M"+"L".join("%.1f %.1f" % q(*p) for p in L_)+"Z", f_, s_, w, ex)
    s = pl([(0, 0, 0), (7, 0, 0), (7, 7, 0), (0, 7, 0)], "#E9F1E1" if not wire else "#EAF2FC", "#A9B99A" if not wire else BLUE)+pl([(0, 3, 0), (7, 3, 0), (7, 3.9, 0), (0, 3.9, 0)], "#8D97A5" if not wire else "#BBD0EE", "none")
    for x, y, w, d, h in [(1, .5, 1.6, 1.8, 3.2), (3.6, .6, 1.4, 1.6, 4.6), (5.3, .8, 1.2, 1.4, 2.4), (.8, 4.5, 1.7, 1.7, 2.2), (4.6, 4.6, 1.6, 1.6, 3.4)]:
        a = [(x, y+d, 0), (x+w, y+d, 0), (x+w, y+d, h), (x, y+d, h)]; c = [(x+w, y, 0), (x+w, y+d, 0), (x+w, y+d, h), (x+w, y, h)]; t = [(x, y, h), (x+w, y, h), (x+w, y+d, h), (x, y+d, h)]
        col = ("#D8B890", "#B99368", "#F0DDC2") if not wire else (mw(BLUE, .72), mw(BLUE, .55), mw(BLUE, .88)); s += pl(a, col[0], "none" if not wire else BLUE)+pl(c, col[1], "none" if not wire else BLUE)+pl(t, col[2], "none" if not wire else BLUE)
        if wire: s += "".join(P("M"+"L".join("%.1f %.1f" % q(*p) for p in [(x, y+d, z), (x+w, y+d, z), (x+w, y, z)]), s=BLUE, w=1.2) for z in np.arange(.8, h, .8))
    if not wire: s += "".join(P("M%.0f %.0fv-16" % q(x, y, 0), s="#80573A", w=5)+C(round(q(x, y, 0)[0]), round(q(x, y, 0)[1]-26), 14, "#4C9F5D") for x, y in [(3, 5), (3.4, 6.2), (6.6, 4.6)])
    return s
b = city(212, 260, 0)+city(748, 260, 1)+T(212, 44, "City", 32, INK, w=800)+T(748, 44, "Digital twin", 32, BLUE, w=800)
b += A("M398 236Q480 180 562 236", ORG, 7)+I("antenna", 480, 146, 72, "badge", ORG)+T(480, 88, "Sensors stream", 23, "#96501F", w=700)+A("M562 400Q480 456 398 400", GRN, 7)+I("adjustments", 480, 480, 72, "badge", GRN)+T(480, 550, "Tested|actions return", 23, "#1F6152", w=700)
b += "".join(I(n, x, 560, 50, "line", INK)+T(x, 604, t, 21) for n, x, t in [("temperature-sun", 110, "heat"), ("bus", 212, "traffic"), ("droplet", 314, "water"), ("chart-line", 646, "forecast"), ("git-branch", 748, "what if?"), ("alert-triangle", 850, "alerts")])
OUT["digitaltwin"] = svg(b)
# 20 resolution
def land(u, v):
    if abs(v-.62-.1*math.sin(u*5)) < .035: return (90, 160, 210)
    if abs(u-.3) < .018 or abs(v-.28) < .018: return (120, 126, 134)
    for a, c, w, h in [(.05, .06, .1, .14), (.18, .05, .07, .16), (.4, .06, .14, .1), (.6, .08, .1, .13), (.78, .05, .16, .15), (.05, .36, .16, .12), (.42, .36, .1, .1), (.6, .38, .18, .08)]:
        if a < u < a+w and c < v < c+h: return (214, 170, 130)
    for a, c, q_ in [(.88, .42, .05), (.15, .85, .07), (.35, .82, .05), (.55, .86, .08), (.75, .8, .06), (.9, .9, .06), (.24, .52, .03), (.5, .53, .035)]:
        if (u-a)**2+(v-c)**2 < q_**2: return (62, 130, 84)
    return (196, 214, 170)
b = ""; M = 60; base_ = np.array([[land((i+.5)/M, (j+.5)/M) for i in range(M)] for j in range(M)], float)
for k, (n, t, d) in enumerate([(60, "1 m", "trees, cars"), (12, "5 m", "buildings"), (4, "15 m", "blocks blur")]):
    x0 = 24+k*314; S = 288; f_ = M//n; z = base_.reshape(n, f_, n, f_, 3).mean((1, 3)); b += T(x0+S/2, 58, f"{t} cells", 29, INK, w=800)+"".join(f'<rect x="{x0+i*S/n:.2f}" y="{96+j*S/n:.2f}" width="{S/n+.3:.2f}" height="{S/n+.3:.2f}" fill="#%02x%02x%02x"/>' % tuple(int(v) for v in z[j, i]) for i in range(n) for j in range(n))+R(x0, 96, S, S, "none", INK, 2, 0)+T(x0+S/2, 424, f"{n*n:,} cells", 25, INK, w=700)+T(x0+S/2, 462, d, 23, GREY)
b += A("M60 540H900", INK, 4)+T(60, 584, "more detail, more data", 24, INK, "start", 700)+T(900, 584, "less detail, mixed cells", 24, INK, "end", 700)
OUT["resolution"] = svg(b)
