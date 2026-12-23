"""Draw the README's descent: the river's long profile with the eight timing points and a dot moving at the estimated pace."""
import json
from pathlib import Path

HERE = Path(__file__).parent
THEMES = {
    "dark": dict(bg="#111415", ink="#e4e6e4", soft="#99a3a6", line="#2b3134", ground="#23292b", observed="#5cc08a", reported="#ef7a62", inferred="#e4b24c", front="#36c5f0"),
    "light": dict(bg="#faf9f6", ink="#1c262c", soft="#5a656b", line="#dcd9d2", ground="#e6e2d8", observed="#23774a", reported="#b83a22", inferred="#8a5e00", front="#1c7fb8"),
}
STOPS = [("Lirung massif", 0), ("Gyirong Port", 1), ("Syabrubesi", 2), ("Betrawati", 1), ("Galchhi", 0), ("Malekhu", 1), ("Kali Khola", 0), ("Devghat", 0)]


def clock(minute):
    t = 8 * 60 + 37 + minute
    return f"{t // 60:02d}:{t % 60:02d}"


def draw(meta, c):
    river, anchors = meta["river"], meta["anchors"]
    x = lambda metres: 50 + metres / 1000 * 4.95
    y = lambda height: 520 - height * 0.078
    line = "L".join(f"{x(p[2]):.1f} {y(p[4]):.1f}" for p in river[::12] + [river[-1]])
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" font-family="-apple-system,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="19">'
           f'<style>@media(prefers-reduced-motion:reduce){{.front{{display:none}}}}</style><rect width="1200" height="630" rx="6" fill="{c["bg"]}"/>'
           f'<path d="M50 540L{line}L{x(river[-1][2]):.1f} 540Z" fill="{c["ground"]}"/><path d="M{line}" fill="none" stroke="{c["soft"]}" stroke-width="2"/>']
    for km in range(0, 201, 50):
        out.append(f'<text x="{x(km * 1000)}" y="568" fill="{c["soft"]}" text-anchor="{"start" if not km else "middle"}">{km} km</text>')
    for a, (name, row) in zip(anchors, STOPS):
        ax = x(a["chain"])
        ay = y(min(river, key=lambda p: abs(p[2] - a["chain"]))[4])
        top = 62 + row * 78
        when = clock(0) if not a["chain"] else clock(round(a["min"])) if a["basis"] == "reported" else f"{clock(a['lo'])} to {clock(a['hi'])}"
        colour = c["reported"] if a["basis"] == "reported" else c["inferred"] if a["basis"] == "inferred" else c["soft"] if a["basis"] == "assumed" else c["observed"]
        out.append(f'<path d="M{ax:.1f} {top - 16}V{ay:.1f}" stroke="{colour}" stroke-width="1.5"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="6" fill="{colour}" stroke="{c["bg"]}" stroke-width="2"/>'
                   f'<text x="{ax + 9:.1f}" y="{top}" fill="{c["ink"]}" font-weight="600">{name}</text><text x="{ax + 9:.1f}" y="{top + 24}" fill="{c["soft"]}">{when}</text>')
    for metres, dx, dy, anchor in ((0, 16, 6, "start"), (21080, -14, 14, "end"), (river[-1][2], 12, 6, "start")):
        p = min(river, key=lambda p, m=metres: abs(p[2] - m))
        out.append(f'<text x="{x(p[2]) + dx:.1f}" y="{y(p[4]) + dy:.1f}" text-anchor="{anchor}" fill="{c["soft"]}">{p[4]:,} m</text>')
    ticks = [min(river, key=lambda p, m=m: abs(p[3] - m)) for m in range(1, 359, 7)] + [river[-1]]
    xs, ys = (";".join(f"{f(p[i]):.1f}" for p in ticks) for f, i in ((x, 2), (y, 4)))
    out.append(f'<circle class="front" r="9" fill="{c["front"]}" stroke="{c["bg"]}" stroke-width="2"><animate attributeName="cx" values="{xs}" dur="14s" repeatCount="indefinite"/>'
               f'<animate attributeName="cy" values="{ys}" dur="14s" repeatCount="indefinite"/></circle>')
    for lx, colour, text in ((56, c["soft"], "seismic signal, start assumed"), (346, c["observed"], "gauge rising"), (500, c["reported"], "camera"), (606, c["inferred"], "gauge stopped sending"), (836, c["front"], "estimated flood front")):
        out.append(f'<circle cx="{lx}" cy="604" r="6" fill="{colour}"/><text x="{lx + 13}" y="610" fill="{c["soft"]}" font-size="17">{text}</text>')
    return "".join(out) + "</svg>"


if __name__ == "__main__":
    meta = json.loads((HERE.parent / "web/data/meta.json").read_text(encoding="utf-8"))
    for theme, colours in THEMES.items():
        (HERE / f"media/descent-{theme}.svg").write_text(draw(meta, colours), encoding="utf-8")
