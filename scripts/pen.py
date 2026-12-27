"""What the pictures share: the colours, the letters as outlines (letters.json: Marcellus and Noto Serif Khmer, both SIL
Open Font License), and small helpers. No packages needed."""
import json, math, os, random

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


# ---------------------------------------------------------------- the stone: how Angkor Wat is built and carved
# Sandstone laid dry: no mortar, courses that never line up, the round holes the blocks were carried by, and the cracks of
# nine centuries. Around it the ornament of the Angkor Wat style: bands of lotus petals (they always point up), coils of
# leaves climbing the sides like a pilaster, a row of buttons, a four-petalled flower in a lozenge at the corners, corners
# cut back in steps, and the naga of the causeways: an odd number of heads in a fan, crested, on a body raised on blocks.
PLAQUE = '<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#75603a"/><stop offset=".12" stop-color="#54452a"/><stop offset=".6" stop-color="#3a301e"/><stop offset="1" stop-color="#241d12"/></linearGradient>'
STONE = PLAQUE + '<linearGradient id="st" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="#83704a"/><stop offset=".5" stop-color="#645334"/><stop offset="1" stop-color="#463923"/></linearGradient><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2418"/><stop offset="1" stop-color="#181510"/></linearGradient><linearGradient id="rl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3cf85"/><stop offset="1" stop-color="#8d6f3a"/></linearGradient>'
def crack(R, x, y, a, L, w=1.1):
    """A crack that wanders and forks, dark, with light on its lower lip."""
    d, forks = f"M{n(x)} {n(y)}", ""; steps = max(3, int(L / 7))
    for i in range(steps):
        a += R.uniform(-.75, .75); x += math.cos(a) * L / steps; y += math.sin(a) * L / steps; d += f"L{n(x)} {n(y)}"
        if i and R.random() < .3: b = a + R.choice((-1, 1)) * R.uniform(.6, 1.1); forks += f"M{n(x)} {n(y)}l{n(math.cos(b)*L*.13)} {n(math.sin(b)*L*.13)}l{n(math.cos(b+.4)*L*.08)} {n(math.sin(b+.4)*L*.08)}"
    return f'<path d="{d}" transform="translate(.8 .9)" fill="none" stroke="{PALE}" stroke-opacity=".16" stroke-width="{n(w)}"/><path d="{d}" fill="none" stroke="#090704" stroke-opacity=".85" stroke-width="{n(w)}" stroke-linejoin="round"/><path d="{forks}" fill="none" stroke="#090704" stroke-opacity=".7" stroke-width="{n(w*.6)}"/>'
def wall(R, x0, y0, x1, y1, course, light=.1, cracks=3):
    """Courses of dry-laid blocks: joints that never line up, a little light on every upper edge, chipped corners, carrying holes."""
    dark, edge, tones, chips, holes = "", "", "", "", ""; rows = max(1, round((y1 - y0) / course)); c = (y1 - y0) / rows; before = []
    for r in range(rows):
        y = y0 + r * c; xs = [x0]
        while xs[-1] < x1:
            step = c * R.uniform(1.5, 2.9); q = xs[-1] + step
            while any(abs(q - b) < c * .32 for b in before): q += c * .36
            xs.append(q if x1 - q > c * .9 else x1)
        before = xs[1:-1]
        for a, b in zip(xs, xs[1:]):
            t = R.uniform(-1, 1); tones += f'<path d="M{n(a)} {n(y)}H{n(b)}V{n(y+c)}H{n(a)}Z" fill="{GOLD if t > 0 else "#000"}" opacity="{abs(t)*(.055 if t > 0 else .16):.3f}"/>'
            edge += f"M{n(a+1.4)} {n(y+c-1)}V{n(y+1.4)}H{n(b-1)}"
            if b < x1: dark += f"M{n(b)} {n(y)}v{n(c*.5)}l{n(R.uniform(-.7,.7))} {n(c*.5)}"
            if R.random() < .3: k = R.uniform(2, 4.5); chips += f"M{n(a)} {n(y)}h{n(k*1.5)}l{n(-k*.7)} {n(k*.5)}l{n(-k*.8)} {n(k*.6)}Z"
            if R.random() < .14 and b - a > c * 1.4 and c > 16: h = (a + b) / 2; holes += "".join(f'<circle cx="{n(h+o)}" cy="{n(y+c*.4)}" r="1.9"/>' for o in (-c * .22, c * .22))
        if r: dark += f"M{n(x0)} {n(y)}H{n(x1)}"
    lines = "".join(crack(R, R.uniform(x0 + 10, x1 - 10), y0 + c * R.randrange(rows), R.uniform(.7, 2.4), R.uniform(.7, 1.6) * min(c, 46)) for _ in range(cracks))
    return f'{tones}<path d="{edge}" fill="none" stroke="{PALE}" stroke-opacity="{light}" stroke-width="1"/><path d="{dark}" fill="none" stroke="#080604" stroke-opacity=".75" stroke-width="1.300"/><path d="{chips}" fill="#080604" opacity=".6"/><g fill="#080604" opacity=".6">{holes}</g>{lines}'
