"""Draws the pictures of this profile into assets/: the banner, the section headers, the About picture and the button.
Run: python3 scripts/art.py   (plain Python, nothing to install; the stats are scripts/stats.py)"""
import base64, math, os, random
from pen import ASSETS, BRONZE, DEEP, EASE, GOLD as GILT, HERE, INK, PALE, n, shine, text, turn, width, write

R = random.Random(12)
P = lambda pts, close=True: "M" + "L".join(n(x) + " " + n(y) for x, y in pts) + ("Z" if close else "")

# ---------------------------------------------------------------- the temple: every part is a list of (points, tone); tones go from far to near
W, H, SHORE, TOP = 1200, 500, 392, -44
FACE, DARK, SIDE, GOLD = "url(#stone)", "#0f0d0a", "#1a160f", "#f5d28a"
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
mirror = {}
for d, f in body: mirror[f] = mirror.get(f, "") + d
mirror = "".join(f'<path d="{d}" fill="{f}"/>' for f, d in mirror.items())
temple = "".join(f'<path d="{d}" fill="{f}"/>' for d, f in body) + f'<path d="{"".join(lit)}" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-opacity=".8" stroke-linecap="round"/>' + "".join(f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-opacity="{o:.2f}"/>' for d, w, o in lines)

# ---------------------------------------------------------------- trees: a soft row of leaves, and the sugar palms
def bushes(x0, x1, y, h, fill):
    d = f"M{n(x0)} {n(y-h*.4)}V{n(y)}H{n(x1)}V{n(y-h*.4)}Z"; x = x0
    while x < x1:
        top = h * (.5 + .5 * math.sin(math.pi * min(1, max(.1, (x - x0 + 40) / (x1 - x0 + 80))))) * R.uniform(.7, 1.05)
        for k in range(4): q = h * R.uniform(.13, .24); cx, cy = x + R.uniform(-9, 9), y - top + q + k * h * .17; d += f"M{n(cx-q)} {n(cy)}a{n(q)} {n(q*.86)} 0 1 0 {n(q*2)} 0a{n(q)} {n(q*.86)} 0 1 0 {n(-q*2)} 0Z"
        x += h * .2
    return f'<path d="{d}" fill="{fill}"/>'
def palm(x, y, h, r, lean, fill="#0b0d0a"):
    tx, ty = x + lean, y - h; d = f"M{n(x-r*.1)} {n(y)}Q{n(x+lean*.2-r*.08)} {n(y-h*.55)} {n(tx-r*.05)} {n(ty)}L{n(tx+r*.05)} {n(ty)}Q{n(x+lean*.2+r*.1)} {n(y-h*.55)} {n(x+r*.12)} {n(y)}Z"; fans = ""
    for j, a in enumerate(list(range(-205, 40, 22)) + [-150, -95, -40, 62, 118]):
        inner = j >= 12; a = math.radians(a + R.uniform(-8, 8)); L = r * (R.uniform(.16, .3) if inner else R.uniform(.5, .72)) * (1 if math.sin(a) < .5 else .8); fx, fy = tx + math.cos(a) * L, ty + math.sin(a) * L; fans += f"M{n(tx)} {n(ty)}L{n(fx)} {n(fy)}"; pts = []; s = r * R.uniform(.38, .47)
        for i in range(17): b = a + math.radians(-100 + i * 12.5); q = s * (R.uniform(.92, 1.08) if i % 2 == 0 else .6); pts.append((fx + math.cos(b) * q, fy + math.sin(b) * q))
        d += P([(fx, fy)] + pts)
    return f'<g><path d="{d}" fill="{fill}"/><path d="{fans}" stroke="{fill}" stroke-width="{n(r*.05)}"/><animateTransform attributeName="transform" type="rotate" values="-.5 {n(x)} {n(y)};.6 {n(x)} {n(y)};-.5 {n(x)} {n(y)}" dur="{R.uniform(6,9):.1f}s" repeatCount="indefinite"/></g>'
def lotus(x, y, s, c="#f2a3b5", t=0):
    """A lotus: its petals open and close a little."""
    leaf = lambda dx, h, w: f"M0 0Q{n(dx*.6-w)} {n(-h*.6)} {n(dx)} {n(-h)}Q{n(dx*.6+w)} {n(-h*.5)} 0 0Z"
    def pair(dx, h, w, o): return "".join(f'<path d="{leaf(q*dx,h,w)}" fill="{c}" fill-opacity="{o}">{turn(f"0;{q*9};0", 5.5, t, "rotate", EASE(2))}</path>' for q in (-1, 1))
    return f'<g transform="translate({n(x)} {n(y)})">{pair(s*1.15,s*.5,s*.2,.62)}{pair(s*.72,s*.9,s*.26,.85)}<path d="{leaf(0,s*1.2,s*.4)}" fill="#ffd9dd"/></g>'
def pad(x, y, r): return f'<path d="M{n(x)} {n(y)}L{n(x+r)} {n(y-r*.1)}A{n(r)} {n(r*.27)} 0 1 1 {n(x+r*.8)} {n(y-r*.17)}Z" fill="#1a2a1e" stroke="{GILT}" stroke-opacity=".5" stroke-width=".9"/>'
def raft(x, y, r, flower=0):
    """A leaf, with or without its flower, riding the water: it drifts, bobs, and rings open around it."""
    t, d = -R.uniform(0, 9), R.uniform(8, 12); a = R.uniform(9, 20) * R.choice((-1, 1)); rings = "".join(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(r)}" ry="{n(r*.27)}" fill="none" stroke="{PALE}" stroke-width="1" opacity="0"><animate attributeName="rx" values="{n(r)};{n(r*1.75)}" dur="6s" begin="{t+3*k:.1f}s" repeatCount="indefinite"/><animate attributeName="ry" values="{n(r*.27)};{n(r*.48)}" dur="6s" begin="{t+3*k:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.34;0" dur="6s" begin="{t+3*k:.1f}s" repeatCount="indefinite"/></ellipse>' for k in (0, 1))
    return f'<g>{turn(f"0 0;{n(a)} 2.5;{n(a*.3)} -1.5;0 0", d, t, more=EASE(3))}{rings}<g>{turn(f"-2.2 {n(x)} {n(y)};2.2 {n(x)} {n(y)};-2.2 {n(x)} {n(y)}", d * .45, t, "rotate", EASE(2))}{pad(x, y, r)}{lotus(x + r * .1, y - r * .06, flower, t=t) if flower else ""}</g></g>'
def petal(y, s, dur, begin, back=False):
    """A loose petal carried all the way across."""
    a, b = (W + 30, -30) if back else (-30, W + 30); return f'<g>{turn(f"{a} {y};{b} {y+R.uniform(-6,6):.0f}", dur, begin)}<path d="M{-s} 0Q{n(-s*.2)} {n(-s*.8)} {s} {n(-s*.25)}Q{n(s*.3)} {n(s*.45)} {-s} 0Z" fill="#f2a3b5">{turn("0 -1.5;0 1.5;0 -1.5", 3, begin, more=EASE(2))}</path></g>'

stars = "".join("" if y < 92 and abs((x := R.uniform(20, W - 20)) - C) < 250 else f'<circle cx="{n(x if y < 92 else R.uniform(20,W-20))}" cy="{n(y)}" r="{n(R.uniform(.5,1.4))}" opacity="{1-y/210:.2f}">' + (f'<animate attributeName="opacity" values="{1-y/210:.2f};.1;{1-y/210:.2f}" dur="{R.uniform(2.4,5):.1f}s" begin="{R.uniform(0,4):.1f}s" repeatCount="indefinite"/>' if i % 2 else "") + "</circle>" for i, y in enumerate(R.uniform(TOP + 8, 190) for _ in range(110)))
clouds = "".join(f'<path d="M{n(x)} {n(y)}q{n(w*.25)} {n(-t)} {n(w*.5)} {n(-t*.6)}t{n(w*.5)} {n(t*.6)}q{n(-w*.3)} {n(t*.7)} {n(-w*.55)} {n(t*.4)}t{n(-w*.45)} {n(-t*.4)}Z" fill="{c}" opacity="{o}"><animateTransform attributeName="transform" type="translate" values="0 0;{m} 0;0 0" dur="{s}s" repeatCount="indefinite"/></path>' for x, y, w, t, c, o, m, s in [(30, 238, 330, 11, "#e6bf72", .5, 26, 38), (150, 268, 270, 8, "#f4dda4", .5, -20, 31), (820, 226, 340, 12, "#d9b062", .5, -28, 42), (760, 262, 300, 8, "#f4dda4", .5, 22, 35), (930, 292, 260, 7, "#ffe0ac", .5, -16, 29), (10, 300, 220, 6, "#ffe0ac", .45, 18, 33)])
def bird(s, d, t):
    """A crane seen from the side of the sky: two wings that beat, and a body."""
    wing = lambda k: "".join(f"M0 0Q{n(q*s*.42)} {n(-s*(k*.75+.2))} {n(q*s)} {n(-s*k)}Q{n(q*s*.5)} {n(-s*(k*.55-.02))} 0 {n(s*.16)}Z" for q in (-1, 1))
    up, mid, dn = wing(.72), wing(.12), wing(-.42)
    return f'<path fill="#14110b" d="{up}"><animate attributeName="d" values="{up};{mid};{dn};{mid};{up}" dur="{d}s" begin="{t}s" repeatCount="indefinite"/></path><ellipse cx="{n(s*.08)}" cy="{n(s*.1)}" rx="{n(s*.34)}" ry="{n(s*.1)}" fill="#14110b"/>'
def flock(y, s, count, dur, begin, back=False):
    """They cross the whole sky in a V, rising and sinking a little on the way, then come round again."""
    a, b, q = (W + 120, -120, 1) if back else (-120, W + 120, -1); each = "".join(f'<g transform="translate({n(q*((k+1)//2)*s*2.5)} {n((k+1)//2*s*(1.15 if k%2 else -1.15)+ (k%3)*s*.2)})">{bird(s*R.uniform(.88,1.06), round(R.uniform(.85,1.15),2), round(-R.uniform(0,1),2))}</g>' for k in range(count))
    return f'<g>{turn(f"{a} {y};{n(a+(b-a)*.3)} {y-22};{n(a+(b-a)*.62)} {y+8};{b} {y-26}", dur, begin)}{each}</g>'
birds = flock(214, 12.5, 5, 34, -9) + flock(176, 8, 4, 47, -30, True) + flock(250, 9, 3, 41, -33) + flock(148, 5, 3, 58, -12)
glints = "".join(f'<path d="M{n(x-w/2)} {n(y)}h{n(w)}" stroke="{c}" stroke-width="{n(1+ (y-SHORE)*.012)}" stroke-linecap="round" opacity="0"><animate attributeName="opacity" values="0;{o:.2f};0" dur="{(d:=R.uniform(2.6,5.4)):.1f}s" begin="{(b:=-R.uniform(0,5)):.1f}s" repeatCount="indefinite"/>{turn(f"-7 0;7 0", d, b)}</path>' for x, y, w, c, o in [(C + R.gauss(0, 1) * (36 + (y - SHORE) * 1.3), y, R.uniform(14, 66), "#fff3cf", R.uniform(.5, .95)) for y in (R.uniform(SHORE + 6, H - 8) for _ in range(40))] + [(R.uniform(40, W - 40), y, R.uniform(20, 90), GILT, R.uniform(.2, .5)) for y in (R.uniform(SHORE + 6, H - 8) for _ in range(26))])
def wave(y, a, L, dur, c, o, w):
    """A line of small waves that runs along without a seam: it moves by exactly one wave."""
    d = f"M{-L} {n(y)}" + f"q{n(L/4)} {n(-a)} {n(L/2)} 0t{n(L/2)} 0" + f"t{n(L/2)} 0" * (2 * int(W / L + 2)); return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}">{turn(f"0 0;{L if y % 2 < 1 else -L} 0", dur, 0)}</path>'
ripples = "".join(wave(SHORE + 5 + i ** 1.5 * 2.6, 1 + i * .42, 46 + i * 15, 5 + i * .55, "#0a0b0b" if i % 2 else PALE, .42 if i % 2 else .16, n(.9 + i * .13)) for i in range(12))
# the reflection in bands, each swaying on its own, wider towards us
EDGES = [SHORE + (H - SHORE) * (i / 9) ** 1.25 for i in range(10)]
bands = "".join(f'<clipPath id="w{i}"><rect y="{n(a)}" width="{W}" height="{n(b-a+.6)}"/></clipPath>' for i, (a, b) in enumerate(zip(EDGES, EDGES[1:])))
shown = "".join(f'<g clip-path="url(#w{i})"><use href="#mirror">{turn(f"-{n(1+i*.75)} 0;{n(1+i*.75)} 0;-{n(1+i*.75)} 0", 3.2 + i * .16, -i * .55, more=EASE(2))}</use></g>' for i in range(9))
flies = "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(R.uniform(1.1,2))}" fill="#fff0c0" opacity="0"><animate attributeName="opacity" values="0;.95;0" dur="{(d:=R.uniform(4,8)):.1f}s" begin="{(b:=R.uniform(0,6)):.1f}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;{n(R.uniform(-30,30))} {n(R.uniform(-34,-12))}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>' for x, y in [(R.choice([R.uniform(30, 330), R.uniform(870, 1170)]), R.uniform(330, 470)) for _ in range(22)])
trees = bushes(-20, 230, SHORE + 1, 62, "#25261a") + bushes(970, 1220, SHORE + 1, 62, "#25261a") + bushes(-30, 176, SHORE + 2, 40, "#10120c") + bushes(1024, 1230, SHORE + 2, 40, "#10120c")
palms = palm(92, SHORE + 2, 186, 40, 12) + palm(150, SHORE + 2, 132, 32, -8) + palm(38, SHORE + 2, 118, 29, -5) + palm(1106, SHORE + 2, 190, 41, -10) + palm(1050, SHORE + 2, 136, 32, 9) + palm(1164, SHORE + 2, 122, 30, 6)
flowers = "".join(raft(*q) for q in [(222, 456, 24, 11), (982, 455, 25, 11), (24, 446, 22), (1180, 447, 22), (330, 480, 23), (872, 482, 22), (84, 470, 44, 21), (1118, 471, 46, 22), (168, 487, 36, 15), (1040, 488, 35, 15), (420, 463, 17, 8), (760, 462, 17, 8)])
flowers += petal(432, 5, 46, -8) + petal(468, 6.5, 38, -21, True) + petal(484, 7, 52, -40)
# the line under the name: typed, held, wiped, then the next one
SAYS, SIZE, GAP = ["Full-stack software engineer", "Web, mobile and 3D", "Turning ideas into products", "Clean architecture, fast apps", "Always learning something new"], 17, 5
steps, clock = [], 0
for i, t in enumerate(x.upper() for x in SAYS):
    full = width(t, SIZE, GAP); at = [0] + [width(t[:k], SIZE, GAP) + GAP / 2 for k in range(1, len(t) + 1)]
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
typing = "".join(f'<clipPath id="t{i}"><rect x="{n(C-width(t.upper(),SIZE,GAP)/2-4)}" y="44" height="32" width="{0 if i else 700}"><animate attributeName="width" {frames(lambda j, w_, full: (w_ + 4 if j == i and w_ else 0))}/></rect></clipPath><path clip-path="url(#t{i})" d="{text(t.upper(), C, 66, SIZE, GAP)}" fill="#f7e2ae"/>' for i, t in enumerate(SAYS))
typing += f'<rect x="{n(C+width(SAYS[0].upper(),SIZE,GAP)/2+4)}" y="50" width="2" height="19" fill="#f0c674"><animate attributeName="x" {frames(lambda j, w_, full: C - full / 2 + w_ + 2)}/><animate attributeName="opacity" values="1;0" keyTimes="0;.5" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>'

banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H-TOP}" width="{W}" height="{H-TOP}" role="img" aria-label="Hey, I'm Raksa. Full-stack software engineer. Angkor Wat at sunrise.">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f14"/><stop offset=".3" stop-color="#171a1b"/><stop offset=".52" stop-color="#40321f"/><stop offset=".72" stop-color="#93703a"/><stop offset=".88" stop-color="#e0b564"/><stop offset="1" stop-color="#f8e2a6"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d2ae62"/><stop offset=".3" stop-color="#856637"/><stop offset=".7" stop-color="#302a1f"/><stop offset="1" stop-color="#0d1114"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#fff3cb" stop-opacity=".95"/><stop offset=".3" stop-color="#f0c674" stop-opacity=".5"/><stop offset="1" stop-color="#c39a4a" stop-opacity="0"/></radialGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fffdf2"/><stop offset=".7" stop-color="#fdf0c4"/><stop offset="1" stop-color="#f3d182"/></radialGradient>
<linearGradient id="stone" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="{SHORE}"><stop offset="0" stop-color="#453a22"/><stop offset=".5" stop-color="#2d2618"/><stop offset="1" stop-color="#1a1710"/></linearGradient>
<linearGradient id="far" gradientUnits="userSpaceOnUse" x1="0" y1="180" x2="0" y2="300"><stop offset="0" stop-color="#6f5c33"/><stop offset="1" stop-color="#4c4026"/></linearGradient>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f401f"/><stop offset="1" stop-color="#d0a654"/></linearGradient><linearGradient id="door" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0c674"/><stop offset="1" stop-color="#fff1c9"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe9"/><stop offset="1" stop-color="#f0c674"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="{SHORE}" x2="0" y2="{H}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="{SHORE}" width="{W}" height="{H-SHORE}"><rect y="{SHORE}" width="{W}" height="{H-SHORE}" fill="url(#fade)"/></mask>
<filter id="b" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="3"/></filter><filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>{bands}<clipPath id="card"><rect y="{TOP}" width="{W}" height="{H-TOP}" rx="22"/></clipPath><clipPath id="up"><rect y="{TOP}" width="{W}" height="{SHORE-TOP}"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect y="{TOP}" width="{W}" height="{SHORE+2-TOP}" fill="url(#sky)"/><g fill="#fff3d6">{stars}</g>
<g clip-path="url(#up)"><circle cx="{C}" cy="262" r="330" fill="url(#halo)"><animate attributeName="r" values="318;350;318" dur="8s" repeatCount="indefinite"/></circle><circle cx="{C}" cy="238" r="92" fill="url(#sun)"/></g>
<g filter="url(#b)">{clouds}</g>{birds}{trees}
<g id="temple">{temple}</g><g id="palms">{palms}</g>
<rect y="{SHORE}" width="{W}" height="{H-SHORE}" fill="url(#water)"/>
<defs><g id="mirror"><g transform="translate(0 {n(SHORE*1.5)}) scale(1 -.5)"><circle cx="{C}" cy="238" r="92" fill="#fdeab4"/>{trees}{mirror}{palms}</g></g></defs>
<g mask="url(#m)">{shown}</g>
{ripples}{glints}<path d="M0 {SHORE}H{W}" stroke="#0b0d0a" stroke-width="3"/><path d="M0 {SHORE+2}H{W}" stroke="{GOLD}" stroke-opacity=".35"/>
{flowers}{flies}
<path d="{text("Hey, I’m Raksa", C, 32, 64, 1)}" fill="#0a0f14" opacity=".75" filter="url(#sh)"/><path d="{text("Hey, I’m Raksa", C, 32, 64, 1)}" fill="url(#title)"/>
{typing}
<rect x="1" y="{TOP+1}" width="{W-2}" height="{H-TOP-2}" rx="21" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>
</g></svg>'''
write("angkor-banner.svg", banner)


# ---------------------------------------------------------------- section headers: a carved beam with a lotus medal, its number in Khmer
# In a loop: the medal turns, a light runs over the letters, sparks travel out along the two lines, and the plaque breathes
PLAQUE = '<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3d22"/><stop offset=".5" stop-color="#2a2316"/><stop offset="1" stop-color="#16130d"/></linearGradient>'
petals = lambda a, b, c, k=12: "".join(f'<path d="M0 {-a}C-{c} {n(-a-6)} -{n(c*.85)} {n(-b+7)} 0 {-b}C{n(c*.85)} {n(-b+7)} {c} {n(-a-6)} 0 {-a}Z" transform="rotate({n(q*360/k)})"/>' for q in range(k))
for i, t in enumerate(["About", "Stack", "Work", "Stats", "Contact"], 1):
    w = width(t.upper(), 30, 5); L = 74 + w + 40; X = (760 - L) / 2; Y = 45; x0, x1 = X + 30, X + L; mx = X + 34; t0 = -i * 1.1
    end = lambda x, q: f"M{n(x)} {Y}q{8*q} -9 {22*q} 0q{-14*q} 9 {-22*q} 0ZM{n(x+30*q)} {Y}l{4*q} -3.4l{4*q} 3.4l{-4*q} 3.4Z"
    spark = lambda a, b, t: f'<circle cx="{n(a)}" cy="{Y}" r="2.6" fill="#fffdf2" opacity="0"><animate attributeName="cx" values="{n(a)};{n(b)}" dur="4.5s" begin="{t:.1f}s" repeatCount="indefinite" calcMode="spline" keySplines=".2 .6 .5 1"/><animate attributeName="opacity" values="0;1;0" keyTimes="0;.15;1" dur="4.5s" begin="{t:.1f}s" repeatCount="indefinite"/></circle>'
    write(f"heads/{i}-{t.lower()}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 90" width="760" height="90" role="img" aria-label="{i}. {t}">
<defs>{shine("g", X, x1, 6, t0)}{PLAQUE}<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="{n(X-8)}" y2="0"><stop offset="0" stop-color="{DEEP}" stop-opacity="0"/><stop offset="1" stop-color="{GILT}"/></linearGradient><linearGradient id="r" gradientUnits="userSpaceOnUse" x1="740" y1="0" x2="{n(x1+8)}" y2="0"><stop offset="0" stop-color="{DEEP}" stop-opacity="0"/><stop offset="1" stop-color="{GILT}"/></linearGradient><radialGradient id="h"><stop offset="0" stop-color="{GILT}" stop-opacity=".55"/><stop offset="1" stop-color="{GILT}" stop-opacity="0"/></radialGradient></defs>
<path d="M20 {Y}H{n(X-46)}" stroke="url(#l)" stroke-width="1.6"/><path d="M740 {Y}H{n(x1+48)}" stroke="url(#r)" stroke-width="1.6"/><path d="{end(X-8,-1)}{end(x1+10,1)}" fill="{GILT}"/>
{"".join(spark(X-48, 30, t0-k)+spark(x1+50, 730, t0-k) for k in (0, 2.25))}
<path d="M{n(x0)} 18H{n(x1-12)}Q{n(x1-10)} 28 {n(x1)} 30V60Q{n(x1-10)} 62 {n(x1-12)} 72H{n(x0)}Z" fill="url(#p)" stroke="{GILT}" stroke-width="2"/><path d="M{n(x0)} 24H{n(x1-17)}Q{n(x1-14)} 32 {n(x1-6)} 34.5V55.5Q{n(x1-14)} 58 {n(x1-17)} 66H{n(x0)}" fill="none" stroke="{GILT}" stroke-opacity=".4"/>
<circle cx="{n(mx)}" cy="{Y}" r="45" fill="url(#h)"><animate attributeName="opacity" values=".35;1;.35" dur="5s" begin="{t0}s" repeatCount="indefinite"/></circle>
<g transform="translate({n(mx)} {Y})"><g fill="#6b5428" stroke="{GILT}" stroke-width="1.3">{turn("0;360", 40, t0, "rotate")}{petals(20, 40, 9)}</g><g fill="{GILT}" fill-opacity=".85">{turn("360;0", 60, t0, "rotate")}{"".join(f'<circle cx="0" cy="-26" r="1.5" transform="rotate({a+15})"/>' for a in range(0, 360, 30))}</g><circle r="22" fill="#16130d" stroke="url(#g)" stroke-width="2.4"/></g><path d="{text(chr(0x17e0+i), mx, Y+8.5, 25)}" fill="url(#g)"/>
<path d="{text(t.upper(), X+90, Y+10.5, 30, 5, "start")}" fill="url(#g)"/></svg>''')

