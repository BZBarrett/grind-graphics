"""One scene, 'how a street tree cools a street', drawn in many illustration looks. Returns {name: svg}."""
import math, random, base64
import numpy as np
from scipy.spatial import Delaunay
W, H = 960, 640
OUT = {}
CROWN = [(470, 225, 92), (398, 262, 64), (544, 260, 66), (432, 172, 58), (512, 172, 60)]
ROOTS = ["M470 486C452 520 400 520 340 548", "M470 486C462 530 424 556 396 596", "M470 486C472 540 470 570 474 612",
         "M470 486C486 526 520 552 552 592", "M470 486C500 512 560 520 612 540"]
def svg(body, defs="", bg="#fff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>'
            f'<marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>{defs}</defs>'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>')
def incrown(x, y, m=0): return any((x-a)**2+(y-b)**2 < (r-m)**2 for a, b, r in CROWN)
def leaves(n, lo, hi, seed=1):
    r = random.Random(seed); L = []
    while len(L) < n:
        x, y = r.uniform(330, 616), r.uniform(108, 336)
        if incrown(x, y, 8): L.append((x, y, r.uniform(lo, hi), max(0, min(1, .5+((470-x)*.45+(225-y))/190+r.uniform(-.14, .14)))))
    return L
def mix(a, b, t):
    a, b = [[int(c[i:i+2], 16) for i in (1, 3, 5)] for c in (a, b)]
    return "#%02x%02x%02x" % tuple(round(p+(q-p)*t) for p, q in zip(a, b))
def ramp(cs, t):
    t = max(0, min(.9999, t))*(len(cs)-1); i = int(t); return mix(cs[i], cs[i+1], t-i)
def wavy(x, y0, y1, amp=7):
    n = 3; s = (y1-y0)/n; d = f"M{x} {y0}"
    for i in range(n): d += f"q{amp if i%2 else -amp} {s/2} 0 {s}"
    return d+"l0 -7"
def labels(o):
    """Shared label set; o = font, size, colour, weight, optional pill."""
    L = [("Solar radiation", 196, 96, "start", o.get("sun", o["ink"])), ("Transpiration", 566, 84, "start", o.get("water", o["ink"])),
         ("Hot pavement", 214, 372, "middle", o.get("heat", o["ink"])), ("Shade", 640, 352, "middle", o.get("shade", o["ink"])),
         ("Root water uptake", 640, 598, "start", o.get("soilink", o["ink"]))]
    s = ""
    for t, x, y, a, c in L:
        t2 = t.upper() if o.get("caps") else t
        if o.get("pill"):
            w = len(t2)*o["size"]*.515+28; x0 = x-13 if a == "start" else x-w/2
            s += f'<rect x="{x0}" y="{y-o["size"]*.98}" width="{w}" height="{o["size"]*1.45}" rx="{o.get("prx",18)}" fill="{o["pill"]}" stroke="{o.get("pst","none")}" stroke-width="2"/>'
        if o.get("halo"): s += f'<text x="{x}" y="{y}" text-anchor="{a}" stroke="{o["halo"]}" stroke-width="7" stroke-linejoin="round" fill="none">{t2}</text>'
        s += f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}">{t2}</text>'
    return f'<g font-family="{o["font"]}" font-size="{o["size"]}" font-weight="{o.get("weight",500)}" {o.get("attr","")}>{s}</g>'
def scene(o):
    """Flat side view. o holds colours; stroke/sw outline everything."""
    st = f'stroke="{o["line"]}" stroke-width="{o.get("sw",0)}" stroke-linejoin="round"' if o.get("sw") else ""
    s = f'<rect width="960" height="470" fill="{o["sky"]}"/>' if o.get("sky") else ""
    s += o.get("behind", "")
    s += f'<rect x="0" y="494" width="960" height="146" fill="{o["soil"]}"/><rect x="0" y="470" width="960" height="26" fill="{o["road"]}" {st}/>'
    s += f'<g {st}><rect x="738" y="150" width="176" height="320" fill="{o["bld"]}"/>'
    for r in range(4):
        for c in range(3): s += f'<rect x="{758+c*50}" y="{176+r*66}" width="34" height="40" fill="{o["win"]}"/>'
    s += "</g>"
    s += f'<path d="M392 320L556 320L700 470L484 470Z" fill="{o["shadec"]}" opacity="{o.get("shadeo",.25)}"/>'
    s += "".join(f'<path d="{d}" fill="none" stroke="{o["root"]}" stroke-width="{o.get("rootw",9)}" stroke-linecap="round"/>' for d in ROOTS)
    s += f'<path d="M448 484C462 440 458 380 456 320L486 320C484 380 480 440 494 484Z" fill="{o["trunk"]}" {st}/>'
    if o.get("crownsvg"): s += o["crownsvg"]
    else:
        if o.get("sw"): s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{o["line"]}" stroke-width="{o["sw"]*2}"/>' for x, y, r in CROWN)
        s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{o["crown"]}"/>' for x, y, r in CROWN)
        if o.get("crown2"): s += "".join(f'<circle cx="{x-r*.22}" cy="{y-r*.22}" r="{r*.6}" fill="{o["crown2"]}"/>' for x, y, r in CROWN)
    s += f'<g {st}><path d="M612 470L612 424Q612 404 628 404Q644 404 644 424L644 470Z" fill="{o["person"]}"/><circle cx="628" cy="388" r="14" fill="{o["skin"]}"/></g>' if not o.get("noperson") else ""
    s += f'<circle cx="112" cy="104" r="46" fill="{o["sunc"]}" {st}/>'
    aw = o.get("aw", 5)
    s += f'<g fill="none" stroke-width="{aw}" stroke-linecap="round" {o.get("arrattr","")}><g stroke="{o["sunray"]}" marker-end="url(#a)">' + "".join(f'<path d="{d}" marker-end="url(#a)"/>' for d in ["M170 134L340 206", "M160 156L318 262", "M134 170L186 316"]) + "</g>"
    s += f'<g stroke="{o["heatc"]}">' + "".join(f'<path d="{wavy(x,456,402)}" marker-end="url(#a)"/>' for x in (150, 214, 278)) + "</g>"
    s += f'<g stroke="{o["waterc"]}">' + "".join(f'<path d="{wavy(x,y,y-62)}" marker-end="url(#a)"/>' for x, y in ((420, 104), (474, 98), (528, 104))) + '<path d="M628 574C580 566 540 540 512 512" marker-end="url(#a)"/></g></g>'
    return s + labels(o["lab"])