def steps(x0, y0, x1, y1, k):
    """A rectangle whose corners step back twice, like the plan of a tower."""
    return f"M{n(x0+2*k)} {n(y0)}H{n(x1-2*k)}V{n(y0+k)}H{n(x1-k)}V{n(y0+2*k)}H{n(x1)}V{n(y1-2*k)}H{n(x1-k)}V{n(y1-k)}H{n(x1-2*k)}V{n(y1)}H{n(x0+2*k)}V{n(y1-k)}H{n(x0+k)}V{n(y1-2*k)}H{n(x0)}V{n(y0+2*k)}H{n(x0+k)}V{n(y0+k)}H{n(x0+2*k)}Z"
def flower(x, y, r):
    """The four-petalled flower."""
    return f'<g transform="translate({n(x)} {n(y)})">' + "".join(f'<path d="M0 {n(-r*.18)}C{n(-r*.52)} {n(-r*.42)} {n(-r*.4)} {n(-r*.86)} 0 {n(-r*1.12)}C{n(r*.4)} {n(-r*.86)} {n(r*.52)} {n(-r*.42)} 0 {n(-r*.18)}Z" transform="rotate({a})"/>' for a in (0, 90, 180, 270)) + "".join(f'<path d="M0 {n(-r*.3)}L{n(r*.13)} {n(-r*.62)}L0 {n(-r*.92)}L{n(-r*.13)} {n(-r*.62)}Z" transform="rotate({a})"/>' for a in (45, 135, 225, 315)) + f'<circle r="{n(r*.24)}" fill="#33291a" stroke="{GOLD}" stroke-width="{n(r*.1)}"/></g>'
