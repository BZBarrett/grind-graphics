"""Twelve conceptual diagrams that use one icon family. Returns OUT {name: svg}."""
import math, random
import iconlib as L
from diagrams import svg as _svg, T, R, B, A, P, C, INK, BLUE, ORG, GRN, RED, PUR, GREY
OUT = {}
TEAL, AMB, PINK = "#1F7A78", "#D98A14", "#B8447A"
I = L.at
def svg(b, d="", bg="#fff"): return _svg(b, L.DEFS+d, bg)
E = lambda x, y, a, b, f="#fff", s="none", w=2, ex="": f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{w}" {ex}/>'
# 1 hub and spokes
b = ""; sp = [("trees", "Shade", GRN), ("walk", "Safe walking", BLUE), ("message", "Social life", PUR), ("building-store", "Local shops", ORG), ("bus", "Transit", TEAL), ("volcano", "", RED)]
sp = [("trees", "Shade", GRN), ("walk", "Safe walking", BLUE), ("message", "Social life", PUR), ("building-store", "Local shops", ORG), ("bus", "Transit", TEAL), ("speakerphone", "Low noise", PINK)]
for i, (n, t, c) in enumerate(sp):
    a = -math.pi/2+i*math.pi/3; x, y = 480+300*math.cos(a)*1.12, 312+222*math.sin(a); b += P(f"M{480+100*math.cos(a):.0f} {312+100*math.sin(a):.0f}L{x-66*math.cos(a):.0f} {y-60*math.sin(a):.0f}", s=L.mixw(c, .45), w=6)+I(n, x, y, 100, "badge", c)+(T(x, y+74, t, 25, INK, w=700) if i else T(x+64, y, t, 25, INK, "start", 700))
b += C(480, 312, 96, "#F1F5FA", BLUE, 4)+I("road", 480, 276, 70, "duotone", BLUE)+T(480, 346, "Healthy|street", 25, BLUE, w=800)
OUT["hub"] = svg(b)
# 2 exposure chain
b = R(20, 206, 920, 190, "#F5F7FA", r=22); ch = [("building-factory-2", "Source", "traffic, industry", GREY), ("wind", "Transport", "wind, street form", BLUE), ("walk", "Exposure", "where people are", AMB), ("heartbeat", "Dose", "breathing rate", RED), ("stethoscope", "Health effect", "asthma, stroke", PUR)]
for i, (n, t, s, c) in enumerate(ch):
    x = 112+i*184; b += I(n, x, 278, 92, "duotone", c)+T(x, 352, t, 25, c, w=800)+T(x, 432, s, 21, GREY)+(A(f"M{x+60} 278H{x+122}", INK, 4) if i < 4 else "")
b += T(480, 100, "What has to happen before pollution harms health", 29, INK, w=800)+T(480, 146, "Break any link and the harm falls", 24, GREY)
for i, t in [(0, "cut|emissions"), (1, "add green|barriers"), (2, "choose other|routes")]: x = 112+i*184; b += A(f"M{x} 536V462", GRN, 4)+T(x, 568, t, 22, "#1F6152", w=700)
OUT["exposure"] = svg(b)
# 3 one-health overlap
mb = 'style="mix-blend-mode:multiply"'; b = C(480, 224, 186, "#DCE8F8", ex=mb)+C(352, 416, 186, "#FBE8CC", ex=mb)+C(608, 416, 186, "#DCF0E3", ex=mb)
b += I("users", 480, 126, 92, "duotone", BLUE)+T(480, 196, "People", 27, BLUE, w=800)+I("paw", 270, 448, 92, "duotone", AMB)+T(270, 518, "Animals", 27, "#96600A", w=800)+I("trees", 690, 448, 92, "duotone", GRN)+T(690, 518, "Ecosystems", 27, "#1F6152", w=800)
b += I("virus", 368, 306, 54, "line", RED)+I("wheat", 592, 306, 54, "line")+I("droplet", 480, 506, 54, "line")+I("heartbeat", 480, 366, 76, "badge", RED)
b += T(120, 120, "Shared|infections", 23, INK)+P("M170 146Q260 190 338 288", s=GREY, w=2)+T(842, 120, "Food", 23, INK)+P("M812 134Q720 190 622 288", s=GREY, w=2)+T(480, 620, "Water", 23, INK)+P("M480 600V538", s=GREY, w=2)
OUT["onehealth"] = svg(b)
# 4 stakeholder map
b = E(480, 330, 440, 288, "#F1F5FA")+E(480, 330, 296, 196, "#DEE8F5")+E(480, 330, 140, 96, BLUE)+I("road", 480, 304, 66, "white")+T(480, 362, "Street plan", 24, "#fff", w=800)
for x, y, n, t, c in [(480, 176, "building-bank", "City council", PUR), (268, 330, "users", "Residents", GRN), (692, 330, "building-store", "Shop owners", ORG), (480, 480, "bus", "Transit agency", TEAL), (170, 150, "news", "Local press", GREY), (790, 150, "school", "Schools", BLUE), (150, 500, "coins", "Funders", AMB), (810, 500, "flask", "Researchers", PINK)]:
    b += I(n, x, y-12, 70, "ring", c)+T(x, y+42, t, 22, INK, w=700)