SANS = "Inter,Arial,sans-serif"
flat = dict(sky="#EAF4FB", soil="#B98A64", road="#6C7480", bld="#E9D9C3", win="#8FB6D9", shadec="#2C4A6B", root="#7A5234", trunk="#80573A", crown="#4C9F5D", crown2="#6BBB72", person="#D9574A", skin="#F2C9A5", sunc="#F8B831", sunray="#E5A019", heatc="#D8442F", waterc="#2476B8",
            lab=dict(font=SANS, size=25, ink="#1E2A36", weight=600, heat="#B3301D", water="#1A5E95", soilink="#fff"))
OUT["flat"] = svg(scene(flat))
# pastel modular (conference style): scene inside tinted rounded zones
p = dict(flat, sky=None, soil="#EFE1D3", road="#C9CED6", bld="#F6E7D4", win="#CFE0F0", shadec="#8AA0BE", root="#C8A588", trunk="#B99474", crown="#A9D5B0", crown2="#C6E6C8", person="#F0AFA4", skin="#F6DEC9", sunc="#FBDD92", sunray="#E0AE3C", heatc="#E08573", waterc="#6FA6D6", aw=4,
         behind='<rect x="24" y="24" width="292" height="420" rx="22" fill="#FFF4E3" stroke="#EBCB94" stroke-width="2" stroke-dasharray="8 6"/><rect x="330" y="24" width="370" height="420" rx="22" fill="#EDF7EF" stroke="#A5D0AE" stroke-width="2" stroke-dasharray="8 6"/><rect x="714" y="24" width="222" height="420" rx="22" fill="#EEF2FB" stroke="#AEBEE2" stroke-width="2" stroke-dasharray="8 6"/>',
         lab=dict(font=SANS, size=23, ink="#3B4552", weight=600, pill="#FFFFFF", pst="#D9DEE6"))
OUT["pastel"] = svg(scene(p))
none = {k: "#fff" for k in ("soil", "road", "bld", "win", "crown", "person", "skin", "sunc")}
# monoline
OUT["line"] = svg(scene(dict(none, sky=None, line="#1B1F24", sw=2.4, shadec="#1B1F24", shadeo=.07, root="#1B1F24", rootw=2.4, trunk="#fff", sunray="#1B1F24", heatc="#D2422D", waterc="#2069B0", aw=2.6,
            lab=dict(font=SANS, size=24, ink="#1B1F24", weight=400, heat="#B3301D", water="#1A5E95"))))
# black and white print
def pat(i, w, d, sw=1.4, bg="#fff"): return f'<pattern id="{i}" width="{w}" height="{w}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{w}" fill="{bg}"/><path d="{d}" stroke="#000" stroke-width="{sw}" fill="none"/></pattern>'
bwd = pat("h1", 9, "M-1 10L10 -1") + pat("h2", 12, "M0 12L12 0M0 0L12 12", 1.1) + pat("h3", 10, "M5 4.2V5.8", 3.2) + pat("h4", 8, "M0 4H8", 1)
OUT["print"] = svg(scene(dict(sky=None, soil="url(#h3)", road="#000", bld="#fff", win="url(#h4)", crown="url(#h1)", person="#fff", skin="#fff", sunc="#fff", line="#000", sw=2.6, shadec="url(#h1)", shadeo=.55, root="#000", rootw=6, trunk="#000", sunray="#000", heatc="#000", waterc="#000", aw=3.6,
            lab=dict(font="Arial,Liberation Sans,sans-serif", size=25, ink="#000", weight=700, halo="#fff"))), bwd)
# hand-drawn sketch
sk = '<filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9"/></filter>' + \
     '<pattern id="sg" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><rect width="11" height="11" fill="#EDF6EC"/><path d="M0 5H11" stroke="#3E9A56" stroke-width="3.2"/></pattern><pattern id="ss" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(-28)"><path d="M0 6H13" stroke="#B07A4C" stroke-width="2.4"/></pattern><pattern id="sb" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><path d="M0 6H12" stroke="#E0B35C" stroke-width="2.4"/></pattern>'