def border(R, x0, y0, x1, y1, b):
    """(defs, picture) of a carved stone frame, b wide, with a slab's thickness under it."""
    u = b / 20; W, H = x1 - x0 - 2 * b, y1 - y0 - 2 * b; pw = W / round(W / (13 * u)); ph = H / round(H / (30 * u)); q = pw / 13; v = ph / 30; bw = 11 * u; X, Y = x0 + b, y0 + b
    petal = lambda dx, k, fill, more="": f'<path d="M{n(dx-5.6*k)} 11.500C{n(dx-6.6*k)} {n(11-6*k)} {n(dx-3*k)} {n(11-8*k)} {n(dx)} {n(11-10.8*k)}C{n(dx+3*k)} {n(11-8*k)} {n(dx+6.6*k)} {n(11-6*k)} {n(dx+5.6*k)} 11.500Z" fill="{fill}"{more}/>'
    lotus = petal(0, .72, "#6f5831") + petal(13, .72, "#6f5831") + petal(6.5, 1, "url(#rl)", ' stroke="#1a140b" stroke-width=".9"') + petal(6.5, .62, "#6b5430") + petal(6.5, .34, GOLD)
    coil = lambda t: f'<g transform="{t}"><path d="M5.500 -.5C12.500 3 12.500 12 5.500 15.500" stroke-width="1.500"/><path d="M10.300 5.500C7.500 .6 1 2.600 1 7.800C1 12.600 8 13 8 8.200C8 5.200 4 5.200 4.200 8" stroke-width="1.200"/><path d="M2.200 3.800Q.4 2.600 .5 .4Q2.900 1.200 3.900 2.600ZM1.300 11.500Q-.2 13 .7 14.800Q3 14 3.300 12.300ZM10.800 9.800Q11.600 11.800 10.300 13.600Q8.900 12 9.200 10.800Z" fill="{GOLD}" stroke="none"/></g>'
    defs = STONE + f'<pattern id="lo" patternUnits="userSpaceOnUse" x="{n(X)}" y="0" width="{pw:.4f}" height="{bw}" viewBox="0 0 13 11" preserveAspectRatio="none">{lotus}</pattern><pattern id="co" patternUnits="userSpaceOnUse" x="0" y="{n(Y)}" width="{bw}" height="{ph:.4f}" viewBox="0 0 11 30" preserveAspectRatio="none"><g fill="none" stroke="#d9b166" stroke-linecap="round">{coil("")}{coil("translate(11 15) scale(-1 1)")}</g></pattern>'
    o = 5 * u; bands = "".join(f'<g transform="translate(0 {n(y)})"><rect x="{n(X)}" width="{n(W)}" height="{n(bw)}" fill="#1c160d"/><rect x="{n(X)}" width="{n(W)}" height="{n(bw)}" fill="url(#lo)"/></g>' for y in (y0 + o, y1 - o - bw)) + "".join(f'<g transform="translate({n(x)} 0)"><rect y="{n(Y)}" width="{n(bw)}" height="{n(H)}" fill="#1c160d"/><rect y="{n(Y)}" width="{n(bw)}" height="{n(H)}" fill="url(#co)"/></g>' for x in (x0 + o, x1 - o - bw))
    lip = b - 2 * u; pearls = f'<rect x="{n(x0+lip)}" y="{n(y0+lip)}" width="{n(x1-x0-2*lip)}" height="{n(y1-y0-2*lip)}" fill="none" stroke="#2a2114" stroke-width="{n(4*u)}"/><rect x="{n(x0+lip)}" y="{n(y0+lip)}" width="{n(x1-x0-2*lip)}" height="{n(y1-y0-2*lip)}" fill="none" stroke="#c7a25a" stroke-width="{n(2.1*u)}" stroke-dasharray="0 {n(4.4*u)}" stroke-linecap="round"/>'
    corner = "".join(f'<g transform="translate({n(x)} {n(y)})"><rect x="{n(-b/2)}" y="{n(-b/2)}" width="{n(b)}" height="{n(b)}" fill="url(#st)" stroke="#080604" stroke-opacity=".7"/><path d="M0 {n(-8.6*u)}L{n(8.6*u)} 0L0 {n(8.6*u)}L{n(-8.6*u)} 0Z" fill="#1c160d" stroke="#d9b166" stroke-width="{n(1.1*u)}"/></g><g fill="url(#rl)">{flower(x, y, 6.6*u)}</g>' for x in (x0 + b / 2, x1 - b / 2) for y in (y0 + b / 2, y1 - b / 2))
    joints = lambda a, z, f: "".join(f(p) for p in cuts(R, a, z, 46 * u)); out = steps(x0, y0, x1, y1, 3.2 * u); d = joints(X, x1 - b, lambda p: f"M{n(p)} {n(y0)}l{n(R.uniform(-1,1))} {n(b)}") + joints(X, x1 - b, lambda p: f"M{n(p)} {n(y1-b)}l{n(R.uniform(-1,1))} {n(b)}") + joints(Y, y1 - b, lambda p: f"M{n(x0)} {n(p)}l{n(b)} {n(R.uniform(-1,1))}") + joints(Y, y1 - b, lambda p: f"M{n(x1-b)} {n(p)}l{n(b)} {n(R.uniform(-1,1))}")
    nicks = "".join(f"M{n(p)} {n(e)}l{n(k*u)} {n(g*R.uniform(1.5,3.2)*u)}l{n(k*u*.8)} {n(-g*R.uniform(.4,1.4)*u)}l{n(k*u*.6)} {n(-g*u*.4)}Z" for e, g in ((y0, 1), (y1, -1)) for p, k in ((R.uniform(X, x1 - 2 * b), R.uniform(2, 4.5)) for _ in range(int(W / 150) + 2)))
    splits = "".join(crack(R, R.uniform(X, x1 - b), y0 + 1, R.uniform(1.1, 2), b * R.uniform(.7, 1), 1.2 * u) + crack(R, R.uniform(X, x1 - b), y1 - 1, -R.uniform(1.1, 2), b * R.uniform(.7, 1), 1.2 * u) for _ in range(int(W / 330) + 1)) + "".join(crack(R, x, R.uniform(Y, y1 - b), t, b * .9, 1.2 * u) for x, t in ((x0 + 1, .3), (x1 - 1, 3.4)))
    ring = f'M{n(x0)} {n(y0)}H{n(x1)}V{n(y1)}H{n(x0)}ZM{n(X)} {n(Y)}V{n(y1-b)}H{n(x1-b)}V{n(Y)}Z'
    return defs + f'<clipPath id="ou"><path d="{out}"/></clipPath>', f'<g clip-path="url(#ou)"><path d="{ring}" fill="url(#st)"/>{bands}{pearls}{corner}<path d="{d}" transform="translate(1 1)" stroke="{PALE}" stroke-opacity=".22" fill="none"/><path d="{d}" stroke="#080604" stroke-width="1.300" fill="none"/>{splits}<path d="{nicks}" fill="{INK}"/></g><path d="{out}" fill="none" stroke="#0a0805" stroke-width="1.200"/><path d="M{n(x0+7*u)} {n(y0+1.2)}H{n(x1-7*u)}M{n(x0+1.2)} {n(y0+7*u)}V{n(y1-7*u)}" stroke="{PALE}" stroke-opacity=".5"/>'
