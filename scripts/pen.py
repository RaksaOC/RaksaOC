"""What the pictures share: the colours, the letters as outlines (letters.json: Marcellus and Noto Serif Khmer, both SIL
Open Font License), and small helpers. No packages needed."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__)); ASSETS = os.path.join(HERE, "..", "assets")
LETTERS = json.load(open(os.path.join(HERE, "letters.json"), encoding="utf-8"))
PALE, GOLD, DEEP, BRONZE, INK = "#fff1c9", "#f0c674", "#c39a4a", "#5c4a26", "#0d1117"      # the gold of the whole page is GOLD
n = lambda v: ("%.1f" % v).rstrip("0").rstrip(".") if "." in "%.1f" % v else "%.1f" % v

def width(t, size, gap=0): return sum(LETTERS[c][0] * size / 1000 + gap for c in t) - gap
def text(t, x, y, size, gap=0, at="mid"):
    """The outline of a line of text; at: start, mid or end."""
    k = size / 1000; w = width(t, size, gap); x -= {"start": 0, "mid": w / 2, "end": w}[at]; d = []
    for c in t:
        adv, ops = LETTERS[c]; d += [o[0] + " ".join(n(x + v * k) if i % 2 == 0 else n(y - v * k) for i, v in enumerate(o[1:])) for o in ops]; x += adv * k + gap
    return "".join(d)
def write(name, svg, folder=ASSETS):
    os.makedirs(os.path.dirname(os.path.join(folder, name)), exist_ok=True); open(os.path.join(folder, name), "w", encoding="utf-8").write(svg)
def turn(values, dur, begin=0, kind="translate", more=""):
    return f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"{more}/>'
EASE = lambda k: ' calcMode="spline" keySplines="' + ";".join([".45 0 .55 1"] * k) + '"'
def shine(id, x0, x1, dur=6, begin=0):
    """Gold with a light that runs over it."""
    s = 90; return f'<linearGradient id="{id}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{s}" y2="26"><stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="#fffdf2"/><stop offset="1" stop-color="{GOLD}"/><animateTransform attributeName="gradientTransform" type="translate" values="{n(x0-s)} 0;{n(x1+s)} 0;{n(x1+s)} 0" keyTimes="0;.45;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></linearGradient>'