# ---------------------------------------------------------------- the button under the projects
w = width("See all 20 projects", 21, .6); L = w + 118; m = L / 2
write("button.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(L+20)} 74" width="{n(L+20)}" height="74" role="img" aria-label="See all 20 projects">
<defs>{PLAQUE}<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe3ab"/><stop offset="1" stop-color="#dcae55"/></linearGradient><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><path d="M34 10H{n(L-14)}Q{n(L-10)} 22 {n(L+4)} 24V46Q{n(L-10)} 48 {n(L-14)} 60H34Q30 48 16 46V24Q30 22 34 10Z"/></clipPath></defs>
<path d="M34 14H{n(L-14)}Q{n(L-10)} 26 {n(L+4)} 28V50Q{n(L-10)} 52 {n(L-14)} 64H34Q30 52 16 50V28Q30 26 34 14Z" fill="#7d6029"/><path d="M34 10H{n(L-14)}Q{n(L-10)} 22 {n(L+4)} 24V46Q{n(L-10)} 48 {n(L-14)} 60H34Q30 48 16 46V24Q30 22 34 10Z" fill="url(#g)"/>
<path d="M38 15H{n(L-18)}Q{n(L-14)} 25 {n(L-2)} 28V42Q{n(L-14)} 45 {n(L-18)} 55H38Q34 45 22 42V28Q34 25 38 15Z" fill="none" stroke="#5c4619" stroke-opacity=".45"/>
<g clip-path="url(#c)"><path d="M-60 4h34l-18 62h-34z" fill="url(#s)">{turn(f"0 0;{n(L+140)} 0;{n(L+140)} 0", 5, 0, more=' keyTimes="0;.4;1"')}</path></g>
<g transform="translate(48 35)" fill="#2b2110"><g>{turn("0;360", 30, 0, "rotate")}{"".join(f'<path d="M0 -3C-3.4 -6 -3 -9 0 -12.5C3 -9 3.4 -6 0 -3Z" transform="rotate({a})"/>' for a in range(0, 360, 45))}</g><circle r="2.4"/></g>
<path d="{text("See all 20 projects", 72, 42.3, 21, .6, "start")}" fill="#241b0c"/>
<path d="M{n(72+w+16)} 35h19m-7.500 -7l7.500 7l-7.500 7" fill="none" stroke="#241b0c" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round">{turn("0 0;5 0;0 0", 1.8, 0, more=EASE(2))}</path></svg>''')

# ---------------------------------------------------------------- About: the portrait in a temple doorway, and what the work covers from screen to server
data = lambda f: "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, f), "rb").read()).decode()
AW, AH = 840, 372; arch = "M52 352V132Q52 118 66 112Q74 60 158 26Q242 60 250 112Q264 118 264 132V352Z"; flame = "M34 150Q28 118 52 108Q58 46 158 8Q258 46 264 108Q288 118 282 150"
crockets = ""
for t in (.12, .3, .48, .66, .84):                                                                    # small leaves up both sides of the arch
    x, y = (1-t)**2*52 + 2*t*(1-t)*58 + t*t*158, (1-t)**2*108 + 2*t*(1-t)*46 + t*t*8; g = math.degrees(math.atan2((1-t)*(46-108) + t*(8-46), (1-t)*(58-52) + t*(158-58)))
    crockets += "".join(f'<path d="M-6 0Q-5 -7 3 -11Q6 -4 6 0Z" transform="{m}translate({n(x)} {n(y)}) rotate({n(g)})"/>' for m in ("", "translate(316 0) scale(-1 1) "))
ICONS = [("Apps", "web, mobile, 3D", '<rect x="-21" y="-15" width="30" height="24" rx="3"/><path d="M-21 -8H9M-12 15H0M-6 9V15"/><rect x="4" y="-6" width="16" height="25" rx="3.500" fill="#1d1912"/><path d="M10 14.500h4"/>'),
         ("APIs", "fast and clear", '<path d="M-9 -16Q-16 -16 -16 -9V-5Q-16 0 -21 0Q-16 0 -16 5V9Q-16 16 -9 16M9 -16Q16 -16 16 -9V-5Q16 0 21 0Q16 0 16 5V9Q16 16 9 16"/><path d="M-6 0h.1M0 0h.1M6 0h.1" stroke-width="4"/>'),
         ("Data", "SQL and beyond", '<ellipse cy="-11" rx="16" ry="6"/><path d="M-16 -11V11C-16 19 16 19 16 11V-11M-16 0C-16 8 16 8 16 0"/>'),
         ("Servers", "up and running", '<rect x="-18" y="-17" width="36" height="14" rx="3"/><rect x="-18" y="3" width="36" height="14" rx="3"/><path d="M-11 -10h.1M-11 10h.1" stroke-width="4"/><path d="M0 -10H11M0 10H11"/>')]
at = [362, 490, 618, 746]
icons = "".join(f'''<g transform="translate({x} 222)"><circle r="36" fill="#1d1912" stroke="{GILT}" stroke-width="1.600"/><circle r="36" fill="none" stroke="{PALE}" stroke-width="2.500" opacity="0"><animate attributeName="r" values="36;36;47;47" keyTimes="0;{.13+k*.2:.2f};{.3+k*.2:.2f};1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;.8;0;0" keyTimes="0;{.12+k*.2:.2f};{.14+k*.2:.2f};{.3+k*.2:.2f};1" dur="6s" repeatCount="indefinite"/></circle><g fill="none" stroke="{GILT}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round">{d}</g></g><path d="{text(a, x, 288, 21)}" fill="{PALE}"/><path d="{text(b, x, 308, 13.5)}" fill="#b9ab8b"/>''' for k, (x, (a, b, d)) in enumerate(zip(at, ICONS)))
write("about.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {AW} {AH}" width="{AW}" height="{AH}" role="img" aria-label="Raksa, full-stack software engineer and computer science student. I turn ideas into products people actually use: apps, APIs, data and servers.">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b1811"/><stop offset="1" stop-color="#0f1213"/></linearGradient><linearGradient id="in" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#33291a"/><stop offset="1" stop-color="#7a6034"/></linearGradient><radialGradient id="halo"><stop offset="0" stop-color="{PALE}"/><stop offset=".45" stop-color="{GILT}" stop-opacity=".75"/><stop offset="1" stop-color="{GILT}" stop-opacity="0"/></radialGradient>{shine("g", 320, 800, 8)}
<clipPath id="arch"><path d="{arch}"/></clipPath><mask id="me" maskUnits="userSpaceOnUse" x="40" y="60" width="240" height="300"><image x="45" y="62" width="226" height="291.600" href="{data("portrait-mask.jpg")}"/></mask><linearGradient id="low" x1="0" y1="0" x2="0" y2="1"><stop offset=".7" stop-color="#16130d" stop-opacity="0"/><stop offset="1" stop-color="#16130d" stop-opacity=".85"/></linearGradient></defs>
<rect x="1" y="1" width="{AW-2}" height="{AH-2}" rx="20" fill="url(#bg)" stroke="{GILT}" stroke-opacity=".35" stroke-width="2"/>
<g clip-path="url(#arch)"><rect x="40" y="10" width="240" height="350" fill="url(#in)"/><circle cx="158" cy="150" r="118" fill="url(#halo)"><animate attributeName="r" values="112;128;112" dur="7s" repeatCount="indefinite"/></circle><g transform="translate(158 150)" fill="{PALE}" opacity=".22">{turn("0;360", 70, 0, "rotate")}{"".join(f'<path d="M-3 -74L0 -150L3 -74Z" transform="rotate({a})"/>' for a in range(0, 360, 15))}</g>
<image x="45" y="62" width="226" height="291.600" href="{data("portrait.jpg")}" mask="url(#me)"/><rect x="40" y="10" width="240" height="350" fill="url(#low)"/></g>
<path d="{arch}" fill="none" stroke="{GILT}" stroke-width="2.500"/><path d="{flame}" fill="none" stroke="{GILT}" stroke-width="2" stroke-linecap="round"/><path d="M42 146V352M274 146V352" stroke="{DEEP}" stroke-width="5"/><path d="M28 352H288" stroke="{GILT}" stroke-width="5" stroke-linecap="round"/><g fill="{GILT}">{crockets}</g>
<path d="{text("I turn ideas into products", 554, 74, 34)}{text("people actually use", 554, 114, 34)}" fill="url(#g)"/><path d="{text("Full-stack engineer  ·  Computer science student", 554, 150, 17.5, .3)}" fill="#cdbf9e"/>
<path d="M398 222H454M526 222H582M654 222H710" stroke="{BRONZE}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/><circle cy="222" r="4" fill="{PALE}"><animate attributeName="cx" values="398;454;526;582;654;710;710" keyTimes="0;.12;.32;.44;.52;.64;1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0;1;1;0;0;1;1;0;0" keyTimes="0;.02;.11;.12;.3199;.33;.43;.44;.5199;.53;.63;.64;1" dur="6s" repeatCount="indefinite"/></circle>{icons}
<path d="{text("Clean architecture  ·  Speed  ·  Small details that feel good", 554, 344, 15.5, .3)}" fill="{GILT}"/></svg>''')
print({f: os.path.getsize(os.path.join(ASSETS, f)) for f in ("angkor-banner.svg", "heads/1-about.svg", "about.svg", "button.svg")})