def cuts(R, a, z, step):
    out = []; p = a + step * R.uniform(.5, 1.1)
    while p < z - step * .4: out.append(p); p += step * R.uniform(.7, 1.5)
    return out
def hollow(x0, y0, x1, y1, k=12):
    """The shadow the frame throws into the sunken field, and the light on its lower edge."""
    return f'<path d="M{n(x0)} {n(y0)}H{n(x1)}L{n(x1-k*.6)} {n(y0+k)}H{n(x0+k)}V{n(y1-k*.4)}L{n(x0)} {n(y1)}Z" fill="#000" opacity=".26"/><path d="M{n(x0)} {n(y0)}H{n(x1)}L{n(x1-k*.3)} {n(y0+k*.5)}H{n(x0+k*.5)}V{n(y1-k*.2)}L{n(x0)} {n(y1)}Z" fill="#000" opacity=".34"/><path d="M{n(x0)} {n(y1-.6)}H{n(x1-.6)}V{n(y0)}" fill="none" stroke="{PALE}" stroke-opacity=".28"/>'
def panel(w, h, label, defs, inside, course=44, cracks=4):
    """A sunken stone field in a carved frame. The frame stands outside the w by h box, so what is drawn inside keeps its room."""
    R = random.Random(label.split(":")[0].split(",")[0][:12]); a, z = -13, 7; d, pic = border(R, a, a, w - a, h - a, z - a); inner = 2 * (w + h - 4 * z)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -14 {w+28} {h+35}" width="{w+28}" height="{h+35}" role="img" aria-label="{label}">
