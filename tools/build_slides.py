#!/usr/bin/env python3
"""Builds everything for the Slides view from src/slides: skills/slides-*, skills/grind-slides, downloads/*.zip, img/sl-*.webp, slides.js and prompts/slide-*.md.

Run in the main folder: python3 tools/build_slides.py [--no-images]
Needs python-pptx, Pillow, node, and for the pictures LibreOffice (soffice) and pdftoppm. The demo maps are in src/slides/maps.
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile, zipfile

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0, "src/slides")
from build_deck import contrast
from demo import demo
from styles import STYLES
from PIL import Image
from pptx import Presentation

IMAGES = "--no-images" not in sys.argv
js = "".join(open(f, encoding="utf-8").read() + "\n" for f in "data.js more.js style.js geo.js maps.js icons.js talks.js".split())
LIB = json.loads(subprocess.run(["node", "-"], input=js + ";const n=l=>Object.fromEntries(l.map(e=>[e[0],e[1]]));console.log(JSON.stringify({style:STYLE,name:{...n(LOOKS),...n(PLOTS),...n(MAPLOOKS),...n(ICONSTYLES)},kinds:KINDS,more:MOREKINDS,plans:PLANS,work:SWORK}))", capture_output=True, text=True, check=True).stdout)
KEYS = dict(p=["Feel", "Color", "Frame and grid", "Marks", "Text and legend", "Avoid"], t=["Feel", "Color", "Basemap", "Data layers", "Labels and legend", "Avoid"],
            s=["Feel", "Color", "Shapes", "Lines and arrows", "Text", "Avoid"], i=["Feel", "Color", "Shapes", "Lines", "Size and padding", "Avoid"])
icons = {os.path.basename(f)[:-4]: re.search(r"<svg[^>]*>(.*)</svg>", open(f).read(), re.S)[1] for f in sorted(glob.glob("icons/*/*.svg"))}
SITE = "https://bzbarrett.github.io/grind-graphics/#slides"
TALK = {p[0]: p[1].lower() for p in LIB["plans"]}

COVER = dict(left="Title at the left, lower half, with one icon at the lower right.", block="A block in the accent color holds the title. A picture fills the rest.", center="Title in the middle, speaker below it, nothing else.",
             band="A band in the accent color across the middle holds the title.", picture="A full-page picture with a panel for the title at the lower left.", giant="The page in the accent color with a very large title at the top.",
             column="A column in the accent color at the left, the title large at the right.", frame="Title inside a framed box in the middle.", shapes="Two overlapping circles at the right, the title at the left.",
             cards="Three cards: a large one for the title, one for a picture, one for the event.", blob="A round picture at the right, the title at the left.")
STATE = dict(plain="One sentence on the normal page, at the left.", invert="One sentence on a page in the accent color.", center="One sentence in the middle, with a small icon above it.", side="A color column with an icon at the left, the sentence at the right.")
PANEL = dict(none="No boxes. Space and thin rules separate things.", fill="Flat boxes in the panel color, square corners.", round="Boxes in the panel color with rounded corners.", tint="Rounded boxes, each in a pale tint of its own color.",
             shadow="White cards with a soft shadow.", outline="Boxes with a thin outline and no fill.", dash="Boxes with a dashed outline and no fill.")
STEPS = dict(flow="Boxes in a row with arrows between them, an icon in each.", cards="Cards in a row, an icon in each.", numbers="Boxes in a row with a large number in each.", line="Round icons on one line with short arrows.", rows="A list of rows with a rule between them.")
TAKE = dict(rows="Up to three numbered rows.", columns="Up to three numbered columns.")
FURN = dict(num="Slide number at the lower right, nothing else.", footer="Speaker, short title and number in small gray type at the bottom.", folio="Short title and number in small gray type at the bottom.",
            tracker="Section names in small type at the top, the current one in the accent color. Number at the lower right.", dots="One dot for each section at the lower left, the current one filled.", none="Nothing.")
ICON = dict(plain="Line icons without a background.", circle="White icons on a filled circle.", square="White icons on a filled square.", tile="Line icons on a pale rounded tile.", ring="Line icons inside a thin circle.")
BACK = dict(grid="A fine grid behind everything.", neatline="A double frame with ticks near the slide edge.", blob="Pale round shapes in two corners.", frame="A thin frame near the slide edge.", notes="Ruled lines for handwriting at the right side of content slides.")
MODE = dict(top="Title at the top left", band="Title in a full-width band at the top", side="Title in a narrow column at the left, content at the right", center="Title at the top, centered", bottom="Title at the bottom")


def sizes(prs, n, title=False):
    out = set()
    for s in prs.slides[n - 1].shapes:
        if s.has_text_frame and (s == prs.slides[n - 1].shapes.title or s.is_placeholder) == title:
            out |= {r.font.size.pt for p in s.text_frame.paragraphs for r in p.runs if r.font.size and r.text.strip()}
    return sorted(out)


def look(i):
    return "**%s** (`%s`)\n" % (LIB["name"][i], i) + "\n".join("- %s: %s" % kv for kv in zip(KEYS[i[0]], LIB["style"][i]))


def simple(s):
    return "\n".join("%s: %s" % kv for kv in s["words"].items())


def rgb(h):
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def other(s):
    c, f, L = s["colors"], s["fonts"], s["layout"]; band = L.get("title_mode") == "band"; tcol = c.get("title", "FFFFFF") if band else c["ink"]
    serif = f["body"] in ("Cambria", "Georgia", "Times New Roman", "Bookman Old Style"); strong = c.get("accent_text") or (c["accent"] if contrast(c["accent"], c["bg"]) >= 4.5 else c["ink"])
    hs = f["head"] in ("Cambria", "Georgia", "Times New Roman", "Bookman Old Style"); b_ = chr(92)
    fontset = b_ + "usepackage{mathptmx}\n" + (b_ + "usefonttheme{serif}" if serif else b_ + "usepackage{helvet}") if hs or serif else b_ + "usepackage{helvet}"
    css = lambda n: "'%s', %s" % (n, "monospace" if n == "Courier New" else "serif" if n in ("Cambria", "Georgia", "Times New Roman", "Bookman Old Style") else "cursive" if n == "Comic Sans MS" else "sans-serif")
    w = "bold" if L.get("title_bold", True) else "normal"; up = "uppercase" if L.get("title_caps") else "none"
    return f"""# {s['name']} in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\\documentclass[aspectratio=169,11pt]{{beamer}}
