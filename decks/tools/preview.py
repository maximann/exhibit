#!/usr/bin/env python3
"""Build a local contact-sheet preview of a deck: python3 preview.py <deck-dir> [slide-id ...]"""
import json, sys, pathlib, re
deck = pathlib.Path(sys.argv[1]).resolve()
proj = deck / "project"
idx = json.loads((proj / "deck.json").read_text())
ids = sys.argv[2:] or idx["order"]
css = (proj / "deck.css").read_text()
assets = deck.parent / "assets"
blobmap = json.loads((deck / "blobs.json").read_text()) if (deck / "blobs.json").exists() else {}
links = "".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in idx["faces"].values() if "href" in f)
out = []
for i in ids:
    h = (proj / "slides" / f"{i}.html").read_text()
    h = re.sub(r"<aside>.*?</aside>", "", h, flags=re.S)
    for blob, local in blobmap.items():
        h = h.replace(f"/_blob/{blob}", str(assets / local))
    h = h.replace("<section ", '<section style="position:relative;width:1920px;height:1080px;overflow:hidden;" ', 1) if 'style="' not in h.split(">")[0] else h
    out.append(f'<div class="frame"><div class="scale">{h}</div><p class="lbl">{i}</p></div>')
S = 0.38
page = f"""<!doctype html><html><head>{links}<style>{css}
body{{margin:0;background:#888;}} .sheet{{display:flex;flex-wrap:wrap;gap:12px;padding:12px;}}
.frame{{width:{1920*S}px;height:{1080*S+28}px;overflow:hidden;}}
.scale{{transform:scale({S});transform-origin:0 0;width:1920px;height:1080px;}}
.scale>section{{position:relative;width:1920px;height:1080px;overflow:hidden;}}
.lbl{{font:14px monospace;color:#fff;margin:4px 0 0;}}
section *{{animation:none!important;}}
</style></head><body><div class="sheet">{''.join(out)}</div></body></html>"""
dst = deck / "preview.html"
dst.write_text(page)
print(dst)
