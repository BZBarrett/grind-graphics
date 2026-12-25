#!/usr/bin/env python3
"""Search the figure library and assemble prompts. Standard library only.

  library.py search WORDS...            ranked matches across all groups
  library.py list GROUP                 maps, charts, diagrams, looks, icon-styles
  library.py show ID...                 full entries
  library.py icons WORDS...             icon files whose name or category matches
  library.py prompt TYPE [LOOK] [--icons ID] [--message M] [--labels "A, B"] [--size S]
"""
import argparse, difflib, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "assets", "catalog.json"), encoding="utf-8") as fh:
    CAT = json.load(fh)
BY = {e["id"]: e for e in CAT["entries"]}
DEMO = "https://bzbarrett.github.io/grind-graphics/img/%s.webp"
GROUPS = {"maps": ["maps"], "charts": ["charts"], "diagrams": ["diagrams"], "looks": ["looks-illustration", "looks-plots", "looks-maps"], "icon-styles": ["icon-styles"]}
# plain words people use -> words the entries use
SYN = {"compare": "comparison group", "trend": "time line", "change": "change over time", "relationship": "scatter correlation", "correlation": "scatter correlation matrix",
       "flow": "flow trips origin", "movement": "flow trips migration", "mobility": "trips flow trajectory", "network": "network link street", "graph": "network chart",
       "heat": "heat temperature", "hot": "heat temperature", "cause": "causal chain", "causal": "causal dag", "framework": "concept framework nested", "pipeline": "workflow steps",
       "process": "workflow cycle steps", "method": "workflow", "uncertainty": "uncertainty interval error", "location": "locator study area site", "where": "locator site",
       "trip": "flow origin destination desire", "accuracy": "matrix predicted calibration", "review": "participant prisma", "level": "nested", "rate": "rate choropleth", "county": "choropleth area", "census": "choropleth area", "tract": "choropleth area", "distribution": "distribution raincloud ridgeline",
       "model": "model architecture importance", "importance": "shap importance", "cluster": "cluster types", "timeline": "time", "bw": "grayscale", "simple": "minimal", "clean": "minimal flat"}


def text(e):
    return " ".join([e["name"], e["use"], e["group"], e.get("find", ""), e.get("arrange", ""), " ".join(e.get("style", {}).values()), e["example"]]).lower()


STOP = set("the and for with between how from that this what where when which into over per are was our their show showing figure plot chart draw make want need two three".split())


