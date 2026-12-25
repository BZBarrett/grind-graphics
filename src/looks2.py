"""Thirteen more looks for the street-tree scene. Returns OUT {name: svg}."""
import io, base64, math, random
import numpy as np
from PIL import Image, ImageDraw
from looks import svg, scene, labels, leaves, wavy, mix, ramp, incrown, CROWN, ROOTS, SANS, flat, none
OUT = {}
W, H = 960, 640
def png(im):
    b = io.BytesIO(); im.save(b, "PNG"); return base64.b64encode(b.getvalue()).decode()
nolab = lambda o: scene(o).rsplit("<g font-family", 1)[0]
RAYS = ["M170 134L340 206", "M160 156L318 262", "M134 170L186 316"]
HEAT = [wavy(x, 456, 402) for x in (150, 214, 278)]
VAP = [wavy(x, y, y-62) for x, y in ((420, 104), (474, 98), (528, 104))]
UP = "M628 574C580 566 540 540 512 512"
TRUNK = "M448 484C462 440 458 380 456 320L486 320C484 380 480 440 494 484Z"
PERSON = "M612 470L612 424Q612 404 628 404Q644 404 644 424L644 470Z"
def arrows(sun, heat, water, w=5, ex=""): return f'<g fill="none" stroke-width="{w}" stroke-linecap="round" {ex}>' + "".join(f'<path d="{d}" stroke="{c}" marker-end="url(#a)"/>' for d, c in [(d, sun) for d in RAYS]+[(d, heat) for d in HEAT]+[(d, water) for d in VAP+[UP]]) + "</g>"
# 1 gray plus one accent
g = dict(sky=None, soil="#E4E5E7", road="#8A8F96", bld="#D3D6DA", win="#F4F5F6", shadec="#6E747C", shadeo=.28, root="#8A8F96", rootw=7, trunk="#6E747C", crown="#B4B9BF", crown2="#C9CDD2", person="#6E747C", skin="#A7ACB3", sunc="#C9CDD2", sunray="#9298A0", heatc="#9298A0", waterc="#0F7FBF", aw=4.6,
         lab=dict(font=SANS, size=25, ink="#4A5058", weight=500, water="#0B6699"))
OUT["grayaccent"] = svg(scene(g).replace('fill="#4A5058">Root', 'fill="#0B6699" font-weight="700">Root').replace('fill="#0B6699">Trans', 'fill="#0B6699" font-weight="700">Trans'))
# 2 paper cut
D = '<filter id="s1" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="3" dy="6" stdDeviation="4" flood-color="#3A2A1C" flood-opacity=".38"/></filter><filter id="pt"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3"/><feColorMatrix values="0 0 0 0 .3 0 0 0 0 .25 0 0 0 0 .2 0 0 0 .32 -.1"/></filter>'
S = 'filter="url(#s1)"'
b = f'<path d="M0 0H960V210C800 150 700 260 520 200C340 140 180 260 0 190Z" fill="#CBE3EC" {S}/><path d="M0 0H960V110C820 70 660 150 480 100C300 50 140 140 0 100Z" fill="#B3D5E2" {S}/>'
b += f'<g {S}><rect x="738" y="150" width="176" height="330" fill="#E9B97C"/></g>' + "".join(f'<rect x="{758+c*50}" y="{176+r*66}" width="34" height="40" fill="#6C93A8"/><path d="M{758+c*50} {176+r*66}h34v5h-29v35h-5z" fill="#3E5F70" opacity=".5"/>' for r in range(4) for c in range(3))
b += f'<path d="M392 330L556 330L700 474L484 474Z" fill="#8FA3B0" opacity=".55"/><rect y="470" width="960" height="60" fill="#77818C" {S}/><path d="M0 500C200 488 380 512 560 498C740 486 860 508 960 496V640H0Z" fill="#C38A5B" {S}/><path d="M0 566C160 550 330 580 520 562C700 546 840 578 960 560V640H0Z" fill="#A66F45" {S}/>'
b += f'<g {S}>' + "".join(f'<path d="{d}" fill="none" stroke="#F0D9BD" stroke-width="11" stroke-linecap="round"/>' for d in ROOTS) + f'<path d="{TRUNK}" fill="#7C4F32"/></g>'
for k, (c, s) in enumerate([("#2F7A55", 1.0), ("#4B9A64", .8), ("#76B870", .58), ("#A6D07F", .36)]):
    b += f'<g {S}>' + "".join(f'<circle cx="{470+(x-470)*(.6+.4*s)-k*7:.0f}" cy="{226+(y-226)*(.6+.4*s)-k*7:.0f}" r="{r*s:.0f}" fill="{c}"/>' for x, y, r in CROWN) + "</g>"