o = dict(sky=None, soil="url(#ss)", road="#FDFBF5", bld="url(#sb)", win="#FDFBF5", crown="url(#sg)", person="#E2674F", skin="#FDFBF5", sunc="#FFD24D", line="#2B2B2B", sw=3.2, shadec="#44546A", shadeo=.22, root="#6B4427", rootw=6, trunk="#B98A5E", sunray="#D99A16", heatc="#D8442F", waterc="#2B78C2", aw=4.6, lab=dict(font="Caveat", size=1, ink="#fff"))
a = scene(o).rsplit("<g font-family", 1)[0]
OUT["sketch"] = svg(f'<g filter="url(#r)">{a}</g>' + labels(dict(font="Caveat", size=39, ink="#222", weight=700, heat="#B3301D", water="#1A5E95", halo="#FDFBF5")), sk, "#FDFBF5")
# engraving
r = random.Random(3); e = ""
def hatch(x0, y0, x1, y1, step, ang=0, w=1.1, col="#2A211A"):
    s = ""; y = y0
    while y < y1:
        s += f"M{x0:.0f} {y+r.uniform(-.5,.5):.1f}Q{(x0+x1)/2:.0f} {y+ang+r.uniform(-1,1):.1f} {x1:.0f} {y+r.uniform(-.5,.5):.1f}"; y += step
    return f'<path d="{s}" stroke="{col}" stroke-width="{w}" fill="none"/>'
K = "#2A211A"
e += hatch(0, 14, 960, 300, 13, 0, .45) + '<circle cx="112" cy="104" r="78" fill="#F4ECDA"/>'
e += "".join(f'<path d="M{112+math.cos(t)*56:.1f} {104+math.sin(t)*56:.1f}L{112+math.cos(t)*(74+(k%2)*16):.1f} {104+math.sin(t)*(74+(k%2)*16):.1f}" stroke="{K}" stroke-width="1.6"/>' for k, t in ((k, k*math.pi/20) for k in range(40)))
e += f'<circle cx="112" cy="104" r="46" fill="#F4ECDA" stroke="{K}" stroke-width="2"/>' + "".join(f'<path d="M{112-math.sqrt(46**2-q*q)*.2:.1f} {104+q}H{112+math.sqrt(46**2-q*q):.1f}" stroke="{K}" stroke-width=".9"/>' for q in range(-40, 44, 5))
e += f'<rect x="738" y="150" width="176" height="320" fill="#F4ECDA" stroke="{K}" stroke-width="2"/>' + hatch(740, 154, 912, 468, 6, 0, .7) + hatch(860, 152, 912, 468, 3, 0, .8)
for i in range(4):
    for c in range(3): e += f'<rect x="{758+c*50}" y="{176+i*66}" width="34" height="40" fill="#F4ECDA" stroke="{K}" stroke-width="1.6"/>' + hatch(760+c*50, 178+i*66, 790+c*50, 214+i*66, 2.6, 0, 1.2)
e += hatch(0, 474, 960, 494, 4, 0, 1.3) + hatch(480, 470, 710, 496, 2.1, 0, 1.1) + f'<path d="M0 470H960M0 496H960" stroke="{K}" stroke-width="2.2"/>'
e += "".join(f'<path d="M{x:.0f} {y:.0f}l{r.uniform(3,9):.1f} {r.uniform(-3,3):.1f}" stroke="{K}" stroke-width="{r.uniform(.7,1.7):.1f}"/>' for x, y in ((r.uniform(0, 960), 500+140*r.random()**.8) for _ in range(1500)))
e += "".join(f'<path d="{d}" fill="none" stroke="#F4ECDA" stroke-width="15" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F4ECDA" stroke-width="2.4" stroke-dasharray="9 5"/>' for d in ROOTS)
e += f'<path d="M448 484C462 440 458 380 456 320L486 320C484 380 480 440 494 484Z" fill="#F4ECDA" stroke="{K}" stroke-width="2"/>' + "".join(f'<path d="M{460+q*3.2:.1f} 330C{462+q*2.7:.1f} 400 {461+q*2.7:.1f} 440 {454+q*4.4:.1f} 480" stroke="{K}" stroke-width="{.7+q*.17:.2f}" fill="none"/>' for q in range(8))
e += "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#F4ECDA"/>' for x, y, q in CROWN)
for x, y, q, t in sorted(leaves(1500, 4, 7, 5), key=lambda k: -k[3]):
    w = .6+2.1*(1-t)**1.3; an = r.uniform(0, 6.3); e += f'<path d="M{x:.1f} {y:.1f}q{math.cos(an)*q:.1f} {math.sin(an)*q-3:.1f} {math.cos(an)*q*1.6:.1f} {math.sin(an)*q*1.2:.1f}q{-q*.4:.1f} {q*.8:.1f} {-q*.9:.1f} {q*.6:.1f}" stroke="{K}" stroke-width="{w:.2f}" fill="none"/>'
