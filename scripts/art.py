"""Draws the pictures of this profile: assets/angkor-banner.svg and the section headers in assets/heads/.
Text becomes outlines, so it looks the same everywhere.
Run: python3 scripts/art.py <Marcellus font file> <Noto Serif Khmer Bold font file>   (needs fonttools; both fonts are SIL Open Font License)"""
import math, os, random, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); R = random.Random(12)
n = lambda v: ("%.1f" % v).rstrip("0").rstrip(".") if "." in "%.1f" % v else "%.1f" % v
P = lambda pts, close=True: "M" + "L".join(n(x) + " " + n(y) for x, y in pts) + ("Z" if close else "")

class Face:
    def __init__(s, file): s.f = TTFont(file); s.g = s.f.getGlyphSet(); s.c = s.f.getBestCmap(); s.u = s.f["head"].unitsPerEm
    def width(s, t, size, gap=0): return sum(s.g[s.c[ord(ch)]].width * size / s.u + gap for ch in t) - gap
    def path(s, t, x, y, size, gap=0, mid=True):
        k = size / s.u; x -= s.width(t, size, gap) / 2 if mid else 0; d = []
        for ch in t:
            g = s.g[s.c[ord(ch)]]; pen = SVGPathPen(s.g, ntos=n); g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); d.append(pen.getCommands()); x += g.width * k + gap
        return "".join(d)
latin, khmer = Face(sys.argv[1]), Face(sys.argv[2])

# ---------------------------------------------------------------- the temple: every part is a list of (points, tone); tones go from far to near
W, H, SHORE, TOP = 1200, 500, 392, -44
FACE, DARK, SIDE, GOLD = "url(#stone)", "#120a0b", "#1d1010", "#ffd58a"
body, lines, lit = [], [], []
def block(pts, fill=FACE): body.append((P(pts), fill))
def edge(pts, w=.8, o=.5): lines.append((P(pts, False), w, o))

def tower(cx, base, w, h, fill=FACE):
    """A lotus-bud tower: nine rings that swell and close, each with a leaf-shaped stone at its corners, and a bud on top."""
    N = 9; prof = lambda t: (1 - t ** 2.05) ** .92 * (1 + .07 * math.sin(math.pi * min(1, t * 2.4)))
    top = h * .86; y = base
    for i in range(N):
        t0, t1 = i / N, (i + 1) / N; a, b = w / 2 * prof(t0), w / 2 * prof(t0 + (t1 - t0) * .72); h0 = top * (1.22 - .44 * t0) / N; y1 = y - h0
        block([(cx - a, y), (cx - a * 1.03, y - h0 * .16), (cx - b, y - h0 * .3), (cx - b * .97, y1), (cx + b * .97, y1), (cx + b, y - h0 * .3), (cx + a * 1.03, y - h0 * .16), (cx + a, y)], fill)
        s = max(1.6, w * .062 * (1 - t0 * .55)); k = h0 * 1.05                                        # the leaf stones
        for q in (-1, -.62, -.3, .3, .62, 1):
            x = cx + q * (a * .97 if abs(q) == 1 else a); block([(x - s, y - h0 * .2), (x - s * .7, y - k * .62), (x + q * s * .3, y - k * 1.12), (x + s * .7, y - k * .62), (x + s, y - h0 * .2)], fill)
        c = a * .24; block([(cx - c, y), (cx - c, y - h0 * .62), (cx, y - h0 * 1.22), (cx + c, y - h0 * .62), (cx + c, y)], SIDE)      # the false window in the middle
        edge([(cx - c, y - h0 * .62), (cx, y - h0 * 1.22), (cx + c, y - h0 * .62)], .7, .42); edge([(cx - a * 1.03, y - h0 * .16), (cx + a * 1.03, y - h0 * .16)], .7, .5 - .2 * t0)
        lit.append(P([(cx + a * 1.03, y - h0 * .16), (cx + b, y - h0 * .3), (cx + b * .97, y1)], False)); lit.append(P([(cx - a * 1.03, y - h0 * .16), (cx - b, y - h0 * .3), (cx - b * .97, y1)], False)); y = y1
    r = w * .1; body.append((f"M{n(cx-r*1.5)} {n(y+1)}Q{n(cx-r*1.7)} {n(y-h*.035)} {n(cx-r*.5)} {n(y-h*.06)}Q{n(cx-r*.7)} {n(y-h*.09)} {n(cx)} {n(y-h*.16)}Q{n(cx+r*.7)} {n(y-h*.09)} {n(cx+r*.5)} {n(y-h*.06)}Q{n(cx+r*1.7)} {n(y-h*.035)} {n(cx+r*1.5)} {n(y+1)}Z", fill))

