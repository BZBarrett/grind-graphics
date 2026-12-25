"""Twenty conceptual diagrams. Returns OUT {name: svg}."""
import math, random
import numpy as np
from diagrams import svg, T, R, B, A, P, C, INK, BLUE, ORG, GRN, RED, PUR, GREY
OUT = {}
E = lambda x, y, a, b, f="#fff", s="none", w=2, ex="": f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{w}" {ex}/>'
# 1 nested levels
b = ""
for (n, rx, ry, f, c) in [("Policy and climate", 440, 292, "#EAF1FB", BLUE), ("Neighborhood", 352, 236, "#D6E4F7", BLUE), ("Workplace and school", 264, 180, "#BFD5F1", BLUE), ("Family and friends", 178, 124, "#9FBFE8", BLUE), ("Person", 92, 68, BLUE, BLUE)]:
    b += E(480, 612-ry, rx, ry, f, "#fff", 3)+T(480, 612-2*ry+(48 if n != "Person" else ry), n, 25, "#fff" if n == "Person" else "#1D3B6E", w=700)
OUT["nested"] = svg(b)
# 2 iceberg
b = R(0, 0, 960, 214, "#EFF6FB", r=0)+R(0, 214, 960, 426, "#2E6A97", r=0)+R(0, 420, 960, 220, "#235579", r=0)
b += P("M318 214L372 122L430 142L484 60L548 120L590 104L650 214Z", "#fff", "#B7CBDA", 2)+P("M484 60L510 140L470 214H318L372 122L430 142Z", "#E3EEF6")+P("M236 214H716L770 330L700 470L560 596L470 604L330 510L214 356Z", "#A9CCE3")+P("M236 214H470L500 380L470 604L330 510L214 356Z", "#8DB9D6")
b += P("M0 214H960", s="#fff", w=4)+T(484, 178, "Trips we count", 26, INK, w=700)+T(486, 282, "Trips never made", 27, "#0E3350", w=700)+T(486, 356, "Fear of traffic|or harassment", 24, "#0E3350")+T(486, 440, "Cost and time", 24, "#0E3350")+T(490, 506, "Social norms", 24, "#0E3350")
b += T(26, 180, "Visible in data", 25, "#235579", "start", 700)+T(26, 252, "Hidden", 25, "#fff", "start", 700)
OUT["iceberg"] = svg(b)
# 3 venn
mb = 'style="mix-blend-mode:multiply"'; b = C(480, 226, 178, "#BFD5F1", ex=mb)+C(366, 414, 178, "#F8D3AE", ex=mb)+C(594, 414, 178, "#BFE2D0", ex=mb)
b += T(480, 130, "Accurate", 28, BLUE, w=700)+T(270, 490, "Explainable", 28, "#9A4E17", w=700)+T(688, 490, "Affordable", 28, "#1F6152", w=700)+C(480, 356, 56, INK)+T(480, 356, "Usable|model", 23, "#fff", w=700)+T(376, 296, "audit", 22)+T(584, 296, "scale", 22)+T(480, 500, "teach", 22)
OUT["venn"] = svg(b)
# 4 typology 2x2
b = ""; x0, y0, s = 200, 40, 262
for i, (t, d, f, c) in enumerate([("Coping", "hot, but has means", "#FCEFE5", ORG), ("At risk", "hot and few means", "#F6D5D3", RED), ("Secure", "cool, has means", "#E9F4EF", GRN), ("Latent risk", "cool now, few means", "#EEF1F5", GREY)]):
    x, y = x0+(i % 2)*(s+90), y0+(i//2)*(s-10); b += R(x, y, s+82, s-18, f, r=10)+T(x+(s+82)/2, y+48, t, 29, c, w=800)+T(x+(s+82)/2, y+88, d, 22, INK)
rn = random.Random(5)
for cx, cy, n, c in [(370, 224, 6, ORG), (724, 226, 11, RED), (370, 474, 8, GRN), (724, 474, 5, GREY)]: b += "".join(C(round(cx+rn.uniform(-120, 120)), round(cy+rn.uniform(-44, 34)), 8, c, "#fff", 1.5) for _ in range(n))
b += A("M178 536V40", INK, 3.4)+A("M200 558H896", INK, 3.4)+T(540, 594, "Fewer resources to adapt", 26, INK, w=700)+f'<g transform="rotate(-90 136 290)">{T(136, 290, "More heat exposure", 26, INK, w=700)}</g>'
OUT["typology"] = svg(b)
# 5 causal loop
nd = lambda x, y, t, c=INK: T(x, y, t, 27, c, w=700)
b = nd(480, 320, "Outdoor|heat", RED)+nd(170, 130, "Air|conditioning")+nd(170, 510, "Waste|heat")+nd(790, 130, "Tree|planting", GRN)+nd(790, 510, "Shade", GRN)
b += A("M424 280Q340 150 258 132", INK, 4)+A("M128 180Q70 320 126 460", INK, 4)+A("M236 512Q360 500 430 370", INK, 4)+A("M536 280Q620 150 716 132", INK, 4)+A("M836 180Q890 320 822 478", INK, 4)+A("M744 512Q600 500 530 370", BLUE, 4)
pm = lambda x, y, t, c=INK: C(x, y, 19, "#fff", c, 2.6)+T(x, y, t, 27, c, w=700)
b += pm(292, 104, "+")+pm(92, 440, "+")+pm(396, 414, "+")+pm(676, 104, "+")+pm(872, 446, "+")+pm(566, 414, "−", BLUE)
for x, t, c, sw in [(246, "R", RED, 1), (716, "B", BLUE, 0)]: b += A(f"M{x-34} 340A40 40 0 1 1 {x+36} 338" if sw == 0 else f"M{x+34} 340A40 40 0 1 0 {x-36} 338", c, 4)+T(x, 322, t, 34, c, w=800)
b += T(246, 392, "reinforcing", 22, RED)+T(716, 392, "balancing", 22, BLUE)
OUT["causalloop"] = svg(b)
# 6 theory of change
b = ""; late = ""; col = [("Inputs", "#EEF1F5", GREY, ["Funding", "Tree crews"]), ("Activities", "#EAF1FB", BLUE, ["Plant trees", "Train residents"]), ("Outputs", "#E3F1F0", "#1F7A78", ["2,000 trees", "40 stewards"]), ("Outcomes", "#E9F4EF", GRN, ["Cooler streets", "More walking"]), ("Impact", "#FCEFE5", ORG, ["Better health"])]
for i, (n, f, c, it) in enumerate(col):
    x = 14+i*188; b += R(x, 40, 178, 420, f, r=14)+T(x+89, 76, n, 25, c, w=800); ys = [180, 340] if len(it) == 2 else [260]
    for t, y in zip(it, ys): b += B(x+12, y-46, 154, 92, t.replace(" ", "|", 1), "#fff", c, 23)
    if i < 3: late += A(f"M{x+166} 180H{x+196}", INK, 3)+A(f"M{x+166} 340H{x+196}", INK, 3)
b += late+A("M742 180Q764 182 774 218", INK, 3)+A("M742 340Q764 338 774 298", INK, 3)
b += A("M296 384V520", GREY, 2.4, ex='stroke-dasharray="4 6"')+A("M672 384V520", GREY, 2.4, ex='stroke-dasharray="4 6"')+R(130, 526, 330, 82, "#fff", GREY, 2, 8, 'stroke-dasharray="7 6"')+T(295, 567, "Assumes residents|have time to join", 22)+R(506, 526, 330, 82, "#fff", GREY, 2, 8, 'stroke-dasharray="7 6"')+T(671, 567, "Assumes trees survive|the first summers", 22)
OUT["theorychange"] = svg(b)
# 7 stability landscape
f = lambda x: 330-90*math.sin((x-60)/840*2*math.pi*1.0+math.pi/2+.0)*-1 if 0 else 0
xs = np.linspace(40, 920, 200); u = (xs-480)/440; y = 470-(-260*(u**4)*1.35+230*u**2-40*u)*-1; y = 300+(-(1.35*u**4-1.15*u**2+.16*u)*430)+0
d = "M"+"L".join(f"{a:.1f} {q:.1f}" for a, q in zip(xs, y)); Y = lambda x: float(np.interp(x, xs, y))
b = P(d+"L920 600L40 600Z", "#E8EEF5")+P(d, s=INK, w=5)
lx = xs[np.argmax(np.where(xs < 480, y, -9))]; rx = xs[np.argmax(np.where(xs > 480, y, -9))]; mx = xs[(xs > lx) & (xs < rx)][np.argmin(y[(xs > lx) & (xs < rx)])]
b += C(lx, Y(lx)-30, 27, BLUE)+C(rx, Y(rx)-30, 27, "none", GRN, 4, 'stroke-dasharray="7 6"')+A(f"M{lx+34} {Y(lx)-62}Q{mx} {Y(mx)-190} {rx-26} {Y(rx)-70}", RED, 5)+P(f"M{mx} {Y(mx)-10}V{Y(mx)+130}", s=RED, w=2.6, ex='stroke-dasharray="7 6"')+T(mx, Y(mx)+156, "Tipping point", 25, RED, w=700)
b += T(lx, 560, "Clear lake", 28, BLUE, w=800)+T(rx, 560, "Cloudy lake", 28, GRN, w=800)+T(mx, 60, "Nutrient pulse pushes the|system over the ridge", 25)
OUT["landscape"] = svg(b)
# 8 spectrum
b = '<rect x="60" y="292" width="840" height="34" rx="17" fill="url(#sp)"/>'
for i, (n, dn) in enumerate([("Manual", "Person does|everything"), ("Assist", "Tool suggests,|person acts"), ("Shared", "Both can|start or stop"), ("Supervised", "Tool acts,|person can veto"), ("Automatic", "Tool acts|alone")]):
    x = 96+i*192; up = i % 2 == 0; c = ["#2F5DA8", "#4C6FA8", "#7A6B8F", "#A7634B", "#C9692B"][i]; b += P(f"M{x} {292 if up else 326}V{232 if up else 386}", s=c, w=3)+C(x, 309, 15, "#fff", c, 6)+T(x, 206 if up else 412, n, 28, c, w=800)+T(x, 152 if up else 466, dn, 23)
b += T(60, 556, "Person decides", 27, BLUE, "start", 800)+T(900, 556, "Machine decides", 27, ORG, "end", 800)+A("M300 556H640", GREY, 3).replace("<path", '<path marker-start="url(#a)"')
OUT["spectrum"] = svg(b, '<linearGradient id="sp"><stop offset="0" stop-color="#2F5DA8"/><stop offset="1" stop-color="#C9692B"/></linearGradient>')
# 9 pyramid
b = ""; L = [("Systematic|reviews", "#1D3B6E", "#fff"), ("Randomized trials", "#2F5DA8", "#fff"), ("Cohort studies", "#6C92CB", "#fff"), ("Case-control studies", "#A9C2E4", INK), ("Case reports, expert opinion", "#D9E4F3", INK)]; ys = [36, 196, 296, 396, 496, 600]
for i, (t, f, c) in enumerate(L):
    w = lambda y: (y-36)/564*340; a, q = ys[i], ys[i+1]-7; b += P(f"M{400-w(a)} {a}H{400+w(a)}L{400+w(q)} {q}H{400-w(q)}Z", f)+T(400, (a+q)/2+(34 if i == 0 else 0), t if i else "Reviews", 24 if i else 22, c, w=700)
b += A("M850 590V50", INK, 4)+T(806, 330, "Less|risk of|bias", 26, INK, "end", 700).replace('text-anchor="end"', 'text-anchor="end"')
OUT["pyramid"] = svg(b)
# 10 gap bridge
b = R(0, 0, 960, 640, "#F4F8FB", r=0)+P("M0 300H300L282 360L306 430L270 520L292 640H0Z", "#CFDDF0")+P("M960 300H660L682 372L650 440L694 530L668 640H960Z", "#D5E9DF")+P("M0 300H300", s=BLUE, w=6)+P("M660 300H960", s=GRN, w=6)
b += "".join(P(f"M{300+i*36} {300-46*math.sin(math.pi*i/10):.1f}V300", s=ORG, w=3) for i in range(1, 10))+P("M300 300Q480 200 660 300", s=ORG, w=8)+P("M300 300H660", s=ORG, w=8)
b += T(150, 414, "Known", 24, BLUE, w=800)+T(140, 476, "Heat varies block|by block", 24)+T(816, 414, "Known", 24, GRN, w=800)+T(822, 476, "Heat harms|health", 24)+T(480, 160, "This study", 30, ORG, w=800)+T(480, 204, "links each person to street-level heat", 24)+T(480, 470, "Gap", 32, RED, w=800)+T(480, 528, "Who is exposed,|where and when?", 24)
OUT["gap"] = svg(b)
# 11 multi-scale zoom
b = P("M196 224L352 120V500L196 262Z", "#DCE6F4")+P("M506 298L668 120V500L506 344Z", "#FBE6D6")
rn = random.Random(3); m = R(30, 150, 270, 320, "#EEF3FA", BLUE, 3, 14)+"".join(R(46+i*31, 168+j*31, 24, 24, ["#B9CCE8", "#CFDCF0", "#9DB7DE", "#CFE3D3"][rn.randrange(4)], r=3) for i in range(8) for j in range(9) if rn.random() > .1)+R(170, 220, 34, 34, "none", ORG, 5, 3)
b += R(20, 120, 280, 380, "#EEF3FA", BLUE, 3, 14)+"".join(R(37+i*31, 138+j*31, 25, 25, ["#B9CCE8", "#CFDCF0", "#9DB7DE", "#CFE3D3"][rn.randrange(4)], r=3) for i in range(8) for j in range(11) if rn.random() > .08)+R(174, 224, 40, 40, "none", ORG, 5, 3)
b += R(340, 120, 280, 380, "#FFF7F0", ORG, 3, 14)+R(360, 140, 90, 120, "#E7C9A6", r=4)+R(360, 290, 90, 190, "#E7C9A6", r=4)+R(530, 140, 72, 150, "#E7C9A6", r=4)+R(530, 380, 72, 100, "#E7C9A6", r=4)+P("M490 120V500", s="#A9B0BA", w=46)+P("M490 130V500", s="#fff", w=3, ex='stroke-dasharray="16 14"')+"".join(C(x, y, 17, "#6FB37A") for x, y in [(456, 200), (456, 276), (524, 326), (456, 420), (524, 460)])+R(484, 300, 42, 42, "none", RED, 5, 3)
b += R(660, 120, 280, 380, "#FDF3F3", RED, 3, 14)+C(800, 228, 42, "#F0C3A0")+P("M728 470V360Q728 288 800 288Q872 288 872 360V470Z", "#D9665A")+R(778, 330, 44, 64, "#2B333D", r=8)+R(784, 338, 32, 44, "#9FD4F2", r=3)+"".join(P(f"M{x} 200q-14 -18 0 -36q14 -18 0 -36", s=RED, w=5, ex='stroke-linecap="round"') for x in (700, 900))
b += T(160, 76, "City", 32, BLUE, w=800)+T(480, 76, "Block", 32, ORG, w=800)+T(800, 76, "Person", 32, RED, w=800)+T(160, 548, "satellite, 30 m", 24)+T(480, 548, "street sensors, 1 m", 24)+T(800, 548, "wearable, 1 minute", 24)
OUT["zoom"] = svg(b)
# 12 space-time prism
iso = lambda x, y, z: (330+(x-y)*C30*42, 342+(x+y)*.5*42-z*40); C30 = math.cos(math.pi/6)
pt = lambda *a: "%.1f %.1f" % iso(*a); pl = lambda L: "M"+"L".join(pt(*q) for q in L)
b = P(pl([(0, 0, 0), (7, 0, 0), (7, 7, 0), (0, 7, 0)])+"Z", "#F0F3F7", "#B9C2CE", 2)+"".join(P(pl([(i, 0, 0), (i, 7, 0)]), s="#D5DBE3", w=1.4)+P(pl([(0, i, 0), (7, i, 0)]), s="#D5DBE3", w=1.4) for i in range(1, 7))
h, w_, sh = (2, 5.4), (5.6, 2.2), (3.2, 2.2)
rim = [(h[0]+(w_[0]-h[0])*.5+2.7*math.cos(t), h[1]+(w_[1]-h[1])*.5+2.7*math.sin(t)) for t in np.linspace(0, 2*math.pi, 60)]
top, bot = iso(*w_, 8.0), iso(*w_, 4.6); R_ = [iso(*w_, 6.3)]
el = [iso(w_[0]+1.5*math.cos(t), w_[1]+1.5*math.sin(t), 6.3) for t in np.linspace(0, 2*math.pi, 60)]; l = min(el); r_ = max(el)
b += P(f"M{bot[0]} {bot[1]}L{l[0]:.0f} {l[1]:.0f}L{top[0]} {top[1]}L{r_[0]:.0f} {r_[1]:.0f}Z", ORG, ORG, 2, 'fill-opacity=".2"')+P("M"+"L".join("%.1f %.1f" % q for q in el)+"Z", "none", ORG, 2, 'stroke-dasharray="6 5"')
for q, c, z in [(h, BLUE, 10), (w_, ORG, 10), (sh, GRN, 10)]: b += P(pl([(*q, 0), (*q, z)]), s=c, w=2.4, ex='stroke-dasharray="3 6"')+E(*iso(*q, 0), 13, 7, c)
path = [(*h, 0), (*h, 1.8), (*w_, 3), (*w_, 4.6)]; p2 = [(*w_, 8.0), (*h, 9.2), (*h, 10)]
b += P(pl(path), s=INK, w=6, ex='stroke-linecap="round"')+P(pl(p2), s=INK, w=6, ex='stroke-linecap="round"')+P(pl([(*w_, 4.6), (6.2, 1.7, 5.6), (6.2, 1.7, 6.8), (*w_, 8.0)]), s=RED, w=4.5, ex='stroke-dasharray="10 6"')
o = iso(0, 7, 0); b += A(f"M{o[0]-26:.0f} {o[1]:.0f}V{o[1]-410:.0f}", INK, 3.4)+T(o[0]-14, o[1]-434, "Time", 25, INK, w=700)
for q, n, c, dx in [(h, "Home", BLUE, -8), (w_, "Work", ORG, 14), (sh, "Shop", GRN, -10)]: x, y = iso(*q, 0); b += T(x+dx, y+30, n, 25, c, w=700)
b += P(f"M{r_[0]-8:.0f} {r_[1]:.0f}L640 100", s=ORG, w=2)+T(648, 90, "Prism: every place|within reach at lunch", 25, "#9A4E17", "start", 600)+P(f"M{iso(*w_,3.8)[0]+4:.0f} {iso(*w_,3.8)[1]:.0f}L640 270", s=INK, w=2)+T(648, 270, "Path: where she was", 25, INK, "start", 600)+P(f"M{iso(6.2,1.7,6.2)[0]+6:.0f} {iso(6.2,1.7,6.2)[1]:.0f}L640 186", s=RED, w=2)+T(648, 186, "One possible trip", 25, RED, "start", 600)+T(648, 420, "Shop lies outside the|prism, so she cannot|go at lunch.", 25, GRN, "start", 500)
OUT["prism"] = svg(b)
# 13 DPSIR
b = ""; pos = {"Drivers": (150, 170, BLUE, "#EAF1FB", "city growth"), "Pressures": (480, 90, ORG, "#FCEFE5", "paved land"), "State": (810, 170, PUR, "#EFEAF7", "hotter nights"), "Impact": (730, 450, RED, "#FAEBEE", "heat illness"), "Responses": (230, 450, GRN, "#E9F4EF", "cool roofs")}
for n, (x, y, c, f, s_) in pos.items(): b += R(x-118, y-52, 236, 104, f, c, 3, 16)+T(x, y-17, n, 28, c, w=800)+T(x, y+20, s_, 23)
b += A("M268 128L356 104", INK, 5)+A("M600 104L688 128", INK, 5)+A("M798 224L752 392", INK, 5)+A("M610 450H354", INK, 5)
b += "".join(A(d, GRN, 3.4, ex='stroke-dasharray="11 8"') for d in ["M200 396L166 228", "M290 396L436 148", "M330 396L690 210"])+T(480, 572, "Responses can act on every step", 25, GRN, w=700)
OUT["dpsir"] = svg(b)
# 14 layer stack
b = ""; q = lambda x, y, z: (90+x*62+y*40, 0+z-y*24); Lp = lambda z: P("M"+"L".join("%.0f %.0f" % q(*c, z) for c in [(0, 0), (6, 0), (6, 4), (0, 4)])+"Z", "{f}", "{s}", 2.4)
def plane(z, f, s, inner): return Lp(z).replace("{f}", f).replace("{s}", s)+inner
pp = lambda L, z: "M"+"L".join("%.1f %.1f" % q(x, y, z) for x, y in L)
z = [600, 480, 360, 240, 120]; rn = random.Random(8)
b += plane(z[0], "#EEF1F5", GREY, P(pp([(0, 1.4), (6, 1.4)], z[0])+pp([(0, 3), (6, 2.7)], z[0])+pp([(1.6, 0), (1.6, 4)], z[0])+pp([(4.2, 0), (4.2, 4)], z[0]), s="#8D97A5", w=7))
b += plane(z[1], "#FBF1E4", "#B98A52", "".join(P(pp([(x, y), (x+w1, y), (x+w1, y+h1), (x, y+h1)], z[1])+"Z", "#D9A868") for x, y, w1, h1 in [(.3, .2, 1, .9), (2, .2, .9, .9), (3.1, .3, .8, .8), (4.6, .2, 1.1, .9), (.3, 1.8, 1, .8), (2, 1.8, 1.8, .7), (4.6, 1.8, .9, .6), (.4, 3.3, .9, .5), (2.1, 3.3, 1.6, .4), (4.7, 3.1, 1, .6)]))
b += plane(z[2], "#EDF6EF", GRN, "".join(E(*q(rn.uniform(.3, 5.7), rn.uniform(.3, 3.7), z[2]), 11, 7, "#5FAE73") for _ in range(38)))
b += plane(z[3], "#FFF3EE", RED, "".join(E(*q(3.7, 1.9, z[3]), r1, r1*.42, "#E8684E", ex=f'opacity="{o_}"') for r1, o_ in [(150, .2), (108, .3), (66, .45), (30, .8)]))
cells = "";
for i in range(6):
    for j in range(4): v = math.exp(-((i-3.4)**2+(j-1.6)**2)/3.2); cells += P(pp([(i, j), (i+1, j), (i+1, j+1), (i, j+1)], z[4])+"Z", "#%02x%02x%02x" % tuple(int(a+(c_-a)*v) for a, c_ in zip((237, 232, 246), (92, 54, 150))), "#fff", 1.5)
b += plane(z[4], "#EFEAF7", PUR, cells)
xq = q(3.5, 1.5, 0)[0]; b += P(f"M{xq:.0f} {z[4]-36+0:.0f}V{z[0]-36:.0f}", s=INK, w=3, ex='stroke-dasharray="7 6"')+"".join(C(xq, zz-36, 6, INK) for zz in z)
for zz, n, c in zip(z, ["Streets", "Buildings", "Trees", "Heat", "Exposure score"], [GREY, "#8F6328", GRN, RED, PUR]): b += T(690, zz-52, n, 28, c, "start", 800)
b += T(690, z[4]-18, "computed from the rest", 22, INK, "start")
OUT["layerstack"] = svg(b)
# 15 stock and flow
b = ""
def valve(x, y, t): return P(f"M{x-19} {y-19}L{x+19} {y+19}V{y-19}L{x-19} {y+19}Z", "#fff", INK, 3)+T(x, y-46, t, 24, INK, w=700)
for x, n, c, f in [(70, "Susceptible", BLUE, "#EAF1FB"), (390, "Infected", RED, "#FAEBEE"), (710, "Recovered", GRN, "#E9F4EF")]: b += R(x, 240, 180, 110, f, c, 4, 4)+T(x+90, 295, n, 27, c, w=700)
for x in (250, 570): b += P(f"M{x+4} 288H{x+118}M{x+4} 302H{x+118}", s=INK, w=3)+P(f"M{x+114} 276L{x+136} 295L{x+114} 314Z", INK)
b += valve(316, 295, "infection")+valve(636, 295, "recovery")
b += A("M160 236Q200 120 300 236", GREY, 2.8, ex='stroke-dasharray="8 6"').replace("300 236", "298 224")+A("M480 354Q440 470 330 326", GREY, 2.8, ex='stroke-dasharray="8 6"')+A("M520 354Q560 460 630 326", GREY, 2.8, ex='stroke-dasharray="8 6"')
b += C(316, 480, 44, "#FFF6E8", ORG, 3)+T(316, 480, "β", 32, ORG, w=700)+A("M316 434V324", ORG, 2.8)+C(636, 480, 44, "#FFF6E8", ORG, 3)+T(636, 480, "γ", 32, ORG, w=700)+A("M636 434V324", ORG, 2.8)+T(316, 552, "contact rate", 23)+T(636, 552, "recovery rate", 23)
b += T(480, 60, "Boxes are stocks. Valves are flows. Dashed arrows carry information.", 23, GREY)
OUT["stockflow"] = svg(b)
# 16 response shapes
b = ""; t = np.linspace(0, 1, 60)
for i, (n, y_, c, s_) in enumerate([("Linear", .12+.76*t, BLUE, "each step adds the same"), ("Saturating", .1+.8*(1-np.exp(-4.2*t)), GRN, "gains fade"), ("Threshold", .1+.78/(1+np.exp(-(t-.58)*22)), ORG, "little, then a jump"), ("Inverted U", .1+.8*np.exp(-((t-.5)/.22)**2), RED, "best in the middle")]):
    x0, y0 = 70+(i % 2)*470, 48+(i//2)*304; b += P(f"M{x0} {y0}V{y0+216}H{x0+370}", s=INK, w=3)+P("M"+"L".join(f"{x0+8+a*346:.1f} {y0+216-v*206:.1f}" for a, v in zip(t, y_)), s=c, w=7, ex='stroke-linecap="round"')+T(x0+18, y0+4, n, 27, c, "start", 800)+T(x0+185, y0+242, s_, 22)
b += T(480, 620, "More shade", 25, INK, w=700)+f'<g transform="rotate(-90 28 310)">{T(28, 310, "More walking", 25, INK, w=700)}</g>'
OUT["curves"] = svg(b)
# 17 concept map
N = {"Street trees": (480, 70, GRN, "#E9F4EF"), "Shade": (200, 230, GRN, "#E9F4EF"), "Water": (780, 230, BLUE, "#EAF1FB"), "Heat stress": (200, 430, RED, "#FAEBEE"), "Drought": (780, 430, ORG, "#FCEFE5"), "Walking": (480, 570, PUR, "#EFEAF7")}
b = ""
def ln(a, c, d, lab, lx, ly): return A(d, INK, 3)+R(lx-len(lab)*6.3-8, ly-17, len(lab)*12.6+16, 34, "#fff", r=0)+T(lx, ly, lab, 23, "#4A5058", ex='font-style="italic"')
b += ln(0, 0, "M400 100L262 192", "provide", 326, 146)+ln(0, 0, "M560 100L706 192", "need", 636, 146)+ln(0, 0, "M200 268V390", "lowers", 200, 330)+ln(0, 0, "M780 392V272", "limits", 780, 330)+ln(0, 0, "M702 430H314", "worsens", 616, 430)+ln(0, 0, "M262 466L404 542", "discourages", 326, 504)+ln(0, 0, "M254 246Q470 290 480 528", "invites", 440, 344)
for n, (x, y, c, f) in N.items(): w1 = len(n)*15+50; b += R(x-w1/2, y-36, w1, 72, f, c, 3, 36)+T(x, y, n, 26, c, w=700)
OUT["conceptmap"] = svg(b)
# 18 paradigm shift
b = R(24, 40, 400, 560, "#F1F2F4", r=20)+R(536, 40, 400, 560, "#EAF1FB", r=20)+P("M438 292H486V262L526 320L486 378V348H438Z", ORG)+T(224, 88, "Old view", 24, GREY, w=700)+T(224, 126, "Places hold people", 28, INK, w=800)+T(736, 88, "New view", 24, BLUE, w=700)+T(736, 126, "People link places", 28, INK, w=800)
rn = random.Random(2)
for i in range(3):
    for j in range(3): x, y = 74+j*106, 174+i*106; b += R(x, y, 90, 90, "#fff", "#9AA3AF", 2.4, 6)+"".join(C(x+14+rn.random()*62, y+14+rn.random()*62, 5, "#7C8695") for _ in range([5, 9, 3, 7, 14, 6, 2, 8, 4][i*3+j]))
Q = [(610, 210), (740, 190), (860, 240), (640, 340), (770, 330), (880, 400), (600, 460), (730, 470), (840, 490)]
for i, j, w1 in [(0, 4, 7), (1, 4, 4), (2, 4, 9), (3, 4, 5), (4, 5, 6), (6, 4, 3), (7, 4, 8), (8, 5, 3), (0, 3, 3), (6, 7, 4), (1, 2, 3)]: (x, y), (u1, v1) = Q[i], Q[j]; b += P(f"M{x} {y}Q{(x+u1)/2+(v1-y)*.28:.0f} {(y+v1)/2-(u1-x)*.28:.0f} {u1} {v1}", s=BLUE, w=w1, ex='opacity=".45" stroke-linecap="round"')
b += "".join(C(x, y, 12 if k != 4 else 22, BLUE, "#fff", 3) for k, (x, y) in enumerate(Q))+T(224, 548, "Count who lives there", 24)+T(736, 548, "Measure who meets whom", 24)
OUT["shift"] = svg(b)
# 19 mixed methods
b = ""
for y, n, c, f, it in [(150, "Quantitative", BLUE, "#EAF1FB", ["Survey|n = 800", "Regression"]), (470, "Qualitative", GRN, "#E9F4EF", ["Interviews|n = 30", "Themes"])]: b += R(20, y-88, 560, 176, f, r=18)+T(44, y-60, n, 24, c, "start", 800)+B(44, y-34, 220, 96, it[0], "#fff", c, 25)+B(336, y-34, 220, 96, it[1], "#fff", c, 25)+A(f"M268 {y+14}H330", INK, 4)
b += C(700, 310, 78, "#FFF6E8", ORG, 4)+T(700, 310, "Merge", 28, "#9A4E17", w=800)+A("M560 172Q660 180 684 228", INK, 4)+A("M560 476Q660 450 686 394", INK, 4)+B(820, 250, 124, 120, "Joint|reading", INK, INK, 25, "#fff", wt=700)+A("M780 310H814", INK, 4)
b += T(210, 310, "same months,|same places", 23, GREY)+P("M330 244V376", s=GREY, w=2.6, ex='marker-start="url(#a)" marker-end="url(#a)" stroke-dasharray="6 6"')+T(762, 560, "Where do numbers|and stories disagree?", 24, "#9A4E17")
OUT["mixed"] = svg(b)
# 20 coupled systems
b = R(24, 60, 380, 500, "#FCEFE5", ORG, 3, 28)+R(556, 60, 380, 500, "#E9F4EF", GRN, 3, 28)+T(214, 104, "Human system", 29, "#9A4E17", w=800)+T(746, 104, "Natural system", 29, "#1F6152", w=800)
for x, c, it in [(214, ORG, ["Policy", "Land use", "Well-being"]), (746, GRN, ["Vegetation", "Water cycle", "Local climate"])]:
    b += "".join(R(x-120, 154+i*132, 240, 74, "#fff", c, 2.6, 37)+T(x, 191+i*132, t, 25) for i, t in enumerate(it))+"".join(A(f"M{x} {230+i*132}V{282+i*132}", c, 3.6) for i in range(2))
b += A("M340 322L620 200", INK, 5)+A("M620 456H342", INK, 5)+T(478, 188, "clears|or plants", 23, INK, w=600)+T(480, 426, "cools|or heats", 23, INK, w=600)+A("M96 456Q40 330 92 200", ORG, 3, ex='stroke-dasharray="9 7"')+T(480, 602, "Each side changes the other, with delays", 25, INK, w=700)
OUT["coupled"] = svg(b)
