"""Draw the map demos (m-*.png, t-*.png, u-*.png) into img/.
Needs numpy, scipy, matplotlib, shapely, pyproj, geopandas and networkx.
Set GEO to a folder with the unpacked npm packages us-atlas 3.0.1 and world-atlas 2.0.2 (as us-atlas-3.0.1/ and world-atlas-2.0.2/)
and nybb_16a.zip from geopandas 0.14. Outlines are real, all mapped values are simulated."""
import os, warnings, logging, numpy as np, matplotlib as mpl, matplotlib.pyplot as plt, geopandas as gpd, networkx as nx, shapely
from shapely.geometry import LineString, Polygon, Point, MultiPoint, box, MultiLineString
from shapely.ops import unary_union, polygonize
from shapely import voronoi_polygons, affinity
from scipy.ndimage import gaussian_filter
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, Wedge, PathPatch
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
from matplotlib.colors import ListedColormap, BoundaryNorm, LinearSegmentedColormap, Normalize, LightSource
warnings.filterwarnings("ignore"); logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    apply_figure_style = lambda **k: None
    render_check = lambda *a, **k: {}
GEO = os.environ.get("GEO", "/home/claude/geo")  # unpacked npm packages us-atlas and world-atlas, and nybb_16a.zip
DEF = dict(mpl.rcParamsDefault); W, H = 4.8, 3.2; issues = {}; os.makedirs("img", exist_ok=True)
def base(**k):
    mpl.rcParams.update({a: b for a, b in DEF.items() if a not in ("backend", "interactive")}); apply_figure_style(sizes=(10, 9, 9))
    mpl.rcParams.update({"savefig.bbox": "standard", "savefig.dpi": 200, "font.family": "Inter", "font.size": 9.5, "axes.titlesize": 10, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 9, "hatch.linewidth": .6}); mpl.rcParams.update(k)
def save(f, name, h=None):
    f.savefig(f"img/{name}.png", dpi=200, facecolor=f.get_facecolor()); r = render_check(f, final_width_in=4.8, min_pt=6.9); r = {k: v for k, v in r.items() if v and k in ("overlaps", "outside", "small")}
    if r: issues[name] = r
    plt.close(f)
def canvas(l=0, b=0, w=1, h=1, H_=H, fc="w"):
    f = plt.figure(figsize=(W, H_), facecolor=fc); a = f.add_axes([l, b, w, h]); a.axis("off"); return f, a
def add(f, l, b, w, h): a = f.add_axes([l, b, w, h]); a.axis("off"); return a
B, O, G, R, Pu, Gy = "#2F5DA8", "#D9793B", "#3C8D7A", "#B8344A", "#7A5BA6", "#8A929C"
halo = lambda w=2.2, c="w": [pe.withStroke(linewidth=w, foreground=c)]
def rd(p, layer, crs=None):
    g = gpd.read_file(f"{GEO}/{p}", layer=layer).set_crs(4326, allow_override=True); g["geometry"] = g.geometry.make_valid(); return g.to_crs(crs) if crs else g
A = 5070; ctyA = gpd.read_file(f"{GEO}/us-atlas-3.0.1/package/counties-albers-10m.json", layer="counties").set_crs(None, allow_override=True); stA = gpd.read_file(f"{GEO}/us-atlas-3.0.1/package/states-albers-10m.json", layer="states").set_crs(None, allow_override=True)
for g in (ctyA, stA): g["geometry"] = affinity.scale and g.geometry.make_valid().affine_transform([1, 0, 0, -1, 0, 610]); g.crs = None if False else g.crs
cty = rd("us-atlas-3.0.1/package/counties-10m.json", "counties"); st = rd("us-atlas-3.0.1/package/states-10m.json", "states"); wd = rd("world-atlas-2.0.2/package/countries-110m.json", "countries")
nyc = gpd.read_file(f"zip://{GEO}/nybb_16a.zip").to_crs(32618); nyc["geometry"] = nyc.simplify(60)
print(ctyA.head(2), len(ctyA), stA.total_bounds, len(st), wd.columns.tolist(), nyc.BoroName.tolist())
def field(xy, seed, n=14, ls=.22):
    r = np.random.default_rng(seed); xy = np.asarray(xy, float); q = (xy - xy.min(0)) / np.ptp(xy, 0).max(); c = r.uniform(-.1, 1.1, (n, 2)); w = r.normal(size=n)
    z = (np.exp(-((q[:, None] - c) ** 2).sum(2) / (2 * ls**2)) * w).sum(1); return (z - z.mean()) / z.std()
cen = lambda g: np.c_[g.centroid.x, g.centroid.y]
# invented districts inside the real borough outlines
def districts(n=150, seed=4):
    r = np.random.default_rng(seed); land = unary_union(nyc.geometry); x0, y0, x1, y1 = land.bounds; P = []
    while len(P) < n:
        p = Point(r.uniform(x0, x1), r.uniform(y0, y1))
        if land.contains(p): P.append(p)
    P = np.array([(p.x, p.y) for p in P])
    for _ in range(4):
        v = gpd.GeoSeries(voronoi_polygons(MultiPoint(P), extend_to=box(x0, y0, x1, y1)).geoms); v = v.intersection(land); v = v[v.area > 0]; P = np.array([(q.representative_point().x if not q.contains(q.centroid) else q.centroid.x, q.representative_point().y if not q.contains(q.centroid) else q.centroid.y) for q in v])
    out = []
    for _, b_ in nyc.iterrows():
        for q in v:
            w = q.intersection(b_.geometry)
            if w.area > 4e5: out.append((b_.BoroName, w))
    return gpd.GeoDataFrame({"boro": [o[0] for o in out]}, geometry=[o[1] for o in out], crs=32618)
dist = districts(); print(len(dist))
# invented city, 6 by 4 km
rng = np.random.default_rng(21); nx_, ny_ = 43, 29; gx, gy = np.meshgrid(np.linspace(-.3, 6.3, nx_), np.linspace(-.3, 4.3, ny_)); warp = lambda x, y: (x + .16 * np.sin(1.1 * y + .4 * x) + .05 * np.sin(2.7 * x), y + .17 * np.sin(.9 * x + .6) + .06 * np.cos(2.2 * y)); X, Y = warp(gx, gy); X += rng.normal(0, .012, X.shape); Y += rng.normal(0, .012, X.shape)
t = np.linspace(-1, 8, 200); rv = LineString(np.c_[t, 2.55 - .33 * t + .42 * np.sin(1.05 * t + .3)]); river = rv.buffer(.17); bay = Polygon([(-1, -1), (2.3, -1), (1.75, .15), (1.1, .55), (.45, .62), (-.2, 1.15), (-1, 1.2)]).buffer(.18).buffer(-.05); water = unary_union([river, bay]); ext = box(0, 0, 6, 4)
parks = [Polygon([warp(*p) for p in q]) for q in ([(3.0, 2.4), (4.05, 2.4), (4.05, 3.15), (3.0, 3.15)], [(4.9, .55), (5.5, .55), (5.5, 1.0), (4.9, 1.0)], [(1.0, 3.2), (1.45, 3.2), (1.45, 3.65), (1.0, 3.65)])]; parks = [p.difference(water.buffer(.03)) for p in parks]; parkU = unary_union(parks)
def cls(i, vert): s = 7; return 3 if i % s == 3 else 2 if i % s in (0, ) or i % 4 == 1 and vert else 1
G0 = nx.Graph(); E = []
for j in range(ny_):
    for i in range(nx_):
        for di, dj, k in ((1, 0, cls(j, False)), (0, 1, cls(i, True))):
            if i + di < nx_ and j + dj < ny_:
                l = LineString([(X[j, i], Y[j, i]), (X[j + dj, i + di], Y[j + dj, i + di])]); m = l.interpolate(.5, True)
                if k == 1 and rng.random() < .13: continue
                if l.intersects(water) and k < 3: continue
                if bay.intersects(l): continue
                if k < 3 and parkU.buffer(-.02).intersects(m): continue
                G0.add_edge((j, i), (j + dj, i + di), k=k, L=l.length, g=l)
G0 = G0.subgraph(max(nx.connected_components(G0), key=len)).copy(); pos = {n: (X[n], Y[n]) for n in G0}; ED = list(G0.edges(data=True)); hw = LineString([(-.2, 3.3), (1.2, 2.95), (2.4, 3.35), (3.6, 3.65), (4.8, 3.2), (6.2, 3.4)]); hw = LineString(np.array([hw.interpolate(s, True).coords[0] for s in np.linspace(0, 1, 60)])); hc = np.array(hw.coords); hc = np.c_[hc[:, 0], gaussian_filter(hc[:, 1], 4)]
print(len(G0), len(ED))
blocks = [b for b in polygonize(unary_union([d["g"] for *_, d in ED] + [ext.boundary])) if b.area < .12]; blocks = [b.difference(unary_union([water.buffer(.02), parkU.buffer(.015), LineString(hc).buffer(.045)])) for b in blocks]; blocks = [b for b in blocks if b.area > .004 and b.geom_type == "Polygon"]
cc = np.array([3.3, 1.55]); bl = []; bh = []; bk = []
for n_, b in enumerate(blocks):
    c = np.array(b.centroid.coords[0]); d = np.hypot(*(c - cc)); q = b.buffer(-.018); 
    if q.is_empty: continue
    m = q.minimum_rotated_rectangle; co = np.array(m.exterior.coords)[:4]; e1, e2 = co[1] - co[0], co[2] - co[1]; n1, n2 = max(1, int(np.hypot(*e1) / .055)), max(1, int(np.hypot(*e2) / .055))
    for i in range(n1):
        for j in range(n2):
            if 0 < i < n1 - 1 and 0 < j < n2 - 1 and rng.random() < .7 or rng.random() < .08 + .05 * d: continue
            o = co[0] + e1 * i / n1 + e2 * j / n2; s1, s2 = e1 / n1 * rng.uniform(.7, .97), e2 / n2 * rng.uniform(.62, .95); p = Polygon([o, o + s1, o + s1 + s2, o + s2]).intersection(q)
            if p.area > 4e-4 and p.geom_type == "Polygon": bl.append(p); bh.append(max(6, 95 * np.exp(-(d / .75) ** 2) * rng.uniform(.4, 1.3) + rng.uniform(6, 16))); bk.append(n_)
print(len(blocks), len(bl)); xyP = lambda p: [np.array(q.exterior.coords) for q in (p.geoms if hasattr(p, "geoms") else [p]) if not q.is_empty and hasattr(q, "exterior")]
def poly(a, gs, **k):
    from matplotlib.path import Path as MP
    pt = [];
    for g in gs if isinstance(gs, (list, tuple)) else [gs]:
        for q in (g.geoms if hasattr(g, "geoms") else [g]):
            if q.geom_type != "Polygon" or q.is_empty: continue
            for ring in [q.exterior, *q.interiors]: pt.append(MP(np.array(ring.coords), closed=True))
    a.add_patch(PathPatch(MP.make_compound_path(*pt), **k))
def city(a, land="#F7F6F2", wat="#CFE3EE", park="#DCEBD3", st_="#FFFFFF", cas=None, w=(.7, 1.3, 2.3), bld=None, hwc=None, only=(1, 2, 3), hww=3, z=1):
    a.set_xlim(0, 6); a.set_ylim(0, 4); a.set_aspect("equal"); a.add_patch(Rectangle((-1, -1), 8, 6, color=land, zorder=0))
    if park: poly(a, parks, fc=park, ec="none", zorder=z)
    if wat: poly(a, water, fc=wat, ec="none", zorder=z + .1)
    if bld: a.add_collection(PolyCollection([np.array(p.exterior.coords) for p in bl], fc=bld, ec="none", zorder=z + .3))
    for k in only:
        s = [np.array(d["g"].coords) for *_, d in ED if d["k"] == k]
        if cas: a.add_collection(LineCollection(s, colors=cas, lw=w[k - 1] + 1, zorder=z + .2, capstyle="round"))
        a.add_collection(LineCollection(s, colors=st_ if isinstance(st_, str) else st_[k - 1], lw=w[k - 1], zorder=z + .4 + k / 10, capstyle="round"))
    if hwc: 
        if cas: a.plot(*hc.T, color=cas, lw=hww + 1.2, zorder=z + .75)
        a.plot(*hc.T, color=hwc, lw=hww, zorder=z + .8)
def bar(a, x, y, w, t, c="k", lw=2.5, dy=None, fs=9, **k): a.plot([x, x + w], [y, y], color=c, lw=lw, solid_capstyle="butt", zorder=20); a.annotate(t, (x + w / 2, y), xytext=(0, 3.5), textcoords="offset points", ha="center", va="bottom", fontsize=fs, color=c, zorder=20, **k)
def north(a, x=.955, y=.86, c="k", fs=9, h=.1): a.annotate("N", (x, y + h), xytext=(x, y), xycoords="axes fraction", textcoords="axes fraction", ha="center", va="center", fontsize=fs, color=c, arrowprops=dict(arrowstyle="-|>", color=c, lw=1.2), zorder=20)
def swatches(a, x, y, cols, labs, title=None, dy=.062, w=.035, fs=9, ec="#777", t=None, hatch=None):
    t = t or a.transAxes
    if title: a.text(x, y + dy * .55, title, transform=t, fontsize=fs, va="bottom", fontweight="bold")
    for i, (c, l) in enumerate(zip(cols, labs)): a.add_patch(Rectangle((x, y - dy * (i + 1) + dy * .15), w, dy * .72, transform=t, fc=c, ec=ec, lw=.4, hatch=hatch[i] if hatch else None, clip_on=False, zorder=20)); a.text(x + w * 1.35, y - dy * (i + .49), l, transform=t, va="center", fontsize=fs, zorder=20)
base(); f, a = canvas(); city(a, cas="#D9D6CC", hwc="#F2B860", bld="#E6E1D6"); save(f, "_city"); print(issues)
base()
seq = ["#FFF3D6", "#FBD08C", "#F39C5C", "#D6573F", "#8C1C3A"]; blu = ["#EAF2F8", "#BCD6E8", "#7FB2D5", "#3F7FB5", "#1B4B82"]; div = ["#9C5A12", "#D79A4A", "#F0D6AC", "#F3F3F1", "#B4DAD4", "#5BADA2", "#0F6B62"]
def ch(a, g, v, br, cols, ec="w", lw=.3, **k): c = np.array(cols)[np.digitize(v, br)]; g.plot(ax=a, color=c, ec=ec, lw=lw, **k); a.set_aspect("equal"); a.axis("off")
# 1 US counties
v = np.clip(38 + 17 * field(cen(ctyA), 3, 22, .16) - 9 * (cen(ctyA)[:, 1] - 300) / 300 * 1.6, 2, 99); f, a = canvas(0, .1, 1, .88); br = [15, 30, 45, 60]; ch(a, ctyA, v, br, seq, lw=.08); stA.boundary.plot(ax=a, color="#5C4A48", lw=.45); a.set_xlim(-60, 960); a.margins(0)
b = add(f, .2, .015, .6, .1); b.set_xlim(0, 5); b.set_ylim(0, 1)
for i, c in enumerate(seq): b.add_patch(Rectangle((i, .42), 1, .34, fc=c)); 
for i, q in enumerate(br): b.text(i + 1, .33, q, ha="center", va="top", fontsize=9)
b.text(-.08, .59, "Hot days per year", ha="right", va="center", fontsize=9); save(f, "m-choro")
# 2 diverging states
z = np.round(9 * field(cen(stA), 8, 9, .25)); f, a = canvas(0, .1, 1, .88); ch(a, stA, z, [-11.5, -6.5, -1.5, 1.5, 6.5, 11.5], div, ec="#777", lw=.35); a.set_xlim(-60, 960); big = stA.area > 9000
for (x, y), q, k in zip(np.array([(p.x, p.y) for p in stA.representative_point()]), z, big):
    if k: a.text(x, y, f"{q:+.0f}".replace("-", "−") if q else "0", ha="center", va="center", fontsize=8, color="w" if abs(q) > 11.5 else "k")
b = add(f, .2, .015, .6, .1); b.set_xlim(0, 7); b.set_ylim(0, 1)
for i, c in enumerate(div): b.add_patch(Rectangle((i, .42), 1, .34, fc=c, ec="#777", lw=.3))
for i, q in enumerate(["−12", "−7", "−2", "+2", "+7", "+12"]): b.text(i + 1, .33, q, ha="center", va="top", fontsize=9)
b.text(-.1, .59, "Change in tree cover, %", ha="right", va="center", fontsize=8.5); save(f, "m-diverge")
# 3 class breaks, California
ca = cty[cty.id.str.startswith("06")].to_crs(3310); r = np.random.default_rng(5); v = np.exp(.75 * field(cen(ca), 12, 9, .3) + r.normal(0, .25, len(ca))) * 12
def jenks(x, k):
    x = np.sort(x); n = len(x); c1, c2 = np.r_[0, np.cumsum(x)], np.r_[0, np.cumsum(x**2)]; sse = lambda i, j: c2[j] - c2[i] - (c1[j] - c1[i]) ** 2 / (j - i); D = np.full((k + 1, n + 1), np.inf); D[0, 0] = 0; T = np.zeros((k + 1, n + 1), int)
    for m in range(1, k + 1):
        for j in range(m, n + 1): q = [D[m - 1, i] + sse(i, j) for i in range(m - 1, j)]; T[m, j] = np.argmin(q) + m - 1; D[m, j] = min(q)
    o = []; j = n
    for m in range(k, 1, -1): j = T[m, j]; o.append((x[j - 1] + x[j]) / 2)
    return o[::-1]