e += f'<path d="M612 470L612 424Q612 404 628 404Q644 404 644 424L644 470Z" fill="{K}"/><circle cx="628" cy="388" r="13" fill="#F4ECDA" stroke="{K}" stroke-width="2"/>'
e += f'<g fill="none" stroke="{K}" stroke-width="2.6">' + "".join(f'<path d="{d}" marker-end="url(#a)"/>' for d in ["M190 144L336 206", "M176 168L318 262", "M142 186L186 316"]+[wavy(x, 456, 402) for x in (150, 214, 278)]+[wavy(x, y, y-62) for x, y in ((420, 104), (474, 98), (528, 104))]+["M628 574C580 566 540 540 512 512"]) + "</g>"
OUT["engrave"] = svg(e + labels(dict(font="IM Fell English,EB Garamond,serif", size=31, ink="#1D1611", weight=400, halo="#F4ECDA", attr='font-style="italic"')), "", "#F4ECDA").replace('x="196"', 'x="216"')
# watercolour
wd = '<filter id="w" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="4" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="24" result="d"/><feGaussianBlur in="d" stdDeviation="1.1" result="b"/><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.5 1.35" result="g"/><feComposite in="b" in2="g" operator="in" result="c"/><feMorphology in="b" operator="erode" radius="2.2" result="er"/><feComposite in="b" in2="er" operator="out" result="edge"/><feMerge><feMergeNode in="c"/><feMergeNode in="edge"/></feMerge></filter><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .32 0 0 0 .5 -.16"/></filter>'
q = '<g style="mix-blend-mode:multiply" filter="url(#w)" opacity=".8">'
w = q+'<path d="M-30 -30H990V300C820 350 640 280 470 330C300 370 140 310 -30 350Z" fill="#CFE4F1"/></g>'
w += q+'<rect x="-20" y="500" width="1000" height="180" fill="#C79A70"/></g>'+q+'<rect x="-20" y="560" width="1000" height="120" fill="#B98660" opacity=".7"/></g>'
w += q+'<rect x="-20" y="468" width="1000" height="32" fill="#8E97A6"/></g>'+q+'<path d="M392 340L556 340L700 474L484 474Z" fill="#8AA0C4" opacity=".6"/></g>'
w += q+'<rect x="738" y="150" width="176" height="320" fill="#EBCFA6"/></g>'+q+"".join(f'<rect x="{758+c*50}" y="{176+i*66}" width="34" height="40" fill="#7FA6CB"/>' for i in range(4) for c in range(3))+'</g>'+q+'<rect x="872" y="152" width="42" height="316" fill="#D9AE7E" opacity=".7"/></g>'
w += q+"".join(f'<path d="{d}" fill="none" stroke="#7D5031" stroke-width="10" stroke-linecap="round"/>' for d in ROOTS)+'<path d="M446 486C462 440 458 380 456 300L488 300C484 380 480 440 498 486Z" fill="#8A5A3A"/></g>'
for k, (n, lo_, hi_, cs) in enumerate([(46, 26, 40, ["#5E9F5A", "#BFD98A"]), (60, 14, 26, ["#3E7F56", "#A5CC74"]), (70, 6, 13, ["#2C6348", "#7DB45F"])]):
    w += q+"".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{g:.0f}" fill="{ramp(cs,t)}" opacity="{.55 if k<2 else .7}"/>' for x, y, g, t in leaves(n, lo_, hi_, 20+k))+"</g>"
