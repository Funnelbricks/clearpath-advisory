"""Clearpath Advisory logo: rebuild the reference (502x142 PNG) as outlined vector SVG.
Reference measurements: mark box 20..135 x 7..113, 'Clearpath' ink 164..488 x 14..81, 'ADVISORY' ink 171..414 x 89..108.
Road curves traced column-by-column from the reference and fitted with cubics (max error ~1.5% of the box).
Run: uv run --with fonttools python build_logo.py <outdir>
"""
import sys, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
TEAL, NAVY = "#328984", "#162a3f"
ROAD = "M0 88C36 55.6 60 46.5 100 42.5V43.5C65 55 55 70 45 100H0Z"  # in a 100x100 box


def outline(font_file, text, track):
    """Glyph set + per-glyph x offsets (font units, tracking in em) + ink bounds."""
    f = TTFont(HERE / font_file)
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    xs, x = [], 0
    for ch in text:
        xs.append(x)
        x += gs[cmap[ord(ch)]].width + track * upm
    bp = BoundsPen(gs)
    for ch, ox in zip(text, xs):
        gs[cmap[ord(ch)]].draw(TransformPen(bp, (1, 0, 0, 1, ox, 0)))
    return gs, cmap, xs, bp.bounds


def fit(font_file, text, box):
    """Scale to the ink height of `box`, then binary-search tracking so the ink width matches."""
    x0, y0, x1, y1 = box
    lo, hi = -0.2, 1.5
    for _ in range(50):
        mid = (lo + hi) / 2
        *_, (bx0, by0, bx1, by1) = outline(font_file, text, mid)
        s = (y1 - y0) / (by1 - by0)
        lo, hi = (mid, hi) if (bx1 - bx0) * s < x1 - x0 else (lo, mid)
    gs, cmap, xs, (bx0, by0, bx1, by1) = outline(font_file, text, lo)
    s = (y1 - y0) / (by1 - by0)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    for ch, ox in zip(text, xs):
        gs[cmap[ord(ch)]].draw(TransformPen(pen, (s, 0, 0, -s, x0 + (ox - bx0) * s, y0 + by1 * s)))
    return pen.getCommands()


HEAD = fit("Montserrat-SemiBold.ttf", "Clearpath", (164, 14, 488, 81))
SUB = fit("Montserrat-SemiBold.ttf", "ADVISORY", (171, 89, 414, 108))


def mark(x, y, w, h, road="#fff"):
    return (f'<g transform="translate({x} {y}) scale({w / 100} {h / 100})"><rect width="100" height="100" fill="{TEAL}"/>'
            f'<path d="{ROAD}" fill="{road}"/></g>')


def horizontal(ink=NAVY, road="#fff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 1 480 118" role="img" aria-label="Clearpath Advisory">'
            f'{mark(20, 7, 115, 106, road)}<path d="{HEAD}" fill="{ink}"/><path d="{SUB}" fill="{ink}"/></svg>')


FILES = {
    "clearpath-logo.svg": horizontal(),
    "clearpath-logo-wit.svg": horizontal("#fff"),
    "clearpath-mark.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mark(0, 0, 100, 100)}</svg>',
}
if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n, svg in FILES.items():
        assert "nan" not in svg, n
        (OUT / n).write_text(svg, encoding="utf-8")
    print("written", list(FILES))
