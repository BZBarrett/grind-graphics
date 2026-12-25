"""Shared icon set (Tabler outline + geoicons) and twelve consistent ways to draw it."""
import re, os
from geoicons import GEO
TD = "/home/claude/icons/node_modules/@tabler/icons/icons/"
def tab(n, kind="outline"):
    s = open(f"{TD}{kind}/{n}.svg").read(); s = re.sub(r"<!--.*?-->", "", s, flags=re.S); b = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    return re.sub(r"\s*\n\s*", "", b).replace(' />', '/>').replace('<path stroke="none" d="M0 0h24v24H0z" fill="none"/>', '')
def ico(n): return GEO[n] if n in GEO else tab(n)
CATS = {
 "Geospatial": list(GEO)+["satellite", "map", "map-2", "map-pin", "map-search", "route", "stack-2", "polygon", "drone", "world", "globe", "compass", "focus-2", "radar-2", "lasso-polygon", "3d-cube-sphere"],
 "Environment": ["trees", "tree", "leaf", "seedling", "cactus", "wheat", "mountain", "volcano", "beach", "ripple", "droplet", "flood", "cloud", "cloud-rain", "cloud-storm", "snowflake", "sun", "moon", "wind", "tornado", "flame", "temperature-sun", "thermometer", "umbrella", "fish", "paw"],
 "City and transport": ["building-community", "building-skyscraper", "buildings", "home", "building-store", "school", "building-hospital", "building-factory-2", "building-bank", "building-bridge-2", "road", "traffic-lights", "parking", "barrier-block", "bus", "train", "car", "bike", "walk", "wheelchair", "plane", "ship", "anchor", "solar-panel", "building-wind-turbine", "bolt", "recycle"],
 "People and society": ["user", "users", "friends", "old", "baby-carriage", "heart-handshake", "heartbeat", "stethoscope", "message", "speakerphone", "hand-stop", "scale", "gavel", "shield", "coins", "flag", "news", "certificate"],
 "Data and AI": ["database", "table", "chart-bar", "chart-line", "chart-scatter", "chart-dots", "chart-treemap", "brain", "cpu", "robot", "network", "sitemap", "topology-star-3", "affiliate", "filter", "adjustments", "vector", "photo", "puzzle", "git-branch", "code", "lock", "refresh"],
 "Research and field": ["search", "eye", "bulb", "target", "microscope", "flask", "test-pipe", "dna", "virus", "telescope", "binoculars", "camera", "device-mobile", "device-watch", "antenna", "gauge", "ruler-measure", "clock", "calendar", "clipboard-list", "file-text", "book", "alert-triangle", "question-mark", "check"],
}
STY = ["fine", "line", "bold", "duotone", "highlight", "blob", "badge", "ring", "tile", "gradient", "sticker", "handdrawn"]
DEFS = '<filter id="gn" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 2.8" result="n"/><feComposite in="SourceGraphic" in2="n" operator="in"/></filter><filter id="hd" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".07" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.1"/></filter><filter id="st" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy=".7" stdDeviation=".7" flood-color="#1B2430" flood-opacity=".35"/></filter>'
def mixw(h, t):
    r = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return "#%02x%02x%02x" % tuple(round(c+(255-c)*t) for c in r)
def mixk(h, t):
    r = [int(h[i:i+2], 16) for i in (1, 3, 5)]; return "#%02x%02x%02x" % tuple(round(c*(1-t)) for c in r)
def g(n, sty="line", col="#2F5DA8", ink="#1E2A36", kind=None):
    """Icon body on a 24-unit square. col = theme colour, ink = line colour."""
    b = ico(n); S = lambda c, w, x="": f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}>{b}</g>'
    F = lambda c, x="": f'<g fill="{c}" stroke="none" {x}>{b}</g>'; small = 'transform="translate(4.8 4.8) scale(.6)"'
    if sty == "fine": return S(ink, 1.1)
    if sty == "line": return S(ink, 1.7)
    if sty == "bold": return S(ink, 2.6)
    if sty == "duotone": return F(mixw(col, .68))+S(col, 1.7)
    if sty == "highlight": return S(mixw(col, .62), 4.4)+S(ink, 1.4)
    if sty == "blob": return f'<path d="M21 13.500c.8 5 -3.500 8.800 -8.500 8.300s-7.500 -3.800 -7 -8.300s4.500 -7.300 8.500 -7.100s6.300 3 7 7.100z" fill="{mixw(col, .62)}"/>'+S(ink, 1.6)
    if sty == "badge": return f'<circle cx="12" cy="12" r="11.500" fill="{col}"/>'+S("#fff", 2.3, small)
    if sty == "ring": return f'<circle cx="12" cy="12" r="10.900" fill="#fff" stroke="{col}" stroke-width="1.200"/>'+S(col, 2.4, small)
    if sty == "tile": return f'<rect x=".5" y=".5" width="23" height="23" rx="5.500" fill="{mixw(col, .84)}"/>'+S(col, 2.3, small)
    if sty == "gradient": u = "gr"+col[1:]; return f'<defs><linearGradient id="{u}" x2=".6" y2="1"><stop offset="0" stop-color="{mixw(col, .32)}"/><stop offset="1" stop-color="{mixk(col, .12)}"/></linearGradient></defs><rect x="1.500" y="3" width="21" height="21" rx="6" fill="{mixk(col, .3)}" opacity=".28"/><rect x=".8" y=".8" width="22.400" height="22.200" rx="6" fill="url(#{u})"/><path d="M6.500 2.200h11" stroke="#fff" stroke-width=".9" stroke-linecap="round" opacity=".55"/>'+S("#fff", 2.5, small)
    if sty == "sticker": return f'<g filter="url(#st)">'+S("#fff", 6.2)+F("#fff")+"</g>"+F(mixw(col, .5))+S(mixk(col, .45), 1.8)
    if sty == "handdrawn": return f'<g filter="url(#hd)">'+F(mixw(col, .72), 'transform="translate(.7 .6)"')+S(ink, 1.6)+"</g>"
    if sty == "solid": return F(col)+S(col, 3)+S("#fff", .95)
    if sty == "chalk": return f'<g filter="url(#hd)">'+S(col, 1.7)+"</g>"
    if sty == "stamp": return f'<g filter="url(#gn)"><circle cx="12" cy="12" r="11.300" fill="none" stroke="{col}" stroke-width="1.100"/><circle cx="12" cy="12" r="9.900" fill="none" stroke="{col}" stroke-width=".5"/>'+S(col, 2.7, 'transform="translate(5.4 5.4) scale(.55)"')+"</g>"
    if sty == "white": return S("#fff", 1.9)
def at(n, x, y, size, sty="line", col="#2F5DA8", ink="#1E2A36"):
    """Place an icon centred on x, y."""
    return f'<g transform="translate({x-size/2:.1f} {y-size/2:.1f}) scale({size/24:.4f})">{g(n, sty, col, ink)}</g>'
