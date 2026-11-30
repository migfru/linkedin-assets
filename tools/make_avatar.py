#!/usr/bin/env python3
"""Genera el avatar de fieltro de Miguel a partir de tools/avatar_spec.json (fuente unica de verdad).
Uso: python3 -I make_avatar.py avatar_spec.json salida_dir
Salida: avatar.svg, avatar.png (transparente), avatar_cabeza.png (insignia), avatar_capas/<id>.png (una por parte)."""
import json, math, random, re, subprocess, sys, tempfile
from pathlib import Path


def rr(rng, lo_hi):
    lo, hi = lo_hi
    return lo if lo == hi else rng.uniform(lo, hi)


def leaf(cx, cy, ang, L, w, fill, shadow, bend, contorno):
    d = (f"M {-w/2:.1f} 0 Q {-w*0.62+bend:.1f} {-L*0.55:.1f} {bend*1.6:.1f} {-L:.1f} "
         f"Q {w*0.62+bend:.1f} {-L*0.55:.1f} {w/2:.1f} 0 Z")
    return (f'<path d="{d}" transform="translate({cx:.1f} {cy:.1f}) rotate({ang:.1f})" fill="{fill}" '
            f'stroke="{contorno}" stroke-width="1.5" filter="url(#{shadow})"/>')


class Builder:
    def __init__(self, spec):
        self.s = spec
        self.pal = spec["paleta"]
        self.rng = random.Random(spec["semilla_aleatoria"])

    def color(self, v):
        return self.pal.get(v, v)

    def attrs(self, n):
        a = []
        if "fill" in n: a.append(f'fill="{self.color(n["fill"])}"')
        if "stroke" in n:
            a.append(f'stroke="{self.color(n["stroke"])}"')
            a.append(f'stroke-width="{n.get("stroke_width", 1)}"')
        if "dash" in n: a.append(f'stroke-dasharray="{n["dash"]}"')
        if "linecap" in n: a.append(f'stroke-linecap="{n["linecap"]}"')
        if "opacity" in n: a.append(f'opacity="{n["opacity"]}"')
        if "filtro" in n: a.append(f'filter="url(#{n["filtro"]})"')
        if "transform" in n: a.append(f'transform="{n["transform"]}"')
        if "id" in n: a.append(f'id="{n["id"]}"')
        return " ".join(a)

    def node(self, n):
        t = n["tipo"]
        if t == "grupo":
            inner = "\n".join(self.node(c) for c in n["capas"])
            return f'<g {self.attrs(n)}>\n{inner}\n</g>'
        if t == "path": return f'<path d="{n["d"]}" {self.attrs(n)}/>'
        if t == "circle": return f'<circle cx="{n["cx"]}" cy="{n["cy"]}" r="{n["r"]}" {self.attrs(n)}/>'
        if t == "ellipse": return f'<ellipse cx="{n["cx"]}" cy="{n["cy"]}" rx="{n["rx"]}" ry="{n["ry"]}" {self.attrs(n)}/>'
        if t == "rect": return f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" rx="{n.get("rx", 0)}" {self.attrs(n)}/>'
        if t == "fila_hojas":
            a, ang = n["arco"], n["angulo"]
            colores = self.pal[n["colores"]] if isinstance(n["colores"], str) else n["colores"]
            out = []
            for i in range(a["cantidad"]):
                tt = a["t_ini"] + i * a["t_paso"]
                r = math.radians(tt)
                bx, by = a["cx"] + a["rx"] * math.sin(r), a["cy"] - a["ry"] * math.cos(r)
                an = ang["base"] + ang["mult"] * tt + self.rng.uniform(-ang["jitter"], ang["jitter"])
                out.append(leaf(bx, by, an, rr(self.rng, n["largo"]), rr(self.rng, n["ancho"]),
                                self.rng.choice(colores), n.get("sombra", "cutS"), rr(self.rng, n["curva"]),
                                self.pal["contorno"]))
            gid = f' id="{n["id"]}"' if "id" in n else ""
            return f'<g{gid}>\n' + "\n".join(out) + "\n</g>"
        raise ValueError(t)

    def defs(self):
        sp, tx = self.s, self.s["textura_fieltro"]
        out = [f'''<filter id="felt" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="{tx["baseFrequency"]}" numOctaves="{tx["numOctaves"]}" seed="{tx["seed"]}" result="noise"/>
      <feDiffuseLighting in="noise" lighting-color="#ffffff" surfaceScale="{tx["surfaceScale"]}" diffuseConstant="{tx["diffuseConstant"]}" result="light">
        <feDistantLight azimuth="{tx["luz"]["azimuth"]}" elevation="{tx["luz"]["elevation"]}"/>
      </feDiffuseLighting>
      <feComposite in="light" in2="SourceAlpha" operator="in" result="lit"/>
      <feBlend in="lit" in2="SourceGraphic" mode="multiply"/>
    </filter>''']
        for name, s in sp["sombras"].items():
            out.append(f'<filter id="{name}" x="-25%" y="-25%" width="160%" height="170%"><feDropShadow dx="{s["dx"]}" dy="{s["dy"]}" stdDeviation="{s["std"]}" flood-color="{s["color"]}" flood-opacity="{s["opacidad"]}"/></filter>')
        for name, g in sp["degradados"].items():
            stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in g["paradas"])
            out.append(f'<linearGradient id="{name}" x1="{g["x1"]}" y1="{g["y1"]}" x2="{g["x2"]}" y2="{g["y2"]}">{stops}</linearGradient>')
        return "\n".join(out)

    def svg(self, only=None, felt=True):
        W, H = self.s["lienzo"]["ancho"], self.s["lienzo"]["alto"]
        self.rng = random.Random(self.s["semilla_aleatoria"])  # mismo resultado siempre
        capas = self.s["capas"]
        body = []
        for n in capas:
            # el rng debe avanzar igual aunque se filtre, para que las capas sueltas coincidan con el avatar completo
            frag = self.node(n)
            if only is None or n.get("id") == only:
                body.append(frag)
        g = ' filter="url(#felt)"' if felt else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n<defs>\n{self.defs()}\n</defs>\n'
                f'<g id="personaje"{g}>\n' + "\n".join(body) + "\n</g>\n</svg>\n")


def png(svg_path, out_png, w, h):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(f'<!DOCTYPE html><html><body style="margin:0;background:transparent"><img src="file://{svg_path}" width="{w}" height="{h}"></body></html>')
        html = f.name
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={out_png}", f"file://{html}"],
                   check=True, capture_output=True)
    Path(html).unlink()


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
    b = Builder(spec)
    W, H = spec["lienzo"]["ancho"], spec["lienzo"]["alto"]
    (out / "avatar.svg").write_text(b.svg(), encoding="utf-8")
    png(str(out / "avatar.svg"), str(out / "avatar.png"), W, H)
    from PIL import Image
    ex = spec["exportar"]["insignia_cabeza"]
    bg = Image.new("RGBA", (ex["tamano"],) * 2, ex["fondo"])
    bg.alpha_composite(Image.open(out / "avatar.png").convert("RGBA").crop(tuple(ex["caja"])))
    bg.convert("RGB").save(out / "avatar_cabeza.png")
    if "--capas" in sys.argv:
        cd = out / "avatar_capas"; cd.mkdir(exist_ok=True)
        for cid in spec["exportar"]["capas_animables"]:
            p = cd / f"{cid}.svg"; p.write_text(b.svg(only=cid), encoding="utf-8")
            png(str(p), str(cd / f"{cid}.png"), W, H)
    print("ok", out)


if __name__ == "__main__":
    main()
