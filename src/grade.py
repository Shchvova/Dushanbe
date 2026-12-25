"""Grade photographs so pictures by many authors share the site's palette.

Usage: python3 src/grade.py <folder of originals>
photos.json says which file each picture comes from, how to crop it and which filter it gets:
  silk     keeps natural colour, with plum shadows and warm highlights
  duotone  full plum to rose print, for archive pictures
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).parent.parent; OUT = ROOT / "docs/assets/img"
STOPS = {"silk": [(0, (44, 6, 34)), (.38, (150, 44, 66)), (.72, (242, 176, 120)), (1, (255, 246, 238))],
         "duotone": [(0, (44, 6, 34)), (.45, (179, 18, 63)), (.8, (248, 176, 168)), (1, (255, 244, 242))]}

def tone(im, kind):
    lut = []
    pos = [p for p, _ in STOPS[kind]]
    for ch in range(3):
        lut += np.interp(np.arange(256) / 255, pos, [c[ch] for _, c in STOPS[kind]]).astype(int).tolist()
    grey = ImageOps.autocontrast(im.convert("L"), cutoff=.5)
    return Image.merge("RGB", [grey] * 3).point(lut)

def grade(im, p):
    im = ImageOps.autocontrast(im, cutoff=.3, preserve_tone=True)
    if p["filter"] == "duotone": return tone(im, "duotone")
    im = ImageEnhance.Brightness(im).enhance(p.get("light", 1))
    return Image.blend(ImageEnhance.Color(im).enhance(1.08), tone(im, "silk"), p.get("mix", .34))

if __name__ == "__main__":
    src = Path(sys.argv[1]); photos = json.loads((ROOT / "src/photos.json").read_text())
    for key, p in photos.items():
        im = Image.open(src / p["file"]).convert("RGB")
        l, t, r, b = p.get("crop", (0, 0, 1, 1)); w, h = im.size
        im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
        im.thumbnail((1600, 1600), Image.LANCZOS)
        p["w"], p["h"] = im.size
        im = grade(im, p)
        im.save(OUT / f"{key}-1600.webp", quality=78, method=5)
        im.thumbnail((800, 800), Image.LANCZOS); im.save(OUT / f"{key}-800.webp", quality=76, method=5)
    (ROOT / "src/photos.json").write_text(json.dumps(photos, ensure_ascii=False, indent=1))