\\usepackage[T1]{{fontenc}}
{fontset}
\\definecolor{{page}}{{HTML}}{{{c['bg']}}}
\\definecolor{{ink}}{{HTML}}{{{c['ink']}}}
\\definecolor{{quiet}}{{HTML}}{{{c['muted']}}}
\\definecolor{{panel}}{{HTML}}{{{c['panel']}}}
\\definecolor{{accent}}{{HTML}}{{{c['accent']}}}
\\definecolor{{strong}}{{HTML}}{{{strong}}}
\\definecolor{{titlecolor}}{{HTML}}{{{tcol}}}
\\definecolor{{onaccent}}{{HTML}}{{{'FFFFFF' if contrast('FFFFFF', c['accent']) >= contrast('111111', c['accent']) else '111111'}}}
\\setbeamercolor{{background canvas}}{{bg=page}}
\\setbeamercolor{{normal text}}{{fg=ink}}
\\setbeamercolor{{frametitle}}{{fg=titlecolor{',bg=' + 'band' if band else ''}}}
\\setbeamercolor{{title}}{{fg=ink}}
\\setbeamercolor{{structure}}{{fg=strong}}
\\setbeamercolor{{alerted text}}{{fg=strong}}
\\setbeamercolor{{block title}}{{fg=onaccent,bg=accent}}
\\setbeamercolor{{block body}}{{fg=ink,bg=panel}}
\\setbeamerfont{{frametitle}}{{size=\\Large,{'family=' + chr(92) + 'rmfamily,' if hs else ''}series=\\{'bfseries' if w == 'bold' else 'mdseries'}}}
\\setbeamertemplate{{navigation symbols}}{{}}
\\setbeamertemplate{{footline}}{{\\hfill\\color{{quiet}}\\small\\insertframenumber\\hspace{{1em}}\\vspace{{.7em}}}}
\\setbeamersize{{text margin left={L.get('margin', .7) * .945:.2f}cm,text margin right={L.get('margin', .7) * .945:.2f}cm}}
\\title{{Your title}}
\\author{{Speaker}}
\\institute{{Affiliation}}
\\date{{Event, date}}
\\begin{{document}}
\\begin{{frame}}[plain]\\titlepage\\end{{frame}}
\\begin{{frame}}{{The title states the message in one sentence}}
  \\begin{{columns}}
    \\column{{.62\\textwidth}} % \\includegraphics[width=\\linewidth]{{figure}}
    \\column{{.34\\textwidth}}\\begin{{block}}{{What to see}}One short sentence.\\end{{block}}
  \\end{{columns}}
  \\note{{What you say.}}