w += q+'<circle cx="112" cy="104" r="62" fill="#FBE3A0"/></g>'+q+'<circle cx="112" cy="104" r="42" fill="#F6B63C"/></g>'
w += q+'<path d="M612 472L612 424Q612 404 628 404Q644 404 644 424L644 472Z" fill="#C9503F"/><circle cx="628" cy="388" r="13" fill="#E5AE86"/></g>'
w += '<g fill="none" stroke-width="5" stroke-linecap="round" opacity=".9">'+"".join(f'<path d="{d}" stroke="{c}" marker-end="url(#a)"/>' for d, c in [("M180 138L336 204", "#D99A2B"), ("M166 160L318 262", "#D99A2B"), ("M134 176L186 316", "#D99A2B")]+[(wavy(x, 456, 402), "#C94F38") for x in (150, 214, 278)]+[(wavy(x, y, y-62), "#3A7DB3") for x, y in ((420, 104), (474, 98), (528, 104))]+[("M628 574C580 566 540 540 512 512", "#2F6C9E")])+"</g>"
OUT["watercolor"] = svg(w+'<rect width="960" height="640" filter="url(#pp)" opacity=".55"/>'+labels(dict(font="Crimson Text,EB Garamond,serif", size=31, ink="#33291F", weight=600, attr='font-style="italic"')), wd, "#FCF9F1")
# blueprint
B = "#DCEBFF"
bp = '<pattern id="g1" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="#5C8FD0" stroke-width=".5" opacity=".55"/></pattern><pattern id="g2" width="80" height="80" patternUnits="userSpaceOnUse"><path d="M80 0H0V80" fill="none" stroke="#86B1E8" stroke-width="1" opacity=".6"/></pattern><pattern id="bh" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M-1 10L10 -1" stroke="#DCEBFF" stroke-width=".9" opacity=".6"/></pattern>'
nb = {k: "#174A8C" for k in ("road", "bld", "win", "crown", "person", "skin", "sunc", "trunk")}
b = scene(dict(nb, sky=None, soil="url(#bh)", line=B, sw=2, shadec="url(#bh)", shadeo=.8, root=B, rootw=2.4, sunray=B, heatc=B, waterc=B, aw=2.2, behind='<rect width="960" height="640" fill="url(#g1)"/><rect width="960" height="640" fill="url(#g2)"/>', lab=dict(font="Share Tech Mono,monospace", size=25, ink="#fff", weight=400, caps=1, halo="#174A8C")))
b += f'<g stroke="{B}" stroke-width="1.6" fill="none"><path d="M934 150V470M926 150H942M926 470H942"/><path d="M334 356H610M334 348V364M610 348V364" stroke-dasharray="none"/></g><g font-family="Share Tech Mono,monospace" font-size="20" fill="#fff"><text x="952" y="310" text-anchor="middle" transform="rotate(-90 952 310)" dy="2">16.0 m</text><rect x="352" y="344" width="70" height="24" fill="#174A8C"/><text x="387" y="363" text-anchor="middle">14 m</text></g>'
OUT["blueprint"] = svg(b, bp, "#174A8C")
# shaded semi-realistic
gd = "".join(f'<radialGradient id="l{i}" cx=".32" cy=".28" r=".85"><stop offset="0" stop-color="{mix(c,"#ffffff",.35)}"/><stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{mix(c,"#0b2a1a",.4)}"/></radialGradient>' for i, c in enumerate(["#1F5F3A", "#2F7D46", "#469A50", "#6DB75C", "#98CF6C"]))
gd += '<linearGradient id="sk" x2="0" y2="1"><stop offset="0" stop-color="#BBDDF3"/><stop offset="1" stop-color="#F6FAFC"/></linearGradient><linearGradient id="so" x2="0" y2="1"><stop offset="0" stop-color="#A9744B"/><stop offset=".45" stop-color="#8A5A38"/><stop offset="1" stop-color="#5D3A24"/></linearGradient><linearGradient id="ro" x2="0" y2="1"><stop offset="0" stop-color="#9BA2AB"/><stop offset="1" stop-color="#565D67"/></linearGradient><linearGradient id="bl"><stop offset="0" stop-color="#FBEBD5"/><stop offset="1" stop-color="#CBAE8D"/></linearGradient><linearGradient id="wi" x2="1" y2="1"><stop offset="0" stop-color="#D9EEFB"/><stop offset="1" stop-color="#4E86B5"/></linearGradient><linearGradient id="tr"><stop offset="0" stop-color="#B98659"/><stop offset=".5" stop-color="#7F5232"/><stop offset="1" stop-color="#4B2E1B"/></linearGradient><radialGradient id="su" cx=".38" cy=".34"><stop offset="0" stop-color="#FFF6C9"/><stop offset=".6" stop-color="#FFC83D"/><stop offset="1" stop-color="#F29A1C"/></radialGradient><radialGradient id="gl"><stop offset=".4" stop-color="#FFE08A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE08A" stop-opacity="0"/></radialGradient><linearGradient id="pe"><stop offset="0" stop-color="#F0796B"/><stop offset="1" stop-color="#A93226"/></linearGradient><radialGradient id="fa" cx=".35" cy=".3"><stop offset="0" stop-color="#FFE6CF"/><stop offset="1" stop-color="#D09A70"/></radialGradient><filter id="bl2"><feGaussianBlur stdDeviation="9"/></filter><filter id="ds"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-opacity=".3"/></filter>'
cr = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.0f}" fill="url(#l{min(4,int(t*5))})"/>' for x, y, q, t in sorted(leaves(330, 13, 24, 9), key=lambda k: k[3]))
o = dict(sky="url(#sk)", soil="url(#so)", road="url(#ro)", bld="url(#bl)", win="url(#wi)", shadec="#1E3048", shadeo=.2, root="#D9B48C", rootw=8, trunk="url(#tr)", crownsvg=cr, person="url(#pe)", skin="url(#fa)", sunc="url(#su)", sunray="#F0A51F", heatc="#D8442F", waterc="#2D86CC", aw=6, arrattr='filter="url(#ds)"',
         behind='<circle cx="112" cy="104" r="110" fill="url(#gl)"/>', lab=dict(font=SANS, size=25, ink="#16212C", weight=600, heat="#9E2716", water="#124F80", soilink="#fff"))
OUT["shaded"] = svg(scene(o)+'<ellipse cx="590" cy="482" rx="120" ry="9" fill="#111C2B" opacity=".4" filter="url(#bl2)"/>'+"".join(f'<ellipse cx="{x}" cy="{y}" rx="{a_}" ry="{b_}" fill="#3F2716" opacity=".35"/>' for x, y, a_, b_ in [(80, 560, 22, 9), (190, 604, 30, 11), (260, 535, 14, 6), (720, 530, 20, 8), (905, 612, 30, 11), (900, 525, 14, 6)]), gd)
# dark
dk = dict(flat, sky="#0E1422", soil="#23202B", road="#3A4356", bld="#1C2740", win="#FFCF70", shadec="#000000", shadeo=.4, root="#8C6BC6", trunk="#6C5A86", crown="#1F8A70", crown2="#35C29A", person="#FF7A6B", skin="#FFD9BF", sunc="#FFC24B", sunray="#FFC24B", heatc="#FF6A55", waterc="#4CC3FF",
          lab=dict(font=SANS, size=28, ink="#F2F5FA", weight=600, heat="#FF9384", water="#7DD5FF", sun="#FFD585"))
OUT["dark"] = svg(scene(dk))
# editorial bold
ed = dict(sky="#FFFFFF", soil="#111111", road="#111111", bld="#D7D7D2", win="#FFFFFF", shadec="#111111", shadeo=.12, root="#FFFFFF", rootw=6, trunk="#111111", crown="#0B7A4B", person="#111111", skin="#111111", sunc="#E4281B", sunray="#E4281B", heatc="#E4281B", waterc="#1553D6", aw=8, lab=dict(font=SANS, size=1, ink="#fff"))
a = scene(ed).rsplit("<g font-family", 1)[0]
OUT["editorial"] = svg(a+f'<g font-family="Archivo,Inter,sans-serif" font-weight="800" font-size="30" fill="#111"><text x="196" y="96" fill="#E4281B">Sun in</text><text x="566" y="66" fill="#1553D6" >Water vapour out</text><text x="566" y="100" font-size="22" font-weight="500">carries heat away</text><text x="214" y="376" text-anchor="middle" fill="#E4281B">Hot</text><text x="640" y="352" text-anchor="middle">Cool</text><text x="640" y="596" fill="#fff">Roots drink</text></g>')
# cartoon
ct = '<g stroke="#2B2B2B" stroke-width="4" stroke-linecap="round" fill="none">'
face = lambda x, y, s=1, m=1: f'<circle cx="{x-13*s}" cy="{y}" r="{4.6*s}" fill="#2B2B2B" stroke="none"/><circle cx="{x+13*s}" cy="{y}" r="{4.6*s}" fill="#2B2B2B" stroke="none"/><path d="M{x-10*s} {y+12*s}q{10*s} {11*s*m} {20*s} 0"/><circle cx="{x-25*s}" cy="{y+11*s}" r="{5*s}" fill="#FF9AA0" stroke="none" opacity=".8"/><circle cx="{x+25*s}" cy="{y+11*s}" r="{5*s}" fill="#FF9AA0" stroke="none" opacity=".8"/>'
c = dict(flat, sky="#DDF3FF", soil="#E2B07E", road="#9AA5B5", bld="#FFE2B8", win="#A9DBF7", crown="#6FCF7A", crown2="#8FE096", trunk="#B97E52", root="#A46B42", person="#FF7F6E", skin="#FFDDBF", sunc="#FFD23F", line="#2B2B2B", sw=4, aw=6, lab=dict(font="Nunito,Inter,sans-serif", size=26, ink="#2B2B2B", weight=800, pill="#fff", pst="#2B2B2B", prx=16))
OUT["cartoon"] = svg(scene(c)+ct+face(112, 100, 1.1)+face(470, 226, 1.7)+'<path d="M622 392q6 5 12 0" stroke-width="2.6"/><circle cx="623" cy="385" r="2" fill="#2B2B2B" stroke="none"/><circle cx="633" cy="385" r="2" fill="#2B2B2B" stroke="none"/></g>')
# low poly
rg = np.random.default_rng(5)
def poly(P, fn, inside):
    T = Delaunay(P); s = ""
    for t in T.simplices:
        q_ = P[t]; c_ = q_.mean(0)
        if inside(*c_): col = fn(*c_); s += f'<path d="M{q_[0,0]:.0f} {q_[0,1]:.0f}L{q_[1,0]:.0f} {q_[1,1]:.0f}L{q_[2,0]:.0f} {q_[2,1]:.0f}Z" fill="{col}" stroke="{col}" stroke-width=".8"/>'
    return s
def gridpts(x0, x1, y0, y1, st):
    P = [(x+(rg.uniform(-.36, .36)*st if x0 < x < x1 else 0), y+(rg.uniform(-.36, .36)*st if y0 < y < y1 else 0)) for x in np.linspace(x0, x1, int((x1-x0)/st)+1) for y in np.linspace(y0, y1, max(2, int((y1-y0)/st)+1))]
    return np.array(P)
l = poly(gridpts(0, 960, 0, 470, 94), lambda x, y: ramp(["#9CC9E8", "#CFE6F3", "#F3EFE2"], y/470+rg.uniform(-.07, .07)), lambda x, y: 1)
l += poly(gridpts(0, 960, 494, 640, 48), lambda x, y: ramp(["#C48F63", "#9C6B45", "#74492D"], (y-494)/146+rg.uniform(-.16, .16)), lambda x, y: 1)
l += poly(gridpts(0, 960, 470, 496, 40), lambda x, y: ramp(["#8B93A0", "#5E6672"], rg.uniform(0, 1)*.6+(.35 if 484 < x < 700 else 0)), lambda x, y: 1)
l += poly(gridpts(738, 914, 150, 470, 46), lambda x, y: ramp(["#F7E3C4", "#D8B88E"], (x-738)/176+rg.uniform(-.15, .15)), lambda x, y: 1)
l += "".join(f'<path d="M{x} {y}h34v40z" fill="#9CC4E4"/><path d="M{x} {y}v40h34z" fill="#6E9FC8"/>' for x, y in ((758+c_*50, 176+i*66) for i in range(4) for c_ in range(3)))
l += "".join(f'<path d="{d}" fill="none" stroke="#D8B48A" stroke-width="8" stroke-linejoin="bevel"/>' for d in ["M470 486L420 524L340 548", "M470 486L432 540L396 596", "M470 486L476 550L474 612", "M470 486L512 540L552 592", "M470 486L540 516L612 540"])
l += '<path d="M448 484L458 320L472 320L470 484Z" fill="#A06C45"/><path d="M470 484L472 320L486 320L494 484Z" fill="#6B4328"/>'
ang = np.linspace(0, 2*np.pi, 90); rim = []
for t in ang[:-1]:
    k_ = 0
    while incrown(470+math.cos(t)*k_, 228+math.sin(t)*k_): k_ += 2
    rim.append((470+math.cos(t)*k_, 228+math.sin(t)*k_))
P = np.array([(x, y) for x, y, _, _ in leaves(70, 1, 2, 12)]+rim[::4])
l += poly(P, lambda x, y: ramp(["#1F6B45", "#3C9A57", "#7CC466", "#B4DD7C"], .5+((470-x)*.45+(225-y))/200+rg.uniform(-.13, .13)), lambda x, y: incrown(x, y, -6))
sp = np.array([(112, 104)]+[(112+48*math.cos(t), 104+48*math.sin(t)) for t in np.arange(8)*math.pi/4])
l += poly(sp, lambda x, y: ramp(["#FFE28A", "#F6A821"], (y-60)/90), lambda x, y: 1)
l += '<path d="M612 470L612 420L628 404L628 470Z" fill="#E8705F"/><path d="M628 470L628 404L644 420L644 470Z" fill="#B84335"/><path d="M628 374L641 382L641 394L628 402L615 394L615 382Z" fill="#EFC09A"/>'
l += '<g fill="none" stroke-width="5">'+"".join(f'<path d="{d}" stroke="{c_}" marker-end="url(#a)"/>' for d, c_ in [("M174 136L340 206", "#E08E12"), ("M160 156L318 262", "#E08E12"), ("M134 170L186 316", "#E08E12")]+[(f"M{x} 456l-9 -18l18 -18l-9 -20", "#C93E2A") for x in (150, 214, 278)]+[(f"M{x} {y}l-9 -20l18 -20l-9 -22", "#1F6FB2") for x, y in ((420, 104), (474, 98), (528, 104))]+[("M628 574L560 552L512 512", "#9ED2F7")])+"</g>"
OUT["lowpoly"] = svg(l+labels(dict(font=SANS, size=25, ink="#1C2733", weight=600, soilink="#fff")))
# duotone riso
rd = '<pattern id="d1" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="4" cy="4" r="2.3" fill="#1B3FA0"/></pattern><pattern id="d2" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(60)"><circle cx="4" cy="4" r="2.6" fill="#FF5A4E"/></pattern><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2"/><feColorMatrix values="0 0 0 0 .97 0 0 0 0 .95 0 0 0 0 .9 0 0 0 1.9 -1.02"/></filter>'
R, U = "#FF5A4E", "#1B3FA0"
m = f'<g style="mix-blend-mode:multiply" transform="translate(3 -2)"><circle cx="112" cy="104" r="50" fill="{R}"/><rect x="738" y="150" width="176" height="320" fill="url(#d2)"/><rect y="494" width="960" height="146" fill="{R}" opacity=".55"/><path d="M0 440H300V470H0Z" fill="{R}" opacity=".5"/>'+"".join(f'<circle cx="{x-r_*.25:.0f}" cy="{y-r_*.2:.0f}" r="{r_*.62:.0f}" fill="#FFC9A8"/>' for x, y, r_ in CROWN)+f'<path d="M612 470L612 424Q612 404 628 404Q644 404 644 424L644 470Z" fill="{R}"/>'+f'<g stroke="{R}" fill="none" stroke-width="7">'+"".join(f'<path d="{d}" marker-end="url(#a)"/>' for d in ["M170 134L340 206", "M160 156L318 262", "M134 170L186 316"]+[wavy(x, 436, 392) for x in (150, 214, 278)])+"</g></g>"
m += f'<g style="mix-blend-mode:multiply"><rect y="470" width="960" height="26" fill="{U}"/><path d="M392 320L556 320L700 470L484 470Z" fill="url(#d1)" opacity=".6"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="url(#d1)"/>' for x, y, r_ in CROWN)+f'<path d="M448 484C462 440 458 380 456 320L486 320C484 380 480 440 494 484Z" fill="{U}"/>'+"".join(f'<path d="{d}" fill="none" stroke="{U}" stroke-width="8" stroke-linecap="round"/>' for d in ROOTS)+"".join(f'<rect x="{758+c_*50}" y="{176+i*66}" width="34" height="40" fill="{U}"/>' for i in range(4) for c_ in range(3))+f'<circle cx="628" cy="388" r="14" fill="{U}"/><g stroke="{U}" fill="none" stroke-width="7">'+"".join(f'<path d="{wavy(x,y,y-62)}" marker-end="url(#a)"/>' for x, y in ((420, 104), (474, 98), (528, 104)))+'<path d="M628 574C580 566 540 540 512 512" marker-end="url(#a)"/></g></g><rect width="960" height="640" filter="url(#gr)"/>'
OUT["duotone"] = svg(m+labels(dict(font="Archivo,Inter,sans-serif", size=28, ink=U, weight=800)).replace('y="372"', 'y="366"'), rd, "#F8F3E7")
# isometric
C30, S30 = math.cos(math.pi/6), .5
def iso(x, y, z): return (500+(x-y)*C30*46, 318+(x+y)*S30*46-z*46)
def P3(pts, fill, ex=""): return '<path d="M'+"L".join("%.1f %.1f" % iso(*p_) for p_ in pts)+f'Z" fill="{fill}" {ex}/>'
def bx(x, y, z, w_, d_, h_, top, left, right): return P3([(x, y+d_, z), (x+w_, y+d_, z), (x+w_, y+d_, z+h_), (x, y+d_, z+h_)], left)+P3([(x+w_, y, z), (x+w_, y+d_, z), (x+w_, y+d_, z+h_), (x+w_, y, z+h_)], right)+P3([(x, y, z+h_), (x+w_, y, z+h_), (x+w_, y+d_, z+h_), (x, y+d_, z+h_)], top)
i_ = bx(-4, -4, -2.1, 8, 8, 1.8, "#B98A64", "#B98A64", "#94694A")+bx(-4, -4, -.3, 8, 8, .3, "#D8DCE3", "#A9AFBA", "#8B92A0")
i_ += P3([(-4, -.3, 0), (4, -.3, 0), (4, 1.5, 0), (-4, 1.5, 0)], "#6D7582")+"".join(P3([(x, .55, 0), (x+.7, .55, 0), (x+.7, .65, 0), (x, .65, 0)], "#fff") for x in np.arange(-3.8, 4, 1.3))
i_ += P3([(-.6, 3.4, 0), (.6, 2.1, 0), (2.5, 2.1, 0), (3.2, 2.8, 0), (2.4, 3.8, 0), (.6, 3.8, 0)], "#6F7E97", 'opacity=".6"')
i_ += bx(-1.6, -3.7, 0, 3.6, 2.5, 3.3, "#F7EBDB", "#EAD5B8", "#CDB08A")
for k in range(3):
    for j in range(4): i_ += P3([(-1.3+j*.82, -1.2, .5+k*.95), (-.8+j*.82, -1.2, .5+k*.95), (-.8+j*.82, -1.2, 1.1+k*.95), (-1.3+j*.82, -1.2, 1.1+k*.95)], "#8FB6D9")
    for j in range(3): i_ += P3([(2, -3.45+j*.75, .5+k*.95), (2, -3+j*.75, .5+k*.95), (2, -3+j*.75, 1.1+k*.95), (2, -3.45+j*.75, 1.1+k*.95)], "#6B98C2")