def gable(cx, y, w, h, door=True):
    """A porch: a roof like a flame, its two ends turned up, and a doorway under it."""
    a = w / 2; body.append((f"M{n(cx-a*1.16)} {n(y-h*.42)}Q{n(cx-a*1.1)} {n(y-h*.62)} {n(cx-a*.66)} {n(y-h*.66)}Q{n(cx-a*.42)} {n(y-h*.86)} {n(cx)} {n(y-h)}Q{n(cx+a*.42)} {n(y-h*.86)} {n(cx+a*.66)} {n(y-h*.66)}Q{n(cx+a*1.1)} {n(y-h*.62)} {n(cx+a*1.16)} {n(y-h*.42)}L{n(cx+a)} {n(y-h*.44)}V{n(y)}H{n(cx-a)}V{n(y-h*.44)}Z", FACE))
    lines.append((f"M{n(cx-a*1.16)} {n(y-h*.42)}Q{n(cx-a*1.1)} {n(y-h*.62)} {n(cx-a*.66)} {n(y-h*.66)}Q{n(cx-a*.42)} {n(y-h*.86)} {n(cx)} {n(y-h)}Q{n(cx+a*.42)} {n(y-h*.86)} {n(cx+a*.66)} {n(y-h*.66)}Q{n(cx+a*1.1)} {n(y-h*.62)} {n(cx+a*1.16)} {n(y-h*.42)}", 1, .75))
    lines.append((f"M{n(cx-a*.6)} {n(y-h*.5)}Q{n(cx-a*.3)} {n(y-h*.72)} {n(cx)} {n(y-h*.8)}Q{n(cx+a*.3)} {n(y-h*.72)} {n(cx+a*.6)} {n(y-h*.5)}Z", .6, .4))
    if door:
        block([(cx - a * .34, y), (cx - a * .34, y - h * .36), (cx + a * .34, y - h * .36), (cx + a * .34, y)], "url(#door)")
        for q in (-.82, -.52, .52, .82): edge([(cx + q * a, y), (cx + q * a, y - h * .42)], 1, .4)

def gallery(x0, x1, y, roof, wall, step):
    """A long hall: a curved roof with its tiles and a comb along the top, over a row of pillars with the light behind them."""
    body.append((f"M{n(x0-4)} {n(y-wall)}Q{n(x0+2)} {n(y-wall-roof*.95)} {n(x0+roof*.9)} {n(y-wall-roof)}H{n(x1-roof*.9)}Q{n(x1-2)} {n(y-wall-roof*.95)} {n(x1+4)} {n(y-wall)}Z", FACE)); block([(x0, y), (x0, y - wall), (x1, y - wall), (x1, y)], "url(#hall)")
    comb = "".join(f"M{n(x)} {n(y-wall-roof)}l1.5 -3.4l1.5 3.4" for x in frange(x0 + roof, x1 - roof, 5)); body.append((comb, DARK)); edge([(x0 + roof * .9, y - wall - roof), (x1 - roof * .9, y - wall - roof)], .8, .6); edge([(x0 - 4, y - wall), (x1 + 4, y - wall)], 1.1, .7)
    lines.append(("".join(f"M{n(x)} {n(y-wall-roof+1)}V{n(y-wall-1)}" for x in frange(x0 + roof * .9, x1 - roof * .9, 4)), .5, .16)); body.append(("".join(f"M{n(x)} {n(y-wall)}h{n(step*.46)}v{n(wall)}h{n(-step*.46)}Z" for x in frange(x0, x1 - step * .4, step)), DARK))

def frange(a, b, s):
    while a < b: yield a; a += s