b += f'<g {S}><path d="{PERSON}" fill="#D9574A"/><circle cx="628" cy="388" r="14" fill="#F2C9A5"/></g>' + "".join(f'<circle cx="112" cy="104" r="{r}" fill="{c}" {S}/>' for r, c in [(64, "#F6D58A"), (46, "#F3B23F")])
OUT["papercut"] = svg(b+arrows("#D98A14", "#C8432F", "#1F6E9E", 7, S)+'<rect width="960" height="640" filter="url(#pt)" opacity=".5"/>'+labels(dict(font=SANS, size=26, ink="#33291F", weight=700, heat="#9E2F1D", water="#175A84", soilink="#FFF6EA")), D, "#F6EFE3")
# 3 stipple
rg = np.random.default_rng(3); ty, tx = np.mgrid[0:H, 0:W].astype(float); den = np.zeros((H, W))
den[494:] = .16+.2*(ty[494:]-494)/146; den[470:496] = .42; den[470:496, 484:700] = .85
bl = (tx > 738) & (tx < 914) & (ty > 150) & (ty < 470); den[bl] = .05+.3*((tx[bl]-738)/176)**2
for r in range(4):
    for c in range(3): den[176+r*66:216+r*66, 758+c*50:792+c*50] = .62
im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); d.polygon([(392, 320), (556, 320), (700, 470), (484, 470)], fill=255); m = (np.array(im) > 0) & (den == 0); den[m] = .13
cr = np.zeros((H, W), bool); hv = np.full((H, W), -9.)
for x, y, r in CROWN:
    q = 1-((tx-x)**2+(ty-y)**2)/r**2; cr |= q > 0; nz = np.sqrt(np.clip(q, 0, 1)); L = (-(tx-x)/r*.55-(ty-y)/r*.6+nz*.58); hv = np.where((q > 0) & (nz*r > hv), L, hv)
den[cr] = np.clip(.62-.62*hv[cr], .05, .8)
im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); d.polygon([(448, 484), (460, 420), (456, 320), (486, 320), (482, 420), (494, 484)], fill=255); m = np.array(im) > 0; den[m] = np.clip(.15+.75*(tx[m]-452)/38, .1, .95)
sr = np.hypot(tx-112, ty-104); den[sr < 46] = np.clip(.02+.3*((tx-112)+(ty-104))[sr < 46]/60, .02, .5); den[(np.abs(sr-46) < 1.6)] = .95
for k in range(24):
    a = k*math.pi/12; t_ = (tx-112)*math.cos(a)+(ty-104)*math.sin(a); n_ = np.abs(-(tx-112)*math.sin(a)+(ty-104)*math.cos(a)); den[(t_ > 56) & (t_ < 74) & (n_ < 1.5)] = .8