tx, ty = iso(-.6, 3.2, 0)
i_ += f'<path d="M{tx-9} {ty}V{ty-90}H{tx+9}V{ty}Z" fill="#80573A"/><path d="M{tx} {ty}V{ty-90}H{tx+9}V{ty}Z" fill="#5F3E28"/>'
for dx, dy, q_ in [(-34, -108, 40), (36, -104, 42), (0, -140, 52), (4, -98, 38)]: i_ += f'<circle cx="{tx+dx}" cy="{ty+dy}" r="{q_}" fill="#3F8A50"/><circle cx="{tx+dx-q_*.2}" cy="{ty+dy-q_*.2}" r="{q_*.74}" fill="#5CB068"/>'
rx, ry = iso(-.6, 4, -.3)
i_ += "".join(f'<path d="M{rx} {ry}l{a_} {b_}" stroke="#5F3E28" stroke-width="6" stroke-linecap="round"/>' for a_, b_ in [(-46, 14), (-22, 48), (10, 66), (44, 62)])
px, py = iso(1.7, 2.9, 0); i_ += f'<path d="M{px-9} {py}v-30q9 -12 18 0v30z" fill="#D9574A"/><circle cx="{px}" cy="{py-46}" r="10" fill="#F2C9A5"/>'
hx, hy = iso(3, .6, 0)
i_ += '<circle cx="98" cy="92" r="42" fill="#F8B831"/><g fill="none" stroke-width="5" stroke-linecap="round">'+"".join(f'<path d="{d}" stroke="{c_}" marker-end="url(#a)"/>' for d, c_ in [("M146 120L262 206", "#E5A019"), ("M130 138L240 258", "#E5A019")]+[(wavy(hx+x, hy+y, hy+y-46), "#D8442F") for x, y in ((-46, -14), (-4, 6), (38, 26))]+[(wavy(tx+x, ty-200, ty-250), "#2476B8") for x in (-34, 2, 38)]+[(f"M{rx-104} {ry+66}Q{rx-60} {ry+62} {rx-34} {ry+40}", "#2476B8")])+"</g>"
OUT["isometric"] = svg(i_+f'<g font-family="{SANS}" font-size="24" font-weight="600" fill="#1E2A36"><text x="152" y="84">Solar radiation</text><text x="{tx-52:.0f}" y="{ty-266:.0f}" fill="#1A5E95">Transpiration</text><text x="770" y="262" fill="#B3301D">Hot pavement</text><path d="M764 262L{hx+54:.0f} {hy-14:.0f}" stroke="#B3301D" stroke-width="2"/><text x="700" y="600">Shade</text><path d="M692 590L{px+44:.0f} {py+4:.0f}" stroke="#1E2A36" stroke-width="2"/><text x="40" y="{ry+100:.0f}" fill="#1A5E95">Root water uptake</text></g>', "", "#F4F7FA")
# clay render with label overlay
im = base64.b64encode(open("/home/claude/src/clay.png", "rb").read()).decode()
OUT["render3d"] = svg(f'<image href="data:image/png;base64,{im}" width="960" height="640"/><g font-family="{SANS}" font-size="25" font-weight="600" fill="#1E2A36">'
   '<text x="190" y="50">Solar radiation</text><text x="566" y="62">Transpiration</text><text x="150" y="340">Hot pavement</text><path d="M236 350L258 414" stroke="#1E2A36" stroke-width="2"/><text x="470" y="436">Shade</text></g>'
   '<g fill="none" stroke-width="7" stroke-linecap="round">'+"".join(f'<path d="{d}" stroke="{c_}" marker-end="url(#a)"/>' for d, c_ in [("M272 124L352 158", "#E9A21B"), ("M262 150L340 208", "#E9A21B")]+[(wavy(x, 78, 28), "#2D86CC") for x in (446, 490, 534)])+"</g>"
   f'<g font-family="{SANS}" font-size="25" font-weight="600" fill="#fff"><text x="640" y="516">Root water</text><text x="640" y="546">uptake</text></g>')