b += T(480, 76, "Consulted", 21, "#5A6B80", w=600)+T(480, 258-128+8, "", 1)
OUT["stakeholders"] = svg(b+T(330, 220, "Decide", 21, "#3E5C8A", w=600))
# 5 data to decision path
b = P("M70 470C230 470 210 180 370 180S560 470 690 470S790 200 920 200", s="#E2E8F0", w=64, ex='stroke-linecap="round"')+P("M70 470C230 470 210 180 370 180S560 470 690 470S790 200 920 200", s="#fff", w=4, ex='stroke-dasharray="16 14"')
for x, y, n, t, d, c, up in [(96, 470, "bulb", "Ask", "a clear question", AMB, 1), (246, 306, "device-mobile", "Collect", "with consent", BLUE, 0), (400, 184, "filter", "Clean", "and document", TEAL, 1), (560, 352, "brain", "Model", "and test", PUR, 0), (716, 466, "chart-line", "Explain", "limits included", ORG, 1), (886, 206, "gavel", "Act", "then review", GRN, 1)]:
    b += I(n, x, y, 92, "badge", c)
for x, y, t, d, c, a in [(96, 560, "Ask", "a clear question", "#96600A", "middle"), (310, 306, "Collect", "with consent", BLUE, "start"), (400, 86, "Clean", "and document", TEAL, "middle"), (624, 330, "Model", "and test", PUR, "start"), (716, 560, "Explain", "limits included", "#96501F", "middle"), (886, 296, "Act", "then review", "#1F6152", "middle")]: b += T(x, y, t, 28, c, a, 800)+T(x, y+32, d, 22, INK, a)
OUT["journey"] = svg(b)
# 6 evidence matrix
b = ""; cols = [("map-pin", "Where"), ("clock", "When"), ("users", "Who"), ("message", "Why")]; rows = [("satellite", "Satellite", BLUE, [2, 1, 0, 0]), ("device-mobile", "Phone GPS", TEAL, [2, 2, 1, 0]), ("street-view", "Street images", ORG, [2, 0, 1, 0]), ("clipboard-list", "Survey", PUR, [1, 1, 2, 2]), ("message", "Interview", PINK, [1, 1, 2, 2])]
for j, (n, t) in enumerate(cols): x = 410+j*150; b += I(n, x, 58, 54, "line")+T(x, 108, t, 24, INK, w=700)
for i, (n, t, c, v) in enumerate(rows):
    y = 178+i*92; b += (R(20, y-42, 920, 84, "#F5F7FA", r=12) if i % 2 == 0 else "")+I(n, 72, y, 60, "duotone", c)+T(120, y, t, 25, INK, "start", 700)
    for j, k in enumerate(v): x = 410+j*150; b += C(x, y, 20, "#fff", c, 3)+(C(x, y, 20, c) if k == 2 else P(f"M{x} {y-20}A20 20 0 0 1 {x} {y+20}Z", c) if k == 1 else "")
