#!/usr/bin/env python3
"""Add photos to the taritattoo7 gallery (index.html).

Usage:
  python3 add_photos.py ../index.html Tattoos "rose, calf" kuva1.jpg
  python3 add_photos.py ../index.html Drawings "eagle" kuva2.jpg

Each photo is rotated upright, shrunk to max 1100 px, saved as JPEG (quality 76)
and embedded into the SEED list at the end of the gallery.
Requires Pillow:  pip install pillow
(HEIC photos: convert them to JPG first, or install pillow-heif.)
"""
import base64, io, json, re, sys
from PIL import Image, ImageOps

def main():
    if len(sys.argv) < 5:
        print(__doc__); sys.exit(1)
    html, category, title, *photos = sys.argv[1:]
    if category not in ("Tattoos", "Drawings", "Paintings", "Other"):
        sys.exit("category must be Tattoos, Drawings, Paintings or Other")
    s = open(html, encoding="utf-8").read()
    m = re.search(r"const SEED=(\[.*?\]);\n", s)
    seed = json.loads(m.group(1))
    used = {x["id"] for x in seed}
    n = len(seed)
    for i, path in enumerate(photos):
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        im.thumbnail((1100, 1100), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=76, optimize=True, progressive=True)
        while f"s{n + 1}" in used:
            n += 1
        sid = f"s{n + 1}"; used.add(sid); n += 1
        t = title if len(photos) == 1 else f"{title} {i + 1}"
        seed.append({"id": sid, "src": "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(),
                     "title": t, "category": category})
        print(f"added {path} as {sid} ({len(buf.getvalue()) // 1024} KB)")
    s = s[:m.start(1)] + json.dumps(seed) + s[m.end(1):]
    open(html, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    main()