sd = [v.mean() + q * v.std() for q in (-1, 0, 1, 2)]; BR = {"Equal steps": np.linspace(v.min(), v.max(), 6)[1:-1], "Quantiles": np.quantile(v, [.2, .4, .6, .8]), "Natural breaks": jenks(v, 5), "Std. deviation": sd}
f = plt.figure(figsize=(W, H))
for i, (n_, q) in enumerate(BR.items()):
    a = add(f, .005 + .249 * i, .3, .243, .6); ch(a, ca, v, q, blu, ec="#667", lw=.25); f.text(.127 + .249 * i, .92, n_, ha="center", fontsize=9.5, fontweight="bold"); h = f.add_axes([.03 + .249 * i, .13, .195, .14]); cnt, e = np.histogram(v, 24); m = (e[1:] + e[:-1]) / 2; h.bar(m, cnt, np.diff(e), color=np.array(blu)[np.digitize(m, q)], ec="#667", lw=.25); [h.axvline(x, color=R, lw=.8) for x in q]; h.set_yticks([]); h.set_xticks([0, 30, 60]); h.set_xlim(0, v.max() * 1.03); [s.set_visible(k == "bottom") for k, s in h.spines.items()]; h.tick_params(labelsize=8.5, length=2)
f.text(.5, .015, "Same data, four sets of class breaks (red lines)", ha="center", fontsize=9); save(f, "m-classes")
# 4 types on NYC districts
c = cen(dist); F = np.array([field(c, s, 12, .16) for s in (31, 32, 33, 34, 35)]); F[0] += 1.6 * np.exp(-np.hypot(*(c - c[dist.boro.eq("Manhattan")].mean(0)).T) / 5000); k = F.argmax(0); tc = ["#C1483C", "#E0A33A", "#4C8C6B", "#4A78B5", "#A58BC0"]; f, a = canvas(.33, .01, .67, .98); dist.plot(ax=a, color=np.array(tc)[k], ec="w", lw=.35); nyc.boundary.plot(ax=a, color="#444", lw=.5); a.set_aspect("equal"); f.text(.03, .9, "Neighborhood type", fontsize=10.5, fontweight="bold")
b = add(f, .03, .3, .36, .56); b.set_xlim(0, 1); b.set_ylim(0, 5)
for i, (l, m) in enumerate([("Dense core", "towers, offices"), ("Mixed rows", "shops below homes"), ("Green edge", "parks, houses"), ("Waterfront", "industry, piers"), ("Suburban", "single homes")]): b.add_patch(Rectangle((0, 4.15 - i), .13, .62, fc=tc[i])); b.text(.19, 4.6 - i, f"{l} ({(k == i).sum()})", fontsize=9.5, va="center", fontweight="bold"); b.text(.19, 4.24 - i, m, fontsize=8.5, va="center", color="#555")
x0, y0, x1, y1 = nyc.total_bounds; bar(a, x1 - 12500, y0 + 1500, 10000, "10 km"); save(f, "m-types")
# 5 uncertainty, New York State
ny = cty[cty.id.str.startswith("36")].to_crs(32618); v = 11 + 3 * field(cen(ny), 15, 9, .25); cv = 14 + 9 * field(cen(ny), 19, 8, .2); f, a = canvas(.005, .02, .8, .96); ch(a, ny, v, [8, 10, 12, 14], blu, ec="#fff", lw=.5); un = cv > 22; ny[un].plot(ax=a, fc="none", ec="#333", hatch="//////", lw=.3); ny.boundary.plot(ax=a, color="#667", lw=.3); a.set_aspect("equal"); a.axis("off")
b = add(f, .73, .28, .27, .68); b.set_xlim(0, 1); b.set_ylim(0, 1); swatches(b, 0, .86, blu[::-1], ["14 or more", "12 to 14", "10 to 12", "8 to 10", "under 8"], "Rate per 1,000", dy=.1, w=.14); swatches(b, 0, .2, ["w"], [f"Uncertain ({un.sum()})"], None, dy=.1, w=.14, hatch=["//////"]); b.text(0, .04, "CV above 22%", fontsize=8.5, color="#555"); save(f, "m-uncertain")
# 6 world, Equal Earth
w = wd[wd.name != "Antarctica"].copy(); w["geometry"] = w.geometry.intersection(box(-179.99, -60, 179.99, 85)); eq = "+proj=eqearth"; v = 50 + 20 * field(cen(w), 6, 16, .2); nod = np.random.default_rng(2).random(len(w)) < .06; f, a = canvas(.005, .1, .99, .89); o = gpd.GeoSeries([Polygon([*[(-180, y) for y in np.linspace(-60, 85, 40)], *[(x, 85) for x in np.linspace(-180, 180, 60)], *[(180, y) for y in np.linspace(85, -60, 40)], *[(x, -60) for x in np.linspace(180, -180, 60)]])], crs=4326).to_crs(eq); o.plot(ax=a, color="#EEF3F7", ec="none")
g_ = gpd.GeoSeries([LineString([(x, y) for y in np.linspace(-60, 85, 40)]) for x in range(-150, 180, 30)] + [LineString([(x, y) for x in np.linspace(-180, 180, 80)]) for y in range(-30, 85, 30)], crs=4326).to_crs(eq); g_.plot(ax=a, color="w", lw=.7); wq = w.to_crs(eq); ch(a, wq, v, [30, 45, 60, 75], ["#F1F0DC", "#C6DDAF", "#80BC8C", "#3C8C7A", "#1C5560"], ec="w", lw=.25); wq[nod].plot(ax=a, color="#C9CCD1", ec="w", lw=.25)
b = add(f, .03, .0, .95, .11); b.set_xlim(0, 12); b.set_ylim(0, 1)
b.text(0, .5, "Index score", va="center", fontsize=9)
for i, (c, l) in enumerate(zip(["#F1F0DC", "#C6DDAF", "#80BC8C", "#3C8C7A", "#1C5560", "#C9CCD1"], ["<30", "30–44", "45–59", "60–74", "75+", "No data"])): b.add_patch(Rectangle((2 + 1.62 * i, .28), .42, .44, fc=c, ec="#888", lw=.3)); b.text(2.52 + 1.62 * i, .5, l, va="center", fontsize=9)
save(f, "m-world")
# 7 tile grid
T = "AK0,0 ME0,10 VT1,9 NH1,10 WA2,0 ID2,1 MT2,2 ND2,3 MN2,4 IL2,5 WI2,6 MI2,7 NY2,8 RI2,9 MA2,10 OR3,0 NV3,1 WY3,2 SD3,3 IA3,4 IN3,5 OH3,6 PA3,7 NJ3,8 CT3,9 CA4,0 UT4,1 CO4,2 NE4,3 MO4,4 KY4,5 WV4,6 VA4,7 MD4,8 DE4,9 AZ5,1 NM5,2 KS5,3 AR5,4 TN5,5 NC5,6 SC5,7 DC5,8 OK6,3 LA6,4 MS6,5 AL6,6 GA6,7 HI7,0 TX7,3 FL7,8".split(); f, a = canvas(.02, .1, .96, .88); P = [(q[:2], *map(int, q[2:].split(","))) for q in T]; v = 50 + 16 * field([(c, -r) for _, r, c in P], 4, 9, .3); K = np.digitize(v, [30, 45, 60, 75])
for (s, r_, c_), k in zip(P, K): a.add_patch(Rectangle((c_ + .04, -r_ + .04), .92, .92, fc=blu[k])); a.text(c_ + .5, -r_ + .5, s, ha="center", va="center", fontsize=9, color="w" if k > 2 else "#223")
a.set_xlim(-1.7, 12.7); a.set_ylim(-7, 1); a.set_aspect("equal"); b = add(f, .2, .015, .6, .1); b.set_xlim(0, 5); b.set_ylim(0, 1)
for i, c in enumerate(blu): b.add_patch(Rectangle((i, .42), 1, .34, fc=c)); b.text(i + 1, .33, [30, 45, 60, 75, ""][i], ha="center", va="top", fontsize=9)
b.text(-.1, .59, "Share, %", ha="right", va="center", fontsize=9); save(f, "m-tilegrid")
# 8 dasymetric
f = plt.figure(figsize=(W, H)); land = unary_union(nyc.geometry); x0, y0, x1, y1 = land.bounds; s = 900; cells = [box(x, y, x + s, y + s) for x in np.arange(x0, x1, s) for y in np.arange(y0, y1, s)]; cg = gpd.GeoDataFrame(geometry=cells, crs=32618); cg = cg[cg.centroid.within(land)].reset_index(drop=True); c = cen(cg); d_ = np.exp(1.0 * field(c, 7, 26, .1)); d_[field(c, 9, 26, .09) > .75] = 0; j = gpd.sjoin(gpd.GeoDataFrame(geometry=cg.centroid, crs=32618), nyc[["BoroName", "geometry"]]); mlt = {"Manhattan": 3.4, "Bronx": 1.7, "Brooklyn": 1.7, "Queens": 1, "Staten Island": .5}; d_ = d_ * j.BoroName.map(mlt).reindex(range(len(cg))).fillna(1).values * 6; bm = nyc.BoroName.map(lambda n_: d_[(j.BoroName.reindex(range(len(cg))) == n_).values].mean()).values; brk = [4, 10, 18, 30]
for i, (g, v, t_) in enumerate([(nyc, bm, "Average by borough"), (cg, d_, "Same totals, lived-in cells only")]):
    a = add(f, .01 + .495 * i, .12, .485, .78); nyc.plot(ax=a, color="#ECEDEF", ec="none"); m = v > 0; ch(a, g[m], v[m], brk, seq, ec="none", lw=0); nyc.boundary.plot(ax=a, color="#666", lw=.45); a.set_title(t_, fontsize=10, loc="center")
swc = ["#ECEDEF"] + seq; b = add(f, .03, .0, .95, .11); b.set_xlim(0, 12); b.set_ylim(0, 1); b.text(0, .5, "1,000 per km²", va="center", fontsize=9)
for i, (c_, l) in enumerate(zip(swc, ["none", "<4", "4–10", "10–18", "18–30", ">30"])): b.add_patch(Rectangle((2.5 + 1.6 * i, .28), .42, .44, fc=c_, ec="#888", lw=.3)); b.text(3.02 + 1.6 * i, .5, l, va="center", fontsize=9)
save(f, "m-dasymetric")
# 9 prism map
f, a = canvas(0, 0, 1, 1); g = dist.copy(); g["geometry"] = g.simplify(150); v = np.clip(3.2 * np.exp(.62 * F[0]), .8, None); c = cen(g); th = np.radians(-28); Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); pr = lambda q: (np.asarray(q) @ Rm.T) * [1, .52]; hs = 620; cm_ = LinearSegmentedColormap.from_list("p", seq); nm = Normalize(0, v.max()); order = np.argsort(-(c @ Rm.T)[:, 1])
for i in order:
    col = np.array(cm_(nm(v[i]))[:3]); hz = v[i] * hs
    for q in xyP(g.geometry.iloc[i]):
        p = pr(q); seg = [np.array([p[k_], p[k_ + 1], p[k_ + 1] + [0, hz], p[k_] + [0, hz]]) for k_ in range(len(p) - 1)]; seg.sort(key=lambda s_: -s_[:2, 1].mean()); a.add_collection(PolyCollection(seg, fc=[col * (.62 + .2 * (s_[1, 0] > s_[0, 0])) for s_ in seg], ec="face", lw=.3)); a.add_collection(PolyCollection([p + [0, hz]], fc=[col], ec="w", lw=.4))