def terrace(x0, x1, y, h, k=5): block([(x0 - k, y), (x0, y - h), (x1, y - h), (x1 + k, y)], SIDE); [edge([(x0 - k * i / 3, y - h + h * i / 3), (x1 + k * i / 3, y - h + h * i / 3)], .7, .5 - .12 * i) for i in range(3)]

C = 600
for q in (-1, 1): tower(C + q * 98, 286, 58, 92, "url(#far)")                                         # the two towers behind
terrace(C - 176, C + 176, 330, 18, 10); gallery(C - 170, C + 170, 312, 11, 15, 7)                      # the top floor
block([(C - 40, 292), (C - 34, 262), (C + 34, 262), (C + 40, 292)]); tower(C, 266, 84, 168)            # the middle tower
for q in (-1, 1): block([(C + q * 176, 306), (C + q * 172, 276), (C + q * 128, 276), (C + q * 124, 306)]); tower(C + q * 150, 280, 66, 122); gable(C + q * 150, 312, 34, 34)
gable(C, 312, 54, 50)
terrace(C - 260, C + 260, 356, 14, 8); gallery(C - 254, C + 254, 342, 10, 13, 7); [gable(C + q * 246, 342, 30, 32) for q in (-1, 1)]    # the second floor
block([(C - 24, 356), (C - 15, 312), (C + 15, 312), (C + 24, 356)], SIDE); [edge([(C - 24 + i * .82, 356 - i * 4), (C + 24 - i * .82, 356 - i * 4)], .7, .45) for i in range(11)]   # the steep stairs
terrace(C - 420, C + 420, SHORE, 9, 8); gallery(C - 412, C + 412, SHORE - 9, 12, 17, 8)                # the long outer hall
for q in (-1, 1): gable(C + q * 400, SHORE - 9, 40, 42); gable(C + q * 74, SHORE - 9, 38, 40); gable(C + q * 236, SHORE - 9, 26, 34)
gable(C, SHORE - 9, 72, 62); block([(C - 30, SHORE), (C - 22, SHORE - 9), (C + 22, SHORE - 9), (C + 30, SHORE)], DARK)
temple = "".join(f'<path d="{d}" fill="{f}"/>' for d, f in body) + f'<path d="{"".join(lit)}" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-opacity=".8" stroke-linecap="round"/>' + "".join(f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-opacity="{o:.2f}"/>' for d, w, o in lines)

# ---------------------------------------------------------------- trees: a soft row of leaves, and the sugar palms
def bushes(x0, x1, y, h, fill):
    d = f"M{n(x0)} {n(y-h*.4)}V{n(y)}H{n(x1)}V{n(y-h*.4)}Z"; x = x0
    while x < x1:
        top = h * (.5 + .5 * math.sin(math.pi * min(1, max(.1, (x - x0 + 40) / (x1 - x0 + 80))))) * R.uniform(.7, 1.05)
        for k in range(4): q = h * R.uniform(.13, .24); cx, cy = x + R.uniform(-9, 9), y - top + q + k * h * .17; d += f"M{n(cx-q)} {n(cy)}a{n(q)} {n(q*.86)} 0 1 0 {n(q*2)} 0a{n(q)} {n(q*.86)} 0 1 0 {n(-q*2)} 0Z"
        x += h * .2
    return f'<path d="{d}" fill="{fill}"/>'
def palm(x, y, h, r, lean, fill="#0c0708"):
    tx, ty = x + lean, y - h; d = f"M{n(x-r*.1)} {n(y)}Q{n(x+lean*.2-r*.08)} {n(y-h*.55)} {n(tx-r*.05)} {n(ty)}L{n(tx+r*.05)} {n(ty)}Q{n(x+lean*.2+r*.1)} {n(y-h*.55)} {n(x+r*.12)} {n(y)}Z"; fans = ""
    for j, a in enumerate(list(range(-205, 40, 22)) + [-150, -95, -40, 62, 118]):
        inner = j >= 12; a = math.radians(a + R.uniform(-8, 8)); L = r * (R.uniform(.16, .3) if inner else R.uniform(.5, .72)) * (1 if math.sin(a) < .5 else .8); fx, fy = tx + math.cos(a) * L, ty + math.sin(a) * L; fans += f"M{n(tx)} {n(ty)}L{n(fx)} {n(fy)}"; pts = []; s = r * R.uniform(.38, .47)
        for i in range(17): b = a + math.radians(-100 + i * 12.5); q = s * (R.uniform(.92, 1.08) if i % 2 == 0 else .6); pts.append((fx + math.cos(b) * q, fy + math.sin(b) * q))
        d += P([(fx, fy)] + pts)
    return f'<g><path d="{d}" fill="{fill}"/><path d="{fans}" stroke="{fill}" stroke-width="{n(r*.05)}"/><animateTransform attributeName="transform" type="rotate" values="-.5 {n(x)} {n(y)};.6 {n(x)} {n(y)};-.5 {n(x)} {n(y)}" dur="{R.uniform(6,9):.1f}s" repeatCount="indefinite"/></g>'
def lotus(x, y, s, c="#f7a8b8"):
    leaf = lambda dx, h, w: f"M{n(x)} {n(y)}Q{n(x+dx*.6-w)} {n(y-h*.6)} {n(x+dx)} {n(y-h)}Q{n(x+dx*.6+w)} {n(y-h*.5)} {n(x)} {n(y)}Z"
    return f'<path d="{leaf(-s*1.15,s*.5,s*.2)}{leaf(s*1.15,s*.5,s*.2)}" fill="{c}" fill-opacity=".62"/><path d="{leaf(-s*.72,s*.9,s*.26)}{leaf(s*.72,s*.9,s*.26)}" fill="{c}" fill-opacity=".85"/><path d="{leaf(0,s*1.2,s*.4)}" fill="#ffd3d8"/>'
def pad(x, y, r, o=1): return f'<path d="M{n(x)} {n(y)}L{n(x+r)} {n(y-r*.1)}A{n(r)} {n(r*.27)} 0 1 1 {n(x+r*.8)} {n(y-r*.17)}Z" fill="#17201a" stroke="#d9a441" stroke-opacity=".45" stroke-width=".8" opacity="{o}"/>'

stars = "".join("" if y < 92 and abs((x := R.uniform(20, W - 20)) - C) < 250 else f'<circle cx="{n(x if y < 92 else R.uniform(20,W-20))}" cy="{n(y)}" r="{n(R.uniform(.5,1.4))}" opacity="{1-y/210:.2f}">' + (f'<animate attributeName="opacity" values="{1-y/210:.2f};.1;{1-y/210:.2f}" dur="{R.uniform(2.4,5):.1f}s" begin="{R.uniform(0,4):.1f}s" repeatCount="indefinite"/>' if i % 2 else "") + "</circle>" for i, y in enumerate(R.uniform(TOP + 8, 190) for _ in range(110)))
clouds = "".join(f'<path d="M{n(x)} {n(y)}q{n(w*.25)} {n(-t)} {n(w*.5)} {n(-t*.6)}t{n(w*.5)} {n(t*.6)}q{n(-w*.3)} {n(t*.7)} {n(-w*.55)} {n(t*.4)}t{n(-w*.45)} {n(-t*.4)}Z" fill="{c}" opacity="{o}"><animateTransform attributeName="transform" type="translate" values="0 0;{m} 0;0 0" dur="{s}s" repeatCount="indefinite"/></path>' for x, y, w, t, c, o, m, s in [(30, 238, 330, 11, "#ff9d57", .5, 26, 38), (150, 268, 270, 8, "#ffc987", .55, -20, 31), (820, 226, 340, 12, "#ff8a4a", .45, -28, 42), (760, 262, 300, 8, "#ffd08c", .5, 22, 35), (930, 292, 260, 7, "#ffe0ac", .5, -16, 29), (10, 300, 220, 6, "#ffe0ac", .45, 18, 33)])
def bird(x, y, s, d):
    up, dn = (f"M{n(-s)} {n(-s*k)}Q{n(-s*.45)} {n(-s*k*.95-s*.1)} 0 0Q{n(s*.45)} {n(-s*k*.95-s*.1)} {n(s)} {n(-s*k)}" for k in (.62, -.2))
    return f'<g transform="translate({x} {y})"><path fill="none" stroke="#1a0d10" stroke-width="{n(s*.19)}" stroke-linecap="round" d="{up}"><animate attributeName="d" values="{up};{dn};{up}" dur="{d}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;60 -16;130 -10" dur="{d*22:.0f}s" repeatCount="indefinite"/></path></g>'
birds = "".join(bird(*b) for b in [(286, 206, 9, 1.1), (314, 196, 7, .9), (338, 212, 6, 1.0), (262, 222, 6, 1.2), (878, 190, 7, 1.0), (902, 200, 5.5, .9)])
glints = "".join(f'<path d="M{n(x-w/2)} {n(y)}h{n(w)}" stroke="{c}" stroke-width="{n(1+ (y-SHORE)*.012)}" stroke-linecap="round" opacity="0"><animate attributeName="opacity" values="0;{o:.2f};0" dur="{R.uniform(2.6,5.4):.1f}s" begin="{R.uniform(0,5):.1f}s" repeatCount="indefinite"/></path>' for x, y, w, c, o in [(C + R.gauss(0, 1) * (40 + (y - SHORE) * 1.5), y, R.uniform(14, 70), "#ffe6ae", R.uniform(.5, .95)) for y in (R.uniform(SHORE + 6, H - 8) for _ in range(46))] + [(R.uniform(40, W - 40), y, R.uniform(20, 90), "#ffb765", R.uniform(.2, .45)) for y in (R.uniform(SHORE + 6, H - 8) for _ in range(40))])
ripples = "".join(f'<path d="M0 {n(y)}H{W}" stroke="#0b0709" stroke-width="{n(.8+(y-SHORE)*.02)}" opacity=".34"><animateTransform attributeName="transform" type="translate" values="0 0;0 {n(2+(y-SHORE)*.03)};0 0" dur="{R.uniform(3,5):.1f}s" repeatCount="indefinite"/></path>' for y in [SHORE + 4 + i ** 1.45 * 1.9 for i in range(17)])
flies = "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(R.uniform(1.1,2))}" fill="#ffe3a1" opacity="0"><animate attributeName="opacity" values="0;.95;0" dur="{(d:=R.uniform(4,8)):.1f}s" begin="{(b:=R.uniform(0,6)):.1f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{n(R.uniform(-30,30))} {n(R.uniform(-34,-12))}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>' for x, y in [(R.choice([R.uniform(30, 330), R.uniform(870, 1170)]), R.uniform(330, 470)) for _ in range(22)])
trees = bushes(-20, 230, SHORE + 1, 62, "#2a1413") + bushes(970, 1220, SHORE + 1, 62, "#2a1413") + bushes(-30, 176, SHORE + 2, 40, "#130a0b") + bushes(1024, 1230, SHORE + 2, 40, "#130a0b")
palms = palm(92, SHORE + 2, 186, 40, 12) + palm(150, SHORE + 2, 132, 32, -8) + palm(38, SHORE + 2, 118, 29, -5) + palm(1106, SHORE + 2, 190, 41, -10) + palm(1050, SHORE + 2, 136, 32, 9) + palm(1164, SHORE + 2, 122, 30, 6)
flowers = "".join(pad(*p) for p in [(70, 474, 44), (150, 488, 38), (214, 466, 26, .9), (18, 452, 24, .85), (1128, 476, 46), (1050, 489, 36), (988, 465, 25, .9), (1184, 453, 24, .85), (300, 484, 22, .8), (905, 485, 22, .8)]) + "".join(lotus(*l) for l in [(80, 470, 20), (160, 485, 15), (1118, 472, 21), (1056, 486, 14), (214, 463, 10), (990, 462, 10)])

# the line under the name: typed, held, wiped, then the next one
SAYS, SIZE, GAP = ["Full-stack software engineer", "Web, mobile and 3D", "Turning ideas into products", "Clean architecture, fast apps", "Always learning something new"], 17, 5
steps, clock = [], 0
for i, t in enumerate(x.upper() for x in SAYS):
    full = latin.width(t, SIZE, GAP); at = [0] + [latin.width(t[:k], SIZE, GAP) + GAP / 2 for k in range(1, len(t) + 1)]
    for w_ in at: steps.append((clock, i, w_, full)); clock += .07
    clock += 2.4
    for w_ in at[-2::-1]: steps.append((clock, i, w_, full)); clock += .025
    clock += .35
def frames(value):
    out = []
    for q in steps:
        v = n(value(*q[1:]))
        if not out or out[-1][1] != v: out.append((q[0], v))
    return f'values="{";".join(v for _, v in out)}" keyTimes="{";".join("0" if t == 0 else ("%.4f" % (t / clock)).lstrip("0") for t, _ in out)}" calcMode="discrete" dur="{clock:.2f}s" repeatCount="indefinite"'
typing = "".join(f'<clipPath id="t{i}"><rect x="{n(C-latin.width(t.upper(),SIZE,GAP)/2-4)}" y="44" height="32" width="{0 if i else 700}"><animate attributeName="width" {frames(lambda j, w_, full: (w_ + 4 if j == i and w_ else 0))}/></rect></clipPath><path clip-path="url(#t{i})" d="{latin.path(t.upper(), C, 66, SIZE, GAP)}" fill="#ffe3b0"/>' for i, t in enumerate(SAYS))
typing += f'<rect x="{n(C+latin.width(SAYS[0].upper(),SIZE,GAP)/2+4)}" y="50" width="2" height="19" fill="#ffc965"><animate attributeName="x" {frames(lambda j, w_, full: C - full / 2 + w_ + 2)}/><animate attributeName="opacity" values="1;0" keyTimes="0;.5" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>'

banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H-TOP}" width="{W}" height="{H-TOP}" role="img" aria-label="Hey, I'm Raksa. Full-stack software engineer. Angkor Wat at sunrise.">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a14"/><stop offset=".3" stop-color="#1b1526"/><stop offset=".52" stop-color="#542327"/><stop offset=".72" stop-color="#b94f27"/><stop offset=".88" stop-color="#f59a3e"/><stop offset="1" stop-color="#ffd98d"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0a04a"/><stop offset=".3" stop-color="#9a4226"/><stop offset=".7" stop-color="#3a1a20"/><stop offset="1" stop-color="#0d0a12"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#ffe7ad" stop-opacity=".95"/><stop offset=".3" stop-color="#ffb14e" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a2c" stop-opacity="0"/></radialGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fffbe8"/><stop offset=".7" stop-color="#ffe9b0"/><stop offset="1" stop-color="#ffc965"/></radialGradient>
<linearGradient id="stone" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="{SHORE}"><stop offset="0" stop-color="#4b241a"/><stop offset=".5" stop-color="#321813"/><stop offset="1" stop-color="#1c0e0e"/></linearGradient>
<linearGradient id="far" gradientUnits="userSpaceOnUse" x1="0" y1="180" x2="0" y2="300"><stop offset="0" stop-color="#7d3b23"/><stop offset="1" stop-color="#5a2a1d"/></linearGradient>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e2c18"/><stop offset="1" stop-color="#e08a37"/></linearGradient><linearGradient id="door" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb552"/><stop offset="1" stop-color="#ffe9b3"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset="1" stop-color="#f0b957"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="{SHORE}" x2="0" y2="{H}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="{SHORE}" width="{W}" height="{H-SHORE}"><rect y="{SHORE}" width="{W}" height="{H-SHORE}" fill="url(#fade)"/></mask>
<filter id="b" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="3"/></filter><filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter><clipPath id="card"><rect y="{TOP}" width="{W}" height="{H-TOP}" rx="22"/></clipPath><clipPath id="up"><rect y="{TOP}" width="{W}" height="{SHORE-TOP}"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect y="{TOP}" width="{W}" height="{SHORE+2-TOP}" fill="url(#sky)"/><g fill="#fff3d6">{stars}</g>
<g clip-path="url(#up)"><circle cx="{C}" cy="262" r="330" fill="url(#halo)"><animate attributeName="r" values="318;350;318" dur="8s" repeatCount="indefinite"/></circle><circle cx="{C}" cy="238" r="92" fill="url(#sun)"/></g>
<g filter="url(#b)">{clouds}</g>{birds}{trees}
<g id="temple">{temple}</g><g id="palms">{palms}</g>
<rect y="{SHORE}" width="{W}" height="{H-SHORE}" fill="url(#water)"/>
<g mask="url(#m)"><g transform="translate(0 {n(SHORE*1.5)}) scale(1 -.5)"><circle cx="{C}" cy="238" r="92" fill="#ffdf9a"/>{trees}<use href="#temple"/><use href="#palms"/></g></g>
{ripples}{glints}<path d="M0 {SHORE}H{W}" stroke="#0c0708" stroke-width="3"/><path d="M0 {SHORE+2}H{W}" stroke="{GOLD}" stroke-opacity=".35"/>
{flowers}{flies}
<path d="{latin.path("Hey, I’m Raksa", C, 32, 64, 1)}" fill="#070a14" opacity=".75" filter="url(#sh)"/><path d="{latin.path("Hey, I’m Raksa", C, 32, 64, 1)}" fill="url(#title)"/>
{typing}
<rect x="1" y="{TOP+1}" width="{W-2}" height="{H-TOP-2}" rx="21" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>
</g></svg>'''
open(os.path.join(OUT, "angkor-banner.svg"), "w").write(banner)

# ---------------------------------------------------------------- section headers: a carved beam with a lotus medal, its number in Khmer
os.makedirs(os.path.join(OUT, "heads"), exist_ok=True)
for i, t in enumerate(["About", "Stack", "Work", "Stats", "Contact"], 1):
    w = latin.width(t.upper(), 30, 5); L = 74 + w + 40; X = (760 - L) / 2; Y = 45; x0, x1 = X + 30, X + L; mx = X + 34
    end = lambda x, s: f"M{n(x)} {Y}q{8*s} -9 {22*s} 0q{-14*s} 9 {-22*s} 0ZM{n(x+30*s)} {Y}l{4*s} -3.4l{4*s} 3.4l{-4*s} 3.4Z"
    petals = "".join(f'<path d="M0 -20C-9.5 -26 -8 -33 0 -40C8 -33 9.5 -26 0 -20Z" transform="translate({n(mx)} {Y}) rotate({a})"/>' for a in range(0, 360, 30))
    open(os.path.join(OUT, "heads", f"{i}-{t.lower()}.svg"), "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 90" width="760" height="90" role="img" aria-label="{i}. {t}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b8"/><stop offset="1" stop-color="#e0a03c"/></linearGradient><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a1c"/><stop offset=".5" stop-color="#341712"/><stop offset="1" stop-color="#1a0c0d"/></linearGradient>
<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="{n(X-8)}" y2="0"><stop offset="0" stop-color="#d9992f" stop-opacity="0"/><stop offset="1" stop-color="#d9992f"/></linearGradient><linearGradient id="r" gradientUnits="userSpaceOnUse" x1="740" y1="0" x2="{n(x1+8)}" y2="0"><stop offset="0" stop-color="#d9992f" stop-opacity="0"/><stop offset="1" stop-color="#d9992f"/></linearGradient></defs>
<path d="M20 {Y}H{n(X-46)}" stroke="url(#l)" stroke-width="1.6"/><path d="M740 {Y}H{n(x1+48)}" stroke="url(#r)" stroke-width="1.6"/><path d="{end(X-8,-1)}{end(x1+10,1)}" fill="#d9992f"/>
<path d="M{n(x0)} 18H{n(x1-12)}Q{n(x1-10)} 28 {n(x1)} 30V60Q{n(x1-10)} 62 {n(x1-12)} 72H{n(x0)}Z" fill="url(#p)" stroke="#e0a03c" stroke-width="2"/><path d="M{n(x0)} 24H{n(x1-17)}Q{n(x1-14)} 32 {n(x1-6)} 34.5V55.5Q{n(x1-14)} 58 {n(x1-17)} 66H{n(x0)}" fill="none" stroke="#ffd58a" stroke-opacity=".4"/>
<g fill="#8f3a22" stroke="#ffd58a" stroke-width="1.3">{petals}</g><circle cx="{n(mx)}" cy="{Y}" r="22" fill="#1a0c0d" stroke="url(#g)" stroke-width="2.4"/><path d="{khmer.path(chr(0x17e0+i), mx, Y+8.5, 25)}" fill="url(#g)"/>
<path d="{latin.path(t.upper(), X+90, Y+10.5, 30, 5, False)}" fill="url(#g)"/></svg>''')
print({f: os.path.getsize(os.path.join(OUT, f)) for f in ("angkor-banner.svg", "heads/1-about.svg")})
