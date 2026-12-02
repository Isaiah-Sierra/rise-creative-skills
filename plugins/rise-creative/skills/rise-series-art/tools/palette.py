"""Measure a series graphic: dominant palette, brightness, saturation, contrast.

Usage:
    python palette.py <image> [--thumb OUT.jpg]

Prints JSON. With --thumb, also writes a 1280px-wide JPG (q85) for the library,
so the repo stays small while the original stays in Drive/Canva.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def hexify(rgb):
    return "#%02x%02x%02x" % tuple(int(c) for c in rgb)


def measure(path):
    im = Image.open(path).convert("RGB")
    small = im.copy()
    small.thumbnail((320, 320))
    arr = np.asarray(small).reshape(-1, 3).astype(float)

    # Quantise with Pillow's median cut, 6 colours, report share of each.
    q = small.quantize(colors=6, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: 6 * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    palette = [
        {"hex": hexify(pal[i * 3 : i * 3 + 3]), "share": round(c / total, 3)}
        for c, i in counts
    ]

    lum = arr @ np.array([0.2126, 0.7152, 0.0722])
    mx, mn = arr.max(1), arr.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    h = np.asarray(small.convert("L"))
    third = h.shape[0] // 3
    return {
        "file": str(path),
        "size": list(im.size),
        "palette": palette,
        "mean_brightness": round(float(lum.mean()), 1),  # 0-255
        "bottom_third_brightness": round(float(h[2 * third :].mean()), 1),
        "mean_saturation": round(float(sat.mean()), 3),  # 0-1
        "contrast_std": round(float(lum.std()), 1),
        "tone": "dark" if lum.mean() < 85 else ("light" if lum.mean() > 170 else "mid"),
    }


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0])
    out = measure(src)
    if "--thumb" in args:
        dst = Path(args[args.index("--thumb") + 1])
        dst.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(src).convert("RGB")
        if im.width > 1280:
            im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
        im.save(dst, "JPEG", quality=85)
        out["thumb"] = str(dst)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