a.autoscale(); a.set_aspect("equal"); xl, yl = a.get_xlim(), a.get_ylim(); a.set_xlim(xl[0] - 1000, xl[1] + 1000); a.set_ylim(yl[0] - 1200, yl[1] + 800); b = f.add_axes([.05, .86, .3, .035]); cb = f.colorbar(plt.cm.ScalarMappable(nm, cm_), cax=b, orientation="horizontal", ticks=[0, 10, 20, 30, 40]); cb.outline.set_visible(False); f.text(.05, .92, "Jobs per hectare (height, color)", fontsize=9); save(f, "m-prism")
# 10 small multiples by group
f = plt.figure(figsize=(W, H)); bs = field(cen(dist), 41, 16, .15)
for i, t_ in enumerate(["Children", "Adults", "Older adults", "Morning", "Midday", "Evening"]):
    v = 50 + 14 * (.75 * bs + .75 * field(cen(dist), 50 + i, 12, .2)) + [-8, 2, 9, -10, 12, 1][i]; a = add(f, .01 + .33 * (i % 3), .55 - .42 * (i // 3), .32, .37); ch(a, dist, v, [30, 42, 54, 66], blu, ec="none", lw=0); nyc.boundary.plot(ax=a, color="#667", lw=.3); f.text(.025 + .33 * (i % 3), .9 - .42 * (i // 3), t_, fontsize=9.5, fontweight="bold", va="center")
b = add(f, .2, .01, .6, .1); b.set_xlim(0, 5); b.set_ylim(0, 1)
for i, c_ in enumerate(blu): b.add_patch(Rectangle((i, .42), 1, .34, fc=c_)); b.text(i + 1, .33, [30, 42, 54, 66, ""][i], ha="center", va="top", fontsize=9)
b.text(-.1, .59, "Visits per 100", ha="right", va="center", fontsize=9); save(f, "m-multiples")
# 11 highlight
f, a = canvas(.0, .02, .74, .96); hi = ["Humboldt", "San Francisco", "Fresno", "Los Angeles", "Imperial"]; m = ca.name.isin(hi); ca.plot(ax=a, color="#E3E5E8", ec="w", lw=.5); ca[m].plot(ax=a, color=[R, O, G, B, Pu], ec="w", lw=.5); a.set_aspect("equal"); a.set_anchor("W"); x0, y0, x1, y1 = ca.total_bounds; a.set_xlim(x0 - 2e4, x1 + 2e4)
nt = {"Humboldt": "cool coast, few sites", "San Francisco": "dense, mild summers", "Fresno": "inland heat, farms", "Los Angeles": "largest sample", "Imperial": "hottest, lowest canopy"}; ys = [.86, .69, .5, .31, .13]
f.canvas.draw()
for n_, y, c_ in zip(hi, ys, [R, O, G, B, Pu]):
    p = ca[ca.name == n_].geometry.iloc[0].representative_point(); f.text(.58, y, n_, fontsize=10.5, fontweight="bold", color=c_, va="center"); f.text(.58, y - .058, nt[n_], fontsize=9, color="#444", va="center"); a.annotate("", (p.x, p.y), xycoords="data", xytext=(.57, y), textcoords="figure fraction", arrowprops=dict(arrowstyle="-", color=c_, lw=1, shrinkA=0, shrinkB=0), annotation_clip=False); a.scatter(p.x, p.y, s=16, color="w", ec=c_, lw=1.2, zorder=9)
save(f, "m-highlight"); print(issues)
A1 = "choro diverge classes types uncertain world tilegrid dasymetric prism multiples highlight".split()
base()
def field(xy, seed, n=14, ls=.22):
    r = np.random.default_rng(seed); xy = np.nan_to_num(np.asarray(xy, float), nan=np.nanmean(np.asarray(xy, float))); q = (xy - xy.min(0)) / np.ptp(xy, 0).max(); c = r.uniform(-.1, 1.1, (n, 2)) * np.r_[1, q[:, 1].max()]; w = r.normal(size=n); z = (np.exp(-((q[:, None] - c) ** 2).sum(2) / (2 * ls**2)) * w).sum(1); return (z - z.mean()) / z.std()
def cbar(f, cols, labs, title, x=.36, w=.6, y=.015, n=None):
    b = add(f, x, y, w, .1); b.set_xlim(0, len(cols)); b.set_ylim(0, 1)
    for i, c in enumerate(cols): b.add_patch(Rectangle((i, .42), 1, .34, fc=c, ec="#777", lw=.3))
    for i, q in enumerate(labs): b.text(i + 1, .33, q, ha="center", va="top", fontsize=9)
    b.text(-.12, .59, title, ha="right", va="center", fontsize=9)
cA = cen(ctyA); v = np.clip(38 + 13 * field(cA, 3, 30, .1) - 14 * np.nan_to_num((cA[:, 1] - 300) / 300) * 1.6, 2, 99); f, a = canvas(0, .1, 1, .89); ch(a, ctyA, v, [15, 30, 45, 60], seq, lw=.06); stA.boundary.plot(ax=a, color="#5C4A48", lw=.4); a.set_xlim(-60, 960); a.margins(0); cbar(f, seq, [15, 30, 45, 60], "Hot days per year"); save(f, "m-choro"); print(np.bincount(np.digitize(v, [15, 30, 45, 60])))
z = np.round(7 * field(cen(stA), 23, 26, .11)); f, a = canvas(0, .1, 1, .89); ch(a, stA, z, [-11.5, -6.5, -1.5, 1.5, 6.5, 11.5], div, ec="#777", lw=.35); a.set_xlim(-60, 960)
for p, q, k in zip(stA.representative_point(), z, stA.area > 9000):
    if k: a.text(p.x, p.y, f"{q:+.0f}".replace("-", "−") if q else "0", ha="center", va="center", fontsize=8, color="w" if abs(q) > 11.5 else "k")
cbar(f, div, ["−12", "−7", "−2", "+2", "+7", "+12"], "Change in tree cover, %", x=.4, w=.57); save(f, "m-diverge")
v = np.exp(.75 * field(cen(ca), 12, 9, .3) + np.random.default_rng(5).normal(0, .25, len(ca))) * 12; sd = [v.mean() + q * v.std() for q in (-1, 0, 1, 2)]; BR = {"Equal steps": np.linspace(v.min(), v.max(), 6)[1:-1], "Quantiles": np.quantile(v, [.2, .4, .6, .8]), "Natural breaks": jenks(v, 5), "Std. deviation": sd}; f = plt.figure(figsize=(W, H))
for i, (n_, q) in enumerate(BR.items()):
    a = add(f, .002 + .25 * i, .33, .248, .55); ch(a, ca, v, q, blu, ec="#667", lw=.25); a.margins(.01); a.set_anchor("N"); f.text(.125 + .25 * i, .93, n_, ha="center", va="center", fontsize=9.5, fontweight="bold"); h = f.add_axes([.03 + .25 * i, .16, .19, .17]); cnt, e = np.histogram(v, 24); m = (e[1:] + e[:-1]) / 2; h.bar(m, cnt, np.diff(e), color=np.array(blu)[np.digitize(m, q)], ec="#667", lw=.25); [h.axvline(x, color=R, lw=.9) for x in q]; h.set_yticks([]); h.set_xticks([0, 30, 60]); h.set_xlim(0, v.max() * 1.03); [s.set_visible(k == "bottom") for k, s in h.spines.items()]; h.tick_params(labelsize=8.5, length=2)
f.text(.5, .02, "Same data in every map. Red lines mark the class breaks.", ha="center", fontsize=9); save(f, "m-classes")
# world: cut at the date line
def cut(g):
    out = []
    for q in (g.geoms if hasattr(g, "geoms") else [g]):
        if q.geom_type != "Polygon": continue
        def un(c): c = np.array(c)[:, :2]; c[:, 0] = np.degrees(np.unwrap(np.radians(c[:, 0]))); return c
        p = shapely.make_valid(Polygon(un(q.exterior.coords), [un(h_.coords) for h_ in q.interiors]))
        out += [affinity.translate(p.intersection(box(-180 + s_, -60, 180 + s_, 85)), -s_) for s_ in (-360, 0, 360)]
    return unary_union([o_ for o_ in out if not o_.is_empty and o_.area > 0])
raw = gpd.read_file(f"{GEO}/world-atlas-2.0.2/package/countries-110m.json", layer="countries"); w = raw[raw.name != "Antarctica"].copy().set_crs(4326, allow_override=True); w["geometry"] = [cut(g) for g in w.geometry]; w = w[~w.is_empty]; wq = w.to_crs(eq); v = 50 + 20 * field(cen(wq), 6, 24, .13); nod = np.random.default_rng(2).random(len(w)) < .06; grn = ["#F1F0DC", "#C6DDAF", "#80BC8C", "#3C8C7A", "#1C5560"]; f, a = canvas(.005, .1, .99, .9); o.plot(ax=a, color="#E9F0F5", ec="none"); g_.plot(ax=a, color="w", lw=.7); ch(a, wq, v, [30, 45, 60, 75], grn, ec="w", lw=.25); wq[nod].plot(ax=a, color="#C9CCD1", ec="w", lw=.25); a.margins(0)
def keys(f, cols, labs, title, x0, dx, wd=12): 
    b = add(f, .03, .0, .95, .11); b.set_xlim(0, wd); b.set_ylim(0, 1); b.text(0, .5, title, va="center", fontsize=9)
    for i, (c, l) in enumerate(zip(cols, labs)): b.add_patch(Rectangle((x0 + dx * i, .28), .42, .44, fc=c, ec="#888", lw=.3)); b.text(x0 + .52 + dx * i, .5, l, va="center", fontsize=9)
keys(f, grn + ["#C9CCD1"], ["<30", "30–44", "45–59", "60–74", "75+", "No data"], "Index score", 2, 1.62); save(f, "m-world")
f = plt.figure(figsize=(W, H)); 
for i, (g, v, t_) in enumerate([(nyc, bm, "Average by borough"), (cg, d_, "Same totals, lived-in cells")]):
    a = add(f, .01 + .495 * i, .11, .485, .8); nyc.plot(ax=a, color="#ECEDEF", ec="none"); m = v > 0; ch(a, g[m], v[m], brk, seq, ec="none", lw=0); nyc.boundary.plot(ax=a, color="#666", lw=.45); a.set_xlim(x0N := nyc.total_bounds[0], nyc.total_bounds[2]); a.set_ylim(nyc.total_bounds[1], nyc.total_bounds[3]); f.text(.03 + .495 * i, .93, t_, fontsize=10, fontweight="bold", va="center")
keys(f, swc, ["none", "<4", "4–10", "10–18", "18–30", ">30"], "1,000 per km²", 2.5, 1.6); save(f, "m-dasymetric")
f, a = canvas(0, 0, 1, 1); g = dist.copy(); g["geometry"] = [max(q.geoms, key=lambda s_: s_.area) if hasattr(q, "geoms") else q for q in g.simplify(150)]; g = g[g.area > 8e5]; c = cen(g); hub = [(583800, 4507000, 34, 2600), (586600, 4512400, 40, 2700), (587300, 4505500, 16, 2200), (590200, 4510500, 13, 2500), (592500, 4520500, 9, 2500), (603500, 4507000, 11, 2600), (575000, 4496000, 5, 3000)]; v = 2.5 + np.random.default_rng(3).uniform(0, 1.6, len(g)) + sum(h_ * np.exp(-((c[:, 0] - x) ** 2 + (c[:, 1] - y) ** 2) / (2 * s_**2)) for x, y, h_, s_ in hub); hs = 330; nm = Normalize(0, v.max()); order = np.argsort(-(c @ Rm.T)[:, 1])
for i in order:
    col = np.array(cm_(nm(v[i]))[:3]); hz = v[i] * hs; p = pr(np.array(g.geometry.iloc[i].exterior.coords)); seg = [np.array([p[k_], p[k_ + 1], p[k_ + 1] + [0, hz], p[k_] + [0, hz]]) for k_ in range(len(p) - 1)]; seg.sort(key=lambda s_: -s_[:2, 1].mean()); a.add_collection(PolyCollection(seg, fc=[col * (.62 + .2 * (s_[1, 0] > s_[0, 0])) for s_ in seg], ec="face", lw=.3)); a.add_collection(PolyCollection([p + [0, hz]], fc=[col], ec="w", lw=.4))
a.autoscale(); a.set_aspect("equal"); xl, yl = a.get_xlim(), a.get_ylim(); a.set_xlim(xl[0] - 800, xl[1] + 800); a.set_ylim(yl[0] - 1200, yl[1] + 800); b = f.add_axes([.05, .84, .32, .035]); cb = f.colorbar(plt.cm.ScalarMappable(nm, cm_), cax=b, orientation="horizontal", ticks=[0, 10, 20, 30, 40]); cb.outline.set_visible(False); f.text(.05, .9, "Jobs per hectare (height, color)", fontsize=9); save(f, "m-prism")
f = plt.figure(figsize=(W, H))
for i, t_ in enumerate(["Children", "Adults", "Older adults", "Morning", "Midday", "Evening"]):
    v = 50 + 14 * (.75 * bs + .75 * field(cen(dist), 50 + i, 12, .2)) + [-8, 2, 9, -10, 12, 1][i]; a = add(f, .05 + .325 * (i % 3), .55 - .43 * (i // 3), .29, .41); ch(a, dist, v, [30, 42, 54, 66], blu, ec="none", lw=0); nyc.boundary.plot(ax=a, color="#667", lw=.3); a.margins(0); f.text(.02 + .325 * (i % 3), .93 - .43 * (i // 3), t_, fontsize=9, fontweight="bold", va="center")
cbar(f, blu, [30, 42, 54, 66], "Visits per 100", x=.3); save(f, "m-multiples")
f, a = canvas(.0, .02, .74, .96); HC = dict(zip(hi, [R, O, G, B, Pu])); ca.plot(ax=a, color="#E3E5E8", ec="w", lw=.5); hc_ = ca[ca.name.isin(hi)]; hc_.plot(ax=a, color=[HC[n_] for n_ in hc_.name], ec="w", lw=.5); a.set_aspect("equal"); a.set_anchor("W"); x0, y0, x1, y1 = ca.total_bounds; a.set_xlim(x0 - 2e4, x1 + 2e4); f.canvas.draw()
for n_, y in zip(hi, ys): p = ca[ca.name == n_].geometry.iloc[0].representative_point(); c_ = HC[n_]; f.text(.58, y, n_, fontsize=10.5, fontweight="bold", color=c_, va="center"); f.text(.58, y - .062, nt[n_], fontsize=9, color="#444", va="center"); a.annotate("", (p.x, p.y), xycoords="data", xytext=(.57, y), textcoords="figure fraction", arrowprops=dict(arrowstyle="-", color=c_, lw=1, shrinkA=0, shrinkB=0), annotation_clip=False); a.scatter(p.x, p.y, s=16, color="w", ec=c_, lw=1.2, zorder=9)
save(f, "m-highlight"); v = 50 + 16 * field([(c, -r_) for _, r_, c in P], 11, 22, .13); K = np.digitize(v, [30, 45, 60, 75]); f, a = canvas(.02, .1, .96, .89)
for (s, r_, c_), k in zip(P, K): a.add_patch(Rectangle((c_ + .04, -r_ + .04), .92, .92, fc=blu[k])); a.text(c_ + .5, -r_ + .5, s, ha="center", va="center", fontsize=9, color="w" if k > 2 else "#223")
a.set_xlim(-.7, 11.7); a.set_ylim(-7, 1); a.set_aspect("equal"); cbar(f, blu, [30, 45, 60, 75], "Share, %", x=.2); save(f, "m-tilegrid"); print(issues)
base(); v = np.clip(38 + 13 * field(cA, 3, 30, .1) - 14 * np.nan_to_num((cA[:, 1] - 300) / 300) * 1.6, 2, 99); f, a = canvas(0, .1, 1, .89); ch(a, ctyA, v, [15, 30, 45, 60], seq, lw=.06); stA.boundary.plot(ax=a, color="#5C4A48", lw=.4); a.set_xlim(-60, 960); a.margins(0); cbar(f, seq, [15, 30, 45, 60], "Rate per 1,000"); save(f, "m-choro")
nt = {"Humboldt": "northern coast", "San Francisco": "dense bay city", "Fresno": "inland valley farms", "Los Angeles": "largest population", "Imperial": "southern desert"}; f, a = canvas(.0, .02, .74, .96); ca.plot(ax=a, color="#E3E5E8", ec="w", lw=.5); hc_.plot(ax=a, color=[HC[n_] for n_ in hc_.name], ec="w", lw=.5); a.set_aspect("equal"); a.set_anchor("W"); a.set_xlim(x0 - 2e4, x1 + 2e4); f.canvas.draw()
for n_, y in zip(hi, ys): p = ca[ca.name == n_].geometry.iloc[0].representative_point(); c_ = HC[n_]; f.text(.58, y, n_, fontsize=10.5, fontweight="bold", color=c_, va="center"); f.text(.58, y - .062, nt[n_], fontsize=9, color="#444", va="center"); a.annotate("", (p.x, p.y), xycoords="data", xytext=(.57, y), textcoords="figure fraction", arrowprops=dict(arrowstyle="-", color=c_, lw=1, shrinkA=0, shrinkB=0), annotation_clip=False); a.scatter(p.x, p.y, s=16, color="w", ec=c_, lw=1.2, zorder=9)
save(f, "m-highlight")
def panel(f, x, y, w, h, al=.93): b = add(f, x, y, w, h); b.set_xlim(0, 1); b.set_ylim(0, 1); b.add_patch(Rectangle((0, 0), 1, 1, fc="w", ec="#BBB", lw=.6, alpha=al, transform=b.transAxes)); return b
seg = lambda q: np.array(q["g"].coords)

# streets by class
f, a = canvas(); city(a, land="#FBFAF7", st_=["#C9C4B8", "#7D8794", "#D9793B"], w=(.6, 1.4, 2.8), hwc=R, hww=3.6); bar(a, 4.7, .16, 1, "1 km", path_effects=halo()); north(a, .965, .5); b = panel(f, .015, .025, .27, .33)
for i, (l, c, w_) in enumerate([("Motorway", R, 3.6), ("Arterial", O, 2.8), ("Collector", "#7D8794", 1.4), ("Local street", "#B5AF9F", .8)]): y = .85 - .235 * i; b.plot([.06, .28], [y, y], color=c, lw=w_, solid_capstyle="butt"); b.text(.36, y, l, va="center", fontsize=9)
save(f, "m-streets")

# link load via shortest paths, speed colour
UG = G0; nd = list(UG); r = np.random.default_rng(8); wt = {1: 1.9, 2: 1.25, 3: .8}
for u, v_, d in UG.edges(data=True): d["t"] = d["L"] * wt[d["k"]]; d["n"] = 0
prb = np.array([np.exp(-np.hypot(*(np.array(pos[n]) - cc)) / .9) for n in nd]); prb /= prb.sum()
for s in r.choice(len(nd), 45, replace=False):
    ps = nx.single_source_dijkstra_path(UG, nd[s], weight="t")
    for q in r.choice(len(nd), 90, p=prb):
        p = ps[nd[q]]
        for u, v_ in zip(p, p[1:]): UG[u][v_]["n"] += 1
ED = list(UG.edges(data=True)); n_ = np.array([d["n"] for *_, d in ED]); ld = n_ / np.quantile(n_, .99); K_ = np.array([d["k"] for *_, d in ED]); sp = np.clip(1.02 - .55 * ld / (np.array([.35, .7, 1.1])[K_ - 1]) + r.normal(0, .05, len(ED)), .15, 1); tcm = LinearSegmentedColormap.from_list("t", ["#8E1B2E", "#E0563F", "#F3B04F", "#8CC08A", "#2F8F6B"]); od_ = np.argsort(-sp)
f, a = canvas(fc="#F4F5F6"); city(a, land="#F4F5F6", park="#E6EBE4", wat="#DCE4EA", only=()); a.add_collection(LineCollection([seg(ED[i][2]) for i in od_], colors=tcm(sp[od_]), lw=.35 + 4.2 * np.clip(ld[od_], 0, 1.3) ** .7, capstyle="round", zorder=5)); b = panel(f, .015, .025, .33, .3); b.text(.05, .85, "Speed, % of free flow", fontsize=9, va="center"); b.imshow(np.linspace(0, 1, 100)[None], cmap=tcm, extent=[.05, .95, .6, .72], aspect="auto", zorder=5); [b.text(x, .5, t_, ha="center", va="center", fontsize=8.5) for x, t_ in ((.09, "20"), (.5, "60"), (.89, "100"))]; b.set_xlim(0, 1); b.set_ylim(0, 1)
for x, w_, t_ in ((.06, .8, "low"), (.38, 2.4, "mid"), (.68, 5, "high")): b.plot([x, x + .1], [.2, .2], color="#666", lw=w_, solid_capstyle="butt"); b.text(x + .12, .2, t_, fontsize=8.5, va="center")
bar(a, 4.7, .16, 1, "1 km", path_effects=halo()); save(f, "m-traffic")

# transit schematic
f, a = canvas(0, 0, 1, 1); a.set_xlim(0, 12); a.set_ylim(0, 8); a.set_aspect("equal"); a.fill([0, 0, 3.2, 5.2, 9.0, 10.4, 12, 12, 10.0, 8.6, 4.8, 2.8], [2.6, 1.9, 1.9, .6, .6, 2.0, 2.0, 2.7, 2.7, 1.3, 1.3, 2.6], color="#D5E8F2", zorder=0); TL = [("1", R, [(.6, 6.6), (3, 6.6), (4.6, 5), (7.6, 5), (9, 3.6), (9, .5)]), ("2", B, [(3.4, .7), (3.4, 3), (6, 5.6), (6, 7.5)]), ("3", G, [(.6, 4), (8, 4), (10.2, 6.2), (11.2, 6.2)]), ("4", O, [(7.6, .3), (7.6, 6.2), (8.8, 7.4), (11.2, 7.4)])]
def rnd(p, r_=.45):
    from matplotlib.path import Path as MP
    p = np.array(p, float); V, C = [p[0]], [1]
    for i in range(1, len(p) - 1): u, w_ = p[i - 1] - p[i], p[i + 1] - p[i]; V += [p[i] + u / np.hypot(*u) * r_, p[i], p[i] + w_ / np.hypot(*w_) * r_]; C += [2, 3, 3]
    return PathPatch(MP(V + [p[-1]], C + [2]), fc="none", lw=6, capstyle="round")
for n_, c, p in TL: q = rnd(p); q.set_edgecolor(c); a.add_patch(q); a.text(*{'1': (.45, 6.6), '2': (3.4, .45), '3': (.45, 4), '4': (11.55, 7.4)}[n_], n_, color="w", fontweight="bold", fontsize=10, ha="center", va="center", bbox=dict(boxstyle="round,pad=.28", fc=c, ec="none"))
ST = [("Harbor", 9, 1.4, 0, .3, 0), ("Museum", 3, 6.6, 0, .32, .32), ("Hill Park", 1.7, 6.6, 0, 0, -.5), ("West End", 1.9, 4, 0, 0, .42), ("Old Town", 3.4, 1.4, 0, .3, 0), ("Union", 7.6, 5, 0, .32, .34), ("North Gate", 6, 6.8, 0, .3, 0), ("Airport", 11.2, 6.2, 0, 0, -.52), ("Campus", 10.2, 7.4, 0, 0, -.5), ("Mill", 9, 2.9, 0, .3, 0), ("South Pier", 7.6, .75, 0, .32, .0)]
for n_, x, y, _, dx, dy in ST: a.scatter(x, y, s=42, color="w", ec="k", lw=1.5, zorder=9); a.text(x + dx, y + dy, n_, fontsize=9, ha="left" if dx > 0 else "right" if dx < 0 else "center", va="center", zorder=9)
for x, y in [(4.4, 4), (5.4, 5), (7.6, 4), (7.6, 5)]: a.scatter(x, y, s=95, color="w", ec="k", lw=2, zorder=10)
a.text(4.35, 4.6, "Central", fontsize=10, fontweight="bold", ha="right", va="center"); a.text(5.6, .95, "River", color="#5B93B3", fontstyle="italic", fontsize=9, ha="center", va="center"); a.scatter(.45, .75, s=95, color="w", ec="k", lw=2); a.text(.8, .75, "Transfer", fontsize=9, va="center"); save(f, "m-transit")

# air routes
cit = {"Seattle": (-122.3, 47.6), "Los Angeles": (-118.2, 34.1), "Denver": (-104.9, 39.7), "Dallas": (-96.8, 32.8), "Chicago": (-87.6, 41.9), "Atlanta": (-84.4, 33.7), "New York": (-74, 40.7), "Miami": (-80.2, 25.8), "Minneapolis": (-93.3, 45), "Phoenix": (-112, 33.4), "Boston": (-71, 42.4), "Houston": (-95.4, 29.8), "Salt Lake City": (-111.9, 40.8), "Detroit": (-83, 42.3), "Charlotte": (-80.8, 35.2), "San Francisco": (-122.4, 37.8), "New Orleans": (-90.1, 30), "Kansas City": (-94.6, 39.1)}
ct = gpd.GeoSeries([Point(*c) for c in cit.values()], crs=4326).to_crs(A); cx = np.c_[ct.x, ct.y]; nm_ = list(cit); hubs = ["Chicago", "Dallas", "Atlanta", "Denver"]; st48 = st[~st.id.isin(["02", "15", "72", "78", "60", "66", "69"])].to_crs(A); f, a = canvas(0, 0, 1, 1); st48.plot(ax=a, color="#ECEEF1", ec="w", lw=.7); r = np.random.default_rng(6); deg = np.zeros(len(nm_)); arcs = []
def arc(p, q, bend=.16, n=40): p, q = np.array(p), np.array(q); d = q - p; m = (p + q) / 2 + np.array([-d[1], d[0]]) * bend * (1 if d[0] > 0 else -1); t_ = np.linspace(0, 1, n)[:, None]; return (1 - t_) ** 2 * p + 2 * t_ * (1 - t_) * m + t_**2 * q
for i in range(len(nm_)):
    for j in range(i):
        h_ = (nm_[i] in hubs) + (nm_[j] in hubs)
        if h_ or r.random() < .09: w_ = (.5 + 1.1 * h_) * r.uniform(.4, 1.3); arcs.append((w_, arc(cx[i], cx[j]))); deg[[i, j]] += w_
a.add_collection(LineCollection([q for _, q in arcs], lw=[1.1 * w_ for w_, _ in arcs], colors=B, alpha=.38, zorder=4)); a.scatter(*cx.T, s=6 + 9 * deg, color=[R if n_ in hubs else "#33404F" for n_ in nm_], ec="w", lw=.8, zorder=6); a.set_aspect("equal"); a.margins(.01)
for n_, dx, dy, ha in [("Chicago", 0, 11, "center"), ("Dallas", -9, -9, "right"), ("Atlanta", 12, -9, "left"), ("Denver", 0, 12, "center"), ("New York", 6, -8, "left"), ("Seattle", 6, 7, "left"), ("Los Angeles", 0, -13, "center"), ("Miami", 8, 0, "left")]: a.annotate(n_, cx[nm_.index(n_)], xytext=(dx, dy), textcoords="offset points", fontsize=9, ha=ha, va="center", path_effects=halo(2.5), zorder=9, fontweight="bold" if n_ in hubs else "normal")
yl = a.get_ylim(); a.set_ylim(yl[0] - 1.5e5, yl[1]); a.set_xlim(a.get_xlim()[0] - 1e5, a.get_xlim()[1] + 5e5); f.legend(handles=[Line2D([], [], marker="o", ls="", color=R, ms=9, mec="w", label="Hub"), Line2D([], [], marker="o", ls="", color="#33404F", ms=6, mec="w", label="Other airport"), Line2D([], [], color=B, alpha=.5, lw=2.5, label="Daily flights (width)")], loc="lower left", ncols=3, columnspacing=1.2, handletextpad=.5); save(f, "m-air")

# desire lines
c = cen(dist); r = np.random.default_rng(12); att = .6 + 6 * np.exp(-((c - [584500, 4508500]) ** 2).sum(1) / (2 * 3500**2)) + 2.2 * np.exp(-((c - [588500, 4505000]) ** 2).sum(1) / (2 * 2500**2)) + r.uniform(0, .5, len(c)); D = np.hypot(*(c[:, None] - c[None]).transpose(2, 0, 1)); Tm = att[None] * r.gamma(2, .5, D.shape) * np.exp(-D / 9000); np.fill_diagonal(Tm, 0); S = Tm + Tm.T; iu = np.array(np.triu_indices(len(c), 1)).T; vals = S[iu[:, 0], iu[:, 1]]; o_ = np.argsort(vals); keep = o_[-1500:]; sc = vals / vals.max(); f, a = canvas(.24, .0, .76, 1, fc="#12161F"); nyc.plot(ax=a, color="#232A38", ec="#3B455A", lw=.5); cmd = LinearSegmentedColormap.from_list("d", ["#2E6F9E", "#5EC1C7", "#F9E79A"]); a.add_collection(LineCollection([c[iu[k]] for k in keep], colors=[(*cmd(sc[k] ** .8)[:3], .12 + .8 * sc[k] ** 1.1) for k in keep], lw=.25 + 2.6 * sc[keep] ** 1.2, zorder=4)); a.scatter(*c.T, s=1.5, color="#C9D3E3", zorder=5, lw=0); a.set_aspect("equal"); x0, y0, x1, y1 = nyc.total_bounds; a.set_xlim(x0 - 800, x1 + 800); a.set_ylim(y0 - 800, y1 + 800); f.text(.03, .9, "Trips between districts", color="w", fontsize=10.5, fontweight="bold"); f.text(.03, .835, "Top 1,500 pairs, both ways", color="#B9C3D3", fontsize=9); b = add(f, .03, .6, .3, .18); b.set_xlim(0, 1); b.set_ylim(0, 1)
for i, (q, t_) in enumerate([(.95, "most trips"), (.5, "half as many"), (.15, "few")]): b.plot([0, .22], [.85 - .33 * i] * 2, color=cmd(q**.8), lw=.25 + 2.6 * q**1.2 + .3, solid_capstyle="butt"); b.text(.3, .85 - .33 * i, t_, color="w", fontsize=9, va="center")
bar(a, x1 - 11500, y0 + 1200, 10000, "10 km", c="w"); save(f, "m-desire")

# communities
Gm = nx.Graph(); [Gm.add_edge(int(iu[k][0]), int(iu[k][1]), weight=float(vals[k])) for k in o_[-2600:]]; Cm = sorted(nx.community.greedy_modularity_communities(Gm, weight="weight", resolution=1.25), key=len, reverse=True); mb = np.full(len(c), -1)
for i, q in enumerate(Cm): mb[list(q)] = i
pc = ["#4A78B5", "#D9793B", "#3C8D7A", "#B8546C", "#8A6BB5", "#C9A227", "#5E8FA3"]
sc = vals / vals.max(); f, a = canvas(.24, 0, .76, 1); dist.plot(ax=a, color=[pc[q % 7] if q >= 0 else "#DDD" for q in mb], ec="w", lw=.3, alpha=.32); dd = dist.assign(m=mb).dissolve("m"); dd.boundary.plot(ax=a, color=[pc[i % 7] for i in dd.index], lw=1.5); kk = [k for k in o_[-420:] if mb[iu[k][0]] == mb[iu[k][1]]]; a.add_collection(LineCollection([c[iu[k]] for k in kk], colors=[pc[mb[iu[k][0]] % 7] for k in kk], lw=.4 + 1.8 * sc[kk], alpha=.75, zorder=4)); a.scatter(*c.T, s=5 + 38 * (S.sum(1) / S.sum(1).max()), color=[pc[q % 7] for q in mb], ec="w", lw=.4, zorder=5); a.set_aspect("equal"); a.set_xlim(x0 - 800, x1 + 800); a.set_ylim(y0 - 800, y1 + 800); f.text(.03, .9, f"{len(Cm)} travel communities", fontsize=10.5, fontweight="bold"); f.text(.03, .75, "Color: community\nDot size: total trips\nLines: strong links\ninside a community", fontsize=9, va="center", linespacing=1.35); save(f, "m-community"); print("communities", len(Cm), [len(q) for q in Cm], "Q", round(nx.community.modularity(Gm, Cm, weight="weight"), 3))

def taper(a, q, w0, c_, z):  # curved arrow, width in data units
    d = np.gradient(q, axis=0); d /= np.hypot(*d.T)[:, None]; n_ = np.c_[-d[:, 1], d[:, 0]]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; hl = min(w0 * 1.8 + 60000, L[-1] * .4); k = L <= L[-1] - hl; e = q[k]; ne = n_[k]; w1 = w0 / 2 * np.linspace(.55, 1, k.sum())[:, None]; tip = q[-1]; hw_ = w0 * .95 + 35000; a.add_patch(plt.Polygon(np.r_[e + ne * w1, [e[-1] + ne[-1] * hw_], [tip], [e[-1] - ne[-1] * hw_], (e - ne * w1)[::-1]], fc=c_, ec="w", lw=.7, alpha=.9, zorder=z))

arc2 = lambda p, q, b_, n: arc(p, q, b_ if q[0] > p[0] else -b_, n)
import heapq

def flows():
    f, a = canvas(0, 0, 1, 1); st48.plot(ax=a, color="#EEF0F2", ec="w", lw=.7); nm2 = st48.set_index("name"); cS = lambda n_: np.array(nm2.geometry[n_].representative_point().coords[0]); FL = [("California", "Texas", 100), ("California", "Washington", 40), ("New York", "Florida", 90), ("Illinois", "Texas", 38), ("Illinois", "Florida", 40), ("New York", "Illinois", 45), ("Texas", "Colorado", 32), ("Texas", "California", 45)]; oc = {"California": O, "New York": B, "Illinois": G, "Texas": Pu}
    for s, e, w_ in FL: taper(a, arc2(cS(s), cS(e), .2, 80)[6:-7], w_ * 1500, oc[s], 5 + (100 - w_) / 100)
    for s, c_ in oc.items(): a.scatter(*cS(s), s=26, color=c_, ec="w", lw=1, zorder=9)
    for s, dx, dy, ha in [("California", 3, -13, "center"), ("New York", -4, 11, "center"), ("Illinois", -8, 5, "right"), ("Texas", 0, -13, "center")]: a.annotate(s, cS(s), xytext=(dx, dy), textcoords="offset points", fontsize=9, ha=ha, va="center", fontweight="bold", color=oc[s] if s != "Ohio" else "#555", path_effects=halo(2.5), zorder=10)
    a.set_aspect("equal"); a.margins(.01); a.set_xlim(a.get_xlim()[0] - 2e5, a.get_xlim()[1] + 2e5); yl = a.get_ylim(); a.set_ylim(yl[0] - 2.4e5, yl[1]); f.text(.02, .04, "Movers per year. Arrow width: volume. Color: origin.", fontsize=9); save(f, "m-migration")

flows()
# rivers: terrain, priority-flood fill, D8, Strahler
ny2, nx2 = 200, 300; r = np.random.default_rng(31); yy, xx = np.mgrid[:ny2, :nx2]; Z = sum(gaussian_filter(r.normal(size=(ny2, nx2)), s_) * s_ * q for s_, q in ((26, 1.5), (11, .8), (5, .4), (2, .12))); Z = Z / Z.std() * .55 + 2.6 * np.hypot((xx - 300) / 300, (yy - 60) / 260); mask = np.hypot((xx - 155) / 140, (yy - 100) / 92) + .09 * np.sin(np.arctan2(yy - 100, xx - 155) * 5) < .97
Zf = np.full(Z.shape, np.inf); out_ = (int(yy[mask][np.argmin(Z[mask] + 1e3 * (xx[mask] < 250))]), int(xx[mask][np.argmin(Z[mask] + 1e3 * (xx[mask] < 250))])); edge = [(y, x) for y, x in zip(yy[mask], xx[mask]) if not mask[y - 1:y + 2, x - 1:x + 2].all() and x > 260]; out_ = min(edge, key=lambda q: Z[q]); rr = gaussian_filter(np.random.default_rng(4).random(Z.shape), .7) ** 2 * .9; hq = [(Z[out_], out_)]; Zf[out_] = Z[out_]; par = {out_: None}; seq_ = []
while hq:
    z_, (y, x) = heapq.heappop(hq); seq_.append((y, x))
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
        q = (y + dy, x + dx)
        if 0 <= q[0] < ny2 and 0 <= q[1] < nx2 and mask[q] and np.isinf(Zf[q]): Zf[q] = max(Z[q], z_ + 1e-6) + rr[q]; par[q] = (y, x); heapq.heappush(hq, (Zf[q], q))
acc = {q: 1 for q in seq_}
for q in reversed(seq_):
    if par[q]: acc[par[q]] += acc[q]
thr = 70; ch_ = {}; ordr = {}; kids = {}
for q in reversed(seq_):
    if acc[q] >= thr:
        k_ = kids.get(q, []); m = max(k_, default=0); ordr[q] = 1 if not k_ else m + (k_.count(m) > 1)
        if par[q]: kids.setdefault(par[q], []).append(ordr[q])
f, a = canvas(0, 0, 1, 1); ls = LightSource(315, 40); cm2 = LinearSegmentedColormap.from_list("t", ["#DDE8D2", "#F1ECD2", "#E3CFAA", "#CDB08C", "#F5F2EE"]); im = ls.shade(np.where(mask, Z, Z[mask].min()), cm2, vert_exag=14, blend_mode="soft"); im[..., 3] = mask; a.imshow(im, origin="upper"); a.contour(mask, [.5], colors="#6B5B45", linewidths=1); mo = max(ordr.values()); bc = ["#8FC1E3", "#5BA0D0", "#2F7DB8", "#165A96", "#0B3C6B"]
for k_ in range(1, mo + 1): a.add_collection(LineCollection([[(q[1], q[0]), (par[q][1], par[q][0])] for q, o2 in ordr.items() if o2 == k_ and par[q]], colors=bc[k_ - 1], lw=.8 + .85 * (k_ - 1), capstyle="round", zorder=3 + k_))
a.scatter(out_[1], out_[0], s=60, marker="v", color=R, ec="w", zorder=12); a.annotate("Outlet", (out_[1], out_[0]), xytext=(-9, 13), textcoords="offset points", ha="center", va="center", fontsize=9, color=R, fontweight="bold", path_effects=halo(2)); a.set_xlim(-72, 312); a.set_ylim(203, -8); a.set_aspect("auto"); b = add(f, .01, .06, .2, .4); b.set_xlim(0, 1); b.set_ylim(0, 1); b.text(0, .97, "Stream order", fontsize=9.5, fontweight="bold", va="center")
for k_ in range(1, mo + 1): b.plot([.0, .3], [.97 - .16 * k_] * 2, color=bc[k_ - 1], lw=.8 + .85 * (k_ - 1), solid_capstyle="butt"); b.text(.4, .97 - .16 * k_, str(k_), va="center", fontsize=9)
save(f, "m-rivers"); print("orders", mo)

# service areas on the network
nd = list(G0); P0 = np.array([pos[n] for n in nd]); near = lambda x, y: nd[int(np.argmin(np.hypot(*(P0 - [x, y]).T)))]; FC = [("A", 1.0, 1.9), ("B", 2.3, 1.0), ("C", 4.3, 2.0), ("D", 5.3, 3.3), ("E", 1.9, 3.5)]; fn = [near(x, y) for _, x, y in FC]; Dm = [nx.single_source_dijkstra_path_length(G0, q, weight="L") for q in fn]; fc_ = ["#3C8D7A", "#D9793B", "#4A78B5", "#8A6BB5", "#B8546C"]; f, a = canvas(); city(a, land="#FAFAF8", park="#EDF2E8", wat="#DDE9F0", only=()); S_, C_, L_ = [], [], []
for u, v_, d in G0.edges(data=True): m = np.array([(q.get(u, 99) + q.get(v_, 99)) / 2 for q in Dm]); k_ = int(m.argmin()); far = m[k_] > 1.0; S_.append(seg(d)); C_.append("#C3C8CE" if far else fc_[k_]); L_.append(.8 if far else 2.6 - 1.5 * m[k_])
a.add_collection(LineCollection(S_, colors=C_, lw=L_, zorder=4, capstyle="round")); share = np.mean([q == "#C3C8CE" for q in C_]); print("beyond 1 km", round(share, 3))
for (l, *_), q, c_ in zip(FC, fn, fc_): a.scatter(*pos[q], s=230, color=c_, ec="w", lw=1.6, zorder=9); a.text(*pos[q], l, color="w", fontsize=10, fontweight="bold", ha="center", va="center", zorder=10)
b = panel(f, .49, .025, .495, .2); b.scatter(.07, .72, s=60, color="#555"); b.text(.14, .7, "Clinic and the streets nearest it", fontsize=8.5, va="center"); b.plot([.03, .11], [.28, .28], color="#C3C8CE", lw=1.5); b.text(.14, .27, "More than 1 km from any clinic", fontsize=8.5, va="center"); save(f, "m-service")

# route comparison: shortest vs shaded
shd = field(np.array([d["g"].interpolate(.5, True).coords[0] for *_, d in G0.edges(data=True)]), 17, 30, .08); shd = 1 / (1 + np.exp(-1.5 * shd))
for (u, v_, d), q in zip(G0.edges(data=True), shd): m = d["g"].interpolate(.5, True); d["shade"] = max(q, .9 if parkU.buffer(.05).contains(m) else 0); d["c"] = d["L"] * (1 + 2.2 * (1 - d["shade"]))
s_, e_ = near(.55, 3.75), near(5.2, 1.45); Rt = {n_: nx.dijkstra_path(G0, s_, e_, weight=k_) for n_, k_ in (("Shortest", "L"), ("Shadiest", "c"))}; scm = LinearSegmentedColormap.from_list("s", ["#F3E3C3", "#BFD8A8", "#4F9A6B"]); f, a = canvas(); city(a, land="#FBFAF7", park="#E3EEDB", wat="#D9E7EF", only=()); a.add_collection(LineCollection([seg(d) for *_, d in G0.edges(data=True)], colors=[scm(d["shade"]) for *_, d in G0.edges(data=True)], lw=1.5, zorder=3, capstyle="round")); inf = {}
for n_, c_, st2, z_ in (("Shortest", R, (0, (3, 1.2)), 7), ("Shadiest", "#1F5FA8", "-", 6)):
    p = Rt[n_]; q = np.array([pos[x] for x in p]); a.plot(*q.T, color="w", lw=5.5, zorder=z_ - 2, solid_joinstyle="round"); a.plot(*q.T, color=c_, lw=3, ls=st2, zorder=z_); dd_ = [G0[u][v_] for u, v_ in zip(p, p[1:])]; ln = sum(d["L"] for d in dd_); inf[n_] = (ln, 100 * sum(d["L"] * d["shade"] for d in dd_) / ln)
for q, l, dx in ((s_, "Start", 10), (e_, "End", 10)): a.scatter(*pos[q], s=70, color="w", ec="k", lw=2, zorder=10); a.annotate(l, pos[q], xytext=(dx, 0), textcoords="offset points", fontsize=9.5, fontweight="bold", va="center", path_effects=halo(3), zorder=11)
b = panel(f, .015, .025, .53, .22); b.plot([.04, .18], [.73, .73], color=R, lw=3, ls=(0, (3, 1.2))); b.text(.22, .73, "Shortest: {:.1f} km, {:.0f}% shade".format(*inf["Shortest"]), fontsize=9, va="center"); b.plot([.04, .18], [.29, .29], color="#1F5FA8", lw=3); b.text(.22, .29, "Shadiest: {:.1f} km, {:.0f}% shade".format(*inf["Shadiest"]), fontsize=9, va="center"); print(inf); save(f, "m-routes")

# flooded links
fl = unary_union([rv.buffer(.17 + .14).buffer(.06), bay.buffer(.32)]).intersection(ext); fl = unary_union([fl, LineString([(3.0, 1.2), (3.7, .8), (4.3, .1)]).buffer(.13)]); f, a = canvas(); city(a, land="#FAFAF8", park="#EDF2E8", wat="#8DB9D6", only=()); poly(a, fl.difference(water), fc="#CBE2F0", ec="none", zorder=1.05); br_ = [d["g"].intersects(fl) and d["k"] < 3 for *_, d in G0.edges(data=True)]; H2 = G0.edge_subgraph([(u, v_) for (u, v_, d), q in zip(G0.edges(data=True), br_) if not q]); big = max(nx.connected_components(H2), key=len); isoE = [u not in big and not q for (u, v_, d), q in zip(G0.edges(data=True), br_)]; EL = list(G0.edges(data=True))
for sel, c_, w_, z_ in (([not q and not i for q, i in zip(br_, isoE)], "#8B939D", .9, 3), (br_, R, 2, 5), (isoE, O, 2, 4)): a.add_collection(LineCollection([seg(e[2]) for e, q in zip(EL, sel) if q], colors=c_, lw=w_, zorder=z_, capstyle="round"))
b = panel(f, .67, .72, .315, .26); km = [sum(e[2]["L"] for e, q in zip(EL, s2) if q) for s2 in (br_, isoE)]
for i, (c_, w_, l) in enumerate([(R, 2.4, f"Flooded: {km[0]:.0f} km"), ("#8B939D", 1.2, "Open")]): b.plot([.05, .2], [.82 - .3 * i] * 2, color=c_, lw=w_); b.text(.27, .82 - .3 * i, l, fontsize=9, va="center")
b.add_patch(Rectangle((.05, .12), .15, .17, fc="#CBE2F0", ec="#88A")); b.text(.27, .2, "Flood zone", fontsize=9, va="center"); print("km", km); save(f, "m-exposure")

base(); x0, y0, x1, y1 = nyc.total_bounds
# dot density
r = np.random.default_rng(14); gp = ["#2F5DA8", "#D9793B", "#3C8D7A", "#B0418C"]; c = cen(dist); pop = 9 + 26 * np.exp(.55 * field(c, 7, 16, .14)); sh = np.exp(1.9 * np.array([field(c, 61 + i, 12, .2) for i in range(4)])); sh /= sh.sum(0); pts = []; col = []
for i, g in enumerate(dist.geometry):
    for k_ in range(4):
        n_ = r.poisson(pop[i] * sh[k_, i] * 1.4)
        if n_: q = gpd.GeoSeries([g]).sample_points(n_, rng=r).iloc[0]; q = np.array([(p.x, p.y) for p in (q.geoms if hasattr(q, "geoms") else [q])]); pts.append(q); col += [k_] * len(q)
pts = np.vstack(pts); col = np.array(col); o_2 = r.permutation(len(pts)); f, a = canvas(.24, 0, .76, 1); nyc.plot(ax=a, color="#F6F6F4", ec="#BBB", lw=.5); a.scatter(*pts[o_2].T, s=1.5, c=np.array(gp)[col[o_2]], lw=0, zorder=4); a.set_xlim(x0 - 800, x1 + 800); a.set_ylim(y0 - 800, y1 + 800); a.set_aspect("equal"); f.text(.03, .9, "1 dot = 1,000 people", fontsize=10.5, fontweight="bold")
for i, l in enumerate(["Group A", "Group B", "Group C", "Group D"]): f.text(.075, .82 - .07 * i, l, fontsize=9.5, va="center"); a.scatter(.045, .82 - .07 * i, s=28, color=gp[i], transform=f.transFigure, clip_on=False, lw=0)
f.text(.03, .52, "Dots are placed at random\ninside each district", fontsize=8.5, color="#555", va="center"); save(f, "m-dots"); print("dots", len(pts))
# proportional symbols, Europe
eu = w[w.name.isin("France Spain Portugal Germany Italy Poland Austria Switzerland Belgium Netherlands Denmark Sweden Norway Finland Ireland Czechia Slovakia Hungary Slovenia Croatia Greece Romania Bulgaria Serbia Albania Macedonia Montenegro Kosovo Estonia Latvia Lithuania Belarus Ukraine Luxembourg Moldova Turkey Russia Morocco Algeria Tunisia".split() + ["United Kingdom", "Bosnia and Herz."])].copy(); hi50 = gpd.read_file(f"{GEO}/world-atlas-2.0.2/package/countries-50m.json", layer="countries").set_crs(4326, allow_override=True); hi50["geometry"] = [cut(g) for g in hi50.geometry]; hi50 = hi50[~hi50.is_empty]; ew = hi50.clip(box(-14, 34, 42, 66)).to_crs(3035); ct2 = {"London": (-.1, 51.5, 88), "Paris": (2.35, 48.85, 95), "Madrid": (-3.7, 40.4, 60), "Berlin": (13.4, 52.5, 42), "Rome": (12.5, 41.9, 38), "Vienna": (16.4, 48.2, 24), "Warsaw": (21, 52.2, 27), "Stockholm": (18.1, 59.3, 18), "Lisbon": (-9.1, 38.7, 20), "Athens": (23.7, 38, 30), "Bucharest": (26.1, 44.4, 17), "Oslo": (10.7, 59.9, 10), "Dublin": (-6.3, 53.3, 14), "Hamburg": (10, 53.6, 16), "Munich": (11.6, 48.1, 18), "Milan": (9.2, 45.5, 40), "Barcelona": (2.2, 41.4, 46), "Kyiv": (30.5, 50.45, 26), "Helsinki": (24.9, 60.2, 9), "Copenhagen": (12.6, 55.7, 12), "Budapest": (19, 47.5, 19), "Lyon": (4.8, 45.8, 14), "Naples": (14.3, 40.85, 25)}; P2 = gpd.GeoSeries([Point(x, y) for x, y, _ in ct2.values()], crs=4326).to_crs(3035); vv = np.array([q[2] for q in ct2.values()]); f, a = canvas(0, 0, .74, 1, fc="w"); a.set_facecolor("#E8F0F5"); a.axis("on"); a.set_xticks([]); a.set_yticks([]); [s_.set_visible(False) for s_ in a.spines.values()]; ew.plot(ax=a, color="#F7F6F1", ec="#B9BDC4", lw=.5); kS = 7.5; od2 = np.argsort(-vv); a.scatter(P2.x.values[od2], P2.y.values[od2], s=vv[od2] * kS, color="#D9793B", alpha=.72, ec="w", lw=.9, zorder=5); a.set_aspect("equal"); a.set_xlim(2.55e6, 5.75e6); a.set_ylim(1.45e6, 4.35e6); a.set_adjustable("datalim")
for n_, dx, dy in [("London", 0, 0), ("Paris", 0, 0), ("Madrid", 0, 0), ("Berlin", 0, -15), ("Milan", 0, 0), ("Barcelona", 0, 15), ("Athens", 0, -13)]: q = P2.iloc[list(ct2).index(n_)]; a.annotate(n_, (q.x, q.y), xytext=(dx, dy), textcoords="offset points", ha="center", va="center", fontsize=8.5, zorder=9, path_effects=halo(1.6, "#ffffffcc"))
b = add(f, .76, .3, .23, .5); b.set_xlim(0, 1); b.set_ylim(0, 1); f.text(.77, .83, "Visitors, millions", fontsize=9, fontweight="bold"); base_ = .36
for q in (100, 50, 10): b.scatter(.36, base_ + np.sqrt(q * kS / np.pi) / 72 / (.5 * H), s=q * kS, fc="none", ec="#555", lw=.9); tp = base_ + 2 * np.sqrt(q * kS / np.pi) / 72 / (.5 * H); b.plot([.36, .72], [tp, tp], color="#999", lw=.6); b.text(.75, tp, q, fontsize=9, va="center")
f.text(.77, .4, "Area is\nproportional\nto the value", fontsize=8.5, color="#555", va="top"); save(f, "m-symbols")
# pies on boroughs
f, a = canvas(.24, 0, .76, 1); nyc.plot(ax=a, color="#EDEFF2", ec="#A9B0B9", lw=.6); md = ["#2F5DA8", "#D9793B", "#3C8D7A", "#C9CDD3"]; bt = {"Manhattan": (92, [58, 8, 28, 6], (-1500, 0)), "Brooklyn": (110, [55, 26, 14, 5], (0, 0)), "Queens": (104, [45, 42, 9, 4], (0, 0)), "Bronx": (62, [54, 32, 10, 4], (0, 0)), "Staten Island": (21, [22, 70, 5, 3], (0, 0))}
for n_, (tot, s_, off) in bt.items():
    p = nyc[nyc.BoroName == n_].geometry.iloc[0].representative_point(); q = np.array([p.x + off[0], p.y + off[1]]); ra = 560 * np.sqrt(tot) * .62; an = 90
    if n_ == "Manhattan": q = np.array([p.x - 6500, p.y + 3500]); a.plot([p.x, q[0]], [p.y, q[1]], color="#777", lw=.9, zorder=3)
    for s1_, c_ in zip(s_, md): a.add_patch(Wedge(q, ra, an - s1_ * 3.6, an, fc=c_, ec="w", lw=.9, zorder=6)); an -= s1_ * 3.6
    a.text(q[0], q[1] - ra - 1700, n_, ha="center", va="center", fontsize=9, fontweight="bold", path_effects=halo(2.5), zorder=9)
a.set_xlim(x0 - 800, x1 + 800); a.set_ylim(y0 - 800, y1 + 800); a.set_aspect("equal"); f.text(.03, .9, "How people commute", fontsize=10.5, fontweight="bold")
for i, l in enumerate(["Transit", "Car", "Walk or cycle", "Other"]): f.patches.append(Rectangle((.03, .805 - .068 * i), .028, .042, transform=f.transFigure, fc=md[i])); f.text(.07, .826 - .068 * i, l, fontsize=9.5, va="center")
f.text(.03, .5, "Pie area: number\nof commuters", fontsize=9, color="#555", va="center"); save(f, "m-pies")
# spikes
cs = ctyA[~ctyA.id.str[:2].isin(["02", "15"])]; q0 = cen(cs); r = np.random.default_rng(2); pk = [(870, 372, 30), (690, 372, 22), (140, 270, 28), (90, 340, 15), (440, 165, 20), (480, 130, 18), (840, 60, 17), (720, 240, 15), (135, 540, 12), (320, 325, 11), (570, 440, 10), (800, 350, 12), (740, 390, 12), (215, 230, 13), (820, 115, 9)]; vs = .25 + r.gamma(.5, .9, len(q0)) + sum(h_ * np.exp(-((q0[:, 0] - x) ** 2 + (q0[:, 1] - y) ** 2) / (2 * 9**2)) * r.uniform(.5, 1.1, len(q0)) for x, y, h_ in pk); f, a = canvas(0, 0, 1, 1); stA[~stA.id.isin(["02", "15"])].plot(ax=a, color="#F1F2F4", ec="w", lw=.8)
for i in np.argsort(-q0[:, 1]): h_ = vs[i] * 4.3; X_, Y_ = q0[i]; a.fill([X_ - 2.6, X_, X_ + 2.6], [Y_, Y_ + h_, Y_], fc=R, alpha=.35, ec="none", zorder=4); a.plot([X_ - 2.6, X_, X_ + 2.6], [Y_, Y_ + h_, Y_], color=R, lw=.45, zorder=5, solid_joinstyle="miter")
a.set_aspect("equal"); a.set_xlim(20, 960); a.set_ylim(-45, 610)
for i, q in enumerate((5, 15, 30)): X_ = 60 + 48 * i; a.fill([X_ - 2.6, X_, X_ + 2.6], [-8, -8 + q * 4.3, -8], fc=R, alpha=.35); a.plot([X_ - 2.6, X_, X_ + 2.6], [-8, -8 + q * 4.3, -8], color=R, lw=.6); a.text(X_, -24, q, ha="center", va="center", fontsize=9)
a.text(190, -8, "thousand events", fontsize=9, va="center"); save(f, "m-spikes")
# sampling sites with callouts
f, a = canvas(.29, .0, .42, 1); im = ls.shade(np.where(mask, Z, Z[mask].min()), cm2, vert_exag=14, blend_mode="soft"); im[..., 3] = mask; a = f.axes[0]; a.set_position([.2, .13, .6, .74]); a.imshow(im); a.contour(mask, [.5], colors="#6B5B45", linewidths=1); a.add_collection(LineCollection([[(q[1], q[0]), (par[q][1], par[q][0])] for q, o2 in ordr.items() if par[q] and o2 > 1], colors="#4A90C2", lw=1.1)); sites = [("S1 Ridge", "1,240 m, pine", 60, 88, .03, .8, R), ("S2 Slope", "870 m, mixed", 95, 145, .03, .47, O), ("S3 Terrace", "610 m, grass", 150, 160, .03, .14, G), ("S4 Fan", "540 m, shrub", 178, 62, .82, .8, B), ("S5 Valley", "420 m, crops", 228, 118, .82, .47, Pu), ("S6 Mouth", "310 m, wetland", 262, 74, .82, .14, "#444")]; f.canvas.draw()
for n_, t2, X_, Y_, lx, ly, c_ in sites: a.scatter(X_, Y_, s=52, color=c_, ec="w", lw=1.2, zorder=9); f.text(lx, ly, n_, fontsize=9.5, fontweight="bold", color=c_, va="center"); f.text(lx, ly - .062, t2, fontsize=8, color="#444", va="center"); a.annotate("", (X_, Y_), xytext=(.195 if lx < .5 else .81, ly), textcoords="figure fraction", arrowprops=dict(arrowstyle="-", color=c_, lw=1, shrinkB=3, shrinkA=0), annotation_clip=False)
a.axis("off"); bar(a, 120, 214, 60, "5 km"); a.set_ylim(220, -5); save(f, "m-sites")
# surface temperature raster
ex = (0, 6, 0, 4); XX, YY = np.meshgrid(np.linspace(0, 6, 360), np.linspace(4, 0, 240)); wm = shapely.contains_xy(water, XX, YY); pm = shapely.contains_xy(parkU, XX, YY); dn = np.zeros(XX.shape); bi = np.array([b_.centroid.coords[0] for b_ in bl]); np.add.at(dn, (np.clip(((4 - bi[:, 1]) / 4 * 239).astype(int), 0, 239), np.clip((bi[:, 0] / 6 * 359).astype(int), 0, 359)), 1); dn = gaussian_filter(dn, 7); dn /= dn.max(); r = np.random.default_rng(3); LST = 31.5 + 8.5 * dn - 6.5 * gaussian_filter(pm * 1., 5) - 9 * gaussian_filter(wm * 1., 5) + 1.6 * gaussian_filter(r.normal(size=XX.shape), 4) * 4 + r.normal(0, .35, XX.shape); LSTm = np.ma.masked_where(wm, LST); f, a = canvas(0, .15, 1, .85); tm = plt.get_cmap("inferno"); im = a.imshow(LSTm, extent=ex, cmap=tm, vmin=np.quantile(LST[~wm], .01), vmax=np.quantile(LST[~wm], .995), interpolation="nearest", aspect="auto"); poly(a, water, fc="#DCE6EC", ec="none", zorder=2); a.add_collection(LineCollection([seg(d) for *_, d in ED if d["k"] == 3], colors="w", lw=.5, alpha=.45, zorder=3)); a.set_xlim(0, 6); a.set_ylim(.1, 3.9); a.text(3.5, 2.8, "Park", color="w", ha="center", va="center", fontsize=10, fontweight="bold", path_effects=halo(1.8, "#0008"), zorder=5); a.text(.75, .32, "Bay", color="#4A7A95", fontstyle="italic", ha="center", va="center", fontsize=10, zorder=5); bar(a, 4.75, .25, 1, "1 km", c="w", path_effects=halo(1.8, "#0008")); cx_ = f.add_axes([.42, .085, .5, .04]); cb = f.colorbar(im, cax=cx_, orientation="horizontal", extend="both", ticks=[26, 30, 34, 38, 42]); cb.outline.set_visible(False); cx_.tick_params(length=2, pad=1.5, labelsize=9); f.text(.03, .075, "Surface temperature, °C", fontsize=9, va="center"); save(f, "m-raster")
# contours
r2 = np.random.default_rng(12); Zt = sum(gaussian_filter(r2.normal(size=(300, 450)), s_) * s_ * q for s_, q in ((50, 1.6), (24, 1), (11, .45))); Zt = (Zt - Zt.min()) / np.ptp(Zt) * 900 + 300; f, a = canvas(); a.set_facecolor("#FBF8EF"); a.add_patch(Rectangle((0, 0), 450, 300, color="#FBF8EF")); a.contourf(Zt, [300, 560], colors=["#DDE9CF"]); a.contour(Zt, range(300, 1240, 20), colors="#B98B5A", linewidths=.45); cl_ = a.contour(Zt, range(300, 1240, 100), colors="#8F5F2F", linewidths=1.2); a.clabel(cl_, fontsize=8, fmt="%d", inline_spacing=2)
from scipy.ndimage import maximum_filter
mx = np.argwhere((maximum_filter(Zt, 61) == Zt) & (Zt > 750)); mx = [m for m in mx if 20 < m[0] < 270 and 30 < m[1] < 400]
for m in mx[:6]: a.scatter(m[1], m[0], marker="^", s=30, color="k", zorder=6); a.annotate(f"{Zt[tuple(m)]:.0f}", (m[1], m[0]), xytext=(6, 5), textcoords="offset points", fontsize=9, fontweight="bold", path_effects=halo(2.5, "#FBF8EF"), zorder=7)
a.set_xlim(0, 449); a.set_ylim(0, 299); b = panel(f, .015, .025, .34, .19, .95); b.plot([.05, .2], [.7, .7], color="#8F5F2F", lw=1.4); b.text(.26, .7, "100 m contour", fontsize=9, va="center"); b.plot([.05, .2], [.28, .28], color="#B98B5A", lw=.7); b.text(.26, .28, "20 m contour", fontsize=9, va="center"); bar(a, 360, 12, 75, "1 km", path_effects=halo(2.5, "#FBF8EF")); save(f, "m-contour")
# wind
lat = np.linspace(24, 50, 60); lon = np.linspace(-126, -66, 110); LO, LA = np.meshgrid(lon, lat); hp = [(-128, 40, 1, 9), (-101, 39, -1, 8), (-72, 32, 1, 10), (-85, 49, -1, 7)]; pf = sum(s_ * 14 * np.exp(-((LO - x) ** 2 * .6 + (LA - y) ** 2) / (2 * g_s**2)) for x, y, s_, g_s in hp) - .25 * (LA - 37); dy_, dx_ = np.gradient(pf, lat, lon); U_, V_ = -dy_ * 5, dx_ * 5; spd = np.hypot(U_, V_); f, a = canvas(0, .13, 1, .87); s4 = st48.to_crs(4326); s4.plot(ax=a, color="#EEF0F2", ec="#fff", lw=.8); cw = LinearSegmentedColormap.from_list("w", ["#A9C9E2", "#4A8BC2", "#1F4E8C", "#5A2A82"]); sp_ = a.streamplot(lon, lat, U_, V_, color=spd, cmap=cw, density=1.9, linewidth=.5 + 1.8 * spd / spd.max(), arrowsize=.75); a.set_aspect(1.28); a.set_xlim(-125.5, -66.5); a.set_ylim(24.2, 49.8); [a.text(x, y, t2, color=c_, fontsize=15, fontweight="bold", ha="center", va="center", path_effects=halo(3), zorder=9) for x, y, t2, c_ in ((-101, 39, "L", R), (-72, 32, "H", B))]; cx_ = f.add_axes([.36, .085, .5, .035]); cb = f.colorbar(sp_.lines, cax=cx_, orientation="horizontal"); cb.outline.set_visible(False); cx_.tick_params(length=2, pad=1.5); f.text(.12, .08, "Wind speed, m/s", fontsize=9, va="center"); save(f, "m-wind")
# flood depth
dl = [(.34, "#D6EAF5"), (.25, "#A5CEE6"), (.16, "#5E9FCB"), (.08, "#2A6BA5")]; f, a = canvas(); city(a, land="#F8F7F3", wat=None, st_="#FFFFFF", cas="#DDD9CE", w=(.6, 1.1, 1.8)); 
for d_1, c_ in dl: poly(a, unary_union([rv.buffer(.17 + d_1).buffer(.05), bay.buffer(d_1 * 1.3), LineString([(3.0, 1.2), (3.7, .8), (4.3, .1)]).buffer(max(d_1 - .12, .001))]), fc=c_, ec="none", zorder=1.6, alpha=.92)
poly(a, water, fc="#12406E", ec="none", zorder=1.7); fz = unary_union([rv.buffer(.17 + .34).buffer(.05), bay.buffer(.44), LineString([(3.0, 1.2), (3.7, .8), (4.3, .1)]).buffer(.22)]); wet = np.array([p.intersects(fz) for p in bl]); a.add_collection(PolyCollection([np.array(p.exterior.coords) for p, q in zip(bl, wet) if not q], fc="#D9D4C6", ec="none", zorder=2)); a.add_collection(PolyCollection([np.array(p.exterior.coords) for p, q in zip(bl, wet) if q], fc="#C8504B", ec="none", zorder=2.1)); b = panel(f, .68, .53, .305, .455, .95); b.text(.06, .91, "Flood depth, m", fontsize=9, fontweight="bold", va="center")
for i, (c_, l) in enumerate([("#D6EAF5", "under 0.5"), ("#A5CEE6", "0.5 to 1"), ("#5E9FCB", "1 to 2"), ("#2A6BA5", "over 2"), ("#C8504B", f"{wet.sum()} buildings hit")]): b.add_patch(Rectangle((.06, .72 - .155 * i), .13, .1, fc=c_, ec="#889", lw=.3)); b.text(.25, .77 - .155 * i, l, fontsize=9, va="center")
save(f, "m-flood"); print({k: v for k, v in issues.items() if k[2:] in "dots symbols pies spikes sites raster contour wind flood"})
base()
f, a = canvas(fc="#FFFFFF"); city(a, land="#FFFFFF", park=None, wat="#E9EEF1", only=()); a.add_collection(PolyCollection([np.array(p.exterior.coords) for p in bl], fc="#1C1F24", ec="none", zorder=3)); q = Rectangle((2.75, 1.05), 1.1, .95, fc="none", ec=R, lw=2, zorder=9); a.add_patch(q); a.text(3.3, 2.08, "Study blocks", color=R, fontweight="bold", fontsize=10, ha="center", va="bottom", path_effects=halo(3.5), zorder=10); bar(a, 4.8, .16, 1, "1 km", path_effects=halo(3.5)); save(f, "m-footprints")
# land use
r = np.random.default_rng(19); bcn = np.array([b.centroid.coords[0] for b in blocks]); d1 = np.hypot(*(bcn - cc).T); dw = np.array([b.distance(water) for b in blocks]); art = unary_union([d["g"] for *_, d in ED if d["k"] == 3]); da = np.array([b.distance(art) for b in blocks]); sc_ = np.c_[1.6 - d1 * .95, .5 - 5 * da + .25 * (d1 < 2.2), .55 + .1 * d1, .35 + .22 * d1 * 0 + .15 * (d1 > 1.2), .9 - 6 * dw + .9 * (bcn[:, 0] < 2.6) * (bcn[:, 1] < 1.6) - .4, -.05 + .0 * d1] + r.gumbel(0, .28, (len(blocks), 6)); lu = sc_.argmax(1); LC_ = ["#D1495B", "#EDAE49", "#F6E3A1", "#C98B5B", "#8E7CC3", "#5B8DB8"]; LL = ["Commercial", "Mixed use", "Low-rise homes", "Apartments", "Industrial", "Civic"]; f, a = canvas(0, 0, .72, 1); city(a, land="#FFFFFF", park="#A9D08E", wat="#CFE3EE", only=()); a.add_collection(PolyCollection([np.array(b.exterior.coords) for b in blocks], fc=[LC_[k] for k in lu], ec="w", lw=.5, zorder=3)); a.set_aspect("equal"); a.set_xlim(1.1, 5.42); a.set_ylim(0, 4); bar(a, 4.2, .14, 1, "1 km", path_effects=halo(3)); ar = np.array([sum(b.area for b, k in zip(blocks, lu) if k == i) for i in range(6)] + [parkU.area]); ar = 100 * ar / ar.sum(); f.text(.745, .92, "Land use", fontsize=10.5, fontweight="bold", va="center")
for i, (c_, l) in enumerate(zip(LC_ + ["#A9D08E"], LL + ["Park"])): f.patches.append(Rectangle((.745, .805 - .078 * i), .03, .05, transform=f.transFigure, fc=c_)); f.text(.785, .83 - .078 * i, l, fontsize=9, va="center")
b = f.add_axes([.745, .14, .235, .045]); l0 = 0
for c_, q in zip(LC_ + ["#A9D08E"], ar): b.barh(0, q, left=l0, color=c_, height=1); l0 += q
b.axis("off"); b.set_xlim(0, 100); f.text(.745, .09, "Share of mapped area", fontsize=8.5, va="center", color="#555"); save(f, "m-landuse")
# suitability
Gd = lambda z_: (z_ - z_.min()) / np.ptp(z_); dart = Gd(-gaussian_filter(np.random.default_rng(1).normal(size=XX.shape), 28)); hot = Gd(LST - 0); hot = Gd(gaussian_filter(LST, 6)); ds = Gd(gaussian_filter(dn, 10)); SU = .5 * hot + .3 * ds + .2 * dart; SU = Gd(np.where(wm | pm, np.nan, SU)[~(wm | pm)]) if False else SU; bad = wm | pm; SU = (SU - SU[~bad].min()) / (SU[~bad].max() - SU[~bad].min()); f = plt.figure(figsize=(W, H)); gc = LinearSegmentedColormap.from_list("g", ["#F5F5EC", "#B9D8A6", "#4F9E6E", "#134E3A"])
for i, (z_, t2, cm3) in enumerate([(hot, "Heat × 0.5", "OrRd"), (ds, "Density × 0.3", "PuBu"), (dart, "Need × 0.2", "BuPu")]): a = add(f, .015, .70 - .315 * i, .24, .24); a.imshow(z_, cmap=cm3, extent=ex, aspect="auto"); f.text(.135, .965 - .315 * i, t2, ha="center", va="center", fontsize=9); 
f.text(.285, .5, "→", fontsize=18, ha="center", va="center"); a = add(f, .32, .13, .665, .79); a.imshow(np.ma.masked_where(bad, SU), cmap=gc, vmin=0, vmax=1, extent=ex, aspect="auto"); poly(a, water, fc="#DCE6EC", ec="none", zorder=2); poly(a, parks, fc="#D9DBDD", ec="none", zorder=2); th_ = np.quantile(SU[~bad], .95); a.contour(np.linspace(0, 6, 360), np.linspace(4, 0, 240), gaussian_filter(np.where(bad, 0, SU), 2), [th_], colors=R, linewidths=1.6, zorder=5); a.set_xlim(0, 6); a.set_ylim(0, 4); f.text(.32, .965, "Priority for new shade", fontsize=10, fontweight="bold", va="center"); b = f.add_axes([.4, .065, .22, .035]); b.imshow(np.linspace(0, 1, 100)[None], cmap=gc, aspect="auto"); b.axis("off"); f.text(.39, .08, "low", ha="right", va="center", fontsize=9); f.text(.63, .08, "high", va="center", fontsize=9); f.text(.735, .08, "Top 5% of area", fontsize=9, va="center"); f.lines.append(Line2D([.695, .725], [.08, .08], color=R, lw=1.8, transform=f.transFigure)); save(f, "m-suitability")
# locator, three scales
f = plt.figure(figsize=(W, H)); a1_, a2_, a3_ = add(f, .01, .53, .36, .4), add(f, .01, .06, .36, .4), add(f, .43, .06, .56, .87); st48.plot(ax=a1_, color="#DDE1E6", ec="w", lw=.4); nyS = st48[st48.name == "New York"]; nyS.plot(ax=a1_, color=B); a1_.set_aspect("equal"); a1_.margins(.02)
nyc_c = cty[cty.id.str.startswith("36")].to_crs(32618); nyc_c.plot(ax=a2_, color="#DDE1E6", ec="w", lw=.4); m = nyc_c.name.isin(["New York", "Kings", "Queens", "Bronx", "Richmond"]); nyc_c[m].plot(ax=a2_, color=B, ec=B, lw=.8); a2_.set_aspect("equal"); a2_.margins(.02); nyc.plot(ax=a3_, color="#EEF0F2", ec="#8A929C", lw=.6); bk = nyc[nyc.BoroName == "Brooklyn"]; bk.plot(ax=a3_, color="#F6C9A8", ec=O, lw=1.2); r = np.random.default_rng(4); sp3 = gpd.GeoSeries(bk.geometry.values).sample_points(14, rng=r).iloc[0]; a3_.scatter([p.x for p in sp3.geoms], [p.y for p in sp3.geoms], s=26, color=R, ec="w", lw=.8, zorder=6); a3_.set_aspect("equal"); a3_.margins(.02); f.canvas.draw()
def frame(ax_, g, pad): x_0, y_0, x_1, y_1 = g.total_bounds; p = pad * (x_1 - x_0); ax_.add_patch(Rectangle((x_0 - p, y_0 - p), x_1 - x_0 + 2 * p, y_1 - y_0 + 2 * p, fc="none", ec=R, lw=1.3, zorder=9)); return x_0 - p, y_0 - p, x_1 + p, y_1 + p
b1 = frame(a1_, nyS, .12); b2 = frame(a2_, nyc_c[m], .3); I = f.transFigure.inverted(); fp = lambda ax_, x, y: I.transform(ax_.transData.transform((x, y)))
def link(p, q): f.lines.append(Line2D([p[0], q[0]], [p[1], q[1]], color=R, lw=.8, transform=f.transFigure))
link(fp(a1_, b1[0], b1[1]), (.02, .47)); link(fp(a1_, b1[2], b1[1]), (.365, .47)); link(fp(a2_, b2[2], b2[3]), (.435, .92)); link(fp(a2_, b2[2], b2[1]), (.435, .07))
for x_, y_, w_, h_ in ((.02, .05, .345, .42), (.435, .05, .555, .885)): f.patches.append(Rectangle((x_, y_), w_, h_, transform=f.transFigure, fc="none", ec=R, lw=1))
f.text(.02, .955, "a  Country", fontsize=9.5, fontweight="bold", va="center"); f.text(.035, .425, "b  State", fontsize=9.5, fontweight="bold", va="center"); f.text(.45, .895, "c  Study area", fontsize=9.5, fontweight="bold", va="center"); a3_.scatter([], []); f.text(.475, .82, "Sites (n = 14)", fontsize=9, va="center"); a3_.scatter(.457, .82, transform=f.transFigure, s=26, color=R, ec="w", lw=.8, clip_on=False); x_0, y_0, x_1, y_1 = nyc.total_bounds; bar(a3_, x_1 - 11500, y_0 + 900, 10000, "10 km"); save(f, "m-locator")
# terrain lines
r2 = np.random.default_rng(40); n1_, n2_ = 58, 420; Zr = sum(gaussian_filter(r2.normal(size=(n1_ * 4, n2_)), (s_, s_)) * s_ * q for s_, q in ((26, 1.1), (12, .8), (5, .55), (2, .25)))[::4]; Zr = np.clip((Zr - np.quantile(Zr, .3)) / Zr.std(), 0, None); xr = np.linspace(0, 1, n2_); env = np.exp(-((xr - .5) / .27) ** 4); f, a = canvas(.04, .04, .92, .92, fc="#F7F4EE")
for i in range(n1_): y_ = n1_ - i + Zr[i] * env * 2.6; a.fill_between(xr, y_, -5, color="#F7F4EE", zorder=i * 2); a.plot(xr, y_, color="#24303C", lw=.95, zorder=i * 2 + 1)
a.set_ylim(0, n1_ + 9); a.set_xlim(0, 1); save(f, "m-terrainlines")
# globe
def ortho(lon, lat, lo0=-35, la0=22): lo, la, l0_, p0 = map(np.radians, (lon, lat, lo0, la0)); return np.cos(la) * np.sin(lo - l0_), np.cos(p0) * np.sin(la) - np.sin(p0) * np.cos(la) * np.cos(lo - l0_), np.sin(p0) * np.sin(la) + np.cos(p0) * np.cos(la) * np.cos(lo - l0_)
f, a = canvas(.0, .0, .7, 1); a.set_xlim(-1.1, 1.1); a.set_ylim(-1.04, 1.04); a.set_aspect("equal")
for i in range(30): a.add_patch(Circle((-.02 * i / 30, .02 * i / 30), 1 - .0 * i, fc="#D8E8F2", ec="none", zorder=0))
def vis(co):
    lo, la = np.array(co)[:, 0], np.array(co)[:, 1]; k_ = np.r_[0, np.cumsum(np.hypot(np.diff(lo), np.diff(la)))]; s_ = np.linspace(0, k_[-1], max(20, int(k_[-1] / 1.5))); x, y, c_ = ortho(np.interp(s_, k_, lo), np.interp(s_, k_, la)); return x, y, c_
for lo in range(-180, 180, 30): x, y, c_ = ortho(np.full(90, lo), np.linspace(-85, 85, 90)); a.plot(np.where(c_ > 0, x, np.nan), np.where(c_ > 0, y, np.nan), color="w", lw=.6, zorder=1)
for la in range(-60, 90, 30): x, y, c_ = ortho(np.linspace(-180, 180, 200), np.full(200, la)); a.plot(np.where(c_ > 0, x, np.nan), np.where(c_ > 0, y, np.nan), color="w", lw=.6, zorder=1)
allw = raw.copy(); 
for g in allw.geometry:
    for q in (g.geoms if hasattr(g, "geoms") else [g]):
        x, y, c_ = vis(q.exterior.coords)
        if (c_ > 0).any(): h_ = np.hypot(x, y); x, y = np.where(c_ > 0, x, x / h_), np.where(c_ > 0, y, y / h_); a.fill(x, y, fc="#C9CFB8", ec="w", lw=.35, zorder=2)
sit = [("New York", -74, 40.7), ("London", 0, 51.5), ("Lagos", 3.4, 6.5), ("São Paulo", -46.6, -23.5), ("Dakar", -17.4, 14.7), ("Mexico City", -99, 19.4), ("Cairo", 31.2, 30)]; u3 = lambda lo, la: np.array([np.cos(np.radians(la)) * np.cos(np.radians(lo)), np.cos(np.radians(la)) * np.sin(np.radians(lo)), np.sin(np.radians(la))])
for i, j, w_ in [(0, 1, 3), (0, 2, 1.2), (0, 3, 1.8), (1, 4, 1.4), (1, 6, 2.2), (0, 5, 2.4), (3, 1, 1.5), (2, 1, 1.8)]:
    p, q = u3(*sit[i][1:]), u3(*sit[j][1:]); om = np.arccos(p @ q); s_ = np.linspace(0, 1, 60)[:, None]; g3 = (np.sin((1 - s_) * om) * p + np.sin(s_ * om) * q) / np.sin(om); lo, la = np.degrees(np.arctan2(g3[:, 1], g3[:, 0])), np.degrees(np.arcsin(g3[:, 2])); x, y, _ = ortho(lo, la); li = 1 + .22 * om * np.sin(np.pi * s_[:, 0]); a.plot(x * li, y * li, color=R, lw=w_, alpha=.8, zorder=5, solid_capstyle="round")
for n_, lo, la in sit: x, y, _ = ortho(lo, la); a.scatter(x, y, s=30, color="w", ec="k", lw=1.3, zorder=7); a.annotate(n_, (x, y), xytext=(6, -8), textcoords="offset points", fontsize=9, fontweight="bold", va="center", path_effects=halo(2.2), zorder=8)
f.text(.7, .62, "Partner cities", fontsize=10.5, fontweight="bold")
for i, (w_, l) in enumerate([(3, "30 projects"), (1.8, "18"), (.9, "9 or fewer")]): f.lines.append(Line2D([.7, .77], [.55 - .075 * i] * 2, color=R, lw=w_, transform=f.transFigure)); f.text(.79, .55 - .075 * i, l, fontsize=9, va="center")
save(f, "m-globe")
# projections
f = plt.figure(figsize=(W, H)); circ = gpd.GeoSeries([shapely.Polygon(np.c_[lo + 9 * np.cos(q_) / max(np.cos(np.radians(la)), .2), la + 9 * np.sin(q_)]) for q_ in [np.linspace(0, 2 * np.pi, 50)] for lo in range(-150, 180, 60) for la in (-50, 0, 50)] + [shapely.Polygon(np.c_[lo + 9 * np.cos(q_) / np.cos(np.radians(la)), la + 9 * np.sin(q_)]) for q_ in [np.linspace(0, 2 * np.pi, 50)] for lo in range(-150, 180, 60) for la in ()], crs=4326); w2 = w.copy(); w2["geometry"] = w2.geometry.intersection(box(-179.9, -60, 179.9, 80))
for i, (n_, cr, nt_) in enumerate([("Mercator", "+proj=merc", "keeps angles, inflates the north"), ("Equal Earth", "+proj=eqearth", "keeps area"), ("Robinson", "+proj=robin", "compromise, for overview"), ("Plate carrée", "+proj=eqc", "plain degrees, not for area")]):
    a = add(f, .01 + .5 * (i % 2), .52 - .5 * (i // 2), .48, .37); w2.to_crs(cr).plot(ax=a, color="#C6CBD2", ec="w", lw=.2); circ.to_crs(cr).plot(ax=a, color=O, ec=R, lw=.6, alpha=.55); a.set_aspect("equal"); a.margins(.01); f.text(.02 + .5 * (i % 2), .965 - .5 * (i // 2), n_, fontsize=10, fontweight="bold", va="center"); f.text(.02 + .5 * (i % 2), .912 - .5 * (i // 2), nt_, fontsize=8.5, color="#555", va="center")
save(f, "m-projections")
# space-time cube
f = plt.figure(figsize=(W, H)); a = f.add_axes([-.08, -.08, 1.02, 1.2], projection="3d", computed_zorder=False); r = np.random.default_rng(15); cl3 = [((1.6, 2.9), (2.2, 2.6), 5, 9), ((3.3, 1.5), (3.4, 1.6), 11, 15), ((4.9, 2.7), (4.0, 3.2), 16, 22)]; P3, C3 = [], []
for i, (p, q, t0, t1) in enumerate(cl3): tt = r.uniform(t0, t1, 170); s_ = ((tt - t0) / (t1 - t0))[:, None]; P3.append(np.c_[np.array(p) * (1 - s_) + np.array(q) * s_ + r.normal(0, .17, (170, 2)), tt]); C3 += [i] * 170
P3.append(np.c_[r.uniform(0, 6, 160), r.uniform(0, 4, 160), r.uniform(0, 24, 160)]); C3 += [3] * 160; P3 = np.vstack(P3); C3 = np.array(C3); c3 = np.array(["#D9793B", "#B8344A", "#7A5BA6", "#A9B0B8"])
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
a.add_collection3d(Poly3DCollection([[(0, 0, 0), (6, 0, 0), (6, 4, 0), (0, 4, 0)]], fc="#F4F2EC", ec="#999", lw=.6, zorder=0)); wi = water.intersection(ext); a.add_collection3d(Poly3DCollection([np.c_[q, np.zeros(len(q))] for q in xyP(wi)], fc="#CFE3EE", ec="none", zorder=1)); a.add_collection3d(Line3DCollection([np.c_[np.clip(q, [0, 0], [6, 4]), np.zeros(len(q))] for q in (seg(d) for *_, d in ED if d["k"] > 1)], colors="#C3BEB2", lw=.7, zorder=2)); a.scatter(P3[:, 0], P3[:, 1], np.zeros(len(P3)), s=2, c=c3[C3], alpha=.35, lw=0, zorder=3); a.scatter(*P3.T, s=7, c=c3[C3], alpha=.75, lw=0, zorder=5)
for x, y in ((0, 0), (6, 0), (6, 4), (0, 4)): a.plot([x, x], [y, y], [0, 24], color="#999", lw=.6, zorder=4)
a.plot([0, 6, 6, 0, 0], [0, 0, 4, 4, 0], [24] * 5, color="#999", lw=.6, zorder=4); a.set_box_aspect((6, 4, 4.4)); a.view_init(20, -58); a.set_axis_off(); a.set_xlim(0, 6); a.set_ylim(0, 4); a.set_zlim(0, 24)
for z_ in (0, 6, 12, 18, 24): a.text(6.25, 0, z_, f"{z_}:00", fontsize=8.5, va="center")
for i, l in enumerate(["Morning cluster, moving", "Midday cluster, fixed", "Evening cluster, moving", "Scattered events"]): f.text(.05, .93 - .06 * i, l, fontsize=8.5, va="center"); a.figure.lines.append(Line2D([.03], [.93 - .06 * i], marker="o", ms=5, color=c3[i], mec="none", transform=f.transFigure))
save(f, "m-stcube"); print({k: v for k, v in issues.items() if k[2:] in "footprints landuse suitability locator terrainlines globe projections stcube"})
base(); ins = (bi[:, 0] > 0) & (bi[:, 0] < 6) & (bi[:, 1] > 0) & (bi[:, 1] < 4); dn = np.zeros(XX.shape); bi2 = bi[ins]; np.add.at(dn, (((4 - bi2[:, 1]) / 4 * 239).astype(int), (bi2[:, 0] / 6 * 359).astype(int)), 1); dn = gaussian_filter(dn, 7); dn /= dn.max(); r = np.random.default_rng(3); core = np.exp(-((XX - 3.3) ** 2 + (YY - 1.55) ** 2) / (2 * 1.1**2)); LST = 31 + 4 * dn + 4.5 * core - 6.5 * gaussian_filter(pm * 1., 5) - 9 * gaussian_filter(wm * 1., 5) + 6 * gaussian_filter(r.normal(size=XX.shape), 4) + r.normal(0, .35, XX.shape)

LSTm = np.ma.masked_where(wm, LST); f, a = canvas(0, .15, 1, .85); tm = plt.get_cmap("inferno"); im = a.imshow(LSTm, extent=ex, cmap=tm, vmin=np.quantile(LST[~wm], .01), vmax=np.quantile(LST[~wm], .995), interpolation="nearest", aspect="auto"); poly(a, water, fc="#DCE6EC", ec="none", zorder=2); a.add_collection(LineCollection([seg(d) for *_, d in ED if d["k"] == 3], colors="w", lw=.5, alpha=.45, zorder=3)); a.set_xlim(0, 6); a.set_ylim(.1, 3.9); a.text(3.5, 2.8, "Park", color="w", ha="center", va="center", fontsize=10, fontweight="bold", path_effects=halo(1.8, "#0008"), zorder=5); a.text(.75, .32, "Bay", color="#4A7A95", fontstyle="italic", ha="center", va="center", fontsize=10, zorder=5); bar(a, 4.75, .25, 1, "1 km", c="w", path_effects=halo(1.8, "#0008")); cx_ = f.add_axes([.42, .085, .5, .04]); cb = f.colorbar(im, cax=cx_, orientation="horizontal", extend="both", ticks=[24, 28, 32, 36, 40]); cb.outline.set_visible(False); cx_.tick_params(length=2, pad=1.5, labelsize=9); f.text(.03, .075, "Surface temperature, °C", fontsize=9, va="center"); save(f, "m-raster")

# land use
r = np.random.default_rng(19); bcn = np.array([b.centroid.coords[0] for b in blocks]); d1 = np.hypot(*(bcn - cc).T); dw = np.array([b.distance(water) for b in blocks]); art = unary_union([d["g"] for *_, d in ED if d["k"] == 3]); da = np.array([b.distance(art) for b in blocks]); sc_ = np.c_[1.6 - d1 * .95, .5 - 5 * da + .25 * (d1 < 2.2), .55 + .1 * d1, .35 + .22 * d1 * 0 + .15 * (d1 > 1.2), .9 - 6 * dw + .9 * (bcn[:, 0] < 2.6) * (bcn[:, 1] < 1.6) - .4, -.05 + .0 * d1] + r.gumbel(0, .28, (len(blocks), 6)); lu = sc_.argmax(1); LC_ = ["#D1495B", "#EDAE49", "#F6E3A1", "#C98B5B", "#8E7CC3", "#5B8DB8"]; LL = ["Commercial", "Mixed use", "Low-rise homes", "Apartments", "Industrial", "Civic"]; f, a = canvas(0, 0, .72, 1); city(a, land="#FFFFFF", park="#A9D08E", wat="#CFE3EE", only=()); a.add_collection(PolyCollection([np.array(b.exterior.coords) for b in blocks], fc=[LC_[k] for k in lu], ec="w", lw=.5, zorder=3)); a.set_aspect("equal"); a.set_xlim(1.1, 5.42); a.set_ylim(0, 4); bar(a, 4.2, .14, 1, "1 km", path_effects=halo(3)); ar = np.array([sum(b.area for b, k in zip(blocks, lu) if k == i) for i in range(6)] + [parkU.area]); ar = 100 * ar / ar.sum(); f.text(.745, .92, "Land use", fontsize=10.5, fontweight="bold", va="center")
for i, (c_, l) in enumerate(zip(LC_ + ["#A9D08E"], LL + ["Park"])): f.patches.append(Rectangle((.745, .805 - .078 * i), .03, .05, transform=f.transFigure, fc=c_)); f.text(.785, .83 - .078 * i, l, fontsize=9, va="center")
b = f.add_axes([.745, .14, .235, .045]); l0 = 0
for c_, q in zip(LC_ + ["#A9D08E"], ar): b.barh(0, q, left=l0, color=c_, height=1); l0 += q
b.axis("off"); b.set_xlim(0, 100); f.text(.745, .09, "Share of area", fontsize=8.5, va="center", color="#555"); save(f, "m-landuse")
# suitability
Gd = lambda z_: (z_ - z_.min()) / np.ptp(z_); dart = Gd(-gaussian_filter(np.random.default_rng(1).normal(size=XX.shape), 28)); hot = Gd(LST - 0); hot = Gd(gaussian_filter(LST, 6)); ds = Gd(gaussian_filter(dn, 10) + .6 * core); dart = Gd(-gaussian_filter(np.random.default_rng(6).normal(size=XX.shape), 40)); SU = .5 * hot + .3 * ds + .2 * dart; SU = Gd(np.where(wm | pm, np.nan, SU)[~(wm | pm)]) if False else SU; bad = wm | pm; SU = (SU - SU[~bad].min()) / (SU[~bad].max() - SU[~bad].min()); f = plt.figure(figsize=(W, H)); gc = LinearSegmentedColormap.from_list("g", ["#F5F5EC", "#B9D8A6", "#4F9E6E", "#134E3A"])
for i, (z_, t2, cm3) in enumerate([(hot, "Heat × 0.5", "OrRd"), (ds, "Density × 0.3", "PuBu"), (dart, "Need × 0.2", "BuPu")]): a = add(f, .015, .70 - .315 * i, .24, .24); a.imshow(z_, cmap=cm3, extent=ex, aspect="auto"); f.text(.135, .965 - .315 * i, t2, ha="center", va="center", fontsize=9); 
f.text(.285, .5, "→", fontsize=18, ha="center", va="center"); a = add(f, .32, .13, .665, .79); a.imshow(np.ma.masked_where(bad, SU), cmap=gc, vmin=0, vmax=1, extent=ex, aspect="auto"); poly(a, water, fc="#DCE6EC", ec="none", zorder=2); poly(a, parks, fc="#D9DBDD", ec="none", zorder=2); th_ = np.quantile(SU[~bad], .95); a.contour(np.linspace(0, 6, 360), np.linspace(4, 0, 240), gaussian_filter(np.where(bad, 0, SU), 2), [th_], colors=R, linewidths=1.6, zorder=5); a.set_xlim(0, 6); a.set_ylim(0, 4); f.text(.32, .965, "Priority for new shade", fontsize=10, fontweight="bold", va="center"); b = f.add_axes([.4, .065, .22, .035]); b.imshow(np.linspace(0, 1, 100)[None], cmap=gc, aspect="auto"); b.axis("off"); f.text(.39, .08, "low", ha="right", va="center", fontsize=9); f.text(.63, .08, "high", va="center", fontsize=9); f.text(.735, .08, "Top 5% of area", fontsize=9, va="center"); f.lines.append(Line2D([.695, .725], [.08, .08], color=R, lw=1.8, transform=f.transFigure)); save(f, "m-suitability")

r2 = np.random.default_rng(44); n1_, n2_ = 46, 480; Zr = sum(gaussian_filter(r2.normal(size=(n1_ * 5, n2_)), (s_ * .8, s_)) * s_ * q for s_, q in ((60, 1.3), (26, .8), (10, .45), (3, .15)))[::5]; Zr = (Zr - Zr.min()) / np.ptp(Zr); xr = np.linspace(0, 12, n2_); f, a = canvas(0, .12, 1, .88); tl = LinearSegmentedColormap.from_list("t", ["#2D7F78", "#8DB255", "#E0B04A", "#B4532A", "#6B2737"])
for i in range(n1_): y_ = (n1_ - i) + Zr[i] * 15; pt_ = np.c_[xr, y_]; a.fill_between(xr, y_, -5, color="w", zorder=i * 2); a.add_collection(LineCollection(np.stack([pt_[:-1], pt_[1:]], 1), colors=tl(Zr[i][:-1]), lw=1.5, zorder=i * 2 + 1))
a.set_ylim(1, n1_ + 18); a.set_xlim(0, 12); b = f.add_axes([.3, .075, .4, .035]); b.imshow(np.linspace(0, 1, 100)[None], cmap=tl, aspect="auto"); b.axis("off"); f.text(.29, .092, "Elevation  200 m", ha="right", va="center", fontsize=9); f.text(.71, .092, "1,400 m", va="center", fontsize=9); save(f, "m-terrainlines")
ft = lambda *n_: next((x for x in n_ if x in {q.name for q in mpl.font_manager.fontManager.ttflist}), 'DejaVu Sans')
cy = shapely.make_valid(ext.difference(water)); r = np.random.default_rng(9); pq = r.uniform([0, 0], [6, 4], (46, 2))
for _ in range(5): vv_ = [g.intersection(ext) for g in voronoi_polygons(MultiPoint(pq), extend_to=ext).geoms]; pq = np.array([g.centroid.coords[0] for g in vv_])
zon = [g.difference(water) for g in vv_]; zv = field(pq, 5, 14, .25); zk = np.digitize(zv, [-.9, -.3, .3, .9])
noise = lambda s_, sd_, sh=(400, 600): (lambda q: (q - q.min()) / np.ptp(q))(gaussian_filter(np.random.default_rng(sd_).normal(size=sh), s_))
L0 = dict(bg="#FFFFFF", land="#F6F6F4", wat="#D8E1E8", park="#E7EEE3", st=["#FFFFFF", "#FFFFFF", "#FFFFFF"], cas="#D5D6D8", w=(.6, 1.2, 2.2), bld=None, hw="#FFFFFF", hww=3.2, tx="#4A5058", tw="#7C98AA", hl="#F6F6F4", font="Inter", ramp=["#EAF2F8", "#BCD6E8", "#7FB2D5", "#3F7FB5", "#1B4B82"], ac="#D1482F", ec="#FFFFFF", caps=False, fst="normal")
LK = {
 "light": {},
 "dark": dict(bg="#14181F", land="#1D232C", wat="#0E1217", park="#212B2A", st=["#2C3440", "#38424F", "#4A5766"], cas=None, hw="#5B6A7C", tx="#C6CFDA", tw="#5F7488", hl="#1D232C", ramp=["#23405A", "#2C6E8F", "#3FA0A8", "#8FD19E", "#F4F1A1"], ac="#FFB347", ec="#14181F"),
 "ink": dict(land="#FFFFFF", wat="#111111", park="#FFFFFF", st=["#111"] * 3, cas=None, w=(.35, .9, 2.0), hw="#111", hww=3.6, tx="#111", tw="#FFF", hl="#FFF", ramp=["#FFFFFF", "#CCCCCC", "#969696", "#555555", "#111111"], ac="#E4002B", ec="#111", font=ft("Archivo Black", "Inter"), hp="...."),
 "atlas": dict(land="#FBF3D9", wat="#A9D6EE", park="#A8D5A0", st=["#E8D9B0", "#E8B64C", "#D9603B"], cas=None, w=(.6, 1.3, 2.2), hw="#B3261E", tx="#3A2E1F", tw="#2B6C96", hl="#FBF3D9", ramp=["#FBE9A7", "#F7C46C", "#EE9549", "#D55F33", "#9C2F24"], ac="#7B3FA0", ec="#8A7A56", font=ft("Fira Sans", "Inter"), coast="#4F9CC6"),
 "topo": dict(land="#FAF8F0", wat="#BFE0EE", park="#CFE5BE", st=["#B9B4A6", "#8C877A", "#E08A3C"], cas=None, w=(.5, .9, 1.9), hw="#C8452E", tx="#2B2B2B", tw="#2D7FA6", hl="#FAF8F0", ramp=["#EEF3D2", "#C9DDA0", "#E4CE8B", "#C99A62", "#8E5E3B"], ac="#C8452E", ec="#8C877A", font=ft("Fira Sans", "Inter"), cont="#B5763A", grid="#9BB8C8", bld="#CFC8B8"),
 "vintage": dict(bg="#EADCBD", land="#EEE1C3", wat="#C9CDB4", park="#D3CC9A", st=["#A88F68", "#7D6442", "#5C4527"], cas=None, w=(.35, .8, 1.5), hw="#7A2E1D", hww=2, tx="#4A351E", tw="#5D6B52", hl="#EEE1C3", ramp=["#EFE0BC", "#D9BE8D", "#BF9562", "#96663E", "#643C22"], ac="#8C2F1B", ec="#6B5334", font="Cardo", coast="#6B5334", paper=.10),
 "blueprint": dict(bg="#143D73", land="#143D73", wat="#1B4C8C", park="#143D73", st=["#6F97C9", "#A9C6E8", "#FFFFFF"], cas=None, w=(.35, .8, 1.4), hw="#FFFFFF", hww=1.8, tx="#FFFFFF", tw="#A9C6E8", hl="#143D73", ramp=["#1D4F92", "#3E70B2", "#6E97CC", "#A7C2E4", "#F2F7FD"], ac="#FFD84D", ec="#CFE0F5", font=ft("Share Tech Mono", "Anonymous Pro"), grid="#2D5C99", coast="#CFE0F5", hp="////", caps=True),
 "news": dict(bg="#FFFFFF", land="#EFEDE8", wat="#FFFFFF", park="#E4E6DC", st=["#FFFFFF", "#FFFFFF", "#D9D5CC"], cas=None, w=(.7, 1.0, 1.4), hw="#C9C4B8", hww=1.8, tx="#222222", tw="#8FA3AE", hl="#EFEDE8", ramp=["#F7E6DC", "#EDBBA0", "#DD8666", "#BE4A3A", "#7F1D27"], ac="#BE2F2A", ec="#FFFFFF", font=ft("Fira Sans", "Inter"), bold=True),
 "watercolor": dict(bg="#FCFAF5", land="#F7F0E1", wat="#8FC3D8", park="#A9C98C", st=["#E8D9C3", "#E3B98F", "#D98C6A"], cas=None, w=(.8, 1.6, 2.8), hw="#C96A54", tx="#4B4038", tw="#FFFFFF", hl="#F7F0E1", ramp=["#F7E3C8", "#EFC09A", "#DE9478", "#B96F7E", "#7B5A86"], ac="#3F6E8C", ec="#FCFAF5", font=ft("IM FELL English", "IM Fell English", "Cardo"), wc=True),
 "satellite": dict(bg="#1E261E", land="#4D5745", wat="#173247", park="#2F4B2C", st=["#A7A79A", "#C9C8BC", "#F4F1E4"], cas=None, w=(.3, .7, 1.2), hw="#FFE9A8", hww=1.6, tx="#FFFFFF", tw="#BFD8E8", hl="#1a1f18", ramp=["#FFFFB2", "#FECC5C", "#FD8D3C", "#F03B20", "#BD0026"], ac="#00E5FF", ec="#FFFFFF", sat=True, bold=True),
 "minimal": dict(land="#FFFFFF", wat="#EEF1F3", park=None, st=["#DDDDDD", "#BBBBBB", "#888888"], cas=None, w=(.35, .5, .8), hw="#444444", hww=1, tx="#222222", tw="#9AA7B0", hl="#FFFFFF", ramp=["#F4F4F4", "#D9DDE1", "#AEB8C2", "#6F8193", "#2F4A66"], ac="#E63946", ec="#FFFFFF", font=ft("Inter Light", "Inter")),
 "neon": dict(bg="#07060F", land="#0B0A18", wat="#05040B", park="#0B0A18", st=["#2A2160", "#5B3FC4", "#FF4FA3"], cas=None, w=(.4, .8, 1.5), hw="#FFD166", hww=1.8, tx="#F2EEFF", tw="#5F58A0", hl="#07060F", ramp=["#1C1446", "#4B2A8C", "#9B2FAE", "#F0508A", "#FFD166"], ac="#37F0E0", ec="#07060F", glow=True, caps=True, font=ft("DM Sans", "Inter")),
 "planning": dict(land="#FFFDF8", wat="#CDE8F2", park="#BFE3B4", st=["#FFFFFF"] * 3, cas="#CFC8BB", w=(.8, 1.6, 2.8), bld="#F1DDC2", hw="#F6B8A4", tx="#5B4B49", tw="#5E9AB5", hl="#FFFDF8", ramp=["#FCEFD3", "#F9D8A8", "#F5B895", "#E394A6", "#A87BB5"], ac="#EF7F63", ec="#FFFFFF", font=ft("DM Sans", "Inter"), trees=True),
 "hand": dict(bg="#FFFDF6", land="#FFFDF6", wat="#BFDDEB", park="#CFE5B8", st=["#C9C2B3", "#8C8577", "#4A463E"], cas=None, w=(.6, 1.0, 1.7), hw="#D9793B", hww=2.6, tx="#33302A", tw="#3E7694", hl="#FFFDF6", ramp=["#FFF3C9", "#FFD98A", "#F8AF62", "#E57F55", "#B5524F"], ac="#C8385A", ec="#4A463E", font=ft("Patrick Hand", "Comic Relief"), sk=True, coast="#4A463E", fsz=1.18),
 "print": dict(land="#FFFFFF", wat="#E2E2E2", park="#FFFFFF", st=["#BDBDBD", "#8A8A8A", "#444444"], cas=None, w=(.4, .8, 1.6), hw="#000000", hww=2.2, tx="#000000", tw="#666666", hl="#FFFFFF", ramp=["#FFFFFF", "#DDDDDD", "#AAAAAA", "#6E6E6E", "#222222"], ac="#000000", ec="#444444", font=ft("Gelasio", "Caladea"), hp="....", hr=["", "....", "////", "", ""], coast="#444444")}
def style_city(a, s, small=False):
    a.set_xlim(0, 6); a.set_ylim(0, 4); a.set_aspect("equal"); a.add_patch(Rectangle((-1, -1), 8, 6, fc=s["land"], ec="none", zorder=0))
    if s.get("grid"): [a.plot([x, x], [0, 4], color=s["grid"], lw=.35, zorder=.3) for x in np.arange(0, 6.1, .5)]; [a.plot([0, 6], [y, y], color=s["grid"], lw=.35, zorder=.3) for y in np.arange(0, 4.1, .5)]
    if s.get("cont"): a.contour(np.linspace(0, 6, 450), np.linspace(0, 4, 300), np.ma.masked_where(shapely.contains_xy(water, *np.meshgrid(np.linspace(0, 6, 450), np.linspace(0, 4, 300))), Zt), range(300, 1240, 60), colors=s["cont"], linewidths=.55, alpha=.85, zorder=1.45)
    if s.get("sat"):
        bs_ = np.stack([.30 + .16 * noise(1.2, 1) + .10 * noise(9, 2), .34 + .15 * noise(1.2, 1) + .12 * noise(9, 2), .25 + .14 * noise(1.2, 1) + .05 * noise(9, 3)], -1); wq_ = shapely.contains_xy(water, *np.meshgrid(np.linspace(0, 6, 600), np.linspace(4, 0, 400))); pq_ = shapely.contains_xy(parkU, *np.meshgrid(np.linspace(0, 6, 600), np.linspace(4, 0, 400))); bs_[pq_] = np.stack([.12 + .12 * noise(1.5, 5), .24 + .14 * noise(1.5, 5), .10 + .08 * noise(1.5, 5)], -1)[pq_]; bs_[wq_] = np.stack([.05 + .03 * noise(6, 7), .15 + .05 * noise(6, 7), .22 + .06 * noise(6, 7)], -1)[wq_]; a.imshow(np.clip(bs_, 0, 1), extent=ex, zorder=.6); r = np.random.default_rng(5); a.add_collection(PolyCollection([np.array(p.exterior.coords) for p in bl], fc=[(q, q * .97, q * .9) for q in r.uniform(.45, .86, len(bl))], ec="none", zorder=1.4)); a.add_collection(PolyCollection([np.array(p.exterior.coords) + [.012, -.012] for p in bl], fc="#0008", ec="none", zorder=1.3))
    else:
        if s["park"]: poly(a, parks, fc=s["park"], ec=s.get("coast", "none") if s.get("sk") else "none", lw=.9, zorder=1)
        if s.get("hp"): poly(a, parks, fc="none", ec=s["st"][2], hatch=s["hp"], lw=.6, zorder=1.05)
        poly(a, water, fc=s["wat"], ec=s.get("coast", "none"), lw=.9, zorder=1.1)
        if s.get("coast") and not s.get("sk") and s["font"] != ft("Share Tech Mono", "Anonymous Pro") and s["land"] != "#FFFFFF":
            for q in (.05, .1): poly(a, water.buffer(-q), fc="none", ec=s["coast"], lw=.4, alpha=.7, zorder=1.15)
        if s["bld"]: a.add_collection(PolyCollection([np.array(p.exterior.coords) for p in bl], fc=s["bld"], ec="none", zorder=1.3))
    for k in (1, 2, 3):
        g_1 = [np.array(d["g"].coords) for *_, d in ED if d["k"] == k]
        if s["cas"]: a.add_collection(LineCollection(g_1, colors=s["cas"], lw=s["w"][k - 1] + 1, zorder=1.5, capstyle="round"))
        if s.get("glow") and k > 1: [a.add_collection(LineCollection(g_1, colors=s["st"][k - 1], lw=s["w"][k - 1] + q, alpha=.07, zorder=1.55, capstyle="round")) for q in (2, 4, 7)]
        a.add_collection(LineCollection(g_1, colors=s["st"][k - 1], lw=s["w"][k - 1], zorder=1.6 + k / 10, capstyle="round"))
    if s["cas"]: a.plot(*hc.T, color=s["cas"], lw=s["hww"] + 1.2, zorder=1.95)
    if s.get("glow"): [a.plot(*hc.T, color=s["hw"], lw=s["hww"] + q, alpha=.08, zorder=1.96) for q in (3, 6, 10)]
    a.plot(*hc.T, color=s["hw"], lw=s["hww"], zorder=2)
    if s.get("trees"): r = np.random.default_rng(3); tr_ = np.array([p for p in r.uniform([0, 0], [6, 4], (2600, 2)) if parkU.buffer(-.03).contains(Point(p))]); a.scatter(*tr_.T, s=22, color="#8CC581", ec="#6FAE66", lw=.4, zorder=1.4)
def look(k):
    s = {**L0, **LK[k]}; base(**{"font.family": s["font"], "text.color": s["tx"]}); z_ = s.get("fsz", 1); sk = dict(sketch_params=(1.0, 60, 12)) if s.get("sk") else {}
    if s.get("sk"): mpl.rcParams["path.sketch"] = (1.4, 70, 14)
    C_ = (lambda t: t.upper()) if s["caps"] else (lambda t: t); wt = "bold" if s.get("bold") else "normal"; hal = [pe.withStroke(linewidth=2.6, foreground=s["hl"])]
    f, a = canvas(fc=s["bg"]); style_city(a, s); dk = s.get("sk") and mpl.rcParams.update({"path.sketch": None})
    if s.get("wc"):
        f.canvas.draw(); im = np.asarray(f.canvas.buffer_rgba())[..., :3].astype(float) / 255; hh, ww = im.shape[:2]; plt.close(f); dx_, dy_ = [(noise(q, sd_, (hh, ww)) - .5) * 16 for q, sd_ in ((9, 1), (9, 2))]; yy_, xx_ = np.mgrid[:hh, :ww]; im = im[np.clip(yy_ + dy_, 0, hh - 1).astype(int), np.clip(xx_ + dx_, 0, ww - 1).astype(int)]; sm_ = np.stack([gaussian_filter(im[..., q], 1.5) for q in range(3)], -1); ed_ = np.abs(np.stack([gaussian_filter(im[..., q], 1.2) - gaussian_filter(im[..., q], 4) for q in range(3)], -1)).sum(-1, keepdims=True); im = np.clip(sm_ * (1 - .45 * ed_) * (.9 + .14 * noise(14, 4, (hh, ww))[..., None]) + .05 * (noise(1, 6, (hh, ww))[..., None] - .5) + .03, 0, 1); f, a = canvas(fc=s["bg"]); a.imshow(im, extent=ex, zorder=0); a.set_xlim(0, 6); a.set_ylim(0, 4)
    if s.get("paper"): q = noise(1.2, 8)[..., None] * .5 + noise(30, 9)[..., None] * .5; a.imshow(np.concatenate([np.zeros((400, 600, 3)) + [.35, .22, .08], q * s["paper"] * 2.2], -1), extent=ex, zorder=2.5); a.add_patch(Rectangle((.07, .07), 5.86, 3.86, fc="none", ec=s["tx"], lw=1.6, zorder=8)); a.add_patch(Rectangle((.12, .12), 5.76, 3.76, fc="none", ec=s["tx"], lw=.5, zorder=8))
    for t2, x, y, fs, ro, wa in [("Northside", 2.15, 3.62 if k != "vintage" else 3.6, 10.5, 0, 0), ("Old Park", 3.52, 2.78, 9.5, 0, 0), ("Market Quarter", 4.9, 1.95, 10.5, 0, 0), ("South Bank", 2.2, 1.45, 10.5, 0, 0), ("Harbor", 3.4, .42, 10.5, 0, 0), ("River Lune", 1.3, 2.62, 9.5, -8, 1), ("Bay", .72, .28, 9.5, 0, 1)]: a.text(x, y, C_(t2), fontsize=fs * z_ * (.86 if s["caps"] else 1), rotation=ro, color=s["tw"] if wa else s["tx"], ha="center", va="center", fontweight=wt if not wa else "normal", fontstyle="italic" if wa and s["font"] not in (ft("Patrick Hand", "x"), ft("Share Tech Mono", "x"), ft("IM FELL English", "x")) else "normal", path_effects=hal if not wa else None, zorder=9)
    for x, y in [(1.6, 1.05), (3.05, 1.75), (4.25, 2.1), (5.2, 2.75), (2.5, 3.1)]: a.scatter(x, y, s=48, marker="o", color=s["ac"], ec=s["hl"], lw=1.3, zorder=9)
    bar(a, 4.75, .2, 1, "1 km", c=s["tx"], fs=9 * z_, path_effects=hal); save(f, "t-" + k)
    # strip
    f = plt.figure(figsize=(W, 1.8), facecolor=s["bg"]); a = add(f, .015, .06, .4, .88); a.set_xlim(0, 6); a.set_ylim(0, 4); a.set_aspect("equal"); poly(a, ext, fc=s["wat"], ec="none")
    if s.get("sk"): mpl.rcParams["path.sketch"] = (1.2, 60, 12)
    for g, q in zip(zon, zk): poly(a, g, fc=s["ramp"][q], ec=s["ec"], lw=.6, zorder=2, **({"hatch": s["hr"][q]} if s.get("hr") else {}))
    b = add(f, .42, .06, .3, .88); b.set_xlim(.7, 5.3); b.set_ylim(0, 4); b.set_aspect("equal"); b.set_adjustable("datalim"); poly(b, unary_union(zon), fc=s["land"], ec=s["ec"] if s["ec"].upper() not in ("#FFFFFF", s["bg"].upper()) else s["wat"], lw=.7); h0 = np.array([3.2, 1.7]); tg = np.array([[1.3, 3.2], [2.5, 3.5], [4.6, 3.3], [5.0, 2.2], [4.7, .9], [2.3, .7], [1.1, 1.2]]); wv = [3.2, 1.5, 4.2, 2.2, 1.1, 2.7, 1.6]
    for q, w_ in zip(tg, wv): p = arc(h0, q, .18); b.plot(*p.T, color=s["ac"], lw=w_, alpha=.75, solid_capstyle="round", zorder=4); b.scatter(*q, s=14 * w_, color=s["ramp"][3], ec=s["hl"], lw=.8, zorder=5)
    b.scatter(*h0, s=95, color=s["ac"], ec=s["hl"], lw=1.3, zorder=6)
    c_ = add(f, .74, .06, .25, .88); c_.set_xlim(0, 1); c_.set_ylim(0, 1); c_.text(0, .9, C_("Visits per 100"), fontsize=9 * z_ * (.86 if s["caps"] else 1), va="center", fontweight="bold" if s["font"] in ("Inter", "Fira Sans", "DM Sans") else "normal")
    for q in range(5): c_.add_patch(Rectangle((0, .7 - .12 * q), .15, .095, fc=s["ramp"][4 - q], ec=s["ec"] if s["ec"].upper() != s["bg"].upper() else "#8888", lw=.5, hatch=s["hr"][4 - q] if s.get("hr") else None)); c_.text(.21, .748 - .12 * q, ["over 60", "45 to 60", "30 to 45", "15 to 30", "under 15"][q], fontsize=8.5 * z_, va="center")
    c_.plot([0, .15], [.09, .09], color=s["ac"], lw=3.2, alpha=.75); c_.text(.21, .09, "trips", fontsize=8.5 * z_, va="center"); mpl.rcParams["path.sketch"] = None; save(f, "u-" + k)
for k in LK: look(k)
base(); print({k: v for k, v in issues.items() if k[0] in "tu"})