def words_of(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def stem(w):
    return w[:-1] if w.endswith("s") and not w.endswith("ss") and len(w) > 4 else w


def hits(t, ws):
    # whole word or word start, so that "heat" does not match "wheat"
    return any(w == t or (len(t) > 3 and w.startswith(t)) for w in ws)


def search(query):
    raw = words_of(" ".join(query))
    terms = [stem(w) for w in raw if len(w) > 2 and w not in STOP] or [stem(w) for w in raw]
    fields = [(words_of(e["name"]), words_of(e["use"]), words_of(text(e)), e) for e in CAT["entries"]]
    n = len(fields)
    rare = lambda t: math.log(1 + n / (1 + sum(hits(t, b) for _, _, b, _ in fields)))
    out = []
    want_look = any(w in ("look", "style", "styled", "aesthetic") for w in raw)
    for name, use, body, e in fields:
        s = 0.0
        for t in terms:
            s += rare(t) * (4 * hits(t, name) + 2.5 * hits(t, use) + hits(t, body))
            s += sum(rare(x) * (1.6 * hits(x, name) + .8 * hits(x, use)) for x in SYN.get(t, "").split())
        if s:
            out.append((s * (1 if want_look or "find" in e else .6), e))
    out.sort(key=lambda q: (-q[0], q[1]["name"]))
    return [e for _, e in out]


def line(e):
    return "%-16s %-34s %s" % (e["id"], e["name"], e["use"])


def show(e):
    r = ["%s  (%s, %s)" % (e["name"], e["id"], e["group"]), "Use: " + e["use"]]
    r += ["%s: %s" % kv for kv in e.get("style", {}).items()]
    if "find" in e:
        r += ["Find: " + e["find"], "Arrange: " + e["arrange"]]
    return "\n".join(r + ["Watch: " + e["watch"], "Example of a finished prompt (demo content, do not reuse): " + e["example"], "Demo: " + DEMO % e["id"]])


def get(i, group=None):
    if i not in BY:
        near = [BY[k] for k in difflib.get_close_matches(i, BY, 5, .5)]
        sys.exit("Unknown id %r. Close matches: %s" % (i, ", ".join(e["id"] for e in near) or "none"))
    e = BY[i]
    if group and not e["group"].startswith(group):
        sys.exit("%s is in %s, but this place needs one from %s" % (i, e["group"], group))
    return e


def prompt(a):
    t = get(a.type)
    if "find" not in t:
        sys.exit("%s is a look. Give a figure type first, then the look." % a.type)
    is_map, is_data = t["group"] == "maps", t["data"]
    look = get(a.look or ("t-light" if is_map else "p-journal" if is_data else "s-flat"), "looks")
    p = ["Make this figure from the %s I attached: %s." % ("data" if is_data else "material", t["name"].lower() if not re.match(r"[A-Z]{2}|\d", t["name"]) else t["name"])]
    if a.message:
        p[0] += " It should show that %s." % a.message.rstrip(".")
    p += ["", "Find: " + t["find"], "Arrange: " + t["arrange"], "", "STYLE: %s. Use it for appearance only." % look["name"]] + ["%s: %s" % kv for kv in look["style"].items()]
    if a.icons:
        i = get(a.icons, "icon-styles")
        p += ["", "ICONS: %s. One icon per main concept, all from one set, concrete objects." % i["name"]] + ["%s: %s" % kv for kv in i["style"].items()]
    p.append("")
    if a.labels:
        p.append(("Columns or labels to use: " if is_data else "Labels, spelled exactly: ") + ", ".join('"%s"' % x.strip() for x in a.labels.split(",") if x.strip()) + ".")
    p.append("Do not invent, smooth, clip or drop values. State n and what every interval shows. If a column is missing, stop and ask." if is_data and not is_map else
             "Do not invent, smooth, clip or drop values. Take all boundaries, streets and coordinates from my files or a named public source, never from memory. State the projection, the data date and the source. Add a scale bar." if is_data else
             "Do not add parts, links or numbers that my material does not state. List anything that is unclear before you draw.")
    p.append("Final size: %s. All text must stay readable at that size." % a.size)
    print("\n".join(p))
    print("\nWatch: " + t["watch"] + " " + look["watch"], file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("search"); q.add_argument("words", nargs="+"); q.add_argument("-n", type=int, default=10)
    q = sub.add_parser("list"); q.add_argument("group", choices=sorted(GROUPS))
    q = sub.add_parser("show"); q.add_argument("ids", nargs="+")
    q = sub.add_parser("icons"); q.add_argument("words", nargs="*")
    q = sub.add_parser("prompt"); q.add_argument("type"); q.add_argument("look", nargs="?"); q.add_argument("--icons"); q.add_argument("--message"); q.add_argument("--labels"); q.add_argument("--size", default="183 mm wide")
    a = ap.parse_args()
    if a.cmd == "search":
        r = search(a.words)[: a.n]
        print("\n".join(line(e) for e in r) or "No match. Try a broader word, or: library.py list maps")
    elif a.cmd == "list":
        for g in GROUPS[a.group]:
            for f in dict.fromkeys(e["family"] for e in CAT["entries"] if e["group"] == g):
                print("\n## " + f); print("\n".join(line(e) for e in CAT["entries"] if e["group"] == g and e["family"] == f))
    elif a.cmd == "show":
        print("\n\n".join(show(get(i)) for i in a.ids))
    elif a.cmd == "icons":
        w = [stem(x.lower()) for x in a.words]
        hit = [i for i in CAT["icons"] if not w or any(hits(x, words_of(i["name"])) or x in [stem(c) for c in words_of(i["category"])] for x in w)]
        print("\n".join("%-24s %s" % (i["name"], i["file"]) for i in hit) or "No icon matches. Draw one: 24 by 24 grid, stroke 1.7, round ends, no fill.")
    else:
        prompt(a)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:  # output was piped to head
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