b += C(330, 618, 11, INK)+T(348, 618, "strong", 20, INK, "start")+C(470, 618, 11, "#fff", INK, 2)+P("M470 607A11 11 0 0 1 470 629Z", INK)+T(488, 618, "partial", 20, INK, "start")+C(610, 618, 11, "#fff", INK, 2)+T(628, 618, "none", 20, INK, "start")
OUT["matrix"] = svg(b)
# 7 scenario branches
b = R(0, 0, 960, 640, "#FBFCFE", r=0);
for y, c, w in [(130, GRN, 16), (320, AMB, 16), (510, RED, 16)]: b += P(f"M210 320C400 320 400 {y} 590 {y}H650", s=L.mixw(c, .35), w=w, ex='stroke-linecap="round"')
b += I("buildings", 150, 320, 130, "badge", "#4A5568")+T(150, 412, "Today", 28, INK, w=800)
for y, n, c, t, d in [(130, "trees", GRN, "Green city", "canopy doubles|heat days fall"), (320, "adjustments", AMB, "Small steps", "pilot streets|heat days hold"), (510, "flame", RED, "As usual", "more paving|heat days rise")]: b += I(n, 672, y, 104, "badge", c)+T(744, y-34, t, 26, c if c != AMB else "#96600A", "start", 800)+T(744, y+22, d, 21, INK, "start")
b += T(420, 520, "Choices made|before 2030", 23, GREY)+P("M420 484V404", s=GREY, w=2.4, ex='stroke-dasharray="5 6"')+C(396, 320, 11, INK)
OUT["scenarios"] = svg(b)
# 8 trade-off balance
b = P("M480 150V500", s=INK, w=9, ex='stroke-linecap="round"')+P("M396 506H564L592 546H368Z", INK)+C(480, 146, 17, INK)+P("M236 204L724 120", s=INK, w=9, ex='stroke-linecap="round"')
for x, y, c, n, t, d in [(236, 204, PUR, "shield", "Privacy", ["coarser grid", "fewer days", "no home points"]), (724, 120, TEAL, "focus-2", "Detail", ["exact routes", "rare groups", "local effects"])]:
    b += P(f"M{x} {y}L{x-112} {y+176}M{x} {y}L{x+112} {y+176}", s=INK, w=3)+P(f"M{x-130} {y+176}H{x+130}Q{x+112} {y+232} {x} {y+232}Q{x-112} {y+232} {x-130} {y+176}Z", L.mixw(c, .72), c, 3)+I(n, x, y+118, 96, "duotone", c)+T(x, y+203, t, 27, c, w=800)+"".join(T(x, y+262+i*30, s, 22) for i, s in enumerate(d))
b += T(480, 596, "Fine location data help research and can expose people", 25, INK, w=700)
OUT["tradeoff"] = svg(b)
# 9 wheel
b = ""; wh = [("walk", "Movement", BLUE), ("users", "People", TEAL), ("building-store", "Services", ORG), ("trees", "Nature", GRN), ("coins", "Economy", AMB), ("message", "Culture", PINK), ("shield", "Safety", PUR), ("bus", "Access", "#4A5568")]
for i, (n, t, c) in enumerate(wh):
    a0, a1 = (i/8*360-112.5+1)*math.pi/180, ((i+1)/8*360-112.5-1)*math.pi/180; q = lambda r, a: f"{480+r*math.cos(a):.1f} {320+r*math.sin(a):.1f}"
    m = (a0+a1)/2; b += P(f"M{q(118, a0)}L{q(292, a0)}A292 292 0 0 1 {q(292, a1)}L{q(118, a1)}A118 118 0 0 0 {q(118, a0)}Z", L.mixw(c, .8))+P(f"M{q(292, a0)}A292 292 0 0 1 {q(292, a1)}L{q(306, a1)}A306 306 0 0 0 {q(306, a0)}Z", c)+I(n, 480+212*math.cos(m), 320+212*math.sin(m)-16, 68, "line", c, L.mixk(c, .25))+T(480+212*math.cos(m), 320+212*math.sin(m)+34, t, 22, L.mixk(c, .35), w=700)