<defs>{d}{defs}</defs><path d="{steps(a, a+7, w-a, h-a+7, 3.2)}" fill="#1d170e"/><path d="M{a+7} {h-a+6.4}H{w-a-7}" stroke="#6d5a37" stroke-opacity=".6"/>
<rect x="{z}" y="{z}" width="{w-2*z}" height="{h-2*z}" fill="url(#fd)"/>{wall(R, z, z, w-z, h-z, course, .09, cracks)}{hollow(z, z, w-z, h-z)}{inside}{pic}
<rect x="{z}" y="{z}" width="{w-2*z}" height="{h-2*z}" fill="none" stroke="{PALE}" stroke-width="1.600" stroke-linecap="round" stroke-dasharray="60 {inner-60}"><animate attributeName="stroke-dashoffset" values="0;{-inner}" dur="{inner/150:.0f}s" repeatCount="indefinite"/></rect></svg>'''
def tablet(R, x, y, w, h):
    """One raised block: light on its upper edges, shadow under it, a chip or a crack."""
    k = 4; return f'<path d="M{x+2} {y+5}H{x+w+3}V{y+h+5}H{x+2}Z" fill="#000" opacity=".45"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#352c1c"/><path d="M{x} {y}H{x+w}L{x+w-k} {y+k}H{x+k}V{y+h-k}L{x} {y+h}Z" fill="{PALE}" opacity=".17"/><path d="M{x+w} {y}V{y+h}H{x}L{x+k} {y+h-k}H{x+w-k}V{y+k}Z" fill="#000" opacity=".38"/><path d="M{x+w} {y+h}h-13l5 -4l3 -6l5 -3Z" fill="#110d07"/>{crack(R, x+w*R.uniform(.93,.97), y+1, 1.9, h*.45, 1)}{crack(R, x+w*R.uniform(.03,.12), y+h-1, -1.3, h*.22, 1)}'
def naga(x, y, s, heads=7):
    """The naga of the causeways from the front: an odd number of cobras, the middle one tallest, side by side in one hood,
    each with its flame crest; under them the bare, swelling neck with its belly scales. s: its height."""
    half = heads // 2; w = s * 1.02 / heads; hood, faces, dark = "", "", ""
    T = lambda a, px, py, q: (x + math.sin(a) * py + math.cos(a) * px * q, y - s * .2 - math.cos(a) * py + math.sin(a) * px * q)
    for i in sorted(range(-half, half + 1), key=lambda v: -abs(v)):
        a = math.radians(i * 62 / half); L = s * (.8 - .2 * (abs(i) / half) ** 1.4); k = w * (1.12 if i == 0 else 1); p = lambda px, py, q=1: "%s %s" % tuple(n(v) for v in T(a, px * k, L * py, q))
        hood += f'<path d="M{p(-.34,.0)}Q{p(-.6,.35)} {p(-.52,.56)}Q{p(-.66,.68)} {p(-.5,.8)}Q{p(-.42,.87)} {p(-.3,.9)}Q{p(-.24,.98)} {p(0,1.14)}Q{p(.24,.98)} {p(.3,.9)}Q{p(.42,.87)} {p(.5,.8)}Q{p(.66,.68)} {p(.52,.56)}Q{p(.6,.35)} {p(.34,.0)}Z"/>'
        dark += f"M{p(-.3,.6)}Q{p(0,.7)} {p(.3,.6)}M{p(-.16,.5)}H{n(T(a,.16*k,L*.5,1)[0])}M{p(-.16,.4)}L{p(.16,.4)}M{p(-.14,.3)}L{p(.14,.3)}M{p(-.3,.9)}Q{p(0,.86)} {p(.3,.9)}"
        faces += "".join(f'<circle cx="{n(T(a, q*.25*k, L*.755, 1)[0])}" cy="{n(T(a, q*.25*k, L*.755, 1)[1])}" r="{n(max(.55, k*.1))}"/>' for q in (-1, 1))
    neck = f"M{n(x-s*.17)} {n(y)}Q{n(x-s*.1)} {n(y-s*.12)} {n(x-s*.2)} {n(y-s*.3)}Q{n(x)} {n(y-s*.4)} {n(x+s*.2)} {n(y-s*.3)}Q{n(x+s*.1)} {n(y-s*.12)} {n(x+s*.17)} {n(y)}Z"; scales = "".join(f"M{n(x-s*(.1+t*.12))} {n(y-s*t)}Q{n(x)} {n(y-s*t+s*.035)} {n(x+s*(.1+t*.12))} {n(y-s*t)}" for t in (.05, .11, .17, .23))
    return f'<g fill="url(#ng)" stroke="#20180c" stroke-width="{n(max(.5, s*.018))}" stroke-linejoin="round">{hood}<path d="{neck}"/></g><path d="{dark.replace("H", "H")}{scales}" fill="none" stroke="#20180c" stroke-width="{n(max(.45, s*.02))}" stroke-linecap="round"/><g fill="#120d06">{faces}</g>'
NAGA = '<linearGradient id="ng" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d3ab60"/><stop offset="1" stop-color="#6a5430"/></linearGradient>'
def button(name, label, says, ends="arrow", dark=False, folder=ASSETS, size=21):
    """A block with stepped ends and a turning lotus: gilded for a link to follow, bare stone for something to read."""
    R = random.Random(says[:3]); w = width(says, size, .6); L = w + (124 if ends else 96); ink = PALE if dark else "#241b0c"; shape = lambda y, i=0: steps(12 + i, 9 + y + i, L + 8 - i, 59 + y - i, 5)
    tail = f'<path d="M{n(74+w+18)} 34.500h19m-7.500 -7l7.500 7l-7.500 7" fill="none" stroke="{ink}" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round">{turn("0 0;5 0;0 0", 1.8, 0, more=EASE(2))}</path>' if ends else ""
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(L+20)} 74" width="{n(L+20)}" height="74" role="img" aria-label="{label}">
<defs>{STONE}<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b6"/><stop offset=".5" stop-color="#eabf69"/><stop offset="1" stop-color="#c9973f"/></linearGradient><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{.2 if dark else .7}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><path d="{shape(0)}"/></clipPath></defs>
<path d="{shape(7)}" fill="#000" opacity=".5"/><path d="{shape(5)}" fill="{"#1d170e" if dark else "#6e5222"}"/><path d="{shape(0)}" fill="url(#{"p" if dark else "g"})"/>
<g clip-path="url(#c)">{crack(R, L*.8, 9, 1.9, 24, 1)}{crack(R, 40, 59, -1.1, 15, 1)}<path d="M{n(L*.42)} 59l4 -4l5 1l4 3Z" fill="{"#120e08" if dark else "#7a5b26"}"/><path d="M-60 4h34l-18 62h-34z" fill="url(#s)">{turn(f"0 0;{n(L+140)} 0;{n(L+140)} 0", 5, 0, more=' keyTimes="0;.4;1"')}</path></g>
<path d="{shape(0, .8)}" fill="none" stroke="{GOLD if dark else "#fff3cf"}" stroke-width="1.300" stroke-opacity="{.8 if dark else .9}"/><path d="{shape(0, 5)}" fill="none" stroke="{"#000" if dark else "#5c4619"}" stroke-opacity=".5" stroke-width="1.200"/><path d="{shape(1, 5)}" fill="none" stroke="{PALE}" stroke-opacity=".3" stroke-width=".8"/>
<g transform="translate(48 34.500)" fill="{GOLD if dark else "#2b2110"}"><g>{turn("0;360", 30, 0, "rotate")}{"".join(f'<path d="M0 -3C-3.4 -6 -3 -9 0 -12.5C3 -9 3.4 -6 0 -3Z" transform="rotate({a})"/>' for a in range(0, 360, 45))}</g><circle r="2.4"/></g>
<path d="{text(says, 74, 42, size, .6, "start")}" transform="translate(0 1.200)" fill="{"#000" if dark else "#fff3cf"}" opacity=".6"/><path d="{text(says, 74, 42, size, .6, "start")}" fill="{ink}"/>{tail}</svg>''', folder)
