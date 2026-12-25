"""Twenty schematic types. Returns OUT {name: svg}."""
import math, random
import numpy as np
W, H = 960, 640
OUT = {}
F = "Inter,Arial,sans-serif"
INK, BLUE, ORG, GRN, RED, PUR, GREY = "#1F2933", "#2F5DA8", "#C9692B", "#2F7F6B", "#B8344A", "#6F54A0", "#6B7480"
def svg(body, defs="", bg="#fff", font=F):
    mk = lambda i, d: f'<marker id="{i}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">{d}</marker>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{font}"><defs>' + mk("a", '<path d="M0 0L10 5L0 10z" fill="context-stroke"/>') + mk("t", '<path d="M8 0V10" stroke="context-stroke" stroke-width="3"/>') + mk("o", '<path d="M1 1L9 5L1 9" fill="none" stroke="context-stroke" stroke-width="1.6"/>') + f'{defs}</defs><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'
def T(x, y, s, z=24, c=INK, a="middle", w=500, ex=""):
    L = s.split("|"); y0 = y-(len(L)-1)*z*.6
    return "".join(f'<text x="{x}" y="{y0+i*z*1.2:.1f}" dy=".35em" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}" {ex}>{l}</text>' for i, l in enumerate(L))
def R(x, y, w, h, f="#fff", s="none", sw=2, r=10, ex=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def B(x, y, w, h, t, f="#fff", s=INK, z=23, c=INK, r=10, sw=2, wt=500, ex=""): return R(x, y, w, h, f, s, sw, r, ex)+T(x+w/2, y+h/2, t, z, c, w=wt)
def A(d, c=INK, w=3, m="a", ex=""): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#{m})" {ex}/>'
def P(d, f="none", s="none", w=2, ex=""): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" {ex}/>'
def C(x, y, r, f="#fff", s="none", w=2, ex=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}" {ex}/>'
rnd = random.Random(2)
# 1 pipeline
b = ""
for x, w, t, f, s in [(20, 236, "Input", "#FFF5E6", "#E8C795"), (276, 408, "Processing", "#EAF2FC", "#A9C4E8"), (704, 236, "Output", "#EBF6EF", "#A6D1B5")]: b += R(x, 90, w, 450, f, s, 2, 20)+T(x+w/2, 126, t, 25, INK, w=700)
for i in range(3):
    ox, oy = 62+i*16, 220+i*16; b += R(ox, oy, 120, 120, "#DDE7D3", "#fff", 3, 4)+P(f"M{ox} {oy+80}L{ox+50} {oy+40}L{ox+120} {oy+90}V{oy+120}H{ox}Z", "#8DB07A")+R(ox+66, oy+14, 36, 26, "#C9A98A", r=2)
b += T(138, 410, "Satellite|tiles", 24)
b += B(306, 200, 156, 92, "Cloud|mask", "#fff", BLUE)+B(306, 380, 156, 92, "Align|dates", "#fff", BLUE)+B(500, 290, 156, 92, "Change|model", "#CFE0F7", BLUE, wt=700)
b += A("M222 290H264V246H302", ex="")+A("M222 330H264V426H302")+A("M462 246H482V322H496")+A("M462 426H482V350H496")+A("M656 336H746")
for i in range(6):
    for j in range(6): b += R(754+i*23, 268+j*23, 21, 21, "#C8553D" if (i in (2, 3) and j in (1, 2, 3)) or (i, j) == (4, 3) else "#D5E3DA", r=2)
b += T(822, 446, "Change map", 24)
OUT["pipeline"] = svg(b)
# 2 U-Net
b = ""
def cub(x, yc, w, h, c, l=None, dz=16):
    d = [int(c[i:i+2], 16) for i in (1, 3, 5)]; k = lambda f: "#%02x%02x%02x" % tuple(min(255, int(v*f)) for v in d); y = yc-h/2
    s = P(f"M{x} {y}l{dz} {-dz}h{w}l{-dz} {dz}z", k(1.14))+P(f"M{x+w} {y}l{dz} {-dz}v{h}l{-dz} {dz}z", k(.78))+R(x, y, w, h, c, r=0)
    return s+(T(x+w/2, yc+h/2+20, l, 20, GREY) if l else "")
E = [(70, 150, 26, 180, "64"), (170, 262, 34, 130, "128"), (280, 370, 44, 88, "256")]; D = [(660, 370, 44, 88, "256"), (770, 262, 34, 130, "128"), (870, 150, 26, 180, "64")]
for (x, y, w, h, l), (x2, y2, w2, h2, l2) in zip(E, D[::-1]): b += A(f"M{x+w+22} {y-10}H{x2-10}", "#8892A0", 2.6, ex='stroke-dasharray="9 7"')
b += T(480, 116, "skip connections", 23, GREY)
for q in E: b += cub(*q[:4], "#7FA6D9", q[4])
b += cub(452, 480, 60, 60, "#E0A458", "512")
for q in D: b += cub(*q[:4], "#8CC0A0", q[4])
for d in ["M112 262L160 250", "M218 350L270 362", "M336 432L440 470", "M534 470L650 420", "M720 340L764 300", "M826 214L864 190"]: b += A(d, INK, 3)
b += T(240, 590, "Encoder", 26, BLUE, w=700)+T(482, 590, "Bottleneck", 26, "#9A6416", w=700)+T(740, 590, "Decoder", 26, GRN, w=700)
OUT["network"] = svg(b)
# 3 agents
def bot(x, y, c, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">'+P("M0 -52V-66", s=INK, w=4)+C(0, -70, 6, "#FFC94D", INK, 3)+R(-44, -52, 88, 68, c, INK, 3.5, 22)+R(-32, -38, 64, 36, "#fff", INK, 3, 14)+C(-13, -20, 5, INK)+C(13, -20, 5, INK)+P("M-8 -10q8 7 16 0", s=INK, w=2.6)+R(-30, 22, 60, 36, c, INK, 3.5, 12)+"</g>"
b = ""
for x, y, c, n in [(150, 220, "#9CC7F2", "Planner"), (480, 220, "#F8C58A", "Retriever"), (810, 220, "#A9DDB3", "Writer"), (650, 480, "#F2A9B5", "Critic")]: b += bot(x, y, c)+T(x, y+86, n, 26, w=700)
b += A("M216 220H410", w=4)+A("M546 220H740", w=4)+A("M818 326Q816 440 716 472", w=4)+A("M584 462Q470 430 472 330", RED, 4, ex='stroke-dasharray="11 8"')
def bub(x, y, w, t, f="#F4F6F9", tail=1): return R(x, y, w, 56, f, "#C9D0D9", 2, 26)+P(f"M{x+w/2-10} {y+55}l{8*tail} 18l14 -18z", f, "#C9D0D9")+R(x+w/2-12, y+48, 30, 7, f, r=0)+T(x+w/2, y+28, t, 22)
b += bub(48, 62, 206, "Split the task")+bub(380, 62, 200, "Find 5 papers")+bub(718, 62, 188, "Draft answer")+T(350, 470, "revise if|a claim lacks|a source", 22, RED)
OUT["agents"] = svg(b)
# 4 graphical model
S = "Latin Modern Math,Latin Modern Roman,Cambria Math,serif"
it = 'font-style="italic" font-family="Latin Modern Roman,EB Garamond,serif"'
b = R(300, 130, 460, 360, "none", INK, 2, 12)+R(470, 190, 256, 220, "none", INK, 2, 12)
for x, y, t, f in [(120, 300, "α", "#fff"), (380, 300, "θ", "#fff"), (540, 300, "z", "#fff"), (660, 300, "w", "#C9D6EA"), (860, 300, "β", "#fff")]: b += C(x, y, 40, f, INK, 2.6)+T(x, y, t, 40, INK, w=400, ex=it)
b += "".join(A(d, INK, 2.6) for d in ["M160 300H336", "M420 300H496", "M580 300H616", "M820 300H704"])
b += T(700, 386, "N", 28, ex=it)+T(734, 466, "M", 28, ex=it)+T(120, 372, "Dirichlet|prior", 22, GREY)+T(380, 380, "topic mix", 22, GREY)+T(540, 366, "topic", 22, GREY)+T(652, 366, "word", 22, GREY)+T(862, 372, "word|probabilities", 22, GREY)+C(330, 565, 14, "#C9D6EA", INK, 2)+T(356, 565, "observed", 22, INK, "start")+C(530, 565, 14, "#fff", INK, 2)+T(556, 565, "latent or parameter", 22, INK, "start")
OUT["theory"] = svg(b)
# 5 multi-view geometry
b = ""; pc = [(rnd.gauss(480, 70), rnd.gauss(190, 46)) for _ in range(330)]
pc = [(480+88*math.cos(t)*(1 if k % 2 else .75)+rnd.gauss(0, 4), 190+58*math.sin(t)*(1 if k % 2 else .7)+rnd.gauss(0, 4)+(k % 7)*6-18) for k, t in enumerate(np.linspace(0, 14*math.pi, 420))]
X = (520, 176)
def cam(x, y, dx, c, n):
    q = [(x+dx-52, y-112), (x+dx+52, y-128), (x+dx+52, y-52), (x+dx-52, y-36)]
    s = "".join(P(f"M{x} {y}L{a} {b_}", s=c, w=2.4) for a, b_ in q)+P("M"+"L".join(f"{a} {b_}" for a, b_ in q)+"Z", c, c, 2.6, 'fill-opacity=".16"')+C(x, y, 7, c)
    k = .42; hx, hy = x+(X[0]-x)*k*(.62 if dx else .5), y+(X[1]-y)*k*(.62 if dx else .5)
    return P(f"M{x} {y}L{X[0]} {X[1]}", s=c, w=2.2, ex='stroke-dasharray="9 6"')+s+T(x, y+34, n, 25, c, w=600)
b += "".join(C(round(x, 1), round(y, 1), 3.1, "#%02x%02x%02x" % tuple(int(p+(q-p)*min(1, max(0, (x-380)/200))) for p, q in zip((68, 40, 120), (94, 201, 98)))) for x, y in pc)
b += cam(170, 520, 52, BLUE, "Camera 1")+cam(500, 560, 4, ORG, "Camera 2")+cam(810, 520, -52, GRN, "Camera 3")+C(*X, 11, "none", RED, 4)+P("M530 166L612 104", s=RED, w=2.2)+T(620, 98, "3D point X", 25, RED, "start", 700)
b += A("M60 130V60", GRN, 4)+A("M60 130H130", RED, 4)+A("M60 130L20 166", BLUE, 4)+T(60, 42, "y", 23, GRN)+T(146, 130, "x", 23, RED)+T(16, 184, "z", 23, BLUE)
OUT["geometry"] = svg(b)
# 6 pathway
b = R(0, 0, 960, 640, "#F3F8FC", r=0)+R(0, 128, 960, 512, "#FFF9EF", r=0)
for x in range(8, 960, 17):
    b += C(x, 120, 7, "#E7B25C")+C(x, 158, 7, "#E7B25C")+P(f"M{x-2} 127v11M{x+3} 127v11M{x-2} 151v-11M{x+3} 151v-11", s="#D09A44", w=1.6)
b += P("M430 92Q430 66 446 66Q456 84 470 84Q484 84 494 66Q510 66 510 92V206H430Z", BLUE, "#fff", 3)+C(470, 58, 19, RED)+T(506, 46, "Ligand", 24, RED, "start", 700)+T(418, 92, "Receptor", 24, BLUE, "end", 700)+T(24, 90, "Outside cell", 22, GREY, "start")+T(24, 190, "Cytoplasm", 22, GREY, "start")
b += '<ellipse cx="470" cy="672" rx="350" ry="176" fill="#EFE8F7" stroke="#9C86C4" stroke-width="4"/>'+T(178, 616, "Nucleus", 22, PUR, "start")
def ob(x, y, t, c): return f'<ellipse cx="{x}" cy="{y}" rx="84" ry="32" fill="{c}"/>'+T(x, y, t, 23, "#fff", w=600)
b += ob(470, 268, "Kinase A", GRN)+ob(470, 372, "Kinase B", GRN)+ob(470, 470, "TF", ORG)+A("M470 208V230", INK, 4)+A("M470 302V334", INK, 4)+A("M470 406V432", INK, 4)+ob(770, 320, "Inhibitor", RED)+A("M686 320Q610 326 566 356", RED, 4, "t")
b += C(544, 344, 15, "#FFD75E", "#A97800", 2)+T(544, 344, "P", 18, w=700)
hx = "".join(P(f"M{x} {566+14*math.sin(x/16):.1f}V{566-14*math.sin(x/16):.1f}", s="#B9A8D8", w=3) for x in range(320, 640, 10))
b += hx+P("M"+"L".join(f"{x} {566+14*math.sin(x/16):.1f}" for x in range(316, 644, 4)), s=PUR, w=4)+P("M"+"L".join(f"{x} {566-14*math.sin(x/16):.1f}" for x in range(316, 644, 4)), s="#9C86C4", w=4)+A("M470 504V546", INK, 4, ex='stroke-dasharray="4 7"')+T(480, 612, "Target gene", 23, PUR, w=600)
b += A("M40 340H100", INK, 4)+T(112, 340, "activates", 21, INK, "start")+A("M40 384H100", RED, 4, "t")+T(112, 384, "inhibits", 21, INK, "start")+A("M40 428H100", INK, 4, ex='stroke-dasharray="4 7"')+T(112, 428, "moves to", 21, INK, "start")
OUT["pathway"] = svg(b)
# 7 apparatus: Michelson interferometer
b = R(20, 40, 920, 560, "#F6F7F9", "#D5DAE1", 2, 14)+"".join(C(x, y, 2.4, "#CBD1D9") for x in range(50, 930, 40) for y in range(70, 590, 40))
L = "#E0322B"
b += P("M210 330H760", s=L, w=6)+P("M450 330V150", s=L, w=6)+P("M450 330V500", s=L, w=6)
b += R(60, 292, 150, 76, "#3A4350", r=8)+T(135, 330, "Laser", 25, "#fff", w=600)
b += f'<g transform="rotate(-45 450 330)">{R(390, 323, 120, 14, "#A9D3EE", "#4B89B4", 2, 2)}</g>'+R(384, 128, 132, 18, "#8E98A5", INK, 2, 2)+R(762, 264, 18, 132, "#8E98A5", INK, 2, 2)+R(396, 500, 108, 62, "#3A4350", r=8)+T(450, 531, "Detector", 22, "#fff", w=600)
b += T(450, 96, "Mirror 1 (fixed)", 24)+T(804, 232, "Mirror 2 (movable)", 24)+T(516, 392, "Beam splitter", 24, INK, "start")+A("M740 432H830", INK, 3)+A("M830 432H740", INK, 3)+T(785, 460, "Δd", 25)+A("M300 330H330", L, 6)+A("M600 330H630", L, 6)
for i in range(5): b += C(660, 536, 9+i*9, "none", L, 4.4-i*.5, ex=f'opacity="{1-i*.17}"')
b += T(722, 536, "Fringe pattern", 24, INK, "start")+A("M506 536H600", INK, 2.4, ex='stroke-dasharray="6 5"')
OUT["apparatus"] = svg(b)
# 8 CONSORT
bx = lambda x, y, w, h, t: B(x, y, w, h, t, "#fff", INK, 22, r=2, sw=2)
b = bx(300, 26, 360, 64, "Assessed for eligibility (n = 240)").replace('font-size="22"', 'font-size="21"')+R(560, 112, 380, 92, "#fff", INK, 2, 2)+T(576, 158, "Excluded (n = 40)|  Not eligible (n = 28)|  Declined (n = 12)", 20, INK, "start")+bx(330, 226, 300, 60, "Randomized (n = 200)")
for x, n, l, q in [(60, "Intervention", 6, 94), (560, "Control", 4, 96)]: b += bx(x, 336, 340, 70, f"{n}|allocated (n = 100)")+bx(x, 446, 340, 58, f"Lost to follow-up (n = {l})")+bx(x, 544, 340, 58, f"Analyzed (n = {q})")+A(f"M{x+170} 406V442", w=2.4)+A(f"M{x+170} 504V540", w=2.4)
b += A("M480 90V222", w=2.4)+A("M480 158H556", w=2.4)+P("M480 286V310", s=INK, w=2.4)+A("M480 310H230V332", w=2.4)+A("M480 310H730V332", w=2.4)
OUT["consort"] = svg(b)
# 9 graphical abstract
b = ""
for x, c, t in [(20, "#FCEBE3", "Problem"), (330, "#E7F0FB", "Approach"), (640, "#E8F5EC", "Finding")]: b += R(x, 24, 300, 510, c, r=22)+T(x+150, 74, t, 30, INK, w=800)
b += "".join(R(60+i*74, 300-h_, 58, h_, c, r=3)+"".join(R(68+i*74+k*23, 316-h_+j*34, 14, 18, "#FCEBE3", r=1) for k in range(2) for j in range(int(h_//40))) for i, (h_, c) in enumerate([(120, "#B7644A"), (180, "#A34B34"), (90, "#C9805F")]))+C(250, 142, 26, "#F2A93B")+"".join(A(f"M{x} 366q-9 -14 0 -28q9 -14 0 -26", RED, 5) for x in (100, 170, 240))
b += T(170, 470, "Dense blocks run|hot in summer", 25)
b += R(376, 150, 208, 150, "#fff", BLUE, 3, 8)+P("M392 276L436 226L470 250L520 186L568 214", s=BLUE, w=5)+"".join(C(x, y, 7, ORG) for x, y in [(436, 226), (470, 250), (520, 186), (568, 214)])+R(424, 322, 112, 30, BLUE, r=6)+T(480, 337, "sensors", 20, "#fff")
b += T(480, 470, "Link street sensors|to tree inventories", 25)
b += P("M772 366L778 270H802L808 366Z", "#80573A")+"".join(C(x, y, r_, "#4C9F5D") for x, y, r_ in [(790, 178, 56), (744, 220, 42), (836, 220, 42)])+T(790, 212, "cooler", 27, "#fff", w=800)+T(790, 470, "Shaded blocks|stay cooler", 25)
b += A("M306 230H344", INK, 9)+A("M616 230H654", INK, 9)+T(480, 588, "Question: can shade cut street heat?", 28, INK, w=700)
OUT["abstract"] = svg(b)
# 10 conceptual framework
b = B(40, 90, 230, 100, "Perceived|safety", "#EEF3FB", BLUE)+B(40, 270, 230, 100, "Street|greenery", "#EEF3FB", BLUE)+B(40, 450, 230, 100, "Access to|transit", "#EEF3FB", BLUE)+B(400, 270, 210, 100, "Intention|to walk", "#fff", INK, wt=700)+B(710, 270, 210, 100, "Walking|trips", "#EAF5EF", GRN, wt=700)
b += A("M270 140L396 286")+A("M270 320H396")+A("M270 500L396 354")+A("M610 320H706")+f'<ellipse cx="658" cy="120" rx="124" ry="48" fill="#FFF6E8" stroke="{ORG}" stroke-width="2.4"/>'+T(658, 120, "Weather", 24)+A("M658 168V312", ORG, 3, ex='stroke-dasharray="8 6"')
b += T(376, 196, "H1 +", 23, BLUE, w=700)+T(332, 300, "H2 +", 23, BLUE, w=700)+T(376, 448, "H3 +", 23, BLUE, w=700)+T(658, 352, "H4 +", 23, BLUE, w=700)+T(672, 226, "H5 moderates", 23, ORG, "start", 700)+A("M270 530Q640 600 812 374", GREY, 2.6, ex='stroke-dasharray="3 7"')+T(600, 556, "direct path, controlled for", 22, GREY)
OUT["framework"] = svg(b)
# 11 DAG
nd = lambda x, y, t, c, f="#fff": C(x, y, 58, f, c, 3)+T(x, y, t, 22, c, w=600)
b = nd(150, 330, "Shade", BLUE, "#EAF1FB")+nd(480, 330, "Heat", GRN)+nd(810, 330, "Walking", ORG, "#FCEFE5")+R(384, 60, 192, 92, "#F1F1F1", INK, 3, 6)+T(480, 106, "Income", 23, w=600)+nd(480, 540, "Visits", RED)
b += A("M208 330H418")+A("M538 330H748")+A("M394 152L196 288")+A("M566 152L764 288")+A("M186 376L432 508", GREY, 2.6)+A("M774 376L528 508", GREY, 2.6)
b += T(150, 246, "exposure", 21, GREY)+T(810, 246, "outcome", 21, GREY)+T(480, 250, "mediator", 21, GREY)+T(592, 90, "confounder,|adjusted (boxed)", 21, GREY, "start")+T(552, 566, "collider,|do not adjust", 21, RED, "start")
OUT["dag"] = svg(b)
# 12 layered architecture
b = ""
for i, (n, c, s, it_) in enumerate([("Interface", "#EAF1FB", BLUE, ["Web app", "Mobile app", "Notebook"]), ("Services", "#FDF1E6", ORG, ["Auth", "Query API", "Job queue"]), ("Models", "#EFEAF7", PUR, ["Forecast", "Matching", "Explainer"]), ("Storage", "#E9F4EF", GRN, ["Raw files", "Feature store", "Results DB"])]):
    y = 30+i*150; b += R(30, y, 900, 124, c, r=14)+T(56, y+62, n, 25, s, "start", 800)
    for j, t in enumerate(it_):
        x = 226+j*234
        if i == 3: b += P(f"M{x} {y+32}V{y+92}A96 13 0 0 0 {x+192} {y+92}V{y+32}", "#fff", s, 2.4)+f'<ellipse cx="{x+96}" cy="{y+32}" rx="96" ry="13" fill="#fff" stroke="{s}" stroke-width="2.4"/>'+T(x+96, y+72, t, 22)
        else: b += B(x, y+28, 192, 68, t, "#fff", s, 22, sw=2.4)
b += "".join(A(f"M{x} {30+i*150+98}V{30+(i+1)*150+(16 if i==2 else 24)}", INK, 3) for x, i in [(556, 0), (556, 1), (790, 1), (556, 2), (322, 2), (790, 2)])+A("M322 128V174", INK, 3)
OUT["layers"] = svg(b)
# 13 timeline
b = ""; mo = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]; x0, dx = 230, 88
for i, m in enumerate(mo): b += T(x0+dx*(i+.5), 56, m, 23, GREY)+P(f"M{x0+dx*i} 84V560", s="#E1E5EA", w=1.6)
b += P(f"M{x0+dx*8} 84V560", s="#E1E5EA", w=1.6)
for i, (n, s, e, c) in enumerate([("Recruit", 0, 2, BLUE), ("Baseline", 1.5, 2.5, ORG), ("Intervention", 2.5, 6, GRN), ("Follow-up", 6, 7, ORG), ("Analysis", 6.5, 8, PUR)]):
    y = 112+i*86; b += T(210, y+26, n, 24, INK, "end", 600)+R(x0+dx*s, y, dx*(e-s), 52, c, r=8)
b += T(x0+dx*4.25, 310, "weekly sessions", 22, "#fff")
for x, t in [(2.5, "Randomize"), (6, "Primary outcome")]: q = x0+dx*x; b += P(f"M{q} 84V576", s=INK, w=2.4, ex='stroke-dasharray="7 6"')+P(f"M{q} 572l13 13l-13 13l-13 -13z", INK)+T(q-22, 586, t, 23, INK, "end", 700)
OUT["timeline"] = svg(b)
# 14 taxonomy
b = B(20, 278, 190, 84, "Explainable|models", "#2B3A55", "#2B3A55", 23, "#fff", wt=700); y = 44
for i, (n, c, f, lv) in enumerate([("Built in", BLUE, "#EAF1FB", ["Linear model", "Decision tree"]), ("Feature-based", ORG, "#FCEFE5", ["SHAP", "Permutation importance", "Partial dependence"]), ("Example-based", GRN, "#E9F4EF", ["Counterfactual", "Prototype"])]):
    h_ = len(lv)*76; yc = y+h_/2; b += P(f"M210 320H250V{yc}H292", s=c, w=3)+B(292, yc-34, 220, 68, n, c, c, 24, "#fff", wt=700)
    for j, t in enumerate(lv): yy = y+j*76+38; b += P(f"M512 {yc}H552V{yy}H590", s=c, w=2.4)+B(590, yy-28, 340, 56, t, f, c, 23, sw=1.8)
    y += h_+10
OUT["taxonomy"] = svg(b)
# 15 exploded view
b = ""; cx = 370; e = lambda y, rx, ry, f, s=INK: f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="2.2"/>'
cyl = lambda y, h_, rx, f, g: P(f"M{cx-rx} {y}V{y+h_}A{rx} {rx*.34} 0 0 0 {cx+rx} {y+h_}V{y}", f, INK, 2.2)+e(y, rx, rx*.34, g)
b += P(f"M{cx} 60V600", s=GREY, w=2, ex='stroke-dasharray="4 7"')
b += cyl(512, 44, 150, "#8E98A5", "#B9C1CB")+e(512, 122, 40, "#7B8592")
b += cyl(418, 22, 112, "#E0A458", "#F2C98D")+R(cx-52, 402, 104, 24, "#C98532", INK, 2, 4)
b += cyl(322, 12, 122, "#2F7F6B", "#4FA48C")+R(cx-64, 308, 46, 22, "#1F2933", r=3)+R(cx+4, 312, 58, 16, "#C9D0D9", r=2)+"".join(C(cx-80+i*13, 340, 2.6, "#F2D36B") for i in range(12))
b += cyl(206, 40, 88, "#7FA6D9", "#A9C4E8")+e(206, 52, 17, "#2B3A55")+"".join(P(f"M{cx} 206L{cx+50*math.cos(t):.0f} {206+16*math.sin(t):.0f}", s="#DCE6F4", w=5) for t in np.arange(5)*2*math.pi/5)
b += P(f"M{cx-140} 112A140 78 0 0 1 {cx+140} 112", "#F4F6F9", INK, 2.2)+e(112, 140, 44, "#DDE2E9")+"".join(P(f"M{cx-60+i*30} 64v22", s="#9AA4B1", w=5, ex='stroke-linecap="round"') for i in range(5))
for i, (y, xe, n, t) in enumerate([(96, 140, "Rain cap", ""), (226, 88, "Intake fan", ""), (330, 122, "Sensor board", ""), (430, 112, "Battery", ""), (534, 150, "Base", "")]): b += P(f"M{cx+xe+6} {y}H640", s=INK, w=1.8)+C(664, y, 21, INK)+T(664, y, str(i+1), 23, "#fff", w=700)+T(698, y, n, 25, INK, "start", 600)
OUT["exploded"] = svg(b)
# 16 leaf cross-section
b = R(0, 0, 960, 640, "#F3F9FD", r=0); x1 = 660
b += R(30, 90, x1-30, 12, "#D9C36A", r=4)
b += "".join(R(30+i*63, 104, 61, 44, "#E3EFC9", "#7E9C52", 2.4, 8) for i in range(10))
chl = lambda x, y: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="4.6" fill="#2F7A35"/>'
for i in range(15):
    x = 32+i*42; b += R(x, 152, 38, 146, "#A9D27C", "#5E8B3E", 2.4, 16)+"".join(chl(x+(10 if k % 2 else 28), 172+k*15) for k in range(8))
rr = random.Random(8); cells = []
for _ in range(4000):
    x, y, r_ = rr.uniform(56, 630), rr.uniform(330, 462), rr.uniform(21, 31)
    if abs(x-346) < 60 and y > 420: continue
    if all(math.hypot(x-a, y-c) > r_+q+1 for a, c, q in cells): cells.append((x, y, r_))
for x, y, r_ in cells: b += C(round(x), round(y), round(r_, 1), "#BCDD94", "#5E8B3E", 2.4)+"".join(chl(x+r_*.55*math.cos(t), y+r_*.55*math.sin(t)) for t in np.arange(4)*1.57+x)
b += "".join(R(30+i*63, 496, 61, 40, "#E3EFC9", "#7E9C52", 2.4, 8) for i in range(10) if i != 5)+'<path d="M346 500Q322 516 346 536Q358 516 346 500Z" fill="#7DBB58" stroke="#3E6B26" stroke-width="2.4" transform="translate(4 0)"/><path d="M406 500Q430 516 406 536Q394 516 406 500Z" fill="#7DBB58" stroke="#3E6B26" stroke-width="2.4" transform="translate(-4 0)"/>'
b += A("M376 610V480", BLUE, 4.5)+T(360, 596, "CO₂ in", 24, BLUE, "end", 700)
for y, n in [(96, "Cuticle"), (126, "Upper epidermis"), (226, "Palisade cells"), (396, "Spongy cells"), (516, "Lower epidermis")]: b += P(f"M{x1+4} {y}H700", s=INK, w=2)+T(708, y, n, 25, INK, "start", 600)
b += P("M414 524L520 586H560", s=INK, w=2)+T(568, 586, "Stoma with guard cells", 25, INK, "start", 600)+T(30, 48, "Leaf cross-section (schematic, not to scale)", 24, GREY, "start")
OUT["crosssection"] = svg(b)
# 17 sequence
b = ""; X4 = [(120, "Participant", BLUE), (360, "Phone app", ORG), (600, "Server", PUR), (840, "Researcher", GRN)]
for x, n, c in X4: b += P(f"M{x} 92V610", s="#AAB3BE", w=2.4, ex='stroke-dasharray="7 7"')+B(x-98, 34, 196, 58, n, c, c, 23, "#fff", wt=700)
b += R(28, 126, 904, 160, "#F6F8FA", r=0)+R(28, 306, 904, 206, "#FFF8EE", r=0)+T(40, 144, "Enroll", 21, GREY, "start", 700)+T(40, 326, "Repeat daily for 14 days", 21, "#8A5A17", "start", 700)
for x, n, c in X4: b += P(f"M{x} 126V512", s="#AAB3BE", w=2.4, ex='stroke-dasharray="7 7"')
b += R(352, 176, 16, 330, "#F3C9A6", ORG, 2, 3)+R(592, 226, 16, 370, "#D9CDEB", PUR, 2, 3)
def msg(x, y, x2, t, d=0): m = (x+x2)/2; w = len(t)*11.6; return R(m-w/2, y-33, w, 25, "#F6F8FA" if y < 290 else "#FFF8EE" if y < 512 else "#fff", r=0)+T(m, y-20, t, 21)+A(f"M{x} {y}H{x2}", INK, 2.8, ex='stroke-dasharray="8 6"' if d else "")
b += msg(120, 206, 348, "consent")+msg(368, 256, 588, "create ID")+msg(352, 394, 124, "send survey", 1)+msg(120, 442, 348, "answers")+msg(368, 486, 588, "encrypted upload")+msg(608, 572, 836, "de-identified data")
OUT["sequence"] = svg(b)
# 18 cycle
b = ""; n4 = [("Collect", BLUE, "#EAF1FB"), ("Clean", ORG, "#FCEFE5"), ("Model", PUR, "#EFEAF7"), ("Publish", GRN, "#E9F4EF"), ("Reuse", RED, "#FAEBEE")]; R0 = 220
for i, (n, c, f) in enumerate(n4):
    t0 = -math.pi/2+i*2*math.pi/5+.37; t1 = t0+2*math.pi/5-.74; b += A(f"M{480+R0*math.cos(t0):.1f} {328+R0*math.sin(t0):.1f}A{R0} {R0} 0 0 1 {480+R0*math.cos(t1):.1f} {328+R0*math.sin(t1):.1f}", c, 8)
for i, (n, c, f) in enumerate(n4): t = -math.pi/2+i*2*math.pi/5; b += C(480+R0*math.cos(t), 328+R0*math.sin(t), 72, f, c, 4)+T(480+R0*math.cos(t), 328+R0*math.sin(t), n, 26, c, w=700)
b += T(480, 328, "Research|data|life cycle", 29, INK, w=800)
OUT["cycle"] = svg(b)
# 19 comparison
b = R(20, 30, 450, 580, "#F4F5F7", r=18)+R(490, 30, 450, 580, "#EAF2FC", r=18)+T(245, 72, "Prior: one stage at a time", 26, "#4B5563", w=700)+T(715, 72, "Ours: joint training", 26, BLUE, w=700)
for x, c, f in [(20, "#6B7280", "#fff"), (490, BLUE, "#fff")]:
    for i, t in enumerate(["Encoder", "Matcher", "Decoder"]): b += B(x+115, 120+i*120, 220, 70, t, f, c, 25, sw=2.6)+(A(f"M{x+225} {190+i*120}V{236+i*120}", c, 3.4) if i < 2 else "")
b += "".join(T(388, 155+i*120, f"loss {i+1}", 22, "#6B7280", "start") for i in range(3))
b += A("M825 395H884V155H829", RED, 3.6, ex='stroke-dasharray="10 7"')+A("M884 275H829", RED, 3.6, ex='stroke-dasharray="10 7"')+T(715, 466, "one shared loss", 25, RED, w=700)
b += T(245, 466, "three separate losses", 25, "#4B5563", w=600)+T(245, 550, "Errors pass on|between stages", 23, "#4B5563")+T(715, 550, "Gradients reach|every stage", 23, INK)
OUT["comparison"] = svg(b)
# 20 cover concept
r = np.random.default_rng(4); b = '<rect width="960" height="640" fill="url(#cv)"/>'; f = ""
def fld(x, y): return 1.1*math.sin(x/170+.6)+1.2*math.cos(y/120)+.7*math.sin((x+y)/210)
cols = ["#FF7A59", "#FFC15E", "#4FD1C5", "#7FB7FF", "#F8F5E9"]
for k in range(620):
    x, y = r.uniform(180, 780), r.uniform(20, 620); d = f"M{x:.0f} {y:.0f}"; c = cols[int(min(4, max(0, (x-180)/600*4+r.normal(0, .7))))]
    if math.hypot((x-480)/1.0, y-320) > 268: continue
    for _ in range(26):
        t = fld(x, y); x += 7*math.cos(t); y += 7*math.sin(t)
        if math.hypot(x-480, y-320) > 276: break
        d += f"L{x:.1f} {y:.1f}"
    f += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{r.uniform(.8,3.4):.1f}" stroke-linecap="round" opacity="{r.uniform(.45,.95):.2f}"/>'
b += C(480, 320, 296, "#0B1D3A", "none")+f+C(480, 320, 296, "none", "#F8F5E9", 1.4, 'opacity=".5"')
for t in np.arange(0, 360, 6): q = math.radians(t); r2 = 316 if t % 30 else 326; b += P(f"M{480+306*math.cos(q):.1f} {320+306*math.sin(q):.1f}L{480+r2*math.cos(q):.1f} {320+r2*math.sin(q):.1f}", s="#F8F5E9", w=1.4, ex='opacity=".55"')
OUT["cover"] = svg(b, '<radialGradient id="cv" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#1C3F73"/><stop offset="1" stop-color="#071327"/></radialGradient>')