b += C(480, 320, 106, INK)+T(480, 320, "Urban|vitality", 30, "#fff", w=800)
OUT["wheel"] = svg(b)
# 10 human and AI roles
b = R(20, 60, 920, 236, "#EEF3FB", r=20)+R(20, 344, 920, 236, "#F1EDF8", r=20)+I("user", 86, 156, 84, "badge", BLUE)+T(86, 226, "Planner", 24, BLUE, w=800)+I("robot", 86, 440, 84, "badge", PUR)+T(86, 510, "AI model", 24, PUR, w=800)
S_ = [(250, 178, "bulb", "Sets goal", BLUE), (430, 462, "search", "Finds sites", PUR), (610, 178, "eye", "Checks", BLUE), (610, 462, "adjustments", "Revises", PUR), (820, 178, "check", "Decides", BLUE)]
for x, y, n, t, c in S_: b += R(x-74, y-66, 148, 132, "#fff", c, 2.6, 16)+I(n, x, y-18, 62, "line", c, c)+T(x, y+42, t, 23, INK, w=700)
b += A("M286 250Q300 440 350 458", INK, 4)+A("M510 456Q560 420 566 256", INK, 4)+A("M598 250V390", RED, 4, ex='stroke-dasharray="10 7"')+A("M630 390V252", INK, 4)+A("M690 178H740", INK, 4)+T(690, 320, "until good enough", 21, RED, "start", 600)
OUT["humanai"] = svg(b)
# 11 pillars
b = P("M480 26L900 176H60Z", BLUE)+I("heart-handshake", 480, 96, 66, "white")+T(480, 150, "Fair access to cool places", 25, "#fff", w=800)
for i, (n, t, d, c) in enumerate([("map", "Map", "who is far|from shade", TEAL), ("users", "Listen", "what residents|need", ORG), ("trees", "Plant", "where it helps|most", GRN), ("gauge", "Measure", "what changed|and for whom", PUR)]):
    x = 96+i*200; b += R(x, 194, 168, 284, L.mixw(c, .84), r=6)+R(x-8, 190, 184, 16, c, r=4)+I(n, x+84, 270, 82, "duotone", c)+T(x+84, 346, t, 27, L.mixk(c, .2), w=800)+T(x+84, 412, d, 21)
b += R(60, 490, 840, 54, "#3B4757", r=6)+T(480, 517, "Open data and shared standards", 24, "#fff", w=700)+R(30, 552, 900, 54, "#1E2A36", r=6)+T(480, 579, "Trust between city and residents", 24, "#fff", w=700)
OUT["pillars"] = svg(b)
# 12 open the black box
b = "".join(I(n, 100, y, 74, "ring", c)+T(100, y+54, t, 21, INK, w=600) for n, t, y, c in [("temperature-sun", "Heat", 130, RED), ("trees", "Canopy", 310, GRN), ("bus", "Transit", 490, TEAL)])
b += R(270, 130, 330, 360, "#1E2A36", r=22)+"".join(A(f"M150 {y}H262", GREY, 4) for y in (130+40, 310, 490-40))
b += C(470, 330, 140, "#fff", AMB, 16)+P("M566 436L650 532", s=AMB, w=30, ex='stroke-linecap="round"')+P("M470 250L400 330L470 410M470 250L540 330L470 410M400 330H540", s="#B9C3D0", w=4)+"".join(C(x, y, 17, c) for x, y, c in [(470, 250, RED), (400, 330, GRN), (540, 330, TEAL), (470, 410, AMB)])
b += T(352, 168, "Model", 26, "#fff", w=800)+A("M612 240H722", GREY, 4)+I("chart-line", 790, 240, 108, "duotone", BLUE)+T(790, 322, "Predicted visits", 24, INK, w=700)+I("message", 790, 440, 96, "duotone", AMB)+T(790, 520, "Fewer visits|because it is hot", 23, INK, w=600)
b += T(480, 60, "Explaining a prediction, not only making it", 28, INK, w=800)
OUT["blackbox"] = svg(b)
