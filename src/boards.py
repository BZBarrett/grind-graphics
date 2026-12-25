"""Each look applied to other content: a bar chart and a three-step loop. OUT {name: svg 960x360}."""
import re, math, random
import looks, looks2
OUT = {}
SANS = "Inter,Arial,sans-serif"
def defs_of(m, k):
    t = m.OUT[k]; return re.search(r"</marker>(.*?)</defs>", t, re.S).group(1)
VAL = [("A", 178), ("B", 132), ("C", 92), ("D", 54)]
def board(t):
    c, ink = t["cols"], t.get("ink", "#1E2A36"); st = f'stroke="{t["line"]}" stroke-width="{t.get("sw", 2)}" stroke-linejoin="round"' if t.get("line") else ""
    sh = f'filter="url(#{t["sh"]})"' if t.get("sh") else ""; rx = t.get("rx", 0); base = 286; aw = t.get("aw", 5); ac = t.get("ac", ink); ex = t.get("extr")
    shp = f'<g {sh}>'
    for i, (n, h) in enumerate(VAL):
        x = 96+i*84; y = base-h
        if ex:
            dx, dy = ex; shp += f'<path d="M{x} {y}l{dx} {-dy}h56l{-dx} {dy}z" fill="{looks.mix(c[i], "#ffffff", .32)}"/><path d="M{x+56} {y}l{dx} {-dy}V{base-dy}l{-dx} {dy}z" fill="{looks.mix(c[i], "#000000", .26)}"/>'
        if t.get("rings"): shp += "".join(f'<rect x="{x+k*7}" y="{y+k*9}" width="{56-k*14}" height="{h-k*9}" fill="none" stroke="{c[i]}" stroke-width="{2.6 if k == 0 else 1.3}"/>' for k in range(4))
        else: shp += f'<rect x="{x}" y="{y}" width="56" height="{h}" rx="{min(rx, 14)}" fill="{c[i]}" {st}/>'
        if t.get("two"): shp += f'<rect x="{x}" y="{y}" width="28" height="{h}" fill="{t["two"][i]}"/>'
    shp += "</g>"
    axis = f'<path d="M72 84V{base}H440" fill="none" stroke="{ink}" stroke-width="{t.get("axw", 2.4)}"/>' + "".join(f'<path d="M64 {base-v}H72" stroke="{ink}" stroke-width="2"/>' for v in (0, 90, 180))
    nd = t.get("nodes", c[:3]); ni = t.get("nink", ["#fff"]*3); P = [(560, 118), (846, 118), (703, 272)]; N = ["Data", "Model", "Insight"]; g = ""
    for i, (x, y) in enumerate(P):
        if ex: dx, dy = ex; g += f'<path d="M{x-72} {y-36}l{dx} {-dy}h144l{-dx} {dy}z" fill="{looks.mix(nd[i], "#ffffff", .32)}"/><path d="M{x+72} {y-36}l{dx} {-dy}v72l{-dx} {dy}z" fill="{looks.mix(nd[i], "#000000", .26)}"/>'
        if t.get("rings"): g += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{78-k*8}" ry="{44-k*7}" fill="none" stroke="{nd[i]}" stroke-width="{2.6 if k == 0 else 1.2}"/>' for k in range(3))
        elif t.get("round"): g += f'<circle cx="{x}" cy="{y}" r="56" fill="{nd[i]}" {st}/>'
        else: g += f'<rect x="{x-72}" y="{y-36}" width="144" height="72" rx="{rx}" fill="{nd[i]}" {st}/>'
    r = 60 if t.get("round") else 84
    ar = f'<g fill="none" stroke="{ac}" stroke-width="{aw}" stroke-linecap="{t.get("cap", "round")}">' + f'<path d="M{560+r+(ex[0] if ex else 0)} 118H{846-r-4}" marker-end="url(#a)"/><path d="M{832 if not t.get("round") else 820} {164 if not t.get("round") else 174}Q812 250 {703+r+8+(ex[0] if ex else 0)} 268" marker-end="url(#a)"/><path d="M{703-r-2} 268Q592 250 574 {168 if not t.get("round") else 184}" marker-end="url(#a)" stroke-dasharray="{t.get("dash", "11 9")}"/></g>'
    f, z, w = t.get("font", SANS), t.get("size", 25), t.get("weight", 600); up = (lambda s: s.upper()) if t.get("caps") else (lambda s: s)
    hal = f'stroke="{t["halo"]}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"' if t.get("halo") else ""; it = 'font-style="italic"' if t.get("it") else ""
    tx = f'<g font-family="{f}" font-size="{z}" font-weight="{w}" {it} {hal}>' + "".join(f'<text x="{124+i*84}" y="318" text-anchor="middle" fill="{ink}">{n}</text>' for i, (n, h) in enumerate(VAL)) + f'<text x="72" y="58" fill="{ink}">{up("Measured effect")}</text>' + "".join(f'<text x="{x}" y="{y}" dy=".35em" text-anchor="middle" fill="{ni[i]}">{up(N[i])}</text>' for i, (x, y) in enumerate(P)) + "</g>"
    body = t.get("under", "") + (f'<g filter="url(#{t["filt"]})">' if t.get("filt") else "<g>") + axis + shp + g + ar + "</g>" + t.get("over", "") + tx
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 360" width="960" height="360"><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>{t.get("defs", "")}</defs><rect width="960" height="360" fill="{t.get("bg", "#fff")}"/>{body}</svg>'
K = "#1B1F24"; dk = ["#1E2A36"]*3
r = random.Random(7)
pats = lambda *a: "".join(looks.pat(i, w, d, s, bg) for i, w, d, s, bg in a)
T = dict(
 flat=dict(cols=["#4C9F5D", "#E5A019", "#2476B8", "#8FB6D9"], bg="#fff", rx=8),
 grayaccent=dict(cols=["#0F7FBF", "#B4B9BF", "#C9CDD2", "#D9DCE0"], ink="#4A5058", nodes=["#D3D6DA", "#0F7FBF", "#D3D6DA"], nink=["#33383E", "#fff", "#33383E"], ac="#9298A0", rx=6),
 pastel=dict(cols=["#A9D5B0", "#FBDD92", "#BFD7EE", "#F0C4BB"], nodes=["#FFF4E3", "#EDF7EF", "#EEF2FB"], nink=["#3B4552"]*3, ink="#3B4552", rx=18, line="#9FB4C9", sw=2, ac="#7C8DA0", aw=4, under='<rect x="24" y="16" width="440" height="328" rx="22" fill="#FBFCFD" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="8 6"/><rect x="480" y="16" width="456" height="328" rx="22" fill="#FBFCFD" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="8 6"/>'),
 line=dict(cols=["#fff"]*4, line=K, sw=2.4, ink=K, nink=[K]*3, aw=2.6, weight=400, rx=4),
 stipple=dict(cols=["url(#t1)", "url(#t2)", "url(#t3)", "url(#t4)"], nodes=["#fff"]*3, line=K, sw=2, nink=[K]*3, ink=K, aw=2.4, font="EB Garamond,serif", size=30, weight=500, round=1, defs=""),
 print=dict(cols=["#000", "url(#h1)", "url(#h3)", "#fff"], nodes=["#fff"]*3, nink=["#000"]*3, line="#000", sw=2.6, ink="#000", aw=3.6, weight=700, font="Liberation Sans,Arial", defs=looks.bwd),
 sketch=dict(cols=["url(#sg)", "url(#sb)", "url(#ss)", "#FDFBF5"], nodes=["#E7F1FB", "#EAF6EA", "#FFF1CF"], nink=["#222"]*3, line="#2B2B2B", sw=3.2, ink="#2B2B2B", bg="#FDFBF5", font="Caveat", size=37, weight=700, filt="r", defs=looks.sk, rx=14, ac="#2B78C2"),
 chalk=dict(cols=["url(#cg)", "url(#cs)", "#2A4038", "#2A4038"], nodes=["#2A4038"]*3, nink=["#FFE995", "#B4E0FF", "#FFB3A4"], line="#F4F4EE", sw=3.6, ink="#F4F4EE", bg="#2A4038", font="Patrick Hand", size=33, weight=400, filt="ck", rx=12, halo="#2A4038", ac="#FFE27A", under='<rect width="960" height="360" filter="url(#sm)" opacity=".35"/>', defs=defs_of(looks2, "chalk")),
 inkwash=dict(cols=["none"]*4, nodes=["none"]*3, nink=["#26221F"]*3, line="#26221F", sw=2, ink="#26221F", bg="#FFFDF8", font="Patrick Hand", size=31, weight=400, filt="iw", aw=2.4, defs=defs_of(looks2, "inkwash"), rx=6, under='<g filter="url(#wb)" opacity=".7"><rect x="104" y="114" width="56" height="176" fill="#B7CFA2"/><rect x="188" y="160" width="56" height="130" fill="#EADBC3"/><rect x="272" y="200" width="56" height="90" fill="#B9C6D6"/><rect x="356" y="238" width="56" height="52" fill="#F6D98F"/><rect x="496" y="90" width="144" height="72" fill="#B9C6D6"/><rect x="782" y="90" width="144" height="72" fill="#B7CFA2"/><rect x="640" y="244" width="144" height="72" fill="#F6D98F"/></g>'),
 engrave=dict(cols=["url(#e1)", "url(#e2)", "url(#e3)", "url(#e4)"], nodes=["#F4ECDA"]*3, nink=["#1D1611"]*3, line="#2A211A", sw=2, ink="#2A211A", bg="#F4ECDA", font="IM Fell English,serif", it=1, size=30, weight=400, aw=2.6, round=1, defs=pats(("e1", 3.4, "M0 1.5H4", 1.7, "#F4ECDA"), ("e2", 5, "M-1 6L6 -1", 1.3, "#F4ECDA"), ("e3", 7, "M0 3H7", 1, "#F4ECDA"), ("e4", 11, "M0 5H11", .9, "#F4ECDA")).replace('stroke="#000"', 'stroke="#2A211A"')),
 watercolor=dict(cols=["#5E9F5A", "#F0B24A", "#6FA6CF", "#D98A6C"], nodes=["#A9CBE2", "#B9D79A", "#F6CF86"], nink=["#33291F"]*3, ink="#33291F", bg="#FCF9F1", font="Crimson Text,serif", it=1, size=30, filt=None, sh="w", defs=looks.wd.replace('scale="24"', 'scale="8"'), over='<rect width="960" height="360" filter="url(#pp)" opacity=".55"/>', ac="#5A6F86", rx=20),
 papercut=dict(cols=["#2F7A55", "#E9B97C", "#6C93A8", "#D9574A"], nodes=["#B3D5E2", "#A6D07F", "#F6D58A"], nink=["#33291F"]*3, ink="#33291F", bg="#F6EFE3", sh="s1", rx=16, defs=defs_of(looks2, "papercut"), ac="#7C4F32", aw=7, weight=700, over='<rect width="960" height="360" filter="url(#pt)" opacity=".5"/>'),
 blueprint=dict(cols=["url(#bh)", "url(#bh)", "url(#bh)", "url(#bh)"], nodes=["#174A8C"]*3, nink=["#fff"]*3, line="#DCEBFF", sw=2, ink="#DCEBFF", bg="#174A8C", font="Share Tech Mono", weight=400, caps=1, aw=2.4, halo="#174A8C", defs=looks.bp, under='<rect width="960" height="360" fill="url(#g1)"/><rect width="960" height="360" fill="url(#g2)"/>'),
 contour=dict(cols=["#2F7F4F", "#D2553F", "#4F79C0", "#B87B0E"], rings=1, nink=["#26303B"]*3, ink="#26303B", bg="#FBFAF5", aw=3, ac="#5B6470", halo="#FBFAF5"),
 shaded=dict(cols=["url(#l2)", "url(#su)", "url(#wi)", "url(#pe)"], nodes=["url(#bl)", "url(#l3)", "url(#wi)"], nink=["#16212C"]*3, ink="#16212C", sh="ds", rx=14, defs=looks.gd, ac="#2D86CC", under='<rect width="960" height="360" fill="url(#sk)" opacity=".45"/>'),
 translucent=dict(cols=["#8FD6B4", "#F6B9A9", "#B6C6F0", "#FFD98F"], nodes=["#C9D6F6", "#BFE8D3", "#FFE2A8"], line="#4664B0", sw=1.8, nink=["#25304A"]*3, ink="#25304A", rx=30, ac="#4664B0", aw=4, under='<g style="mix-blend-mode:multiply"><circle cx="640" cy="180" r="120" fill="#DCE6FB"/><circle cx="770" cy="180" r="120" fill="#DDF3E6"/></g>'),
 isometric=dict(cols=["#4C9F5D", "#E9A93A", "#4F86BE", "#D9665A"], nodes=["#8FB6D9", "#8CC79A", "#F2CC86"], nink=["#1E2A36"]*3, bg="#F4F7FA", extr=(18, 12)),
 lowpoly=dict(cols=["#2F8A57", "#F0A531", "#3F7DB5", "#D0584A"], two=["#6DBB6C", "#FFD06B", "#7FB2DC", "#EC8B7B"], nodes=["#A9CBE6", "#A9D48F", "#FFD98A"], nink=["#1C2733"]*3, ink="#1C2733", bg="#F4F7F9", cap="butt"),
 icons=dict(cols=["#2F8A57", "#E39A17", "#2476B8", "#D2452F"], round=1, rx=10, aw=6, ac="#2B333D", weight=700),
 editorial=dict(cols=["#E4281B", "#111", "#8D8D88", "#D7D7D2"], nodes=["#111", "#E4281B", "#0B7A4B"], ink="#111", font="Archivo", weight=800, size=28, aw=9, axw=5),
 bauhaus=dict(cols=["#D8301F", "#1F4FA3", "#F2B517", "#161616"], nodes=["#F2B517", "#1F4FA3", "#D8301F"], nink=["#161616", "#fff", "#fff"], ink="#161616", bg="#F3EBDB", font="Jost", weight=700, size=27, aw=8, axw=6, round=1, cap="butt"),
 cartoon=dict(cols=["#6FCF7A", "#FFD23F", "#7FC4F5", "#FF7F6E"], nodes=["#DDF3FF", "#D9F5DC", "#FFF0B8"], line="#2B2B2B", sw=4, nink=["#2B2B2B"]*3, ink="#2B2B2B", rx=24, font="Nunito", weight=800, size=26, aw=6, axw=4, bg="#fff"),
 dark=dict(cols=["#FFC24B", "#4CC3FF", "#35C29A", "#5A6684"], nodes=["#1C2740", "#FFC24B", "#1C2740"], nink=["#F2F5FA", "#0E1422", "#F2F5FA"], line="#5A6684", sw=1.5, ink="#F2F5FA", bg="#0E1422", rx=10, ac="#C6CCD8", size=27),
 duotone=dict(cols=["#1B3FA0", "url(#d1)", "url(#d2)", "#FF5A4E"], nodes=["#FFC9C2", "#FFC9C2", "#FFC9C2"], nink=["#1B3FA0"]*3, ink="#1B3FA0", bg="#F8F3E7", font="Archivo", weight=800, size=27, aw=7, defs=looks.rd, over='<rect width="960" height="360" filter="url(#gr)"/>'),
 thermal=dict(cols=["#FCA50A", "#DD513A", "#932667", "#420A68"], nodes=["#420A68", "#DD513A", "#FCA50A"], nink=["#fff", "#fff", "#1B0C41"], line="#FFE9C7", sw=1.4, ink="#fff", bg="#160B39", ac="#8FE3FF", aw=4, rx=8),
 woodblock=dict(cols=["#2F5C86", "#B9402F", "#5D8C68", "#D9B26A"], nodes=["#E8D6AE", "#A9C6CF", "#E9B98F"], nink=["#1D2C3B"]*3, line="#1D2C3B", sw=3, ink="#1D2C3B", bg="#F3E7CC", font="Shippori Mincho", weight=700, over='<rect width="960" height="360" filter="url(#wg)" opacity=".5"/>', defs=defs_of(looks2, "woodblock"), aw=4),
 pixel=dict(cols=["#4AA85A", "#F5B52E", "#4F83B5", "#D9493A"], nodes=["#BFE3F5", "#B8E3A6", "#FFE08A"], nink=["#17202A"]*3, line="#17202A", sw=8, ink="#17202A", bg="#F4F8EC", font="VT323", weight=400, size=37, aw=8, axw=8, cap="butt", dash="16 16"),
 softgradient=dict(cols=["url(#q1)", "url(#q3)", "url(#q5)", "url(#q4)"], nodes=["url(#q2)"]*3, nink=["#24344A"]*3, ink="#24344A", rx=20, sh="cs2", defs=looks2.D, aw=5, ac="#3D7FD6", under='<g filter="url(#bb)" opacity=".6"><circle cx="180" cy="120" r="130" fill="#BFEFDF"/><circle cx="700" cy="180" r="150" fill="#CFE0FF"/><circle cx="880" cy="60" r="90" fill="#FFE1A8"/></g>'),
)
dots = ""
for i, (st, rr) in enumerate([(3.4, 1.25), (4.6, 1.15), (6.4, 1.05), (9.5, 1)]):
    n = 12; q = random.Random(i); dots += f'<pattern id="t{i+1}" width="{n*st}" height="{n*st}" patternUnits="userSpaceOnUse"><rect width="{n*st}" height="{n*st}" fill="#fff"/>' + "".join(f'<circle cx="{(a+.5+(b%2)*.5+q.uniform(-.22,.22))*st%(n*st):.1f}" cy="{(b+.5+q.uniform(-.22,.22))*st:.1f}" r="{rr}" fill="#1B1B1B"/>' for a in range(n) for b in range(n)) + "</pattern>"
T["stipple"]["defs"] = dots
for k, t in T.items(): OUT[k] = board(t)

import base64
im = base64.b64encode(open("/home/claude/src/clay2.png", "rb").read()).decode()
OUT["render3d"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 360" width="960" height="360"><rect width="960" height="360" fill="#fff"/><image href="data:image/png;base64,{im}" x="-60" y="6" width="1080" height="405"/><g font-family="{SANS}" font-size="25" font-weight="600" fill="#1E2A36" text-anchor="middle"><text x="60" y="40" text-anchor="start">Measured effect</text><text x="81" y="294">A</text><text x="156" y="294">B</text><text x="228" y="294">C</text><text x="303" y="294">D</text><text x="565" y="196">Data</text><text x="849" y="196">Model</text><text x="741" y="272">Insight</text></g></svg>'''