\\end{{frame}}
\\end{{document}}
```
""".replace("\\definecolor{titlecolor}", ("\\definecolor{band}{HTML}{%s}\n" % c["band"] if band else "") + "\\definecolor{titlecolor}", 1) + f"""
## Quarto revealjs

Save as `style.scss` and set `format: revealjs: theme: [default, style.scss]`.

```scss
/*-- scss:defaults --*/
$body-bg: #{c['bg']};
$body-color: #{c['ink']};
$link-color: #{strong};
$font-family-sans-serif: {css(f['body'])};
$presentation-heading-font: {css(f['head'])};
$presentation-heading-color: #{c['ink']};
$presentation-heading-font-weight: {w};
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides {{ text-align: {'center' if L.get('title_mode') == 'center' else 'left'}; }}
.reveal h2 {{ text-transform: {up}; }}
.reveal strong {{ color: #{strong}; }}
.reveal .panel {{ background: #{c['panel']}; padding: .6em .8em; }}
.reveal .source {{ color: #{c['muted']}; font-size: .6em; }}
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section {{ background: #{c['bg']}; color: #{c['ink']}; font-family: {css(f['body'])}; font-size: 28px; padding: 60px {round(L.get('margin', .7) * 96)}px; }}
  h1, h2 {{ font-family: {css(f['head'])}; font-weight: {w}; text-transform: {up}; color: #{c['ink']}; }}
  h2 {{ font-size: {round(L.get('title_size', 32) * 1.33)}px; }}
  strong {{ color: #{strong}; }}
  section::after {{ color: #{c['muted']}; }}
  blockquote {{ background: #{c['panel']}; border: 0; padding: .6em .8em; color: #{c['ink']}; }}
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
"""


def body(s, prs):
    c, f, L = s["colors"], s["fonts"], s["layout"]; P = s["pair"]; m = L.get("margin", .7); mode = L.get("title_mode", "top")
    role = [("Page", "bg", "Background of content slides"), ("Text", "ink", "Titles and text"), ("Quiet text", "muted", "Sources, captions, axis labels"), ("Panel", "panel", "Boxes behind text"),
            ("Line", "line", "Rules, axes, outlines"), ("Accent", "accent", "The one point on each slide"), ("Second accent", "accent2", "Only for a second group")]
    if c.get("band"):
        role.insert(1, ("Title band", "band", "Band behind the title, with %s text" % ("#" + c["title"])))
    pal = "\n".join("| %s | `#%s` | %s | %s |" % (n, c[k], u, "%.1f to 1" % contrast(c[k], c["bg"]) if k in ("ink", "muted", "accent", "accent2") else "") for n, k, u in role)
    big, st, it, src = max(sizes(prs, 10)), sizes(prs, 2, True), sizes(prs, 3), 14; stmt = max(st) if st else L.get("statement_size", 48)
    weak = contrast(c["accent"], c["bg"]) < 4.5
    return f"""## The style

{simple(s).replace(chr(10), chr(10) + chr(10)).replace('Feel:', '**Feel:**').replace('Color:', '**Color:**').replace('Type:', '**Type:**').replace('Layout:', '**Layout:**').replace('Figures:', '**Figures:**').replace('Avoid:', '**Avoid:**')}

**Watch:** {s['watch']}

### Colors

| Role | Hex | Use | Contrast with the page |
|---|---|---|---|
{pal}

Series colors for charts, in this order: {', '.join('`#%s`' % x for x in c['series'])}. Highlight one series with the accent and set the others to gray{' `#%s`' % c['quiet'] if c.get('quiet') else ''} whenever the title is about one group.
{'The accent is too light for text on the page. Use it for fills and marks, and print text in the text color.' if weak else 'The accent is dark enough for large and small text.' if c['bg'] > '888888' else 'The accent is light enough for text on this dark page.'}

### Type on a 13.33 by 7.5 inch slide

| Element | Font | Size |
|---|---|---|
| Slide title | {f['head']}, {'bold' if L.get('title_bold', True) else 'regular'}{', capitals' if L.get('title_caps') else ''} | {L.get('title_size', 32)} pt, at most two lines |
| Cover title | {f['head']} | {L.get('cover_size', 48)} pt, smaller if it needs three lines |
| One-sentence slide | {f['head']} | {stmt:g} pt |
| Item name and text | {f['body']} | {max(it):g} and {min(it):g} pt |
| Large number | {f['head']} | up to {big:g} pt |
| Source and axis labels | {f['body']} | {src} pt, never smaller |
| Slide number | {f['body']} | 12 pt |

### Layout

- Margins: {m:g} inch at the sides. {MODE[mode]}, starting {L.get('title_y', .5):g} inch from the top, in the same place on every slide.
- Boxes: {PANEL[L.get('panel', 'fill')]}
- Icons: {ICON[L.get('icon_style', 'plain')]}{' Each item may have its own color from the series.' if L.get('icon_multi') else ' One color for all.'}
- At the edge: {FURN[L.get('furniture', 'num')]}{' ' + BACK[L['backdrop']] if L.get('backdrop') else ''}

### Slide by slide

- **Cover:** {COVER[L.get('cover', 'left')]}
- **Question or key sentence:** {STATE[L.get('statement', 'plain')]}
- **Steps:** {STEPS[L.get('steps', 'flow')]}
- **Chart:** Native chart at the left, about two thirds of the width, with one takeaway at the right{' in a box filled with the accent' if L.get('callout') == 'accent' else ''}. Source line below.
- **Figure or map:** At the left, up to three short facts at the right.
- **Takeaways:** {TAKE[L.get('takeaways', 'rows')]}

`theme.json` holds all of these values. `assets/demo.pptx` shows them on 16 slides with invented content. Take its look, never its content.

## Figures that match

Charts from the builder already follow the style. For anything else, draw the figure in code with these looks, transparent or in the page color, and place it with the `figure` slide.

### Plots
{look(P['plot'])}

### Maps
{look(P['map'])}

### Diagrams
{look(P['diagram'])}

### Icons
{look(P['icons'])}

171 matching icons are in `assets/icons.json`. More figure types are at https://bzbarrett.github.io/grind-graphics/."""


def write(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(t)


def common(d, question):
    for f in ("layouts", "talk-plans", "checks"):
        write(d + "/references/%s.md" % f, open("src/slides/refs/%s.md" % f).read())
    write(d + "/references/questions.md", open("src/slides/refs/questions.md").read().replace("**{STYLE_QUESTION}**", question))
    os.makedirs(d + "/scripts", exist_ok=True)
    for f in ("build_deck.py", "check_deck.py"):
        shutil.copy("src/slides/" + f, d + "/scripts/" + f)
    write(d + "/assets/icons.json", json.dumps(icons, separators=(",", ":"))); shutil.copy("icons/TABLER-LICENSE.txt", d + "/assets/TABLER-LICENSE.txt"); shutil.copy("LICENSE", d + "/LICENSE.txt")


def pack(d, out):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for a, ds, fs in sorted(os.walk(d)):
            ds[:] = sorted(x for x in ds if x != "__pycache__")
            for f in sorted(fs):
                p = os.path.join(a, f); i = zipfile.ZipInfo(os.path.relpath(p, "skills"), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = (0o755 if f.endswith(".py") else 0o644) << 16; z.writestr(i, open(p, "rb").read())


T = open("src/slides/skill.tmpl.md").read(); os.makedirs("downloads", exist_ok=True); decks = []
for d in glob.glob("skills/slides-*"):
    shutil.rmtree(d)
for s in STYLES:
    d = "skills/slides-" + s["id"]; os.makedirs(d + "/assets")
    common(d, "**Does this style fit?** It is %s: %s Show `assets/demo.pptx` or %s if they want to see it. If it does not fit, the 23 other styles are on that page." % (s["name"], s["words"]["Feel"][0].lower() + s["words"]["Feel"][1:], SITE))
    for k in ("map", "cover"):
        shutil.copy("src/slides/maps/%s-%s.jpg" % (s["pair"]["map"], k), d + "/assets/demo-%s.jpg" % k)
    write(d + "/theme.json", json.dumps(dict(name=s["name"], colors=s["colors"], fonts=s["fonts"], layout=s["layout"]), indent=1)); write(d + "/assets/demo.json", json.dumps(demo(s), ensure_ascii=False, indent=1))
    q = subprocess.run([sys.executable, d + "/scripts/build_deck.py", d + "/assets/demo.json", "-o", d + "/assets/demo.pptx"], capture_output=True, text=True); shutil.rmtree(d + "/scripts/__pycache__", ignore_errors=True)
    if q.returncode or "CHECK" in q.stdout:
        print(s["id"], q.stdout, q.stderr)
    write(d + "/references/other-tools.md", other(s)); decks.append(d + "/assets/demo.pptx")
    talks = [TALK[t] for t in s["talks"]]
    desc = "Makes academic talk slides in the %s style (%s) as an editable PowerPoint deck. Asks a few questions, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants slides, a deck, a PPT or a presentation in this look, wants to turn a paper, thesis or data into a talk, or wants an existing deck restyled this way. Good for: %s." % (s["name"], s["words"]["Feel"].rstrip(".").lower().replace(". ", ", "), ", ".join(talks))
    t = T
    for k, v in dict(NAME="slides-" + s["id"], DESC=json.dumps(desc), TITLE=s["name"] + " slides", INTRO="Turn research material into a talk in one consistent style. %s Best for: %s." % (s["use"], ", ".join(talks)), THEMEARG="", BODY=body(s, Presentation(decks[-1]))).items():
        t = t.replace("{" + k + "}", v)
    write(d + "/SKILL.md", t); pack(d, "downloads/slides-%s.zip" % s["id"])

# one skill with all styles
d = "skills/grind-slides"; shutil.rmtree(d, ignore_errors=True)
common(d, "**Which style?** Offer two or three from `references/styles.md` that suit the talk and the audience, one line each, and say which you would take. They can see all of them at %s." % SITE)
shutil.copy("skills/slides-evidence/assets/demo.json", d + "/assets/demo.json")
for k in ("map", "cover"):
    shutil.copy("skills/slides-evidence/assets/demo-%s.jpg" % k, d + "/assets/demo-%s.jpg" % k)
st = "# The 24 styles\n\nPick by talk and audience, then use `themes/<id>.json`.\n\n| Style | id | Best for |\n|---|---|---|\n" + "\n".join("| %s | `%s` | %s |" % (s["name"], s["id"], ", ".join(TALK[t] for t in s["talks"])) for s in STYLES) + "\n"
for s in STYLES:
    write(d + "/themes/%s.json" % s["id"], json.dumps(dict(name=s["name"], colors=s["colors"], fonts=s["fonts"], layout=s["layout"]), indent=1))
    st += "\n## %s `%s`\n\n%s\n\n%s\n- Watch: %s\n- Matching figure looks: %s\n" % (s["name"], s["id"], s["use"], "\n".join("- %s: %s" % kv for kv in s["words"].items()), s["watch"], ", ".join("%s `%s`" % (LIB["name"][i], i) for i in s["pair"].values()))
write(d + "/references/styles.md", st)
lk = "# Looks for figures inside slides\n\n" + "\n\n".join(look(i) for i in sorted({i for s in STYLES for i in s["pair"].values()})) + "\n"; write(d + "/references/figure-looks.md", lk)
ot = "# Other slide tools\n\nTake the hex codes and fonts from `themes/<id>.json` and put them in these places. Assertion and evidence is shown as the example.\n\n" + other(STYLES[0]).split("\n\n", 2)[2]; write(d + "/references/other-tools.md", ot)
desc = "Makes academic talk slides as an editable PowerPoint deck in one of 24 styles, such as assertion and evidence, LaTeX talk, Swiss grid, dark stage, thesis defense, map atlas, clinical, grant briefing and lightning talk. Asks about message, audience, time and style, writes message titles, builds charts, figures and notes, then checks the result. Use whenever someone wants research slides, a deck, a PPT, a conference talk, a defense, a lecture or a lab meeting presentation, wants a paper turned into a talk, or wants a deck restyled or critiqued."
t = T
for k, v in dict(NAME="grind-slides", DESC=json.dumps(desc), TITLE="Grind Slides", INTRO="Turn research material into a talk in one of 24 styles. Each style is a theme file, so the same outline can be shown in several looks.", THEMEARG=" --theme themes/evidence.json",
                 BODY="""## Choosing the style

Read the table at the top of `references/styles.md`. Match the talk first, then the room (dark styles need a dark room), then the taste of the field. When unsure take `evidence`. Offer two or three, not all 24.

To let people compare, build the first three slides of their own outline in two themes and show both. That says more than any description.

Keep one theme for the whole deck. To adapt it to a university, change `accent` and the fonts in a copy of the theme file and keep text contrast at 4.5 to 1 or more.

## Figures that match

Charts from the builder follow the theme. For error bars, small multiples, maps, networks and diagrams, draw the figure in code with the looks named for the style. Their specifications are in `references/figure-looks.md`. 171 icons are in `assets/icons.json`.""").items():
    t = t.replace("{" + k + "}", v)
write(d + "/SKILL.md", t); pack(d, "downloads/grind-slides.zip")

# website data and prompt files
web = [dict(id=s["id"], n=s["name"], u=s["use"], w=s["words"], t=s["watch"], k=s["talks"], c=[s["colors"][k] for k in ("bg", "ink", "panel", "accent", "accent2")], f=[s["fonts"]["head"], s["fonts"]["body"]], p=list(s["pair"].values())) for s in STYLES]
write("./slides.js", "// The 24 slide styles. Written by tools/build_slides.py from src/slides/styles.py, so change them there.\nconst SLIDES=" + json.dumps(web, ensure_ascii=False, separators=(",", ":")).replace("},{\"id\"", "},\n{\"id\"") + ";\n")
write("prompts/slide-styles.md", "# Slide styles\n\nAdd a style to any slide prompt. It describes the look only, so it works with your own content.\n\n" + "\n".join("## %s\n\n<img src=\"../img/sl-%s-1.webp\" width=\"320\" alt=\"%s cover\"> <img src=\"../img/sl-%s-6.webp\" width=\"320\" alt=\"%s chart slide\">\n\n%s\n\n```text\nSTYLE: %s\n%s\n```\n\nWatch: %s\n\n[Skill](../skills/slides-%s/SKILL.md) | [ZIP](../downloads/slides-%s.zip) | [Demo deck](../skills/slides-%s/assets/demo.pptx)\n" % (s["name"], s["id"], s["name"], s["id"], s["name"], s["use"], s["name"], simple(s), s["watch"], s["id"], s["id"], s["id"]) for s in STYLES))
write("prompts/slide-types.md", "# Slide types\n\n" + "\n".join("## %s\n\n%s\n\n```text\n%s\n```\n" % (k[1], k[3], k[4]) for k in LIB["kinds"]) + "\n" + "\n".join("## %s\n\n```text\n%s\n```\n" % tuple(k) for k in LIB["more"]))
write("prompts/slide-workflow.md", "# Working prompts for talks\n\n" + "\n".join("## %s\n\n```text\n%s\n```\n" % tuple(k) for k in LIB["work"]))

if IMAGES:
    with tempfile.TemporaryDirectory() as tmp:
        fs = [shutil.copy(p, tmp + "/%s.pptx" % p.split("/")[1][7:]) for p in decks]
        soffice = os.environ.get("SOFFICE", "soffice").split()
        subprocess.run([*soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, *fs], check=True, capture_output=True)
        for f in glob.glob("img/sl-*.webp"):
            os.remove(f)
        for s in STYLES:
            subprocess.run(["pdftoppm", "-png", "-r", "96", tmp + "/%s.pdf" % s["id"], tmp + "/" + s["id"]], check=True)
            for n, f in enumerate(sorted(glob.glob(tmp + "/" + s["id"] + "-*.png")), 1):
                Image.open(f).convert("RGB").resize((960, 540), Image.LANCZOS).save("img/sl-%s-%d.webp" % (s["id"], n), quality=84, method=6)
print(len(STYLES), "styles,", len(glob.glob("img/sl-*.webp")), "pictures,", len(icons), "icons, ZIPs", sum(os.path.getsize(f) for f in glob.glob("downloads/*slides*.zip")) // 1024, "KB")
