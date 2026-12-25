"""Rasterise the SVG demos with Chromium at 1.25x. Usage: shoot.py module prefix [names]"""
import sys, importlib, glob, os
sys.path.insert(0, "/home/claude/src")
from playwright.sync_api import sync_playwright
mod, pre = sys.argv[1:3]; only = sys.argv[3:]
D = importlib.import_module(mod).OUT
F = "/home/claude/fonts/node_modules/@fontsource"
css = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url('file://{F}/{d}/files/{d}-latin-{w}-normal.woff2')}}" for n, d, w in
   [("Caveat", "caveat", 700), ("Share Tech Mono", "share-tech-mono", 400), ("Nunito", "nunito", 800), ("Archivo", "archivo", 800), ("Archivo", "archivo", 500), ("Patrick Hand", "patrick-hand", 400), ("Jost", "jost", 700), ("Jost", "jost", 400), ("VT323", "vt323", 400), ("Shippori Mincho", "shippori-mincho", 700)] if os.path.exists(f"{F}/{d}/files/{d}-latin-{w}-normal.woff2"))
css += f"@font-face{{font-family:'IM Fell English';font-style:italic;src:url('file://{F}/im-fell-english/files/im-fell-english-latin-400-italic.woff2')}}"
out = "/home/claude/results/img"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 960, "height": 640}, device_scale_factor=1.25)
    for k, s in D.items():
        if only and k not in only: continue
        t = f"/home/claude/src/_{k}.html"; open(t, "w").write(f"<meta charset=utf-8><style>{css}body{{margin:0}}svg{{display:block}}</style>{s}")
        h = 640 if 'height="640"' in s[:200] else 360; pg.set_viewport_size({"width": 960, "height": h}); pg.goto("file://"+t); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60); pg.screenshot(path=f"{out}/{pre}-{k}.png"); os.remove(t)
    b.close()
print(len(D), list(D))
