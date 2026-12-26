#!/usr/bin/env python3
"""Build an editable 16:9 PowerPoint deck from an outline and a theme. Needs python-pptx (pip install python-pptx).

  build_deck.py outline.json -o talk.pptx [--theme theme.json]

The outline format is in references/layouts.md. Text, shapes, icons, tables and charts stay native, so everything can be
edited in PowerPoint, Keynote or Google Slides. Colors and fonts are theme colors and theme fonts: change them once under
Design > Variants and the deck follows.
"""
import argparse, copy, json, math, os, re, sys

try:
    from lxml import etree
    from pptx import Presentation
    from pptx.chart.data import CategoryChartData
    from pptx.dml.color import RGBColor
    from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE, XL_TICK_LABEL_POSITION, XL_TICK_MARK
    from pptx.enum.dml import MSO_LINE, MSO_THEME_COLOR
    from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.oxml.ns import qn
    from pptx.util import Emu, Inches, Pt
except ImportError:
    sys.exit("python-pptx is missing. Install it with: pip install python-pptx")

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 13.333, 7.5
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}
# average letter width as a share of the font size, used to estimate wrapping
WIDE = {"Arial Black": .66, "Courier New": .6, "Verdana": .58, "Bookman Old Style": .55, "Comic Sans MS": .54, "Georgia": .52, "Arial": .5, "Trebuchet MS": .5,
        "Times New Roman": .45, "Cambria": .49, "Calibri": .475}


def lum(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


def mix(a, b, t):
    return "".join("%02X" % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))


def cjk(s):
    return sum(1 for ch in s if ord(ch) > 0x2E80)


