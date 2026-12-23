"""Generates the website artwork: the home page cover and the side margins.

Usage: python3 scripts/generate_art.py
The drawing is a commit graph. The green branch (greenfield) starts from
nothing; the copper branch (brownfield) already carries a long history. Dashed
detours are AI proposals, and the ringed commits are the human reviews that
bring them back.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "resources"
GREEN, COPPER, CREAM, GREY = "#9cc27a", "#e09156", "#f1f1ea", "#8b8b83"


def dot(x, y, r, color, op=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" fill-opacity="{op}"/>'


def ring(x, y, color):
    return (f'<circle cx="{x}" cy="{y}" r="17" fill="#1d1d1b" stroke="{color}" stroke-width="3"/>'
            f'<path d="M{x-7} {y} l5 6 l10 -11" fill="none" stroke="{CREAM}" stroke-width="3" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def branch(x0, x1, y, dy, color):
    """AI proposal: a dashed detour that ends in a human review."""
    top, k = y + dy, 60
    path = (f'<path d="M{x0} {y} C{x0+k} {y} {x0+k-20} {top} {x0+2*k} {top} L{x1-2*k} {top} '
            f'C{x1-k+20} {top} {x1-k} {y} {x1} {y}" fill="none" stroke="{color}" '
            'stroke-width="2.4" stroke-dasharray="3 9" stroke-linecap="round" stroke-opacity="0.85"/>')
    span = x1 - x0 - 4 * k
    n = max(1, span // 70)
    marks = "".join(
        f'<circle cx="{x0 + 2*k + span*(i+0.5)/n:.0f}" cy="{top}" r="7" fill="#1d1d1b" '
        f'stroke="{color}" stroke-width="2.4"/>' for i in range(n))
    return path + marks + ring(x1, y, color)


def cover():
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" '
         'preserveAspectRatio="xMidYMid slice"><defs>'
         '<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1d1b"/>'
         '<stop offset="0.45" stop-color="#2b2a27"/><stop offset="1" stop-color="#2b2a27"/></linearGradient>'
         '<linearGradient id="past" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e09156" stop-opacity="0"/>'
         '<stop offset="1" stop-color="#e09156"/></linearGradient></defs>'
         '<rect width="1920" height="1080" fill="url(#bg)"/>']
    # Greenfield: starts at its first commit.
    y = 118
    p.append(f'<path d="M1400 {y} H1920" stroke="{GREEN}" stroke-width="3.5"/>')
    p.append(branch(1470, 1790, y, -62, GREEN))
    p += [dot(x, y, 9, GREEN) for x in (1400, 1470, 1550, 1630, 1710, 1860)]
    # Brownfield: a long history before AI arrives.
    y = 206
    p.append(f'<rect x="1010" y="{y-1.75}" width="300" height="3.5" fill="url(#past)"/>')
    p.append(f'<path d="M1310 {y} H1920" stroke="{COPPER}" stroke-width="3.5"/>')
    p += [dot(1010 + i * 27, y, 6, COPPER, round(0.15 + i * 0.07, 2)) for i in range(12)]
    p.append(branch(1380, 1680, y, 54, COPPER))
    p += [dot(x, y, 9, COPPER) for x in (1380, 1455, 1530, 1605, 1760, 1840)]
    p.append("</svg>")
    return "\n".join(p) + "\n"


def margin(seed, mirror, dark):
    """Vertical commit graph; fades towards the text and tiles vertically."""
    w, h, rng = 420, 1400, random.Random(seed)
    colors = (GREEN, COPPER, GREY) if dark else ("#5e8a3c", "#b5652b", "#8b8b83")
    fx = (lambda x: w - x) if mirror else (lambda x: x)
    a, b = ("1", "0") if mirror else ("0", "1")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
         f'<defs><linearGradient id="f" x1="{a}" y1="0" x2="{b}" y2="0"><stop offset="0" stop-color="#fff"/>'
         '<stop offset="0.7" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<mask id="m"><rect width="{w}" height="{h}" fill="url(#f)"/></mask></defs>'
         f'<g mask="url(#m)" opacity="{0.5 if dark else 0.42}" fill="none">']
    for lane, color in zip((38, 92, 146), colors):
        p.append(f'<path d="M{fx(lane)} 0 V{h}" stroke="{color}" stroke-width="1.6" stroke-opacity="0.6"/>')
        y = rng.randint(30, 90)
        while y < h - 30:
            p.append(f'<circle cx="{fx(lane)}" cy="{y}" r="{rng.choice((3, 4, 5))}" fill="{color}"/>')
            y += rng.randint(48, 130)
    for y in range(90, h - 260, 310):
        x0, x1, c = rng.choice(((38, 92, 0), (92, 146, 1), (146, 200, 2)))
        length = rng.randint(120, 200)
        p.append(f'<path d="M{fx(x0)} {y} C{fx(x0)} {y+40} {fx(x1)} {y+20} {fx(x1)} {y+60} V{y+length} '
                 f'C{fx(x1)} {y+length+40} {fx(x0)} {y+length+20} {fx(x0)} {y+length+60}" '
                 f'stroke="{colors[c]}" stroke-width="1.6" stroke-dasharray="3 6"/>')
    p.append("</g></svg>")
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    (OUT / "cover").mkdir(parents=True, exist_ok=True)
    (OUT / "background").mkdir(parents=True, exist_ok=True)
    (OUT / "cover" / "cover-branches.svg").write_text(cover())
    for dark, suffix in ((True, "dark"), (False, "light")):
        (OUT / "background" / f"margin-left-{suffix}.svg").write_text(margin(2028, False, dark))
        (OUT / "background" / f"margin-right-{suffix}.svg").write_text(margin(7, True, dark))
