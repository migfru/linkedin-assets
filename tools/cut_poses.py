#!/usr/bin/env python3
"""Recorta una hoja de poses 3x3 y deja cada pose con bordes difuminados al crema de la cuenta personal.
Uso: python3 -I cut_poses.py hoja.png avatar_spec.json salida_dir [clave_orden]"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

BG = (245, 241, 232)


def gutters(im, axis):
    """Encuentra los 2 separadores (franjas mas claras) en el eje dado."""
    g = im.convert("L")
    w, h = g.size
    n = w if axis == 0 else h
    px = g.load()
    score = []
    for i in range(n):
        vals = [px[i, j] if axis == 0 else px[j, i] for j in range(0, (h if axis == 0 else w), 4)]
        score.append(sum(vals) / len(vals))
    cuts = []
    for target in (n / 3, 2 * n / 3):
        lo, hi = int(target - n * 0.06), int(target + n * 0.06)
        best = max(range(lo, hi), key=lambda i: score[i])
        cuts.append(best)
    return [0] + cuts + [n]


def match_bg(tile):
    """Escala cada canal para que el fondo de la celda coincida con el crema de la tarjeta."""
    w, h = tile.size
    pts = [tile.getpixel((x, y)) for x in (3, w - 4) for y in (3, h // 3, 2 * h // 3)]
    bg = [sorted(p[i] for p in pts)[len(pts) // 2] for i in range(3)]
    f = [BG[i] / max(bg[i], 1) for i in range(3)]
    ch = [c.point(lambda v, k=f[i]: min(255, int(v * k))) for i, c in enumerate(tile.split())]
    return Image.merge("RGB", ch)


def feather(tile, r=26):
    w, h = tile.size
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([r, r, w - r, h - r], radius=r * 2, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(r * 0.7))
    out = tile.convert("RGBA"); out.putalpha(m)
    return out


def main():
    hoja = Image.open(sys.argv[1]).convert("RGB")
    spec = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
    orden = spec[sys.argv[4] if len(sys.argv) > 4 else "hoja_v1_orden"]
    xs, ys = gutters(hoja, 0), gutters(hoja, 1)
    k = 0
    for r in range(3):
        for c in range(3):
            pad = 6
            t = hoja.crop((xs[c] + pad, ys[r] + pad, xs[c + 1] - pad, ys[r + 1] - pad))
            t = match_bg(t)
            t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS)
            feather(t).save(out / f"{orden[k]}.png")
            k += 1
    print("ok", xs, ys)


if __name__ == "__main__":
    main()