den[(np.abs(tx-738) < 1.5) & (ty > 150) & (ty < 470)] = .9; den[(np.abs(tx-914) < 1.5) & (ty > 150) & (ty < 470)] = .9; den[(np.abs(ty-150) < 1.5) & (tx > 738) & (tx < 914)] = .9
G = 3; gd = np.array([[den[min(H-1, int((j+.5)*G)), min(W-1, int((i+.5)*G))] for i in range(W//G)] for j in range(H//G)])*.95
gd = np.pad(gd, 1); cand = []
for j in range(1, H//G+1):
    rng_ = range(1, W//G+1) if j % 2 else range(W//G, 0, -1); s1 = 1 if j % 2 else -1
    for i in rng_:
        v = gd[j, i]; on = v > .5+rg.uniform(-.22, .22); e_ = v-on
        if on and den[min(H-1, int((j-.5)*G)), min(W-1, int((i-.5)*G))] > .015: cand.append(((i-.5)*G+rg.uniform(-.7, .7), (j-.5)*G+rg.uniform(-.7, .7)))
        for di, dj, f_ in ((s1, 0, 7), (-s1, 1, 3), (0, 1, 5), (s1, 1, 1)):
            if j+dj < gd.shape[0]: gd[j+dj, i+di] += e_*f_/16
K = "#1B1B1B"; b = f'<path d="{"".join(f"M{x:.1f} {y:.1f}h.01" for x, y in cand)}" stroke="{K}" stroke-width="2.3" stroke-linecap="round"/>'
b += "".join(f'<path d="{d_}" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="{d_}" fill="none" stroke="{K}" stroke-width="6.5" stroke-linecap="round" stroke-dasharray="0.1 6.6"/>' for d_ in ROOTS)+f'<path d="{PERSON}" fill="{K}"/><circle cx="628" cy="388" r="13" fill="#fff" stroke="{K}" stroke-width="2"/>'
OUT["stipple"] = svg(b+arrows(K, K, K, 2.6).replace("M170 134", "M196 146").replace("M160 156", "M182 174").replace("M134 170", "M142 188")+labels(dict(font="EB Garamond,Crimson Text,serif", size=30, ink=K, weight=500, halo="#fff")).replace('x="196"', 'x="204"'))
# 4 chalkboard
D = '<filter id="ck" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="6" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="6" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4.2 3.05" result="n"/><feComposite in="d" in2="n" operator="in"/></filter><filter id="sm" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .012" numOctaves="4" seed="9"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 -.2"/></filter><pattern id="cg" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(-40)"><rect width="13" height="13" fill="#2A4038"/><path d="M0 6H13" stroke="#A8E0A2" stroke-width="3.4"/></pattern><pattern id="cs" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(-20)"><path d="M0 6H16" stroke="#D8B08A" stroke-width="2.6"/></pattern>'
BG = "#2A4038"; o = dict(sky=None, soil="url(#cs)", road=BG, bld=BG, win=BG, crown="url(#cg)", person=BG, skin=BG, sunc="#FFE27A", line="#F4F4EE", sw=3.6, shadec="#0E1A16", shadeo=.5, root="#F4F4EE", rootw=5, trunk="#C99B72", sunray="#FFE27A", heatc="#FF9C8A", waterc="#9AD4FF", aw=5, lab=dict(font="x", size=1, ink="#fff"))
OUT["chalk"] = svg(f'<rect width="960" height="640" filter="url(#sm)" opacity=".35"/><g filter="url(#ck)">{nolab(o)}</g>'+labels(dict(font="Patrick Hand", size=34, ink="#F7F7F1", weight=400, heat="#FFB3A4", water="#B4E0FF", sun="#FFE995", halo=BG)), D, BG)
# 5 ink and wash
D = '<filter id="iw"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="3.6"/></filter><filter id="wb" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="3" seed="12"/><feDisplacementMap in="SourceGraphic" scale="34"/><feGaussianBlur stdDeviation="1.6"/></filter>'
b = '<g filter="url(#wb)" opacity=".62"><rect x="-10" y="504" width="990" height="150" fill="#D9C2A4"/><path d="M400 330L560 330L710 470L490 470Z" fill="#B9C6D6"/><rect x="752" y="164" width="176" height="306" fill="#EADBC3"/>'+"".join(f'<circle cx="{x+12}" cy="{y+9}" r="{r*.97}" fill="#B7CFA2"/>' for x, y, r in CROWN)+"".join(f'<circle cx="{x+18}" cy="{y+22}" r="{r*.55}" fill="#8FB384"/>' for x, y, r in CROWN)+'<circle cx="120" cy="110" r="48" fill="#F6D98F"/></g>'
w = dict(none, sky=None, soil="none", road="none", bld="none", win="none", crown="none", person="none", skin="none", sunc="none", line="#26221F", sw=1.9, shadec="#fff", shadeo=0, root="#26221F", rootw=2.4, trunk="none", sunray="#26221F", heatc="#B5402C", waterc="#2B6E9E", aw=2.4, crownsvg="", lab=dict(font="x", size=1, ink="#fff"))
r = random.Random(4); outl = ""
for x, y, q in CROWN:
    for k in range(34):
        a = k*2*math.pi/34; px, py = x+q*math.cos(a), y+q*math.sin(a)
        if not any((px-u)**2+(py-v)**2 < (s-5)**2 for u, v, s in CROWN if (u, v) != (x, y)): outl += f"M{px-7*math.sin(a):.1f} {py+7*math.cos(a):.1f}q{8*math.cos(a)+5*math.sin(a):.1f} {8*math.sin(a)-5*math.cos(a):.1f} {14*math.sin(a):.1f} {-14*math.cos(a):.1f}"
for x, y, q, t in leaves(90, 5, 8, 31):
    if t < .55: outl += f"M{x:.0f} {y:.0f}q{q*.5:.1f} {-q*.8:.1f} {q:.1f} 0"
w["crownsvg"] = f'<path d="{outl}" fill="none" stroke="#26221F" stroke-width="1.9" stroke-linecap="round"/>'
hs = "".join(f"M{x} 496l-14 20" for x in range(14, 970, 15)); b += f'<g filter="url(#iw)">{nolab(w)}<path d="{hs}" stroke="#26221F" stroke-width="1.3"/><path d="M0 470H960" stroke="#26221F" stroke-width="3.6"/></g>'
OUT["inkwash"] = svg(b+labels(dict(font="Patrick Hand", size=31, ink="#26221F", weight=400, heat="#9E3522", water="#205A85", halo="#FFFDF8")), D, "#FFFDF8")
# 6 translucent overlay
ov = '<g style="mix-blend-mode:multiply" fill-opacity=".45" stroke-width="2">'
b = '<rect y="494" width="960" height="146" fill="#EFE3D4"/><rect y="470" width="960" height="26" fill="#C7CDD6"/>'+ov+'<circle cx="112" cy="104" r="82" fill="#FFD66B" stroke="none"/><circle cx="112" cy="104" r="46" fill="#FFB02E" stroke="#C97F00"/><path d="M112 104L340 170L330 300Z" fill="#FFD66B" fill-opacity=".35"/><rect x="738" y="150" width="176" height="320" fill="#9DB4E8" stroke="#4664B0"/>'
b += "".join(f'<rect x="{758+c*50}" y="{176+i*66}" width="34" height="40" fill="#5F7FD0" stroke="#4664B0" stroke-width="1"/>' for i in range(4) for c in range(3))
b += '<path d="M392 320L556 320L700 470L484 470Z" fill="#7C93C9" stroke="none"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#54C08A" stroke="#1F7F52"/>' for x, y, q in CROWN)+f'<path d="{TRUNK}" fill="#B07B52" stroke="#754A2A"/><path d="{PERSON}" fill="#F0705F" stroke="#A83A2B"/><circle cx="628" cy="388" r="14" fill="#F2B48A" stroke="#A8643A"/><ellipse cx="474" cy="556" rx="168" ry="66" fill="#6FB7E6" stroke="#2B78B0" fill-opacity=".3"/><ellipse cx="214" cy="440" rx="130" ry="52" fill="#FF8A70" stroke="none" fill-opacity=".4"/></g>'
b += "".join(f'<path d="{d_}" fill="none" stroke="#754A2A" stroke-width="5" stroke-linecap="round"/>' for d_ in ROOTS)
OUT["translucent"] = svg(b+arrows("#C98400", "#C23A24", "#1C6CA8", 4)+labels(dict(font=SANS, size=25, ink="#25304A", weight=600, heat="#A32E1A", water="#175A8E")))
# 7 thermal
T = 24+6*np.exp(-((ty-470)/200)**2); T[470:] = 34; T[470:496] = np.where((tx[470:496] > 470) & (tx[470:496] < 712), 27, 52)
T[496:] = 22+20*np.exp(-(ty[496:]-496)/38)*np.where((tx[496:] > 440) & (tx[496:] < 720), .35, 1)
T += 15*np.exp(-((ty-458)/52)**2)*np.exp(-((tx-200)/170)**2)*(ty < 470); T[bl] = 36+8*(1-(tx[bl]-738)/176)
for r_ in range(4):
    for c in range(3): T[176+r_*66:216+r_*66, 758+c*50:792+c*50] = 29
im = Image.new("L", (W, H)); ImageDraw.Draw(im).polygon([(392, 320), (556, 320), (700, 470), (484, 470)], fill=255); T[(np.array(im) > 0)] -= 5
T[m] = 25; T[cr] = 19-4*hv[cr]
im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); d.rounded_rectangle((612, 404, 644, 470), 14, fill=255); d.ellipse((614, 374, 642, 402), fill=255); T[np.array(im) > 0] = 37; T[sr < 46] = 58
im = Image.new("L", (W, H)); d = ImageDraw.Draw(im)
for (x, y) in [(340, 548), (396, 596), (474, 612), (552, 592), (612, 540)]: d.line([(470, 486), ((470+x)//2+6, (486+y)//2+4), (x, y)], fill=255, width=9)
T[(np.array(im) > 0) & (ty > 496)] = 15
from scipy.ndimage import gaussian_filter
import matplotlib
T = gaussian_filter(T, 2.2)+rg.normal(0, .35, T.shape); rgb = matplotlib.colormaps["inferno"](np.clip((T-10)/48, 0, 1))[..., :3]; im = Image.fromarray((rgb*255).astype("uint8")).resize((480, 320), Image.BILINEAR)
gr = "".join(f'<stop offset="{i/10}" stop-color="{matplotlib.colors.to_hex(matplotlib.colormaps["inferno"](i/10))}"/>' for i in range(11))
b = f'<image href="data:image/png;base64,{png(im)}" width="960" height="640" preserveAspectRatio="none"/>'+arrows("#FFFFFF", "#FFFFFF", "#8FE3FF", 3.6)
OUT["thermal"] = svg(b+labels(dict(font=SANS, size=25, ink="#fff", weight=600, water="#BDF0FF"))+f'<rect x="60" y="566" width="200" height="18" fill="url(#ig)" stroke="#fff" stroke-width="1.5"/><g font-family="{SANS}" font-size="21" fill="#fff" font-weight="600"><text x="60" y="608">Cool</text><text x="260" y="608" text-anchor="end">Hot</text></g>', f'<linearGradient id="ig">{gr}</linearGradient>', "#000")
# 8 icon set
def ic(x, y, c, body, t, tc=None): return f'<circle cx="{x}" cy="{y}" r="86" fill="{c}"/><g transform="translate({x} {y})">{body}</g><text x="{x}" y="{y+122}" text-anchor="middle" font-size="26" font-weight="700" fill="{tc or c}">{t}</text>'
WH = "#fff"
sun = f'<circle r="26" fill="{WH}"/>'+"".join(f'<path d="M{37*math.cos(a):.1f} {37*math.sin(a):.1f}L{52*math.cos(a):.1f} {52*math.sin(a):.1f}" stroke="{WH}" stroke-width="8" stroke-linecap="round"/>' for a in np.arange(8)*math.pi/4)
tree = f'<path d="M-6 52V6H6V52Z" fill="{WH}"/><circle cy="-28" r="26" fill="{WH}"/><circle cx="-22" cy="-6" r="20" fill="{WH}"/><circle cx="22" cy="-6" r="20" fill="{WH}"/>'
drop = f'<path d="M0 -48C24 -14 32 2 32 18A32 32 0 0 1 -32 18C-32 2 -24 -14 0 -48Z" fill="{WH}"/>'
road = f'<path d="M-16 -8L16 -8L44 48L-44 48Z" fill="{WH}"/><path d="M0 0V10M0 22V36" stroke="#D2452F" stroke-width="6"/>'+"".join(f'<path d="M{x} -18q-8 -9 0 -18q8 -9 0 -18" stroke="{WH}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (-24, 0, 24))
vapor = "".join(f'<path d="M{x} 40q-14 -16 0 -32q14 -16 0 -32l0 -14" stroke="{WH}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M{x-12} -26L{x} -44L{x+12} -26Z" fill="{WH}"/>' for x in (-30, 0, 30))
pers = f'<circle cy="-14" r="13" fill="{WH}"/><path d="M-18 48V20Q-18 4 0 4Q18 4 18 20V48Z" fill="{WH}"/><path d="M-50 -22A50 34 0 0 1 50 -22Z" fill="{WH}"/>'
b = ic(140, 150, "#E39A17", sun, "Solar radiation", "#9A6200")+ic(480, 260, "#2F8A57", tree, "Street tree")+ic(140, 460, "#D2452F", road, "Hot pavement")+ic(820, 130, "#2476B8", vapor, "Transpiration")+ic(820, 460, "#4A5568", pers, "Shade")+ic(480, 500, "#6A5140", drop, "Root water uptake").replace('y="622"', 'y="620"')
b += '<g fill="none" stroke="#2B333D" stroke-width="6" stroke-linecap="round">'+"".join(f'<path d="{d_}" marker-end="url(#a)"/>' for d_ in ["M236 178L382 226", "M140 292V362", "M578 228L722 168", "M572 306L726 412"])+"</g>"
b = b.replace('<circle cx="480" cy="260" r="86"', '<circle cx="480" cy="180" r="86"').replace("translate(480 260)", "translate(480 180)").replace('x="480" y="382"', 'x="480" y="302"').replace("M236 178L382 226", "M238 156L382 172").replace("M578 228L722 168", "M578 170L720 144").replace("M572 306L726 412", "M560 246L740 392")+'<path d="M480 402V326" stroke="#2B333D" stroke-width="6" marker-end="url(#a)"/>'
OUT["icons"] = svg(f'<g font-family="{SANS}">{b}</g>')
# 9 bauhaus
R_, Y_, B_, K_ = "#D8301F", "#F2B517", "#1F4FA3", "#161616"
b = f'<rect y="470" width="960" height="26" fill="{K_}"/><rect y="496" width="960" height="144" fill="#D9CDB6"/><circle cx="112" cy="104" r="64" fill="{Y_}"/><path d="M112 40A64 64 0 0 1 112 168Z" fill="{R_}"/>'
b += f'<rect x="738" y="110" width="88" height="360" fill="{K_}"/><rect x="826" y="190" width="88" height="280" fill="{R_}"/>'+"".join(f'<rect x="{760}" y="{136+i*66}" width="44" height="30" fill="#F3EBDB"/>' for i in range(5))+"".join(f'<circle cx="870" cy="{226+i*66}" r="17" fill="#F3EBDB"/>' for i in range(4))
b += f'<path d="M392 320L556 320L700 470L484 470Z" fill="{K_}" opacity=".18"/><rect x="456" y="300" width="28" height="170" fill="{K_}"/><path d="M340 300A130 130 0 0 1 600 300Z" fill="{B_}"/><circle cx="470" cy="190" r="72" fill="{Y_}"/><path d="M470 118A72 72 0 0 0 470 262Z" fill="{B_}"/><path d="M470 300H600A130 130 0 0 0 470 170Z" fill="{R_}" opacity=".95"/>'
b += "".join(f'<path d="M470 496L{x} {y}" stroke="{K_}" stroke-width="7"/>' for x, y in [(350, 556), (410, 606), (470, 616), (530, 606), (590, 556)])+f'<rect x="612" y="408" width="32" height="62" fill="{B_}"/><circle cx="628" cy="390" r="16" fill="{K_}"/>'
b += f'<g fill="none" stroke-width="8">'+"".join(f'<path d="{d_}" stroke="{c}" marker-end="url(#a)"/>' for d_, c in [("M190 138L334 206", K_), ("M176 164L330 266", K_), ("M136 186L186 316", K_)]+[(f"M{x} 456V400", R_) for x in (150, 214, 278)]+[(f"M{x} 104V46", B_) for x in (430, 474, 518)]+[("M650 586L530 526", B_)])+"</g>"
OUT["bauhaus"] = svg(b+labels(dict(font="Jost", size=28, ink=K_, weight=700)).replace('x="640" y="598"', 'x="662" y="600"').replace('x="566"', 'x="556"'), "", "#F3EBDB")
# 10 woodblock
D = '<linearGradient id="k1" x2="0" y2="1"><stop offset="0" stop-color="#2F5C86"/><stop offset=".38" stop-color="#A9C6CF"/><stop offset=".75" stop-color="#F1E4C8"/><stop offset="1" stop-color="#E9B98F"/></linearGradient><linearGradient id="k2" x2="0" y2="1"><stop offset="0" stop-color="#8F6A48"/><stop offset="1" stop-color="#5A4231"/></linearGradient><filter id="wg"><feTurbulence type="fractalNoise" baseFrequency=".006 .22" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 .96 0 0 0 0 .88 0 0 0 1.1 -.42"/></filter>'
o = dict(sky="url(#k1)", soil="url(#k2)", road="#6D7C86", bld="#E8D6AE", win="#44687F", shadec="#1F3A52", shadeo=.35, root="#E8D6AE", rootw=7, trunk="#6B4A34", crown="#3F6F58", crown2="#5D8C68", person="#B9402F", skin="#EBC79E", sunc="#C8402E", line="#1D2C3B", sw=3, sunray="#1D2C3B", heatc="#B9402F", waterc="#F4EEDC", aw=4, lab=dict(font="x", size=1, ink="#fff"))
wv = "".join(f'<path d="M{x} {y}q30 -22 60 0q30 22 60 0q30 -22 60 0" fill="none" stroke="#F4EEDC" stroke-width="3" opacity=".7"/>' for x, y in [(690, 116), (250, 30)])
OUT["woodblock"] = svg(nolab(o).replace('<g fill="none" stroke-width="4"', wv+'<g fill="none" stroke-width="4"', 1)+'<rect width="960" height="640" filter="url(#wg)" opacity=".5"/>'+labels(dict(font="Shippori Mincho,serif", size=26, ink="#1D2C3B", weight=700, water="#F9F4E4", soilink="#F9F4E4", sun="#F9F4E4", heat="#8E2A1B")), D)
# 11 pixel
s_ = 8; im = Image.new("RGB", (W//s_, H//s_), "#BFE3F5"); d = ImageDraw.Draw(im); q = lambda *a: [v/s_ for v in a]
d.rectangle(q(0, 496, 960, 640), fill="#A9744B"); d.rectangle(q(0, 470, 960, 495), fill="#5F6874")
for _ in range(160): x, y = rg.integers(0, 120), rg.integers(63, 80); d.point((x, y), fill=["#8F5F3B", "#C08A5E"][rg.integers(2)])
d.polygon(q(400, 330, 556, 330, 700, 464, 484, 464), fill="#9FBFD3"); d.rectangle(q(738, 150, 908, 468), fill="#E8C99A"); d.rectangle(q(888, 150, 908, 468), fill="#C9A270")
for i in range(4):
    for c in range(3): d.rectangle(q(760+c*48, 180+i*68, 784+c*48, 212+i*68), fill="#4F83B5"); d.point((int((760+c*48)/s_), int((180+i*68)/s_)), fill="#CDE8F8")
for x, y in [(340, 548), (396, 596), (474, 616), (552, 592), (612, 540)]: d.line(q(470, 490, (470+x)/2, (490+y)/2+6, x, y), fill="#E6C49C", width=1)
d.rectangle(q(456, 316, 484, 490), fill="#7A4E30"); d.rectangle(q(478, 316, 484, 490), fill="#5B3820")
for k, (c, dx, sc) in enumerate([("#2E7D45", 0, 1), ("#4AA85A", -8, .8), ("#7CCB6B", -18, .48)]):
    for x, y, r_ in CROWN: d.ellipse(q(x+dx-r_*sc, y+dx-r_*sc, x+dx+r_*sc, y+dx+r_*sc), fill=c)
d.ellipse(q(66, 58, 158, 150), fill="#F5B52E"); d.ellipse(q(72, 64, 136, 128), fill="#FFD75E"); d.rectangle(q(614, 408, 640, 466), fill="#D9493A"); d.rectangle(q(616, 378, 638, 402), fill="#F2C9A5")
for pts, c in [([(172, 136), (330, 204)], "#D98A0B"), ([(162, 160), (310, 258)], "#D98A0B"), ([(134, 172), (184, 312)], "#D98A0B"), ([(600, 566), (524, 520)], "#7FD0FF")]:
    d.line([(x/s_, y/s_) for x, y in pts], fill=c, width=1); x, y = pts[1]; d.rectangle([x/s_-1, y/s_-1, x/s_+1, y/s_+1], fill=c)
for xs, y0, c in [((150, 214, 278), 456, "#D93A25"), ((420, 474, 528), 96, "#1F74C4")]:
    for x in xs:
        X, Y = int(x/s_), int(y0/s_)
        for k in range(7): d.point((X, Y-k), fill=c)
        d.line([(X-2, Y-5), (X+2, Y-5)], fill=c); d.line([(X-1, Y-6), (X+1, Y-6)], fill=c); d.point((X, Y-7), fill=c)
OUT["pixel"] = svg(f'<image href="data:image/png;base64,{png(im)}" width="960" height="640" style="image-rendering:pixelated"/>'+labels(dict(font="VT323", size=36, ink="#17202A", weight=400, heat="#A32112", water="#0F4F8F", soilink="#fff")))
# 12 contour lines
import contourpy
def cont(Z, lv, x=None):
    g_ = contourpy.contour_generator(z=Z); s = ""
    for l in lv:
        for ln in g_.lines(l): s += "M"+"L".join(f"{p[0]*4:.1f} {p[1]*4:.1f}" for p in ln)
    return s
sm = lambda a: a[::4, ::4]; wob = gaussian_filter(rg.normal(0, 1, (160, 240)), 9); wob /= wob.std()
el = np.max([1-np.hypot(tx-x, (ty-y))/r_ for x, y, r_ in CROWN], 0); el = sm(el)+.05*wob
hot = sm(np.exp(-((tx-214)/170)**2-((ty-470)/120)**2)); hot[118:] = 0; suni = sm(1-np.hypot(tx-112, ty-104)/110)+.02*wob; so = sm((ty-496)/144+.12*np.exp(-((tx-470)/120)**2))+.07*wob; so[:124] = np.nan
P_ = lambda d_, c, w_=1.6, e="": f'<path d="{d_}" fill="none" stroke="{c}" stroke-width="{w_}" stroke-linejoin="round" {e}/>'
b = P_(cont(so, np.arange(.1, 1, .13)), "#A9744B")+P_(cont(hot, np.arange(.2, 1, .13)), "#D2553F")+P_(cont(suni, np.arange(.05, 1, .14)), "#D9971E")+P_(cont(el, [.02]), "#2F7F4F", 3)+P_(cont(el, np.arange(.12, .95, .1)), "#4C9F5D", 1.5)
b += "".join(f'<rect x="{738+k*11}" y="{150+k*11}" width="{176-k*22}" height="{320-k*11}" fill="none" stroke="#7A86A8" stroke-width="{2.6 if k==0 else 1.3}"/>' for k in range(7))+P_("M448 484C462 440 458 380 456 330M494 484C480 440 484 380 486 330M466 484C470 430 468 380 468 336M480 484C474 430 476 380 476 336", "#80573A", 2)+"".join(P_(d_, "#80573A", 2.4) for d_ in ROOTS)+'<path d="M0 470H960M0 496H960" stroke="#5B6470" stroke-width="2.6"/>'+P_("M400 330L484 470M556 330L700 470M440 330L538 470M480 330L592 470M518 330L646 470", "#8E9BB0", 1.4, 'stroke-dasharray="7 5"')+P_(PERSON+"M614 388a14 14 0 1 0 28 0a14 14 0 1 0 -28 0", "#33415A", 2.4, 'style="fill:#fff"')
OUT["contour"] = svg(b+arrows("#B87B0E", "#B8402B", "#2069B0", 3)+labels(dict(font=SANS, size=24, ink="#26303B", weight=600, heat="#9E2F1D", water="#1A5E95", halo="#FBFAF5")), "", "#FBFAF5")
# 13 soft gradient
D = '<filter id="bb" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="60"/></filter><filter id="cs2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#30506E" flood-opacity=".22"/></filter>'
gr = lambda i, a, b_, v=1: f'<linearGradient id="{i}" x2="{0 if v else 1}" y2="{1 if v else 0}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b_}"/></linearGradient>'
D += gr("q1", "#7FE0C0", "#2E9E8F")+gr("q2", "#F9FBFF", "#D5E3F6")+gr("q3", "#FFE29A", "#FFA04D")+gr("q4", "#FF9E8A", "#E2574C")+gr("q5", "#9BC8FF", "#4C86E0")+gr("q6", "#F3DCC7", "#D9B08C")+gr("q7", "#A9B7CC", "#7C8CA6")+gr("q8", "#B98C6A", "#7E5636")
b = '<g filter="url(#bb)" opacity=".75"><circle cx="120" cy="100" r="170" fill="#FFE1A8"/><circle cx="520" cy="200" r="190" fill="#BFEFDF"/><circle cx="860" cy="260" r="180" fill="#CFE0FF"/><circle cx="210" cy="430" r="130" fill="#FFCFC2"/></g>'
b += f'<g filter="url(#cs2)"><rect x="-10" y="470" width="980" height="28" fill="url(#q7)"/><rect y="496" width="960" height="150" fill="url(#q6)"/></g><g filter="url(#cs2)"><rect x="738" y="150" width="176" height="326" rx="18" fill="url(#q2)"/>'+"".join(f'<rect x="{758+c*50}" y="{176+i*66}" width="34" height="40" rx="9" fill="url(#q5)"/>' for i in range(4) for c in range(3))+f'</g><path d="M392 320L556 320L700 470L484 470Z" fill="#5C7BA6" opacity=".2"/>'+"".join(f'<path d="{d_}" fill="none" stroke="#9A6B47" stroke-width="8" stroke-linecap="round"/>' for d_ in ROOTS)+f'<path d="{TRUNK}" fill="url(#q8)"/><g filter="url(#cs2)">'+"".join(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="url(#q1)"/>' for x, y, r_ in CROWN)+f'</g><g filter="url(#cs2)"><path d="{PERSON}" fill="url(#q4)"/><circle cx="628" cy="388" r="14" fill="#FFD9BC"/><circle cx="112" cy="104" r="48" fill="url(#q3)"/></g>'
OUT["softgradient"] = svg(b+arrows("#EE9A2E", "#DE5A48", "#3D7FD6", 6)+labels(dict(font=SANS, size=25, ink="#24344A", weight=600, heat="#B33A2A", water="#1F5AA6")), D)
