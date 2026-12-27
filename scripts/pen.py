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
def word(key, x, y, size):
    """A word kept as one outline (Khmer letters join, so they can't be set one by one), centred on x."""
    adv, ops = LETTERS[key][:2]; k = size / 1000; x -= adv * k / 2; return "".join(o[0] + " ".join(n(x + v * k) if i % 2 == 0 else n(y - v * k) for i, v in enumerate(o[1:])) for o in ops)
def write(name, svg, folder=ASSETS):
    os.makedirs(os.path.dirname(os.path.join(folder, name)), exist_ok=True); open(os.path.join(folder, name), "w", encoding="utf-8").write(svg)
def turn(values, dur, begin=0, kind="translate", more=""):
    return f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"{more}/>'
EASE = lambda k: ' calcMode="spline" keySplines="' + ";".join([".45 0 .55 1"] * k) + '"'
def shine(id, x0, x1, dur=6, begin=0):
    """Gold with a light that runs over it."""
    s = 90; return f'<linearGradient id="{id}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{s}" y2="26"><stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="#fffdf2"/><stop offset="1" stop-color="{GOLD}"/><animateTransform attributeName="gradientTransform" type="translate" values="{n(x0-s)} 0;{n(x1+s)} 0;{n(x1+s)} 0" keyTimes="0;.45;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></linearGradient>'

PLAQUE = '<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3d22"/><stop offset=".5" stop-color="#2a2316"/><stop offset="1" stop-color="#16130d"/></linearGradient>'
def button(name, label, says, ends="arrow", dark=False, folder=ASSETS, size=21):
    """A carved plaque with a turning lotus: gold for a link to follow, dark for something to read."""
    w = width(says, size, .6); L = w + (118 if ends else 92); ink = PALE if dark else "#241b0c"
    shape = lambda y: f"M34 {10+y}H{n(L-14)}Q{n(L-10)} {22+y} {n(L+4)} {24+y}V{46+y}Q{n(L-10)} {48+y} {n(L-14)} {60+y}H34Q30 {48+y} 16 {46+y}V{24+y}Q30 {22+y} 34 {10+y}Z"
    tail = f'<path d="M{n(72+w+16)} 35h19m-7.500 -7l7.500 7l-7.500 7" fill="none" stroke="{ink}" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round">{turn("0 0;5 0;0 0", 1.8, 0, more=EASE(2))}</path>' if ends else ""
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(L+20)} 74" width="{n(L+20)}" height="74" role="img" aria-label="{label}">
<defs>{PLAQUE}<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe3ab"/><stop offset="1" stop-color="#dcae55"/></linearGradient><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{.22 if dark else .75}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><path d="{shape(0)}"/></clipPath></defs>
<path d="{shape(4)}" fill="{"#5c4a26" if dark else "#7d6029"}"/><path d="{shape(0)}" fill="url(#{"p" if dark else "g"})" stroke="{GOLD}" stroke-width="{1.6 if dark else 0}"/>
<path d="M38 15H{n(L-18)}Q{n(L-14)} 25 {n(L-2)} 28V42Q{n(L-14)} 45 {n(L-18)} 55H38Q34 45 22 42V28Q34 25 38 15Z" fill="none" stroke="{GOLD if dark else "#5c4619"}" stroke-opacity=".45"/>
<g clip-path="url(#c)"><path d="M-60 4h34l-18 62h-34z" fill="url(#s)">{turn(f"0 0;{n(L+140)} 0;{n(L+140)} 0", 5, 0, more=' keyTimes="0;.4;1"')}</path></g>
<g transform="translate(48 35)" fill="{GOLD if dark else "#2b2110"}"><g>{turn("0;360", 30, 0, "rotate")}{"".join(f'<path d="M0 -3C-3.4 -6 -3 -9 0 -12.5C3 -9 3.4 -6 0 -3Z" transform="rotate({a})"/>' for a in range(0, 360, 45))}</g><circle r="2.4"/></g>
<path d="{text(says, 72, 42.3, size, .6, "start")}" fill="{ink}"/>{tail}</svg>''', folder)
def frame(w, h, k=16, m=3):
    """The outline of a panel whose corners are cut in, the way the plaques are."""
    return f"M{m+k} {m}H{w-m-k}Q{w-m-k} {m+k} {w-m} {m+k}V{h-m-k}Q{w-m-k} {h-m-k} {w-m-k} {h-m}H{m+k}Q{m+k} {h-m-k} {m} {h-m-k}V{m+k}Q{m+k} {m+k} {m+k} {m}Z"
def corners(w, h, at=13, r=5):
    """A small lotus in every cut corner."""
    leaf = "".join(f'<path d="M0 -1.500C-2.200 -3.500 -2 -6 0 -8.500C2 -6 2.200 -3.500 0 -1.500Z" transform="rotate({a})"/>' for a in range(0, 360, 60)); return "".join(f'<g transform="translate({x} {y})" fill="{GOLD}">{leaf}</g>' for x in (at, w - at) for y in (at, h - at))
def panel(w, h, label, defs, inside, links=""):
    """A dark panel in a double gold frame; a light travels round it."""
    around = 2 * (w + h); return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e1a12"/><stop offset="1" stop-color="#0f1213"/></linearGradient>{defs}</defs>
<path d="{frame(w, h)}" fill="url(#bg)" stroke="{DEEP}" stroke-width="2"/>{inside}<path d="{frame(w, h, 15, 9)}" fill="none" stroke="{GOLD}" stroke-opacity=".28"/>
<path d="{frame(w, h)}" fill="none" stroke="{PALE}" stroke-width="2.200" stroke-linecap="round" stroke-dasharray="70 {around-70}"><animate attributeName="stroke-dashoffset" values="0;{-around}" dur="{around/170:.0f}s" repeatCount="indefinite"/></path>{corners(w, h, 11)}</svg>'''