def lines_needed(text, width_in, size, font, bold=False, caps=False):
    k = WIDE.get(font, .52) * (1.06 if bold else 1) * (1.2 if caps else 1)
    cap = max(1.0, width_in * 72 / (size * k))
    n = 0
    for para in str(text).split("\n"):
        cur, n = 0.0, n + 1
        for w in para.split(" ") or [""]:
            L = len(w) + cjk(w) * (1 / k - 1)
            if cur and cur + 1 + L > cap:
                n, cur = n + 1, 0.0
            if L > cap:
                n += int(L // cap); L = L % cap
            cur += L + (1 if cur else 0)
    return n


def fit(text, w, h, size, floor, font, bold=False, caps=False, lead=1.12):
    while size > floor and (lines_needed(text, w, size, font, bold, caps) * size * lead / 72 > h or
                            max((lines_needed(x, w, size, font, bold, caps) for x in str(text).split() if not cjk(x)), default=1) > 1):
        size -= 1
    return size


class Deck:
    def __init__(self, theme, outline, base="."):
        self.t, self.o, self.base = theme, outline, base
        self.c = {k: v.lstrip("#").upper() for k, v in theme["colors"].items() if isinstance(v, str)}
        self.series = [x.lstrip("#").upper() for x in theme["colors"]["series"]]
        self.head, self.body = theme["fonts"]["head"], theme["fonts"]["body"]
        self.p = theme["layout"]
        self.meta = outline.get("meta", {})
        self.m = self.p.get("margin", .65)
        with open(theme.get("icons") or os.path.join(HERE, "assets", "icons.json"), encoding="utf-8") as fh:
            self.icons = json.load(fh)
        self.warn = []
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Inches(W), Inches(H)
        cp = self.prs.core_properties
        cp.title, cp.author, cp.subject = self.meta.get("title", ""), self.meta.get("authors", ""), theme["name"] + " slide style"
        self.slots = {}
        self._theme()
        self._layouts()

    # ---------- theme, master, layouts
    def _theme(self):
        c, master = self.c, self.prs.slide_master
        part = next(r.target_part for r in master.part.rels.values() if r.reltype.endswith("/theme"))
        root = etree.fromstring(part.blob)
        s = self.series + [c["accent"]] * 6
        vals = dict(dk1=c["ink"], lt1=c["bg"], dk2=c["muted"], lt2=c["panel"], accent1=c["accent"], accent2=c["accent2"], accent3=s[0], accent4=s[1], accent5=s[2], accent6=c["line"],
                    hlink=c["accent"], folHlink=c["muted"])
        root.set("name", self.t["name"])
        for k, v in vals.items():
            el = root.find(".//{%s}clrScheme/{%s}%s" % (A, A, k))
            for ch in list(el):
                el.remove(ch)
            etree.SubElement(el, "{%s}srgbClr" % A).set("val", v)
        root.find(".//{%s}clrScheme" % A).set("name", self.t["name"])
        for tag, f in (("majorFont", self.head), ("minorFont", self.body)):
            root.find(".//{%s}%s/{%s}latin" % (A, tag, A)).set("typeface", f)
        part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
        T = MSO_THEME_COLOR
        for name, k in ((T.TEXT_1, "dk1"), (T.BACKGROUND_1, "lt1"), (T.TEXT_2, "dk2"), (T.BACKGROUND_2, "lt2"), (T.ACCENT_1, "accent1"), (T.ACCENT_2, "accent2"),
                        (T.ACCENT_3, "accent3"), (T.ACCENT_4, "accent4"), (T.ACCENT_5, "accent5"), (T.ACCENT_6, "accent6")):
            self.slots.setdefault(vals[k], name)

    def _layouts(self):
        p, prs, m = self.p, self.prs, self.m
        master = prs.slide_master
        keep = {0: "Cover", 1: "Open", 5: "Content"}
        lst = master.part._element.find(qn("p:sldLayoutIdLst"))
        for i in reversed(range(len(prs.slide_layouts))):
            if i not in keep:
                master.part.drop_rel(lst[i].get(qn("r:id"))); lst.remove(lst[i])
        self.L = dict(zip(("cover", "open", "content"), prs.slide_layouts))
        for (k, lay), n in zip(self.L.items(), keep.values()):
            lay.name = n
            for sh in list(lay.placeholders):
                if sh.placeholder_format.type not in (1, 3):  # keep titles only
                    sh._element.getparent().remove(sh._element)
        for sh in list(master.placeholders):
            if sh.placeholder_format.type not in (1, 3):
                sh._element.getparent().remove(sh._element)
        mode = p.get("title_mode", "top")
        tw = p.get("title_w", W - 2 * m)
        boxes = {"top": (m, p.get("title_y", .5), tw, 1.25), "band": (m, .12, W - 2 * m, .96), "side": (m, .75, 3.45, 5.4), "center": (m + .6, .5, W - 2 * m - 1.2, 1.25), "bottom": (m, 6.0, tw - .8, 1.05)}
        self.tb = boxes[mode]
        x, y, w, h = self.tb
        titles = [s.get("title", "") for s in self.o["slides"] if s["kind"] not in ("cover", "statement", "section", "quote", "picture")] or ["x"]
        self.ts = min(fit(q, w, h, p.get("title_size", 32), 20, self.head, p.get("title_bold", True), p.get("title_caps")) for q in titles)
        if mode in ("top", "center"):  # the body starts right below the tallest title
            nl = max(lines_needed(q, w, self.ts, self.head, p.get("title_bold", True), p.get("title_caps")) for q in titles); h = nl * self.ts * 1.2 / 72; self.tb = (x, y, w, h)
        bw = p.get("body_w", W - 2 * m); low = 1.0 if p.get("backdrop") == "neatline" else .8
        self.B = {"band": (m, 1.55, bw, 5.1), "side": (4.75, .8, W - 4.75 - m, 5.85)}.get(mode, (m, y + h + .4, bw, H - y - h - .4 - low))
        if self.ts < 24:
            self.warn.append("The longest slide title forces all titles down to %d pt. Shorten it to two lines." % self.ts)
        for sh in (list(master.placeholders) + [q for l in self.L.values() for q in l.placeholders]):
            sh.left, sh.top, sh.width, sh.height = [Inches(v) for v in self.tb]
            self._frame(sh.text_frame, ANCHOR[p.get("title_anchor", "m" if mode == "band" else "b" if mode in ("top", "center") and p.get("title_low") else "t")])
        st = master._element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr"))
        st.set("algn", "ctr" if mode == "center" else "l")
        rp = st.find(qn("a:defRPr")); rp.set("sz", str(self.ts * 100)); rp.set("b", "1" if p.get("title_bold", True) else "0")
        if p.get("title_caps"):
            rp.set("cap", "all")
        for ch in list(rp):
            if ch.tag == qn("a:solidFill"):
                rp.remove(ch)
        rp.insert(0, self._fill_el(self.c.get("title", self.c["ink"])))
        master.background.fill.solid(); self._paint(master.background.fill.fore_color, self.c["bg"])
        # furniture that never changes lives on the layouts, not on the slides
        self.s = prs.slides.add_slide(self.L["open"])
        base = len(self.s.shapes._spTree)
        self._backdrop()
        back = [copy.deepcopy(e) for e in list(self.s.shapes._spTree)[base:]]
        for e in list(self.s.shapes._spTree)[base:]:
            self.s.shapes._spTree.remove(e)
        if mode == "band":
            self.rect(0, 0, W, 1.2, self.c.get("band", self.c["accent"]), name="Title band")
        self._furniture()
        furn = list(self.s.shapes._spTree)[base:]
        for k, lay in self.L.items():
            if p.get("backdrop") == "notes" and k != "content":  # ruled lines only where there is content beside them
                continue
            for e in reversed(back):
                lay.shapes._spTree.insert(2, copy.deepcopy(e))
        for e in furn:
            self.L["content"].shapes._spTree.insert(2 + len(back), copy.deepcopy(e)) if mode == "band" and "Title band" in etree.tostring(e).decode() else self.L["content"].shapes._spTree.append(copy.deepcopy(e))
        sid = prs.slides._sldIdLst
        prs.part.drop_rel(sid[0].get(qn("r:id"))); sid.remove(sid[0])

    def _backdrop(self):
        k, c, L = self.p.get("backdrop"), self.c, self.c["line"]
        if k == "grid":
            for i in range(1, 27):
                self.line(i * .5, 0, i * .5, H, L, .5)
            for i in range(1, 15):
                self.line(0, i * .5, W, i * .5, L, .5)
        elif k == "neatline":
            self.rect(.22, .22, W - .44, H - .44, None, L, 1.5)
            self.rect(.36, .36, W - .72, H - .72, None, L, .5)
            for i in range(1, 6):
                x = .36 + i * (W - .72) / 6
                self.line(x, .22, x, .36, L, 1); self.line(x, H - .36, x, H - .22, L, 1)
            for i in range(1, 4):
                y = .36 + i * (H - .72) / 4
                self.line(.22, y, .36, y, L, 1); self.line(W - .36, y, W - .22, y, L, 1)
        elif k == "blob":
            self.oval(W - 2.7, -1.9, 4.2, 3.6, c["panel"]); self.oval(-1.6, H - 1.3, 3.4, 2.8, c["panel"])
        elif k == "frame":
            self.rect(.25, .25, W - .5, H - .5, None, L, 2.5)
        elif k == "notes":
            for i in range(9):
                self.line(9.75, 1.45 + i * .6, W - .55, 1.45 + i * .6, L, .75)
            self.text(9.75, .85, 3, .35, "Notes", 12, c["muted"])

    def _furniture(self):
        k, c, m = self.p.get("furniture", "num"), self.c, self.m
        short = self.meta.get("short") or self.meta.get("title", "")
        who = self.meta.get("speaker") or self.meta.get("authors", "").split(",")[0]
        y = H - .5
        if k == "none":
            return
        if k == "footer":
            self.text(m, y, 4, .3, who, 12, c["muted"]); self.text(W / 2 - 3, y, 6, .3, short, 12, c["muted"], align="c")
        if k == "folio":
            self.text(m, y, 8, .3, short, 12, c["muted"], italic=True)
        self.text(W - m - 1.2, y, 1.2, .3, "#", 12, c["muted"], align="r", name="Slide number", field=True)

    # ---------- drawing helpers
    def _paint(self, color, hexv):
        hexv = hexv.lstrip("#").upper()
        if hexv in self.slots:
            color.theme_color = self.slots[hexv]
        else:
            color.rgb = RGBColor.from_string(hexv)

    def _fill_el(self, hexv):
        el = etree.Element(qn("a:solidFill"))
        names = {MSO_THEME_COLOR.TEXT_1: "tx1", MSO_THEME_COLOR.BACKGROUND_1: "bg1", MSO_THEME_COLOR.TEXT_2: "tx2", MSO_THEME_COLOR.BACKGROUND_2: "bg2"}
        s = self.slots.get(hexv)
        if s is not None:
            etree.SubElement(el, qn("a:schemeClr")).set("val", names.get(s) or "accent%d" % (int(s) - int(MSO_THEME_COLOR.ACCENT_1) + 1))
        else:
            etree.SubElement(el, qn("a:srgbClr")).set("val", hexv)
        return el

    def on(self, fill):
        """Readable text color on a fill."""
        return max((self.c["ink"], self.c["bg"], "FFFFFF", "111111"), key=lambda q: (contrast(q, fill) >= 4.5, q in (self.c["ink"], self.c["bg"]), contrast(q, fill)))

    def strong(self, col, bg=None):
        """The color if it reads as text on bg, else a darker or lighter shade of it."""
        bg = bg or self.c["bg"]
        if col == self.c["accent"] and self.c.get("accent_text") and contrast(self.c["accent_text"], bg) >= 4.5:
            return self.c["accent_text"]
        end = "000000" if lum(bg) > .3 else "FFFFFF"
        for i in range(11):
            q = mix(col, end, i / 10)
            if contrast(q, bg) >= 4.5:
                return q
        return self.c["ink"]

    def _frame(self, tf, anchor=MSO_ANCHOR.TOP, pad=0):
        tf.word_wrap, tf.vertical_anchor = True, anchor
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(pad)

    def shape(self, kind, x, y, w, h, fill=None, line=None, lw=1, dash=False, name=None, shadow=False, radius=None):
        s = self.s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill:
            s.fill.solid(); self._paint(s.fill.fore_color, fill)
        else:
            s.fill.background()
        if line:
            self._paint(s.line.color, line); s.line.width = Pt(lw)
            if dash:
                s.line.dash_style = MSO_LINE.DASH
        else:
            s.line.fill.background()
        if radius is not None and len(s.adjustments):
            s.adjustments[0] = min(.5, radius / max(.01, min(w, h)))
        sp = s._element.spPr
        if not shadow:
            etree.SubElement(sp, qn("a:effectLst"))
        else:
            e = etree.SubElement(etree.SubElement(sp, qn("a:effectLst")), qn("a:outerShdw"), blurRad="160000", dist="50000", dir="5400000", algn="t", rotWithShape="0")
            etree.SubElement(etree.SubElement(e, qn("a:srgbClr"), val="000000"), qn("a:alpha"), val="14000")
        self._flat(s)
        if name:
            s.name = name
        return s

    def _flat(self, s):
        ref = s._element.find('.//' + qn('a:effectRef'))
        if ref is not None:
            ref.set('idx', '0')

    def rect(self, x, y, w, h, fill=None, line=None, lw=1, radius=None, **k):
        return self.shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, x, y, w, h, fill, line, lw, radius=radius, **k)

    def oval(self, x, y, w, h, fill=None, line=None, lw=1, alpha=None, **k):
        s = self.shape(MSO_SHAPE.OVAL, x, y, w, h, fill, line, lw, **k)
        if alpha:
            clr = s._element.spPr.find(qn("a:solidFill"))[0]
            etree.SubElement(clr, qn("a:alpha")).set("val", str(int(alpha * 1000)))
        return s

    def line(self, x1, y1, x2, y2, color, lw=1, dash=False, arrow=False):
        s = self.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        self._paint(s.line.color, color); s.line.width = Pt(lw); self._flat(s)
        if dash:
            s.line.dash_style = MSO_LINE.DASH
        if arrow:
            etree.SubElement(s.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle", w="med", len="med")
        return s

    def text(self, x, y, w, h, body, size, color=None, bold=False, head=False, align="l", anchor="t", italic=False, caps=False, floor=12, gap=0, name=None, field=False, lead=None, one=False):
        """body is a string, or a list of paragraphs. A paragraph is a string or a list of (text, {bold, color, italic, head})."""
        s = self.s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        self._frame(s.text_frame, ANCHOR[anchor])
        paras = body if isinstance(body, list) else [body]
        flat = "\n".join(q if isinstance(q, str) else "".join(r[0] for r in q) for q in paras)
        fnt = self.head if head else self.body
        got = fit(flat, w * (.66 if one else 1), max(.1, h - gap * (len(paras) - 1) / 72) if not one else size * 1.2 / 72, size, floor, fnt, bold, caps)
        if not one and lines_needed(flat, w, got, fnt, bold, caps) * got * 1.12 / 72 > h * 1.12 + .05:
            self.warn.append("Too much text on slide %d: %r. Cut words or split the slide." % (len(self.prs.slides), flat[:60]))
        self._write(s.text_frame, paras, got, color or self.c["ink"], bold, head, align, italic, caps, gap, field, lead)
        if name:
            s.name = name
        return s

    def _write(self, tf, paras, size, color, bold=False, head=False, align="l", italic=False, caps=False, gap=0, field=False, lead=None):
        for i, q in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = ALIGN[align]
            if lead:
                p.line_spacing = lead
            if gap and i:
                p.space_before = Pt(gap)
            for txt, o in ([(q, {})] if isinstance(q, str) else q):
                r = p.add_run(); r.text = str(txt)
                f = r.font; f.size, f.bold, f.italic = Pt(o.get("size", size)), o.get("bold", bold) and not (o.get("head", head) and self.head == "Arial Black"), o.get("italic", italic)
                self._paint(f.color, o.get("color", color))
                rp = r._r.get_or_add_rPr()
                if caps:
                    rp.set("cap", "all")
                etree.SubElement(rp, qn("a:latin")).set("typeface", "+mj-lt" if o.get("head", head) else "+mn-lt")
                if field:
                    el = r._r; f2 = etree.Element(qn("a:fld"), id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}", type="slidenum")
                    el.getparent().replace(el, f2); f2.append(rp); t = etree.SubElement(f2, qn("a:t")); t.text = "‹#›"

    def icon(self, name, x, y, size, color, lw=2.0):
        """Draw a line icon as one native shape, so that color and line width can be changed in PowerPoint."""
        if name not in self.icons:
            self.warn.append("No icon %r. Names are in assets/icons.json." % name); return None
        s = self.shape(MSO_SHAPE.RECTANGLE, x, y, size, size, None, color, lw, name="Icon: " + name)
        sp = s._element.spPr
        sp.remove(sp.find(qn("a:prstGeom")))
        g = etree.Element(qn("a:custGeom"))
        for t in ("avLst", "gdLst", "ahLst", "cxnLst"):
            etree.SubElement(g, qn("a:" + t))
        etree.SubElement(g, qn("a:rect"), l="0", t="0", r="r", b="b")
        pl = etree.SubElement(g, qn("a:pathLst"))
        pt = lambda el, q: etree.SubElement(el, qn("a:pt"), x=str(round(q[0] * 1000)), y=str(round(q[1] * 1000)))
        for path in svg_paths(self.icons[name]):
            pe = etree.SubElement(pl, qn("a:path"), w="24000", h="24000", fill="none")
            for cmd, pts in path:
                if cmd == "Z":
                    etree.SubElement(pe, qn("a:close")); continue
                e = etree.SubElement(pe, qn({"M": "a:moveTo", "L": "a:lnTo", "C": "a:cubicBezTo"}[cmd]))
                for q in pts:
                    pt(e, q)
        sp.insert(1, g)
        ln = s.line._get_or_add_ln(); ln.set("cap", "rnd")
        etree.SubElement(ln, qn("a:round"))
        return s

    def badge(self, name, x, y, d, i=0, fill=None):
        """An icon in the shape that this style uses."""
        k = self.p.get("icon_style", "circle"); col = fill or (self.series[i % len(self.series)] if self.p.get("icon_multi") else self.c["accent"])
        if k == "circle":
            self.oval(x, y, d, d, col); self.icon(name, x + d * .22, y + d * .22, d * .56, self.on(col), 2)
        elif k == "square":
            self.rect(x, y, d, d, col); self.icon(name, x + d * .22, y + d * .22, d * .56, self.on(col), 2)
        elif k == "tile":
            self.rect(x, y, d, d, mix(col, self.c["bg"], .8), radius=.18); self.icon(name, x + d * .2, y + d * .2, d * .6, self.strong(col, mix(col, self.c["bg"], .8)), 2.25)
        elif k == "ring":
            self.oval(x, y, d, d, self.c["bg"], col, 2.25); self.icon(name, x + d * .22, y + d * .22, d * .56, self.strong(col), 2)
        else:
            self.icon(name, x, y, d * .9, self.strong(col), 2.5)

    def panel(self, x, y, w, h, fill=None, i=0):
        k, c = self.p.get("panel", "fill"), self.c
        r = {"round": .16, "shadow": .16, "tint": .2}.get(k)
        if fill:
            return self.rect(x, y, w, h, fill, radius=r)
        if k in ("fill", "round"):
            return self.rect(x, y, w, h, c["panel"], radius=r)
        if k == "tint":
            return self.rect(x, y, w, h, mix(self.series[i % len(self.series)], c["bg"], .84), radius=r)
        if k == "shadow":
            return self.rect(x, y, w, h, c.get("card", "FFFFFF"), radius=r, shadow=True)
        if k in ("outline", "dash"):
            return self.rect(x, y, w, h, None, c["line"], 1.25, dash=k == "dash")
        return None

    def panel_bg(self, i=0):
        k, c = self.p.get("panel", "fill"), self.c
        return {"fill": c["panel"], "round": c["panel"], "tint": mix(self.series[i % len(self.series)], c["bg"], .84), "shadow": c.get("card", "FFFFFF")}.get(k, c["bg"])

    @property
    def pad(self):
        return 0 if self.p.get("panel") == "none" else .3

    def picture(self, path, x, y, w, h, mode="contain", alt="", frame=None):
        f = path if os.path.isabs(path) else os.path.join(self.base, path)
        if not os.path.exists(f):
            self.warn.append("Picture not found: %s. A gray box marks its place." % path)
            self.rect(x, y, w, h, self.c["panel"], self.c["line"], 1, dash=True); self.text(x, y, w, h, "Picture: " + os.path.basename(path), 16, self.c["muted"], align="c", anchor="m"); return (x, y, w, h)
        pic = self.s.shapes.add_picture(f, Inches(x), Inches(y))
        r, R = pic.width / pic.height, w / h
        if mode == "cover":
            if r > R:
                pic.crop_left = pic.crop_right = (1 - R / r) / 2
            else:
                pic.crop_top = pic.crop_bottom = (1 - r / R) / 2
            box = (x, y, w, h)
        else:
            ww, hh = (w, w / r) if r > R else (h * r, h)
            box = (x + (w - ww) / 2, y + (h - hh) / 2, ww, hh)
        pic.left, pic.top, pic.width, pic.height = [Inches(v) for v in box]
        pic._element.nvPicPr.cNvPr.set("descr", alt)
        if frame:
            self._paint(pic.line.color, frame); pic.line.width = Pt(1.25)
        return box

    def title(self, s, text, box=None, size=None, color=None, anchor=None, align=None, floor=20, caps=None):
        ph = s.shapes.title
        ph.text_frame.text = text
        tree = s.shapes._spTree; tree.remove(ph._element); tree.append(ph._element)
        if box:
            ph.left, ph.top, ph.width, ph.height = [Inches(v) for v in box]
            self._frame(ph.text_frame, ANCHOR[anchor or "t"])
        if box and not color and self.c.get("title"):
            color = self.c["ink"]
        for p in ph.text_frame.paragraphs:
            if align:
                p.alignment = ALIGN[align]
            for q in p.runs:
                if size and box:
                    q.font.size = Pt(fit(text, box[2], box[3], size, floor, self.head, self.p.get("title_bold", True), self.p.get("title_caps")))
                if color:
                    self._paint(q.font.color, color)
        return ph

    # ---------- slides
    def build(self):
        self.content_index = 0
        for i, d in enumerate(self.o["slides"]):
            fn = getattr(self, "k_" + d["kind"].replace("-", "_"), None)
            if fn is None:
                raise SystemExit("Unknown slide kind %r on slide %d. Known: %s" % (d["kind"], i + 1, ", ".join(sorted(k[2:] for k in dir(self) if k.startswith("k_")))))
            lay = "cover" if d["kind"] == "cover" else "open" if d["kind"] in ("statement", "section", "quote", "picture") else "content"
            self.s = self.prs.slides.add_slide(self.L[lay])
            if lay == "content":
                self.title(self.s, d.get("title", "")); self._tracker(d)
            if not d.get("title") and not d.get("text") and not (lay == "cover" and self.meta.get("title")):
                self.warn.append("Slide %d has no title." % (i + 1))
            fn(d)
            if d.get("notes"):
                self.s.notes_slide.notes_text_frame.text = d["notes"]
        return self.prs

    def _tracker(self, d):
        k, c, secs = self.p.get("furniture"), self.c, self.meta.get("sections", [])
        if k == "tracker" and secs:
            x = self.m; cur = d.get("section")
            for q in secs:
                w = .14 + len(q) * .108
                self.text(x, .2, w, .32, q, 14, self.strong(c["accent"]) if q == cur else c["muted"], bold=q == cur); x += w + .1
        if k == "dots" and secs and d.get("section") in secs:
            n = len(secs); x0 = self.m
            for i, q in enumerate(secs):
                self.oval(x0 + i * .3, H - .42, .13, .13, c["accent"] if i == secs.index(d["section"]) else c["line"])

    def bgfill(self, color):
        self.s.background.fill.solid(); self._paint(self.s.background.fill.fore_color, color)

    def k_cover(self, d):
        c, m, k = self.c, self.m, self.p.get("cover", "left")
        d = {**self.meta, **d}
        sub, who = d.get("subtitle", ""), [q for q in (d.get("authors", ""), d.get("affiliation", ""), "  |  ".join(q for q in (d.get("event", ""), d.get("date", "")) if q)) if q]
        big = self.p.get("cover_size", 54); img = d.get("image")

        def meta(x, y, w, col, col2, al="l"):
            self.text(x, y, w, 1.15, [[(who[0], {"bold": True, "color": col})]] + who[1:] if who else [""], 16, col2, align=al, gap=2)
        if k == "left":
            self.title(self.s, d["title"], (m, 1.5, 9.6, 2.7), big, anchor="b"); self.text(m, 4.4, 8.6, .8, sub, 22, c["muted"]); meta(m, 5.75, 8, c["ink"], c["muted"])
            if d.get("icon"):
                self.icon(d["icon"], W - m - 2.1, 5.0, 1.8, c["accent"], 5)
        elif k == "block":
            bw = 7.4; self.rect(0, 0, bw, H, c["accent"]); fg = self.on(c["accent"])
            if img:
                self.picture(img, bw, 0, W - bw, H, "cover", d.get("alt", "Cover picture"))
            self.title(self.s, d["title"], (m, .9, bw - 2 * m, 3.3), big, fg, "b"); self.text(m, 4.4, bw - 2 * m, .8, sub, 20, fg); meta(m, 5.75, bw - 2 * m, fg, fg)
        elif k == "center":
            self.title(self.s, d["title"], (1.4, 1.35, W - 2.8, 2.5), big, anchor="b", align="c"); self.text(2, 4.05, W - 4, .7, sub, 22, c["muted"], align="c", italic=self.p.get("italic_sub", False)); meta(2, 5.35, W - 4, c["ink"], c["muted"], "c")
        elif k == "band":
            self.rect(0, 1.75, W, 2.75, c.get("band", c["accent"])); fg = self.on(c.get("band", c["accent"]))
            self.title(self.s, d["title"], (m, 1.95, W - 2 * m, 1.6), big, fg, "m", "c"); self.text(m, 3.6, W - 2 * m, .6, sub, 20, fg, align="c"); meta(2, 5.1, W - 4, c["ink"], c["muted"], "c")
        elif k == "picture":
            if img:
                self.picture(img, 0, 0, W, H, "cover", d.get("alt", "Cover picture"))
            self.rect(m, 3.35, 8.7, 3.5, c["bg"]); self.title(self.s, d["title"], (m + .45, 3.6, 7.8, 1.65), big, anchor="m"); self.text(m + .45, 5.3, 7.8, .45, sub, 18, c["muted"]); self.text(m + .45, 5.95, 7.8, .6, [[(who[0], {"bold": True})] + [("   " + q, {"color": c["muted"]}) for q in who[1:2]]] if who else "", 15)
        elif k == "giant":
            self.bgfill(c["accent"]); fg = self.on(c["accent"]); self.title(self.s, d["title"], (m, .6, W - 2 * m, 4.6), big, fg, "t"); self.text(m, 5.3, 8, .5, sub, 22, fg); self.text(m, 6.25, W - 2 * m, .6, "   ".join(who), 16, fg)
        elif k == "column":
            self.rect(0, 0, 4.1, H, c["accent"]); fg = self.on(c["accent"]); self.text(m, .75, 3, .5, d.get("event", ""), 18, fg, True); self.text(m, H - 1.6, 3.1, 1, [q for q in who[:1] + [d.get("affiliation", "")] if q], 15, fg, anchor="b")
            self.title(self.s, d["title"], (4.75, .7, W - 4.75 - m, 4.2), big, anchor="t"); self.text(4.75, 5.55, W - 4.75 - m, 1.1, sub, 22, c["muted"], anchor="b")
        elif k == "frame":
            self.rect(1.9, 1.25, W - 3.8, 5, c["panel"], c["line"], 1.5); self.title(self.s, d["title"], (2.4, 1.6, W - 4.8, 2.1), big, anchor="m", align="c"); self.text(2.4, 3.8, W - 4.8, .6, sub, 20, c["muted"], align="c", italic=self.p.get("italic_sub", False)); meta(2.4, 4.75, W - 4.8, c["ink"], c["muted"], "c")
        elif k == "shapes":
            self.oval(7.4, .5, 4.9, 4.9, c["accent"], alpha=85); self.oval(9.6, 2.5, 4.2, 4.2, c["accent2"], alpha=72)
            self.title(self.s, d["title"], (m, 1.0, 6.6, 3.5), big, anchor="b"); self.text(m, 4.7, 6.3, .7, sub, 20, c["muted"]); meta(m, 5.9, 6.3, c["ink"], c["muted"])
        elif k == "cards":
            self.panel(m, .65, 8.1, 6.2, c["accent"]); fg = self.on(c["accent"]); self.title(self.s, d["title"], (m + .5, 1.1, 7.1, 3.1), big, fg, "t"); self.text(m + .5, 4.35, 7.1, .8, sub, 20, fg); meta(m + .5, 5.5, 7.1, fg, fg)
            x = m + 8.3; ww = W - m - x
            if img:
                self.picture(img, x, .65, ww, 3.9, "cover", d.get("alt", "Cover picture"))
            else:
                self.panel(x, .65, ww, 3.9)
            self.panel(x, 4.75, ww, 2.1); self.text(x + .3, 4.95, ww - .6, 1.7, [[(d.get("event", ""), {"bold": True})], d.get("date", "")], 18, anchor="m", gap=4)
        elif k == "blob":
            if img:
                p = self.picture(img, 7.6, 1.2, 5.1, 5.1, "cover", d.get("alt", "Cover picture")); pic = self.s.shapes[-1]; pic.auto_shape_type = MSO_SHAPE.OVAL
            self.title(self.s, d["title"], (m, 1.0, 6.7, 3.3), big, anchor="b"); self.text(m, 4.5, 6.4, .7, sub, 20, c["muted"]); meta(m, 5.75, 6.4, c["ink"], c["muted"])

    def k_statement(self, d):
        c, m, k, txt = self.c, self.m, self.p.get("statement", "plain"), d.get("text") or d.get("title", "")
        size = self.p.get("statement_size", 48); sub = d.get("sub", "")
        if k == "invert":
            self.bgfill(c["accent"]); fg = self.on(c["accent"]); self.title(self.s, txt, (m, 1.2, W - 2 * m - 1, 3.9), size, fg, "m"); self.text(m, 5.4, 9.5, 1, sub, 22, fg)
        elif k == "center":
            if d.get("icon"):
                self.badge(d["icon"], W / 2 - .55, .95, 1.1)
            self.title(self.s, txt, (1.5, 2.2, W - 3, 2.7), size, anchor="m", align="c"); self.text(2.2, 5.15, W - 4.4, 1, sub, 22, c["muted"], align="c")
        elif k == "side":
            self.rect(0, 0, 4.1, H, c["accent"]); fg = self.on(c["accent"])
            if d.get("icon"):
                self.icon(d["icon"], m, .75, 1.9, fg, 4)
            self.title(self.s, txt, (4.75, .7, W - 4.75 - m, 4.4), size, anchor="t"); self.text(4.75, 5.5, W - 4.75 - m, 1.2, sub, 22, c["muted"], anchor="b")
        else:
            self.title(self.s, txt, (m, 1.35, W - 2 * m - .8, 3.5), size, anchor="m"); self.text(m, 5.1, 10.2, 1.1, sub, 22, c["muted"])
            if d.get("icon"):
                self.badge(d["icon"], W - m - 1.3, 5.25, 1.3)

    def k_section(self, d):
        c, m = self.c, self.m
        fill = c["accent"] if self.p.get("statement") == "invert" or self.p.get("cover") in ("block", "giant", "column", "cards") else None
        fg = self.on(fill) if fill else c["ink"]
        if fill:
            self.bgfill(fill)
        n = d.get("number")
        if n:
            self.text(m, 1.0, 4, 1.7, str(n), 96, fg if fill else self.strong(c["accent"]), bold=True, head=True, anchor="b")
        self.title(self.s, d["title"], (m, 2.95, W - 2 * m - 1, 2), 48, fg, "t", "l"); self.text(m, 5.1, 9.5, 1, d.get("sub", ""), 22, fg if fill else c["muted"])

    def _rows(self, items, x, y, w, h, numbers=False):
        c, n = self.c, max(1, len(items)); g = .22; rh = min((h - g * (n - 1)) / n, 1.75); y += (h - (rh * n + g * (n - 1))) / 2 if n > 2 else 0
        boxed = self.p.get("panel", "fill") != "none"
        for i, q in enumerate(items):
            q = {"head": q} if isinstance(q, str) else q
            yy = y + i * (rh + g)
            if boxed:
                self.panel(x, yy, w, rh, i=i)
            elif i:
                self.line(x, yy - g / 2, x + w, yy - g / 2, c["line"], 1)
            bg = self.panel_bg(i); d = min(.8, rh * .62); tx = x + (.3 if boxed else 0)
            if numbers:
                self.text(tx, yy, 1.0, rh, str(i + 1), 40, self.strong(c["accent"], bg), True, True, anchor="m")
            elif q.get("icon"):
                self.badge(q["icon"], tx, yy + (rh - d) / 2, d, i)
            else:
                d = -.25
            tx += 1.0 if numbers else d + .3
            big = {"size": 30, "head": True} if q.get("text") and len(q.get("head", "")) <= 5 and not q.get("icon") and not numbers else {}
            ps = [[(q.get("head", ""), {**big, "bold": bool(q.get("text")) or numbers, "color": self.on(bg) if boxed else c["ink"]})]] + ([q["text"]] if q.get("text") else [])
            self.text(tx, yy + .08, x + w - tx - .25, rh - .16, ps, 24 if not q.get("text") else 22, self.strong(c["muted"], bg), anchor="m", gap=2, floor=14)

    def k_points(self, d):
        x, y, w, h = self.B
        if d.get("image"):
            iw = w * .46; self.picture(d["image"], x + w - iw, y, iw, h, "contain", d.get("alt", "")); w -= iw + .5
        self._rows(d["items"], x, y, w, h)

    def k_takeaways(self, d):
        x, y, w, h = self.B; it = d["items"]; k = self.p.get("takeaways", "rows")
        if k == "columns" and len(it) <= 4:
            n = len(it); g = .3; cw = (w - g * (n - 1)) / n; ch = min(h, 4.6)
            for i, q in enumerate(it):
                q = {"head": q} if isinstance(q, str) else q; xx = x + i * (cw + g); self.panel(xx, y, cw, ch, i=i); bg = self.panel_bg(i); pd = self.pad
                self.text(xx + pd, y + .25, cw - 2 * pd, .95, str(i + 1), 54, self.strong(self.c["accent"], bg), True, True); self.text(xx + pd, y + 1.4, cw - 2 * pd, ch - 1.6, [[(q.get("head", ""), {"bold": True, "color": self.on(bg) if pd else self.c["ink"]})]] + ([q["text"]] if q.get("text") else []), 22, self.strong(self.c["muted"], bg), gap=6, floor=15)
        else:
            self._rows(it, x, y, w, h, numbers=True)

    def k_steps(self, d):
        c, (x, y, w, h), st, k = self.c, self.B, d["steps"], self.p.get("steps", "cards")
        same = lambda ww, hh: min(fit(q["head"] + "\n" + q.get("text", ""), ww, hh, 20, 14, self.body) for q in st)  # one size for all steps
        n = len(st); arrow = self.strong(c["muted"]) if contrast(c["line"], c["bg"]) < 3 else c["line"]
        if self.p.get("title_mode") == "side" and n > 3 and k != "line":
            k = "rows"
        if k == "rows":
            return self._rows(st, x, y, w, h)
        if k == "line":
            cw = w / n; r = .95; cy = y + 1.2
            if self.p.get("title_mode") == "side":
                cy = y + 1.5
            for i in range(n - 1):
                self.line(x + cw * i + cw / 2 + r / 2 + .12, cy, x + cw * (i + 1) + cw / 2 - r / 2 - .12, cy, arrow, 2.25, arrow=True)
            for i, q in enumerate(st):
                cx = x + cw * i + cw / 2; self.badge(q.get("icon", "check"), cx - r / 2, cy - r / 2, r, i)
                self.text(cx - cw / 2 + .12, cy + .8, cw - .24, 2.6, [[(q["head"], {"bold": True, "color": c["ink"]})], q.get("text", "")], same(cw - .24, 2.5), c["muted"], align="c", gap=4, floor=14)
        else:
            g = .55 if k == "flow" else .3; cw = (w - g * (n - 1)) / n; ch = min(h, 4.4); pd = self.pad
            for i, q in enumerate(st):
                xx = x + i * (cw + g); self.panel(xx, y, cw, ch, i=i); bg = self.panel_bg(i)
                if k == "numbers":
                    self.text(xx + pd, y + .2, cw - 2 * pd, 1.0, str(i + 1), 60, self.strong(self.series[i % len(self.series)] if self.p.get("icon_multi") else c["accent"], bg), True, True)
                else:
                    self.badge(q.get("icon", "check"), xx + pd, y + .3, .9, i)
                self.text(xx + pd, y + 1.5, cw - 2 * pd, ch - 1.65, [[(q["head"], {"bold": True, "color": self.on(bg) if pd else c["ink"]})], q.get("text", "")], same(cw - 2 * pd, ch - 1.75), self.strong(c["muted"], bg), gap=5, floor=14)
                if k == "flow" and i < n - 1:
                    self.line(xx + cw + .07, y + ch / 2, xx + cw + g - .07, y + ch / 2, arrow, 2.25, arrow=True)
        if d.get("note"):
            self.text(x, y + h - .4, w, .4, d["note"], 14, c["muted"])

    def _source(self, d, x, y, w):
        if d.get("source") or d.get("caption"):
            self.text(x, y, w, .36, "  ".join(q for q in (d.get("caption"), d.get("source")) if q), 14, self.c["muted"], anchor="b")

    def k_figure(self, d):
        x, y, w, h = self.B; side = d.get("side"); cap = .45 if d.get("source") or d.get("caption") else 0; iw = w * .68 if side else w
        fr = self.c["line"] if self.p.get("figure_frame") else None
        box = self.picture(d["image"], x, y, iw, h - cap, "contain", d.get("alt", ""), fr);
        if side:
            pic = self.s.shapes[-1]; pic.left = Inches(x); bx = x + box[2] + .45; self._rows(side, bx, y, x + w - bx, h - cap)
        self._source(d, x, y + h - .36, w)

    def k_picture(self, d):
        c, m = self.c, self.m; self.picture(d["image"], 0, 0, W, H, "cover", d.get("alt", "")); n = lines_needed(d["title"], 5.2, 28, self.head, True)
        hh = .55 + min(n, 4) * .47 + (.5 if d.get("caption") else 0)
        self.rect(m, H - m - hh, 6, hh, c["bg"]); self.title(self.s, d["title"], (m + .35, H - m - hh + .22, 5.3, min(n, 4) * .47 + .1), 28, anchor="t")
        if d.get("caption"):
            self.text(m + .35, H - m - .62, 5.3, .4, d["caption"], 14, c["muted"])

    def k_chart(self, d):
        c, (x, y, w, h), q = self.c, self.B, d["chart"]
        note = d.get("takeaway"); src = .45 if d.get("source") or d.get("caption") else 0; cw = w * (.66 if self.p.get("title_mode") == "side" else .7) if note else w; unit = q.get("unit", "")
        pad_n = 0 if q.get("type", "column") != "line" else 3 if WIDE.get(self.body, .5) > .53 else 2  # an empty last category makes room for the series names
        cd = CategoryChartData(); cd.categories = list(q["categories"]) + ([" ", "  ", "   "][:pad_n])
        for s in q["series"]:
            cd.add_series(s["name"], list(s["values"]) + [None] * pad_n)
        typ = {"column": XL_CHART_TYPE.COLUMN_CLUSTERED, "bar": XL_CHART_TYPE.BAR_CLUSTERED, "line": XL_CHART_TYPE.LINE_MARKERS, "stacked": XL_CHART_TYPE.COLUMN_STACKED}[q.get("type", "column")]
        if unit:
            self.text(x, y, cw, .35, unit, 14, c["muted"])
        gf = self.s.shapes.add_chart(typ, Inches(x - .1), Inches(y + (.35 if unit else 0)), Inches(cw), Inches(h - src - (.35 if unit else 0)), cd); gf._element.nvGraphicFramePr.cNvPr.set("descr", d.get("alt", d.get("title", "Chart")))
        ch = gf.chart; ch.font.size = Pt(14); ch.font.name = self.body; self._paint(ch.font.color, c["muted"]); ch.has_title = False
        multi = len(q["series"]) > 1; ch.has_legend = multi and typ != XL_CHART_TYPE.LINE_MARKERS
        if ch.has_legend:
            ch.legend.position, ch.legend.include_in_layout = XL_LEGEND_POSITION.TOP, False; ch.legend.font.size = Pt(14)
        va, ca = ch.value_axis, ch.category_axis
        ca.format.line.fill.solid(); self._paint(ca.format.line.color, c["muted"]); ca.major_tick_mark = va.major_tick_mark = XL_TICK_MARK.NONE; ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
        va.format.line.fill.background(); lab = not multi and typ != XL_CHART_TYPE.LINE_MARKERS
        va.has_major_gridlines = not lab; va.visible = not lab
        if va.has_major_gridlines:
            va.major_gridlines.format.line.fill.solid(); self._paint(va.major_gridlines.format.line.color, mix(c["line"], c["bg"], .35)); va.major_gridlines.format.line.width = Pt(.75)
        if q.get("min") is not None:
            va.minimum_scale = q["min"]
        if q.get("max") is not None:
            va.maximum_scale = q["max"]
        if typ == XL_CHART_TYPE.BAR_CLUSTERED:
            ca.reverse_order = True
        hi = q.get("highlight"); grey = c.get("quiet", mix(c["muted"], c["bg"], .55))
        plot = ch.plots[0]
        if typ != XL_CHART_TYPE.LINE_MARKERS:
            plot.gap_width = 45; plot.overlap = 100 if q.get("type") == "stacked" else -5
        for i, s in enumerate(plot.series):
            col = self.series[i % len(self.series)]
            if multi and hi is not None:
                col = c["accent"] if s.name == hi else grey
            if typ == XL_CHART_TYPE.LINE_MARKERS:
                s.smooth = False; s.format.line.width = Pt(3.5 if hi is None or s.name == hi else 2.25); s.format.line.fill.solid(); self._paint(s.format.line.color, col)
                s.marker.style = [XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.SQUARE, XL_MARKER_STYLE.TRIANGLE, XL_MARKER_STYLE.DIAMOND][i % 4]; s.marker.size = 8; s.marker.format.fill.solid(); self._paint(s.marker.format.fill.fore_color, col); s.marker.format.line.fill.background()
                pt = s.points[len(q["categories"]) - 1].data_label; tf = pt.text_frame; tf.text = s.name; r = tf.paragraphs[0].runs[0]; r.font.size, r.font.bold = Pt(14), True; self._paint(r.font.color, self.strong(col)); pt.position = XL_LABEL_POSITION.RIGHT
            else:
                s.format.fill.solid(); self._paint(s.format.fill.fore_color, col); s.invert_if_negative = False
                if not multi:
                    for j, cat in enumerate(q["categories"]):
                        f = s.points[j].format.fill; f.solid(); self._paint(f.fore_color, c["accent"] if hi is None or cat == hi else grey)
        if lab:
            plot.has_data_labels = True; dl = plot.data_labels; dl.font.size, dl.font.bold = Pt(18), True; self._paint(dl.font.color, c["ink"]); dl.number_format, dl.number_format_is_linked = q.get("format", "General"), False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
        if note:
            nx = x + cw + .3; nw = w - cw - .3; note = note if isinstance(note, dict) else {"text": note}; nh = min(3.6, h - src)
            f = c["accent"] if self.p.get("callout") == "accent" else None; self.panel(nx, y + .35, nw, nh, f) if f or self.p.get("panel") != "none" else None
            bg = f or self.panel_bg(0); fg = self.on(bg); pd = .28 if f or self.p.get("panel") != "none" else 0
            if note.get("value"):
                self.text(nx + pd, y + .55, nw - 2 * pd, 1.15, note["value"], 54, fg if f else self.strong(c["accent"], bg), True, True, anchor="m", floor=24, one=True)
                self.text(nx + pd, y + 1.8, nw - 2 * pd, nh - 1.6, note.get("text", ""), 20, fg, floor=14)
            else:
                self.text(nx + pd, y + .55, nw - 2 * pd, nh - .4, note["text"], 22, fg, floor=14)
        self._source(d, x, y + h - .36, w)

    def k_compare(self, d):
        c, (x, y, w, h) = self.c, self.B; g = .4; cw = (w - g) / 2; vh = .95 if d.get("verdict") else 0; ch = min(h - vh, 4.6)
        for i, s in enumerate((d["left"], d["right"])):
            xx = x + i * (cw + g); win = d.get("winner") == ("left", "right")[i]; f = c["accent"] if win and self.p.get("callout") == "accent" else None
            if f or self.p.get("panel") != "none":
                self.panel(xx, y, cw, ch, f, i)
            bg = f or self.panel_bg(i); fg = self.on(bg); pd = .35 if f or self.p.get("panel") != "none" else 0; hx = xx + pd
            if s.get("icon"):
                self.icon(s["icon"], hx, y + .35, .7, fg if f else self.strong(self.series[i % 2] if self.p.get("icon_multi") else c["accent"], bg), 2.5); hx += .95
            self.text(hx, y + .3, xx + cw - hx - pd, .8, s["head"], 26, fg if f or self.p.get("panel") != "none" else c["ink"], True, True, anchor="m", floor=16)
            self.text(xx + pd, y + 1.35, cw - 2 * pd, ch - 1.55, s["items"], 20, fg if f else self.strong(mix(c["ink"], c["muted"], .4), bg), gap=9, floor=14)
        if vh:
            self.text(x, y + ch + .2, w, vh - .2, d["verdict"], 22, self.strong(c["accent"]), True, anchor="m", floor=15)

    def k_stats(self, d):
        c, (x, y, w, h), st = self.c, self.B, d["stats"]; n = len(st); g = .35; side = self.p.get("title_mode") == "side"
        cw = (w - g * (n - 1)) / n; ch = min(3.4, h - .8)
        for i, q in enumerate(st):
            xx = x + i * (cw + g); f = c["accent"] if i == 0 and self.p.get("callout") == "accent" else None
            if f or self.p.get("panel") != "none":
                self.panel(xx, y + .2, cw, ch, f, i)
            bg = f or self.panel_bg(i); pd = .3 if f or self.p.get("panel") != "none" else 0
            self.text(xx + pd, y + .45, cw - 2 * pd, 1.35, q["value"], 60 if side else 72, self.on(bg) if f else self.strong(self.series[i % len(self.series)] if self.p.get("icon_multi") else c["accent"], bg), True, True, anchor="m", floor=26, one=True)
            self.text(xx + pd, y + 1.95, cw - 2 * pd, ch - 1.9, q["label"], 20, self.on(bg) if pd else c["ink"], floor=14)
        if d.get("note"):
            self.text(x, y + ch + .5, w, .8, d["note"], 18, c["muted"], floor=14)

    def k_table(self, d):
        c, (x, y, w, h) = self.c, self.B; rows = [d["header"]] + d["rows"]; nr, nc = len(rows), len(rows[0]); src = .45 if d.get("source") or d.get("caption") else 0; rh = min(.82, (h - src) / nr)
        gf = self.s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(rh * nr)); tb = gf.table
        gf._element.graphic.graphicData.tbl.tblPr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"; tb.first_row, tb.horz_banding = True, False
        fw = 1.7 if nc > 2 else 1.2; u = w / (nc - 1 + fw)
        for j in range(nc):
            tb.columns[j].width = Inches(u * (fw if j == 0 else 1))
        for i, r in enumerate(rows):
            tb.rows[i].height = Inches(rh); hot = i and d.get("highlight") == i - 1
            for j, v in enumerate(r):
                cell = tb.cell(i, j); cell.margin_left = cell.margin_right = Inches(.12); cell.margin_top = cell.margin_bottom = Inches(.03); cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                fl = c["accent"] if hot else None
                if fl:
                    cell.fill.solid(); self._paint(cell.fill.fore_color, fl)
                else:
                    cell.fill.background()
                num = j > 0 and re.match(r"^[\s<>~±+−-]*[\d.,]+", str(v)) or (i == 0 and j > 0)
                self._write(cell.text_frame, [str(v)], (20 if nr < 6 else 18 if nr < 8 else 14) - (4 if self.p.get("title_mode") == "side" or self.p.get("body_w") else 0), self.on(fl) if fl else c["muted"] if i == 0 else c["ink"], bold=bool(i == 0 or hot), align="r" if num else "l")
                pr = cell._tc.get_or_add_tcPr()
                for tag, wd in (("a:lnT", 1.75 if i == 0 else 0), ("a:lnB", 1.25 if i in (0, nr - 1) else .5)):
                    if wd:
                        ln = etree.Element(qn(tag), w=str(int(wd * 12700))); ln.append(self._fill_el(c["ink"] if i in (0, nr - 1) else c["line"])); pr.insert(0 if tag == "a:lnT" else len(pr.findall(qn("a:lnT"))), ln)
        self._source(d, x, y + h - .36, w)

    def k_timeline(self, d):
        c, (x, y, w, h), ev = self.c, self.B, d["events"]; n = len(ev)
        if self.p.get("title_mode") == "side":
            return self._rows([{"head": q["when"] + "  " + q["head"], "text": q.get("text", ""), "icon": q.get("icon", "calendar")} for q in ev], x, y, w, h)
        cw = w / n; y += max(0, (h - 3.4) / 3); cy = y + 1.35; self.line(x, cy, x + w, cy, c["line"], 3)
        for i, q in enumerate(ev):
            xx = x + i * cw; now = q.get("now"); self.oval(xx, cy - .16, .32, .32, c["accent"] if now or not any(z.get("now") for z in ev) else c["bg"], self.strong(c["accent"]), 2.5)
            self.text(xx, y + .3, cw - .2, .7, q["when"], 24, self.strong(c["accent"]), True, True, anchor="b", floor=16)
            self.text(xx, cy + .45, cw - .3, 2.6, [[(q["head"], {"bold": True, "color": c["ink"]})], q.get("text", "")], 20, c["muted"], gap=4, floor=14)

    def k_equation(self, d):
        c, (x, y, w, h) = self.c, self.B; eh = 1.7; self.panel(x, y, w, eh); bg = self.panel_bg()
        self.text(x + .3, y, w - .6, eh, d["equation"], 40, self.on(bg) if self.pad else c["ink"], align="c", anchor="m", italic=True, floor=20, one=True); s = self.s.shapes[-1]
        for r in s.text_frame.paragraphs[0].runs:
            r._r.rPr.find(qn("a:latin")).set("typeface", "Cambria Math")
        n = len(d["terms"]); cols = 1 if self.p.get("title_mode") == "side" else 2; per = math.ceil(n / cols); cw = w / cols; rh = min(.85, (h - eh - .5) / per)
        for i, q in enumerate(d["terms"]):
            xx, yy = x + (i // per) * cw, y + eh + .45 + (i % per) * rh; self.text(xx, yy, 1.1, rh, q["symbol"], 24, self.strong(c["accent"]), True, anchor="m", italic=True, floor=16); self.text(xx + 1.15, yy, cw - 1.45, rh, q["meaning"], 20, anchor="m", floor=14)

    def k_quote(self, d):
        c, m = self.c, self.m; x = 1.9 if self.p.get("title_mode") != "side" else 4.75
        self.text(x - 1.2, 1.35, 1.2, 1.6, "“", 120, self.strong(c["accent"]), True, True, floor=100); self.title(self.s, d["text"], (x, 1.7, W - x - 1.5, 3.1), 36, anchor="m"); self.text(x, 5.0, W - x - 1.5, .5, d.get("source", ""), 18, c["muted"])
        if d.get("comment"):
            self.text(x, 5.75, W - x - 1.5, .9, d["comment"], 20, floor=14)

    def k_closing(self, d):
        c, (x, y, w, h) = self.c, self.B; lw = w * .5
        self._rows(d.get("items", []), x, y, lw - .4, min(h, 3.9)); xx = x + lw; self.text(xx, y, w - lw, 1.5, [[(d.get("contact", ""), {"bold": True, "color": c["ink"]})]] + d.get("links", []), 20, c["muted"], gap=4, floor=14)
        if d.get("refs"):
            self.text(xx, y + 1.75, w - lw, h - 1.8, [[("References", {"bold": True, "color": c["ink"]})]] + d["refs"], 14, c["muted"], gap=5)

    def k_references(self, d):
        x, y, w, h = self.B; self.text(x, y, w, h, d["items"], 16, self.c["ink"], gap=8)


# ---------- SVG icon to path commands
def svg_paths(inner):
    out = []
    for tag, attrs in re.findall(r"<(path|circle|ellipse|rect|line|polyline|polygon)\b([^>]*)>", inner):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', attrs)); f = lambda k, z=0: float(a.get(k, z))
        if tag == "path" and a.get("stroke") != "none":
            out += path_cmds(a["d"])
        elif tag in ("circle", "ellipse"):
            rx, ry = (f("r"),) * 2 if tag == "circle" else (f("rx"), f("ry")); cx, cy, k = f("cx"), f("cy"), .5523
            out.append([("M", [(cx + rx, cy)])] + [("C", [(cx + p[0] * rx, cy + p[1] * ry) for p in q]) for q in (((1, k), (k, 1), (0, 1)), ((-k, 1), (-1, k), (-1, 0)), ((-1, -k), (-k, -1), (0, -1)), ((k, -1), (1, -k), (1, 0)))] + [("Z", [])])
        elif tag == "rect":
            x, y, w, h = f("x"), f("y"), f("width"), f("height"); out.append([("M", [(x, y)]), ("L", [(x + w, y)]), ("L", [(x + w, y + h)]), ("L", [(x, y + h)]), ("Z", [])])
        elif tag == "line":
            out.append([("M", [(f("x1"), f("y1"))]), ("L", [(f("x2"), f("y2"))])])
        elif tag in ("polyline", "polygon"):
            v = [float(q) for q in re.findall(r"-?[\d.]+", a["points"])]; p = list(zip(v[::2], v[1::2])); out.append([("M", [p[0]])] + [("L", [q]) for q in p[1:]] + ([("Z", [])] if tag == "polygon" else []))
    return out


def arc(p0, rx, ry, phi, large, sweep, p1):
    """SVG arc to cubic curves (SVG 1.1, appendix F.6)."""
    if p0 == p1 or not rx or not ry:
        return [("L", [p1])]
    phi = math.radians(phi); cs, sn = math.cos(phi), math.sin(phi); dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x, y = cs * dx + sn * dy, -sn * dx + cs * dy; rx, ry = abs(rx), abs(ry); s = max(1, math.sqrt(x * x / rx**2 + y * y / ry**2)); rx, ry = rx * s, ry * s
    q = max(0, (rx * ry) ** 2 - (rx * y) ** 2 - (ry * x) ** 2) / ((rx * y) ** 2 + (ry * x) ** 2); k = math.sqrt(q) * (-1 if large == sweep else 1)
    cx_, cy_ = k * rx * y / ry, -k * ry * x / rx; cx, cy = cs * cx_ - sn * cy_ + (p0[0] + p1[0]) / 2, sn * cx_ + cs * cy_ + (p0[1] + p1[1]) / 2
    a0 = math.atan2((y - cy_) / ry, (x - cx_) / rx); a1 = math.atan2((-y - cy_) / ry, (-x - cx_) / rx); d = a1 - a0
    d += 2 * math.pi if sweep and d < 0 else -2 * math.pi if not sweep and d > 0 else 0
    n = max(1, math.ceil(abs(d) / (math.pi / 2) - 1e-9)); h = d / n; t = 4 / 3 * math.tan(h / 4); out = []
    pt = lambda u, v: (cx + cs * rx * u - sn * ry * v, cy + sn * rx * u + cs * ry * v)
    for i in range(n):
        a, b = a0 + i * h, a0 + (i + 1) * h
        out.append(("C", [pt(math.cos(a) - t * math.sin(a), math.sin(a) + t * math.cos(a)), pt(math.cos(b) + t * math.sin(b), math.sin(b) - t * math.cos(b)), pt(math.cos(b), math.sin(b))]))
    return out


def path_cmds(d):
    tok = re.findall(r"[A-Za-z]|-?(?:\d*\.\d+|\d+\.?)(?:e-?\d+)?", d); i, cmd, cur, start, prev = 0, "", (0., 0.), (0., 0.), None; out, sub = [], []

    def num():
        nonlocal i
        i += 1; return float(tok[i - 1])

    def flag():
        # arc flags may be glued to the next number, as in "a2 2 0 012 2"
        nonlocal i
        s = tok[i]
        if len(s) > 1 and s[0] in "01":
            tok[i] = s[1:]; return s[0] == "1"
        i += 1; return s == "1"
    while i < len(tok):
        if tok[i].isalpha():
            cmd = tok[i]; i += 1
        rel = cmd.islower(); C = cmd.upper(); o = cur if rel else (0., 0.); P = lambda: (o[0] + num(), o[1] + num())
        if C == "M":
            cur = P(); start = cur
            if sub:
                out.append(sub)
            sub = [("M", [cur])]; cmd = "l" if rel else "L"; prev = None; continue
        if C == "Z":
            sub.append(("Z", [])); cur = start; prev = None
            if i < len(tok) and tok[i].upper() != "M":
                out.append(sub); sub = [("M", [cur])]
            continue
        if C in "LHV":
            cur = P() if C == "L" else (o[0] + num(), cur[1]) if C == "H" else (cur[0], o[1] + num()); sub.append(("L", [cur])); prev = None
        elif C in "CS":
            a = P() if C == "C" else ((2 * cur[0] - prev[0], 2 * cur[1] - prev[1]) if prev else cur); b = P(); e = P(); sub.append(("C", [a, b, e])); prev, cur = b, e
        elif C in "QT":
            q = P() if C == "Q" else ((2 * cur[0] - prev[0], 2 * cur[1] - prev[1]) if prev else cur); e = P(); sub.append(("C", [tuple(cur[k] + 2 / 3 * (q[k] - cur[k]) for k in (0, 1)), tuple(e[k] + 2 / 3 * (q[k] - e[k]) for k in (0, 1)), e])); prev, cur = q, e
        elif C == "A":
            rx, ry, ph = num(), num(), num(); la, sw = flag(), flag(); e = P(); sub += arc(cur, rx, ry, ph, la, sw, e); cur = e; prev = None
    if sub:
        out.append(sub)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("outline"); ap.add_argument("-o", "--out", default="talk.pptx"); ap.add_argument("--theme", default=os.path.join(HERE, "theme.json"))
    a = ap.parse_args()
    try:
        with open(a.theme, encoding="utf-8") as fh:
            theme = json.load(fh)
        with open(a.outline, encoding="utf-8") as fh:
            outline = json.load(fh)
    except (OSError, ValueError) as e:
        sys.exit("Cannot read the input: %s" % e)
    deck = Deck(theme, outline, os.path.dirname(os.path.abspath(a.outline)))
    try:
        deck.build().save(a.out)
    except KeyError as e:
        sys.exit("Slide %d (%s) needs the field %s. See references/layouts.md." % (len(deck.prs.slides), outline["slides"][len(deck.prs.slides) - 1]["kind"], e))
    print("Wrote %s with %d slides in the %s style." % (a.out, len(deck.prs.slides), theme["name"]))
    for w in dict.fromkeys(deck.warn):
        print("CHECK: " + w)


if __name__ == "__main__":
    main()
