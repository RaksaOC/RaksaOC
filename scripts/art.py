"""Draws the pictures of this profile into assets/: the banner, the section headers, the About picture and the button.
Run: python3 scripts/art.py   (plain Python, nothing to install; the stats are scripts/stats.py)"""
import base64, math, os, random, re
import pen
from pen import LETTERS, ASSETS, BRONZE, DEEP, EASE, GOLD as GILT, HERE, PALE, STONE, button, n, panel, crack, tablet, shine, text, turn, width, word, write

R = random.Random(12)
P = lambda pts, close=True: "M" + "L".join(n(x) + " " + n(y) for x, y in pts) + ("Z" if close else "")

# ---------------------------------------------------------------- the temple: every part is a list of (points, tone); tones go from far to near
W, H, SHORE, TOP = 1200, 500, 392, -44
FACE, DARK, SIDE, GOLD = "url(#stone)", "#0f0d0a", "#1a160f", "#f5d28a"
body, lines, lit, shade = [], [], [], []
def block(pts, fill=FACE): body.append((P(pts), fill))
def edge(pts, w=.8, o=.5): lines.append((P(pts, False), w, o))

FINE, NICHE, FIGURE, CARVED, NAGAS = [], [], [], [], []                                                                        # hair lines, the dark of the niches, the figures in them
def devata(x, y, h):
    """A dancer in a pointed niche."""
    w = h * .3; NICHE.append(f"M{n(x-w)} {n(y)}V{n(y-h*.6)}Q{n(x-w*.7)} {n(y-h*.9)} {n(x)} {n(y-h*1.05)}Q{n(x+w*.7)} {n(y-h*.9)} {n(x+w)} {n(y-h*.6)}V{n(y)}Z")
    FIGURE.append(f"M{n(x)} {n(y-h*.92)}L{n(x+h*.09)} {n(y-h*.72)}L{n(x+h*.05)} {n(y-h*.6)}L{n(x+h*.13)} {n(y-h*.52)}L{n(x+h*.06)} {n(y-h*.36)}L{n(x+h*.13)} {n(y-h*.04)}H{n(x-h*.13)}L{n(x-h*.06)} {n(y-h*.36)}L{n(x-h*.13)} {n(y-h*.52)}L{n(x-h*.05)} {n(y-h*.6)}L{n(x-h*.09)} {n(y-h*.72)}Z")
def wall(cx, y0, w0, y1, w1):
    """The plain storey under a tower: courses of stone, pilasters and two dancers."""
    for t in (.12, .22, .8, .9): w = w0 + (w1 - w0) * t; FINE.append(f"M{n(cx-w)} {n(y0+(y1-y0)*t)}H{n(cx+w)}")
    for q in (-.92, -.8, .8, .92): FINE.append(f"M{n(cx+q*w0)} {n(y0)}L{n(cx+q*w1)} {n(y1)}")
def naga(x0, x1, y, q):
    """The rail of the causeway: a long snake on short posts that rears up its fan of heads at the end (q: which side it faces)."""
    hx = x1 if q > 0 else x0; d = "".join(f"M{n(x-1.2)} {n(y)}V{n(y-6)}H{n(x+1.2)}V{n(y)}Z" for x in frange(x0, x1, 11)); CARVED.append(d + f"M{n(x0)} {n(y-8.5)}H{n(x1)}V{n(y-5.5)}H{n(x0)}Z"); FINE.append(f"M{n(x0)} {n(y-8.5)}H{n(x1)}")
    NAGAS.append(pen.naga(hx + q * 4, y + .5, 27, heads=7))
def lion(x, y, q, s=1):
    """A guardian lion, sitting up."""
    m = lambda *p: " ".join(n(x + v * q * s) if i % 2 == 0 else n(y + v * s) for i, v in enumerate(p)); d = f"M{m(-7,0)}L{m(-7,-3)}L{m(8,-3)}L{m(8,0)}ZM{m(-5,-3)}Q{m(-8,-10,-3,-13)}Q{m(-4,-20,2,-21)}Q{m(7,-21,7,-17)}L{m(9,-15)}L{m(6,-13)}Q{m(6,-9,7,-3)}L{m(3,-3)}L{m(2,-8)}L{m(0,-3)}Z"; CARVED.append(d)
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
        FINE.append("".join(f"M{n(cx+q*a)} {n(y+h0*.96)}L{n(cx+q*b)} {n(y+h0*.08)}" for q in (-.86, -.7, -.36, .36, .7, .86)))      # the walls step back in ribs
        FINE.append(f"M{n(cx-a*.98)} {n(y+h0*.72)}H{n(cx+a*.98)}M{n(cx-b)} {n(y+h0*.1)}H{n(cx+b)}")
        for q in (-1, -.62, -.3, .3, .62, 1): x = cx + q * a * .97; FINE.append(f"M{n(x-s)} {n(y+h0*.8)}Q{n(x-s*.8)} {n(y+h0-k*.7)} {n(x+q*s*.3)} {n(y+h0-k*1.12)}Q{n(x+s*.8)} {n(y+h0-k*.7)} {n(x+s)} {n(y+h0*.8)}")      # and every leaf stone has its edge
        if i < 5 and w > 50:                                                                          # a dancer in a niche on each side
            for q in (-.53, .53): devata(cx + q * (a + b) / 2, y + h0 * .93, h0 * .72)
        shade.append(P([(cx - a, y + h0), (cx - b * .97, y), (cx - b * .55, y), (cx - a * .55, y + h0)])); shade.append(P([(cx + a, y + h0), (cx + b * .97, y), (cx + b * .55, y), (cx + a * .55, y + h0)]))
    for rr, yy, k, ph in ((w * .2, -h * .008, 3, h * .05), (w * .145, h * .022, 2, h * .05)):              # the lotus crown: two rows of petals
        for q in sorted(range(-k, k + 1), key=lambda v: -abs(v)):
            px, pw = cx + rr * q / k * .86, rr * .3; lean = q / k * pw * .5; d = f"M{n(px-pw*.6)} {n(y-yy)}Q{n(px-pw*.8+lean)} {n(y-yy-ph*.6)} {n(px+lean)} {n(y-yy-ph)}Q{n(px+pw*.8+lean)} {n(y-yy-ph*.6)} {n(px+pw*.6)} {n(y-yy)}Z"; body.append((d, fill)); FINE.append(d)
    FINE.append(f"M{n(cx)} {n(y-h*.16)}V{n(y-h*.2)}M{n(cx-w*.03)} {n(y-h*.155)}Q{n(cx-w*.035)} {n(y-h*.18)} {n(cx)} {n(y-h*.17)}Q{n(cx+w*.035)} {n(y-h*.18)} {n(cx+w*.03)} {n(y-h*.155)}")
    r = w * .1; body.append((f"M{n(cx-r*1.5)} {n(y+1)}Q{n(cx-r*1.7)} {n(y-h*.035)} {n(cx-r*.5)} {n(y-h*.06)}Q{n(cx-r*.7)} {n(y-h*.09)} {n(cx)} {n(y-h*.16)}Q{n(cx+r*.7)} {n(y-h*.09)} {n(cx+r*.5)} {n(y-h*.06)}Q{n(cx+r*1.7)} {n(y-h*.035)} {n(cx+r*1.5)} {n(y+1)}Z", fill))

def gable(cx, y, w, h, door=True):
    """A porch: a roof like a flame, its two ends turned up, and a doorway under it."""
    a = w / 2
    b_, z, u = a * 1.12, h * .1, y - h * .02; body.append((f"M{n(cx-b_*1.1)} {n(u-h*.44)}Q{n(cx-b_*.98)} {n(u-h*.68-z*.6)} {n(cx-b_*.6)} {n(u-h*.72-z*.6)}Q{n(cx-b_*.36)} {n(u-h*.92-z)} {n(cx)} {n(u-h*1.08-z)}Q{n(cx+b_*.36)} {n(u-h*.92-z)} {n(cx+b_*.6)} {n(u-h*.72-z*.6)}Q{n(cx+b_*.98)} {n(u-h*.68-z*.6)} {n(cx+b_*1.1)} {n(u-h*.44)}Z", SIDE)); FINE.append(f"M{n(cx-b_*1.1)} {n(u-h*.44)}Q{n(cx-b_*.98)} {n(u-h*.68-z*.6)} {n(cx-b_*.6)} {n(u-h*.72-z*.6)}Q{n(cx-b_*.36)} {n(u-h*.92-z)} {n(cx)} {n(u-h*1.08-z)}Q{n(cx+b_*.36)} {n(u-h*.92-z)} {n(cx+b_*.6)} {n(u-h*.72-z*.6)}Q{n(cx+b_*.98)} {n(u-h*.68-z*.6)} {n(cx+b_*1.1)} {n(u-h*.44)}")
    body.append((f"M{n(cx-a*1.16)} {n(y-h*.42)}Q{n(cx-a*1.1)} {n(y-h*.62)} {n(cx-a*.66)} {n(y-h*.66)}Q{n(cx-a*.42)} {n(y-h*.86)} {n(cx)} {n(y-h)}Q{n(cx+a*.42)} {n(y-h*.86)} {n(cx+a*.66)} {n(y-h*.66)}Q{n(cx+a*1.1)} {n(y-h*.62)} {n(cx+a*1.16)} {n(y-h*.42)}L{n(cx+a)} {n(y-h*.44)}V{n(y)}H{n(cx-a)}V{n(y-h*.44)}Z", FACE))
    lines.append((f"M{n(cx-a*1.16)} {n(y-h*.42)}Q{n(cx-a*1.1)} {n(y-h*.62)} {n(cx-a*.66)} {n(y-h*.66)}Q{n(cx-a*.42)} {n(y-h*.86)} {n(cx)} {n(y-h)}Q{n(cx+a*.42)} {n(y-h*.86)} {n(cx+a*.66)} {n(y-h*.66)}Q{n(cx+a*1.1)} {n(y-h*.62)} {n(cx+a*1.16)} {n(y-h*.42)}", 1, .75))
    lines.append((f"M{n(cx-a*.6)} {n(y-h*.5)}Q{n(cx-a*.3)} {n(y-h*.72)} {n(cx)} {n(y-h*.8)}Q{n(cx+a*.3)} {n(y-h*.72)} {n(cx+a*.6)} {n(y-h*.5)}Z", .6, .4))
    FINE.append("".join(f"M{n(cx+q*a*1.16)} {n(y-h*.42)}q{n(q*a*.16)} {n(-h*.02)} {n(q*a*.13)} {n(-h*.13)}q{n(-q*a*.02)} {n(h*.06)} {n(-q*a*.12)} {n(h*.05)}" for q in (-1, 1)))                        # snake heads at both ends of the roof
    FINE.append("".join(f"M{n(cx+q*a*.17-a*.07)} {n(y-h*.53)}Q{n(cx+q*a*.17)} {n(y-h*(.68-abs(q)*.035))} {n(cx+q*a*.17+a*.07)} {n(y-h*.53)}" for q in range(-2, 3)) + f"M{n(cx-a*.92)} {n(y-h*.46)}H{n(cx+a*.92)}M{n(cx-a*.92)} {n(y-h*.42)}H{n(cx+a*.92)}")
    if door:
        FINE.append("".join(f"M{n(cx+q*a-a*.07)} {n(y-h*.38)}h{n(a*.14)}M{n(cx+q*a-a*.07)} {n(y-h*.04)}h{n(a*.14)}" for q in (-.82, -.52, .52, .82)))
        block([(cx - a * .34, y), (cx - a * .34, y - h * .36), (cx + a * .34, y - h * .36), (cx + a * .34, y)], "url(#door)")
        for q in (-.82, -.52, .52, .82): edge([(cx + q * a, y), (cx + q * a, y - h * .42)], 1, .4)

def gallery(x0, x1, y, roof, wall, step):
    """A long hall: a curved roof with its tiles and a comb along the top, over a row of pillars with the light behind them."""
    body.append((f"M{n(x0-4)} {n(y-wall)}Q{n(x0+2)} {n(y-wall-roof*.95)} {n(x0+roof*.9)} {n(y-wall-roof)}H{n(x1-roof*.9)}Q{n(x1-2)} {n(y-wall-roof*.95)} {n(x1+4)} {n(y-wall)}Z", FACE)); block([(x0, y), (x0, y - wall), (x1, y - wall), (x1, y)], "url(#hall)")
    comb = "".join(f"M{n(x)} {n(y-wall-roof)}l1.5 -3.4l1.5 3.4" for x in frange(x0 + roof, x1 - roof, 5)); body.append((comb, DARK)); edge([(x0 + roof * .9, y - wall - roof), (x1 - roof * .9, y - wall - roof)], .8, .6); edge([(x0 - 4, y - wall), (x1 + 4, y - wall)], 1.1, .7)
    lines.append(("".join(f"M{n(x)} {n(y-wall-roof+1)}V{n(y-wall-1)}" for x in frange(x0 + roof * .9, x1 - roof * .9, 4)), .5, .16)); body.append(("".join(f"M{n(x)} {n(y-wall)}h{n(step*.46)}v{n(wall)}h{n(-step*.46)}Z" for x in frange(x0, x1 - step * .4, step)), DARK))

    FINE.append("".join(f"M{n(x-.6)} {n(y-wall+2.2)}h{n(step*.46+1.2)}M{n(x-.6)} {n(y-1.6)}h{n(step*.46+1.2)}" for x in frange(x0, x1 - step * .4, step)) + f"M{n(x0+2)} {n(y-wall-roof*.5)}H{n(x1-2)}"); FINE.append("".join(f"M{n(x)} {n(y-wall-1.4)}l1.600 -1.700l1.600 1.700l-1.600 1.700Z" for x in frange(x0 + 2, x1 - 4, 6)))
def frange(a, b, s):
    while a < b: yield a; a += s
def terrace(x0, x1, y, h, k=5): block([(x0 - k, y), (x0, y - h), (x1, y - h), (x1 + k, y)], SIDE); [edge([(x0 - k * i / 3, y - h + h * i / 3), (x1 + k * i / 3, y - h + h * i / 3)], .7, .5 - .12 * i) for i in range(3)]; FINE.append("".join(f"M{n(x)} {n(y-h*.62)}v{n(h*.3)}" for x in frange(x0 + 6, x1 - 4, 9)))

C = 600
for q in (-1, 1): tower(C + q * 98, 286, 58, 92, "url(#far)")                                         # the two towers behind
terrace(C - 176, C + 176, 330, 18, 10); gallery(C - 170, C + 170, 312, 11, 15, 7)                      # the top floor
block([(C - 40, 292), (C - 34, 262), (C + 34, 262), (C + 40, 292)]); wall(C, 266, 35, 292, 40); tower(C, 266, 84, 168)            # the middle tower
for q in (-1, 1): block([(C + q * 176, 306), (C + q * 172, 276), (C + q * 128, 276), (C + q * 124, 306)]); wall(C + q * 150, 278, 22, 306, 26); tower(C + q * 150, 280, 66, 122); gable(C + q * 150, 312, 34, 34)
gable(C, 312, 54, 50)
terrace(C - 260, C + 260, 356, 14, 8); gallery(C - 254, C + 254, 342, 10, 13, 7); [(tower(C + q * 246, 322, 36, 50), gable(C + q * 246, 342, 30, 32)) for q in (-1, 1)]    # the second floor
block([(C - 24, 356), (C - 15, 312), (C + 15, 312), (C + 24, 356)], SIDE); [edge([(C - 24 + i * .82, 356 - i * 4), (C + 24 - i * .82, 356 - i * 4)], .7, .45) for i in range(11)]   # the steep stairs
terrace(C - 420, C + 420, SHORE, 9, 8); gallery(C - 412, C + 412, SHORE - 9, 12, 17, 8)                # the long outer hall
for q in (-1, 1): gable(C + q * 400, SHORE - 9, 40, 42); gable(C + q * 74, SHORE - 9, 38, 40); gable(C + q * 236, SHORE - 9, 26, 34)
gable(C, SHORE - 9, 72, 62); block([(C - 30, SHORE), (C - 22, SHORE - 9), (C + 22, SHORE - 9), (C + 30, SHORE)], DARK)
for q in (-1, 1): naga(*sorted((C + q * 62, C + q * 392)), SHORE + 1, -q); lion(C + q * 38, SHORE, q, .95)       # the causeway: snakes and lions
mirror = {}
for d, f in body: mirror[f] = mirror.get(f, "") + d
mirror = "".join(f'<path d="{d}" fill="{f}"/>' for f, d in mirror.items())
temple = "".join(f'<path d="{d}" fill="{f}"/>' for d, f in body) + f'<path d="{"".join(lit)}" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-opacity=".8" stroke-linecap="round"/>' + "".join(f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-opacity="{o:.2f}"/>' for d, w, o in lines)
temple += f'<path d="{"".join(shade)}" fill="{GOLD}" fill-opacity=".07"/><path d="{"".join(NICHE)}" fill="{DARK}" stroke="{GOLD}" stroke-width=".5" stroke-opacity=".55"/><path d="{"".join(FIGURE)}" fill="{GOLD}" fill-opacity=".7"/><path d="{"".join(FINE)}" fill="none" stroke="{GOLD}" stroke-width=".55" stroke-opacity=".38" stroke-linecap="round"/><path d="{"".join(CARVED)}" fill="#6a5529" stroke="{GOLD}" stroke-width=".7" stroke-linejoin="round"/>' + "".join(NAGAS)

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
def frames(value, steps=None, clock=None):
    steps, clock = steps or globals()["steps"], clock or globals()["clock"]
    out = []
    for q in steps:
        v = n(value(*q[1:]))
        if not out or out[-1][1] != v: out.append((q[0], v))
    return f'values="{";".join(v for _, v in out)}" keyTimes="{";".join("0" if t == 0 else ("%.4f" % (t / clock)).lstrip("0") for t, _ in out)}" calcMode="discrete" dur="{clock:.2f}s" repeatCount="indefinite"'
typing = "".join(f'<clipPath id="t{i}"><rect x="{n(C-width(t.upper(),SIZE,GAP)/2-4)}" y="44" height="32" width="{0 if i else 700}"><animate attributeName="width" {frames(lambda j, w_, full: (w_ + 4 if j == i and w_ else 0))}/></rect></clipPath><path clip-path="url(#t{i})" d="{text(t.upper(), C, 66, SIZE, GAP)}" fill="#f7e2ae"/>' for i, t in enumerate(SAYS))
typing += f'<rect x="{n(C+width(SAYS[0].upper(),SIZE,GAP)/2+4)}" y="50" width="2" height="19" fill="#f0c674"><animate attributeName="x" {frames(lambda j, w_, full: C - full / 2 + w_ + 2)}/><animate attributeName="opacity" values="1;0" keyTimes="0;.5" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>'

# the name on top: English and Khmer in turn, typed letter by letter (Khmer: syllable by syllable), starting with the English one in place
EN, KS = "Hey, I’m Raksa", 49; k = KS / 1000; adv, _, stops = LETTERS["HELLO KM"]
names = [(text(EN, C, 32, 64, 1), width(EN, 64, 1), [0] + [width(EN[:q], 64, 1) for q in range(1, len(EN) + 1)], .085), (word("HELLO KM", C, 20, KS), adv * k, [0] + [q * k for q in stops], .15)]
go, at_ = [(0, 0, names[0][1], names[0][1], 0)], 5.5                                                     # when, which, how wide it shows, its full width, is it moving
def wipe(i):
    global at_
    for w_ in names[i][2][::-1]: go.append((at_, i, w_, names[i][1], 1)); at_ += .04
    at_ += .3
def type_(i, hold):
    global at_
    for w_ in names[i][2]: go.append((at_, i, w_, names[i][1], 1)); at_ += names[i][3]
    at_ += .5; go.append((at_, i, names[i][1], names[i][1], 0)); at_ += hold
wipe(0); type_(1, 5); wipe(1); type_(0, .1)
title = "".join(f'<clipPath id="n{i}"><rect x="{n(C-full/2-14)}" y="{TOP}" height="98" width="{0 if i else n(full+28)}"><animate attributeName="width" {frames(lambda j, w_, f_, m: 0 if j != i or not w_ else w_ + (28 if w_ == f_ else 14), go, at_)}/></rect></clipPath><g clip-path="url(#n{i})"><path d="{d}" fill="#0a0f14" opacity=".75" filter="url(#sh)"/><path d="{d}" fill="url(#title)"/></g>' for i, (d, full, _, _) in enumerate(names))
title += f'<rect x="{n(C+names[0][1]/2+6)}" y="-14" width="3" height="50" rx="1.5" fill="{GILT}" opacity="0"><animate attributeName="x" {frames(lambda j, w_, f_, m: C - f_ / 2 + w_ + 5, go, at_)}/><animate attributeName="opacity" {frames(lambda j, w_, f_, m: m, go, at_)}/></rect>'

FB = 28; fdefs, fpic = pen.border(random.Random(5), -FB, TOP - FB, W + FB, H + FB, FB)
banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-FB-1} {TOP-FB-1} {W+2*FB+2} {H-TOP+2*FB+11}" width="{W+2*FB+2}" height="{H-TOP+2*FB+11}" role="img" aria-label="Hey, I'm Raksa. សួស្តី ខ្ញុំឈ្មោះ រក្សា. Full-stack software engineer. Angkor Wat at sunrise.">
<defs>
{fdefs}{pen.NAGA}<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f14"/><stop offset=".3" stop-color="#171a1b"/><stop offset=".52" stop-color="#40321f"/><stop offset=".72" stop-color="#93703a"/><stop offset=".88" stop-color="#e0b564"/><stop offset="1" stop-color="#f8e2a6"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d2ae62"/><stop offset=".3" stop-color="#856637"/><stop offset=".7" stop-color="#302a1f"/><stop offset="1" stop-color="#0d1114"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#fff3cb" stop-opacity=".95"/><stop offset=".3" stop-color="#f0c674" stop-opacity=".5"/><stop offset="1" stop-color="#c39a4a" stop-opacity="0"/></radialGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fffdf2"/><stop offset=".7" stop-color="#fdf0c4"/><stop offset="1" stop-color="#f3d182"/></radialGradient>
<linearGradient id="stone" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="{SHORE}"><stop offset="0" stop-color="#453a22"/><stop offset=".5" stop-color="#2d2618"/><stop offset="1" stop-color="#1a1710"/></linearGradient>
<linearGradient id="far" gradientUnits="userSpaceOnUse" x1="0" y1="180" x2="0" y2="300"><stop offset="0" stop-color="#6f5c33"/><stop offset="1" stop-color="#4c4026"/></linearGradient>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f401f"/><stop offset="1" stop-color="#d0a654"/></linearGradient><linearGradient id="door" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0c674"/><stop offset="1" stop-color="#fff1c9"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe9"/><stop offset="1" stop-color="#f0c674"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="{SHORE}" x2="0" y2="{H}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="{SHORE}" width="{W}" height="{H-SHORE}"><rect y="{SHORE}" width="{W}" height="{H-SHORE}" fill="url(#fade)"/></mask>
<filter id="b" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="3"/></filter><filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>{bands}<clipPath id="card"><rect y="{TOP}" width="{W}" height="{H-TOP}"/></clipPath><clipPath id="up"><rect y="{TOP}" width="{W}" height="{SHORE-TOP}"/></clipPath>
</defs>
<path d="{pen.steps(-FB, TOP-FB+9, W+FB, H+FB+9, 4.5)}" fill="#1d170e"/><path d="M{-FB+10} {H+FB+8.4}H{W+FB-10}" stroke="#6d5a37" stroke-opacity=".6"/>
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
{title}
{typing}
</g>{pen.hollow(0, TOP, W, H, 14)}{fpic}</svg>'''
write("angkor-banner.svg", banner)


# ---------------------------------------------------------------- section headers: a carved beam with a lotus medal, its number in Khmer
# In a loop: the medal turns, a light runs over the letters, sparks travel out along the two lines, and the plaque breathes
petals = lambda a, b, c, k=12: "".join(f'<path d="M0 {-a}C-{c} {n(-a-6)} -{n(c*.85)} {n(-b+7)} 0 {-b}C{n(c*.85)} {n(-b+7)} {c} {n(-a-6)} 0 {-a}Z" transform="rotate({n(q*360/k)})"/>' for q in range(k))
for i, t in enumerate(["About", "Stack", "Featured Projects", "Stats", "Contact"], 1):
    w = width(t.upper(), 30, 5); L = 74 + w + 40; X = (760 - L) / 2; Y = 45; x0, x1 = X + 30, X + L; mx = X + 34; t0 = -i * 1.1
    B = 57; Q = random.Random(t); PX = lambda k, y=0: pen.steps(x0 + k - 6, 17 + k + y, x1 - k, 73 - k + y, 5)
    # the line on both sides is the naga of the causeway: its body raised on blocks, its fan of heads at the far end
    def rail(a, b):
        q = 1 if b > a else -1; lo, hi = sorted((a, b)); d = "".join(f"M{n(x-3)} {B+13}V{B+4}H{n(x+3)}V{B+13}Z" for x in range(int(lo) + 8, int(hi), 26))
        scales = "".join(f"M{n(x)} {B-3.5}q2.500 3.500 0 7" for x in frange(lo + 4, hi - 2, 6)); return f'<path d="{d}" fill="#4b3d25" stroke="#0a0805" stroke-width=".8"/><path d="M{n(a)} {B-4}H{n(b)}V{B+4}H{n(a)}Z" fill="url(#ng)" stroke="{GILT}" stroke-width=".8"/><path d="{scales}" fill="none" stroke="#1c150a" stroke-opacity=".6"/><path d="M{n(lo)} {B+13.6}H{n(hi)}" stroke="{BRONZE}" stroke-width="1.200"/>{pen.naga(b, B+12, 46)}'
    spark = lambda a, b, t: f'<circle cx="{n(a)}" cy="{B-3}" r="2.2" fill="#fffdf2" opacity="0"><animate attributeName="cx" values="{n(a)};{n(b)}" dur="4.5s" begin="{t:.1f}s" repeatCount="indefinite" calcMode="spline" keySplines=".2 .6 .5 1"/><animate attributeName="opacity" values="0;1;0" keyTimes="0;.15;1" dur="4.5s" begin="{t:.1f}s" repeatCount="indefinite"/></circle>'
    F = min(150, X - 60)                                                                               # how far the snakes reach
    write(f"heads/{i}-{t.split()[-1].lower()}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 90" width="760" height="90" role="img" aria-label="{i}. {t}">
<defs>{shine("g", X, x1, 6, t0)}{STONE}{pen.NAGA}<clipPath id="pc"><path d="{PX(0)}"/></clipPath><radialGradient id="h"><stop offset="0" stop-color="{GILT}" stop-opacity=".5"/><stop offset="1" stop-color="{GILT}" stop-opacity="0"/></radialGradient></defs>
{rail(X-2, X-F)}{rail(x1+4, x1+F+4)}{"".join(spark(X-10, X-F+16, t0-k)+spark(x1+12, x1+F-12, t0-k) for k in (0, 2.25))}
<path d="{PX(0, 7)}" fill="#000" opacity=".5"/><path d="{PX(0, 5)}" fill="#1d170e"/><path d="{PX(0)}" fill="url(#p)"/><g clip-path="url(#pc)">{pen.wall(Q, x0-6, 17, x1, 73, 28, .16, 0)}{crack(Q, x1-w*.28, 18, 1.8, 30)}{crack(Q, x1-26, 72, -1.9, 22)}{crack(Q, x0+76, 72, -1.2, 14)}<path d="M{n(x1-w*.55)} 73l5 -5l7 1.500l5 3.500Z" fill="#110d07"/></g>
<path d="{PX(.8)}" fill="none" stroke="{GILT}" stroke-width="1.600"/><path d="{PX(6)}" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="1.400"/><path d="{PX(6, 1.2)}" fill="none" stroke="{GILT}" stroke-opacity=".45" stroke-width=".8"/>
<circle cx="{n(mx)}" cy="{Y}" r="45" fill="url(#h)"><animate attributeName="opacity" values=".35;1;.35" dur="5s" begin="{t0}s" repeatCount="indefinite"/></circle><circle cx="{n(mx+1.5)}" cy="{Y+3.5}" r="35" fill="#000" opacity=".45"/>
<g transform="translate({n(mx)} {Y})"><g fill="#7a6236" stroke="{GILT}" stroke-width="1.2">{turn("0;360", 40, t0, "rotate")}<g transform="rotate(11.250)" fill="#4f3f23">{petals(18, 40, 8, 16)}</g>{petals(18, 36, 8, 16)}</g><g fill="{GILT}">{turn("360;0", 60, t0, "rotate")}{"".join(f'<circle cx="0" cy="-23.500" r="1.300" transform="rotate({a})"/>' for a in range(0, 360, 20))}</g><circle r="21" fill="#1a150d" stroke="url(#g)" stroke-width="2"/></g><path d="{text(chr(0x17e0+i), mx, Y+8.5, 25)}" fill="url(#g)"/>
<path d="{text(t.upper(), X+90, Y+10.5, 30, 5, "start")}" transform="translate(1 2)" fill="#000" opacity=".65"/><path d="{text(t.upper(), X+90, Y+10.5, 30, 5, "start")}" fill="url(#g)"/></svg>''')

# ---------------------------------------------------------------- the buttons (the count of views is drawn by stats.py)
button("button.svg", "See all 20 projects", "See all 20 projects"); button("portfolio.svg", "Portfolio: chanraksa.com", "chanraksa.com", None)

# ---------------------------------------------------------------- About: the photo in a camera's frame, the name, and what the work covers from screen to server
part = lambda f: os.path.join(HERE, "parts", f); photo = lambda f: f"data:image/{'webp' if f.endswith('webp') else 'jpeg'};base64," + base64.b64encode(open(part(f), "rb").read()).decode()
AW, AH = 840, 474; X, Y, Z = 46, 44, 196
ICONS = [("Apps", '<rect x="-21" y="-15" width="30" height="24" rx="3"/><path d="M-21 -8H9M-12 15H0M-6 9V15"/><rect x="4" y="-6" width="16" height="25" rx="3.500" fill="#1d1912"/><path d="M10 14.500h4"/>'),
         ("APIs", '<path d="M-9 -16Q-16 -16 -16 -9V-5Q-16 0 -21 0Q-16 0 -16 5V9Q-16 16 -9 16M9 -16Q16 -16 16 -9V-5Q16 0 21 0Q16 0 16 5V9Q16 16 9 16"/><path d="M-6 0h.1M0 0h.1M6 0h.1" stroke-width="4"/>'),
         ("Data", '<ellipse cy="-11" rx="16" ry="6"/><path d="M-16 -11V11C-16 19 16 19 16 11V-11M-16 0C-16 8 16 8 16 0"/>'),
         ("Servers", '<rect x="-18" y="-17" width="36" height="14" rx="3"/><rect x="-18" y="3" width="36" height="14" rx="3"/><path d="M-11 -10h.1M-11 10h.1" stroke-width="4"/><path d="M0 -10H11M0 10H11"/>')]
at = [388, 502, 616, 730]; M = 559; IY = 178
icons = "".join(f'''<g transform="translate({x} {IY})"><circle cy="3" r="27" fill="#000" opacity=".5"/><circle r="26" fill="#2b2316" stroke="{GILT}" stroke-width="1.500"/><circle r="26" fill="none" stroke="{PALE}" stroke-width="2.200" opacity="0"><animate attributeName="r" values="26;26;35;35" keyTimes="0;{.13+k*.2:.2f};{.3+k*.2:.2f};1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;.8;0;0" keyTimes="0;{.12+k*.2:.2f};{.14+k*.2:.2f};{.3+k*.2:.2f};1" dur="6s" repeatCount="indefinite"/></circle><g transform="scale(.7)" fill="none" stroke="{GILT}" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round">{d}</g></g><path d="{text(a, x, IY+48, 16)}" fill="{PALE}"/>''' for k, (x, (a, d)) in enumerate(zip(at, ICONS)))
def side_line(q, x, y, L=62):
    """A line running out from the words, fading away, with a small lozenge at its near end (q: left or right)."""
    return f'<path d="M{n(x)} {y}l{q*5} -4.500l{q*5} 4.500l{q*-5} 4.500Z" fill="{GILT}"/>' + "".join(f'<path d="M{n(x+q*(14+k*L/6))} {y}h{n(q*L/6+q*.3)}" stroke="{GILT}" stroke-width="1.600" stroke-opacity="{n(1-k*.16)}"/>' for k in range(6))
SAYS = ["Hey! I'm a software engineer. I love to solve problems and turn ideas into reality.", "Experienced in full-stack and mobile apps, using modern, production-ready tech.",
        "After many projects, I value thoughtful design, speed and clean architecture.", "I see things through, from the first sketch to a live app on servers I run myself."]
def wrap(t, size, most):
    out = [""]
    for q in t.replace("'", "’").split():
        if width((out[-1] + " " + q).strip(), size) > most: out.append("")
        out[-1] = (out[-1] + " " + q).strip()
    return out
notes, Q = "", random.Random(9)
for k, t in enumerate(SAYS):
    x, y = 40 + k % 2 * 386, 272 + k // 2 * 92; rows = wrap(t, 15.5, 304); assert len(rows) == 2, rows; notes += tablet(Q, x, y, 374, 78) + f'<g transform="translate({x+29} {y+39})" fill="{GILT}">{pen.flower(0, 0, 10)}</g>' + "".join(f'<path d="{text(q, x+54, y+39+5.500+(m-(len(rows)-1)/2)*20, 15.5, 0, "start")}" fill="{PALE}"/>' for m, q in enumerate(rows))
gaps = [(a + 30, b - 30) for a, b in zip(at, at[1:])]
TURN, ME = 5, ["portrait.jpg"] + [f"me-{q}.webp" for q in ("02", "13", "04", "10", "06", "03", "11", "09", "05", "12")]; ALL = TURN * len(ME)
def shows(k):
    """When photo k is the one in the frame, as values and times of one long loop (it starts half way through the first)."""
    a, b = k / len(ME), (k + 1) / len(ME); return f'values="{"1;0" if k == 0 else "0;1;0" if b < 1 else "0;1"}" keyTimes="{f"0;{b:.5f}" if k == 0 else f"0;{a:.5f};{b:.5f}" if b < 1 else f"0;{a:.5f}"}"'
faces = "".join(f'<image x="{X}" y="{Y}" width="{Z}" height="{Z}" href="{photo(m)}" clip-path="url(#ph)" opacity="{int(k == 0)}"><animate attributeName="opacity" {shows(k)} calcMode="discrete" dur="{ALL}s" begin="{-TURN/2}s" repeatCount="indefinite"/></image>' for k, m in enumerate(ME))
corner = "".join(f'<path d="M0 26V0H26" transform="translate({x} {y}) scale({a} {b})"/>' for x, y, a, b in [(X-9, Y-9, 1, 1), (X+Z+9, Y-9, -1, 1), (X-9, Y+Z+9, 1, -1), (X+Z+9, Y+Z+9, -1, -1)])
half = width("Full-stack software engineer", 19, .3) / 2; sides = "".join(side_line(q, M + q * (half + 12), 123) for q in (-1, 1))
write("about.svg", panel(AW, AH, "Ory Chanraksa, full-stack software engineer: " + " ".join(SAYS), f'''{shine("g", 330, 800, 8)}<clipPath id="ph"><rect x="{X}" y="{Y}" width="{Z}" height="{Z}"/></clipPath><linearGradient id="bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f2617"/><stop offset="1" stop-color="#8a6d3b"/></linearGradient><radialGradient id="sn"><stop offset="0" stop-color="#fdeab4" stop-opacity=".9"/><stop offset="1" stop-color="{GILT}" stop-opacity="0"/></radialGradient><linearGradient id="low" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#16130d" stop-opacity="0"/><stop offset="1" stop-color="#16130d" stop-opacity=".45"/></linearGradient>''', f'''
<g transform="translate({X+Z/2} {Y+Z/2})"><g><animateTransform attributeName="transform" type="scale" values="0 1;1 1;1 1;0 1" keyTimes="0;.1;.9;1" calcMode="spline" keySplines=".2 .7 .3 1;0 0 1 1;.7 0 .8 .3" dur="{TURN}s" begin="{-TURN/2}s" repeatCount="indefinite"/><g transform="translate({-X-Z/2} {-Y-Z/2})"><rect x="{X}" y="{Y}" width="{Z}" height="{Z}" fill="url(#bk)"/><circle cx="{X+Z/2}" cy="{Y+Z*.42}" r="{Z*.46}" fill="url(#sn)"/>{faces}<rect x="{X}" y="{Y}" width="{Z}" height="{Z}" fill="url(#low)" stroke="{GILT}" stroke-width="2"/></g></g></g>
<g fill="none" stroke="{GILT}" stroke-width="3" stroke-linecap="square">{corner}<animate attributeName="stroke" values="{GILT};{PALE};{GILT}" dur="4s" repeatCount="indefinite"/></g>
<path d="{text("Ory Chanraksa", M, 65, 38, .5)}" fill="url(#g)"/><path d="{word("ORY KM", M, 100, 22)}" fill="{GILT}"/><path d="{text("Full-stack software engineer", M, 129, 19, .3)}" fill="{PALE}"/>{sides}{notes}
<path d="{"".join(f"M{a} {IY}H{b}" for a, b in gaps)}" stroke="{BRONZE}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/><circle cy="{IY}" r="3.200" fill="{PALE}"><animate attributeName="cx" values="{";".join(f"{a};{b}" for a, b in gaps)};{gaps[-1][1]}" keyTimes="0;.12;.32;.44;.52;.64;1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0;1;1;0;0;1;1;0;0" keyTimes="0;.02;.11;.12;.3199;.33;.43;.44;.5199;.53;.63;.64;1" dur="6s" repeatCount="indefinite"/></circle>{icons}'''))

# ---------------------------------------------------------------- Stack: the icons (parts/1-4.svg, from skillicons.dev, MIT) on four shelves
SW, ROW = 840, 78; shelves = ""
for i, name in enumerate(["Languages", "Frontend & Mobile", "Backend & Data", "DevOps & Tools"]):
    icon = open(part(f"{i+1}.svg"), encoding="utf-8").read(); box = re.search(r'viewBox="0 0 ([\d.]+) 256"', icon)[1]; icon = icon[icon.index(">") + 1:icon.rindex("</svg>")]; y = 24 + i * ROW; w = float(box) * 44 / 256
    icon = re.sub(r'id="([^"]+)"', rf'id="r{i}-\1"', icon); icon = re.sub(r'url\(#([^)]+)\)', rf'url(#r{i}-\1)', icon); icon = re.sub(r'href="#([^"]+)"', rf'href="#r{i}-\1"', icon)
    shelves += (f'<path d="M40 {y}H800" stroke="{BRONZE}"/><path d="M254 {y-4}l4 4l-4 4l-4 -4Z" fill="{GILT}"/>' if i else "") + f'<path d="{text(name, 147, y+46, 21, .3)}" fill="{GILT}"/><path d="M254 {y+18}V{y+60}" stroke="{BRONZE}"/><svg x="{n(527-w/2)}" y="{y+17}" width="{n(w)}" height="44" viewBox="0 0 {box} 256">{icon}</svg>'
write("stack.svg", panel(SW, 48 + ROW * 4, "The tools I use, by kind", "", shelves).replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1))

# ---------------------------------------------------------------- Featured projects: a card each, with its poster from the portfolio
PW, PH = 412, 366
SLIDES = {"spacebar": "F135", "ground-control": "F147", "tactile": "1352", "v-menu": "F256", "grand-cineplex": "F357", "3dport": "F234"}
def strip(f, first):
    """The poster, the video (F: 30 frames on one sheet, shown one after the other) and screenshots, swiped from one to the next; then the poster again, so the loop has no jump."""
    kinds = ["c"] + list(SLIDES[f]) + ["c"]; hold = {"c": 3.2 + first, "F": 6.0}; go_ = .7; W_, H_ = 398, 239; t = 0; times, values, spans = [], [], []
    for k, c in enumerate(kinds[:-1]): stay = hold.get(c, 2.8); times += [t, t + stay]; values += [-k * W_] * 2; spans.append((t, t + stay)); t += stay + go_
    D = t; times.append(D); values.append(-(len(kinds) - 1) * W_); keys = ";".join(f"{q/D:.5f}" for q in times[:-1]) + ";1"; ease = ";".join("0 0 1 1" if k % 2 == 0 else ".6 0 .2 1" for k in range(len(times) - 1)); pics = ""
    for k, c in enumerate(kinds):
        x = 7 + k * W_
        if c == "F":
            a, b = spans[k]; fr = [(0, 0)] + [(a + (b - a) * q / 30, q) for q in range(1, 30)]; pics += f'<svg x="{x}" y="7" width="{W_}" height="{H_}" viewBox="0 0 440 264.200" preserveAspectRatio="xMidYMid slice"><g><animateTransform attributeName="transform" type="translate" calcMode="discrete" values="{";".join(f"{-(q%6)*440} {-(q//6)*275}" for _, q in fr)}" keyTimes="{";".join(f"{v/D:.5f}" for v, _ in fr)}" dur="{D:.2f}s" repeatCount="indefinite"/><image width="2640" height="1375" href="{photo(f + "-film.webp")}"/></g></svg>'
        elif k == len(kinds) - 1: pics += f'<use href="#c0" x="{x-7}"/>'
        else: pics += f'<image {'id="c0" ' if k == 0 else ""}x="{x}" y="7" width="{W_}" height="{H_}" preserveAspectRatio="xMidYMid slice" href="{photo(f + (".webp" if c == "c" else f"-{c}.webp"))}"/>'
    m = len(kinds) - 1; dots = "".join(f'<path d="M{206+(k-(m-1)/2)*17} 240.500l5.500 5.500l-5.500 5.500l-5.500 -5.500Z" fill="#4a3b20" stroke="{GILT}" stroke-width="1.100"><animate attributeName="fill" calcMode="discrete" values="{"#ffe9b6;#4a3b20;#ffe9b6" if k == 0 else "#4a3b20;#ffe9b6;#4a3b20"}" keyTimes="0;{(spans[k][1] if k == 0 else spans[k][0]-.35)/D:.5f};{(D-.35)/D if k == 0 else spans[k][1]/D:.5f}" dur="{D:.2f}s" repeatCount="indefinite"/></path>' for k in range(m))
    return f'<g clip-path="url(#ph)"><g><animateTransform attributeName="transform" type="translate" values="{";".join(f"{v} 0" for v in values)}" keyTimes="{keys}" calcMode="spline" keySplines="{ease}" dur="{D:.2f}s" repeatCount="indefinite"/>{pics}</g></g>', dots
for i, (f, name, says, tech) in enumerate([("spacebar", "Spacebar", "Notes, slides and lessons in one place", "Next.js  ·  TypeScript  ·  Three.js"), ("ground-control", "Ground Control", "A desktop for your server, over SSH", "Electron  ·  Docker  ·  Three.js"), ("tactile", "Tactile", "Your MacBook's trackpad and notch as tools", "Swift  ·  SwiftUI  ·  AppKit"),
        ("v-menu", "V-Menu", "Restaurant ordering from a QR code", "Next.js  ·  Express  ·  MongoDB"), ("grand-cineplex", "Grand Cineplex", "Cinema booking, cashier and manager apps", "React  ·  Express  ·  PostgreSQL"), ("3dPort", "3D Portfolio", "25 themes and an AI assistant", "Vue  ·  Three.js  ·  Vite")]):
    pics, dots = strip(f.lower(), i * .45)
    write(f"projects/{f.lower()}.svg", panel(PW, PH, f"{name}: {says}", f'<clipPath id="ph"><path d="M7 7H405V246H7Z"/></clipPath>{shine("g", 60, 350, 7, -i)}', f'''{pics}<path d="M7 246H405V252H7Z" fill="#000" opacity=".4"/><path d="M7 246H405" stroke="{GILT}" stroke-width="1.500"/>{dots}
<path d="{text(name, 206, 284, 26, .4)}" fill="url(#g)"/><path d="{text(says.replace("'", "’"), 206, 312, 17.5)}" fill="{PALE}"/><path d="{text(tech, 206, 339, 15)}" fill="#b9ab8b"/>'''))
# ---------------------------------------------------------------- Contact: a small carved box for each (marks from simpleicons.org, CC0; the envelope is ours)
MARKS = {'linkedin': 'M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z', 'telegram': 'M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z', 'youtube': 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z', 'facebook': 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z'}
for name, d in [("LinkedIn", MARKS["linkedin"]), ("Email", ""), ("Telegram", MARKS["telegram"]), ("YouTube", MARKS["youtube"]), ("Facebook", MARKS["facebook"])]:
    mark = f'<path d="{d}" fill="url(#g)"/>' if d else '<path d="M2 4.500H22V19.500H2ZM2.500 5L12 13L21.500 5" fill="none" stroke="url(#g)" stroke-width="2.200" stroke-linejoin="round"/>'
    write(f"contact/{name.lower()}.svg", panel(150, 104, name, shine("g", 0, 24, 6).replace('x2="90" y2="26"', 'x2="14" y2="5"').replace("-90 0;114 0;114 0", "-14 0;26 0;26 0"), f'<g transform="translate(57 21) scale(1.500)">{mark}</g><path d="{text(name, 75, 83, 18, .3)}" transform="translate(0 1.500)" fill="#000" opacity=".6"/><path d="{text(name, 75, 83, 18, .3)}" fill="{PALE}"/>', 26, 1))

# ---------------------------------------------------------------- the end of the page: a lotus in full bloom on still water, buds and leaves on both sides
FW, FH, CX, WY = 840, 270, 420, 200
def bloom_petal(a, L, w, fill, t, swing):
    """A petal seen from the side: a narrow foot, a full belly, a point, and its veins. It opens and closes a little."""
    d = f"M0 0C{n(-w*.55)} {n(-L*.16)} {n(-w*1.15)} {n(-L*.52)} {n(-w*.62)} {n(-L*.78)}Q{n(-w*.3)} {n(-L*.92)} 0 {-L}Q{n(w*.3)} {n(-L*.92)} {n(w*.62)} {n(-L*.78)}C{n(w*1.15)} {n(-L*.52)} {n(w*.55)} {n(-L*.16)} 0 0Z"
    veins = "".join(f"M0 {n(-L*.12)}Q{n(q*w*.75)} {n(-L*.5)} {n(q*w*.2)} {n(-L*.86)}" for q in (-1, -.5, 0, .5, 1))
    return f'<g>{turn(f"{n(a)};{n(a+swing)};{n(a)}", 7, t, "rotate", EASE(2))}<path d="{d}" fill="url(#{fill})" stroke="#1d1509" stroke-width="1.800"/><path d="{veins}" fill="none" stroke="#5c4519" stroke-opacity=".55" stroke-width="1"/><path d="M{n(-w*.62)} {n(-L*.78)}Q{n(-w*.3)} {n(-L*.92)} 0 {-L}Q{n(w*.3)} {n(-L*.92)} {n(w*.62)} {n(-L*.78)}" fill="none" stroke="{PALE}" stroke-width="2" stroke-linecap="round"/></g>'
rows = [([-86, -64, -43, -21, 0, 21, 43, 64, 86], 78, 21, "pb", 4), ([-74, -50, -25, 25, 50, 74], 70, 21, "pm", 3), ([-60, -36, -12, 12, 36, 60], 58, 19.5, "pm", 2.2), ([-42, 42, -21, 21, 0], 45, 17, "pf", 1.4)]
flower_ = "".join(bloom_petal(a, L * (1 - .16 * abs(a) / 90), w, fill, -k * .5, swing * a / 60) for k, (at__, L, w, fill, swing) in enumerate(rows) for a in sorted(at__, key=lambda v: -abs(v)))
sepals = "".join(f'<path d="M0 0C{q*20} 9 {q*58} 11 {q*90} {-14}C{q*64} {-21} {q*24} {-18} 0 0Z" fill="url(#pm)" stroke="#1d1509" stroke-width="1.800"/><path d="M{q*12} -3Q{q*50} 1 {q*86} -13" fill="none" stroke="{PALE}" stroke-width="1.600"/><path d="M{q*8} -2C{q*22} 13 {q*40} 14 {q*58} 7C{q*40} 2 {q*24} 0 {q*8} -2Z" fill="url(#pb)" stroke="#1d1509" stroke-width="1.600"/>' for q in (-1, 1))
def side(q):
    """Leaves on the water, a bud and a half-open flower on their stems (q: left or right)."""
    X = lambda v: n(CX + q * v); leaf = lambda v, y, r: f'<ellipse cx="{X(v)}" cy="{y}" rx="{r}" ry="{n(r*.2)}" fill="#1c2a1e" stroke="{GILT}" stroke-opacity=".7"/><path d="{"".join(f"M{X(v)} {y}L{n(CX+q*v+math.cos(b)*r*.9)} {n(y+math.sin(b)*r*.18)}" for b in [k * math.pi / 5 for k in range(10)])}" stroke="{GILT}" stroke-opacity=".28" stroke-width=".8"/>'
    small = lambda v, y, L, o: f'<g transform="translate({X(v)} {y})">' + "".join(bloom_petal(a, L, L * .3, f_, -2, a * .06) for a, f_ in [(-o, "pb"), (o, "pb"), (-o * .5, "pm"), (o * .5, "pm"), (0, "pf")]) + "</g>"
    stem = lambda v, y, b: f'<path d="M{X(v+b)} {WY+4}Q{X(v+b*1.1)} {n((WY+y)/2)} {X(v)} {y}" fill="none" stroke="#1d1509" stroke-width="7"/><path d="M{X(v+b)} {WY+4}Q{X(v+b*1.1)} {n((WY+y)/2)} {X(v)} {y}" fill="none" stroke="#b08b48" stroke-width="4.200"/>'
    return f'<g>{turn("0 0;0 1.6;0 0", 6 + q * .5, 0, more=EASE(2))}{leaf(212, WY+3, 52)}{leaf(306, WY+1, 34)}</g><g>{turn(f"-1.2 {X(210)} {WY};1.2 {X(210)} {WY};-1.2 {X(210)} {WY}", 7 + q * .6, 0, "rotate", EASE(2))}{stem(272, 142, -12)}{small(272, 145, 42, 17)}{stem(196, 118, 16)}{small(196, 121, 58, 42)}</g>'
Q = random.Random(4); BY = WY + 26; lo_ = "".join(f'<g transform="translate({x} {BY+7})"><path d="M-7 13C-8.500 6 -4 3 0 -1C4 3 8.500 6 7 13Z" fill="url(#rl)" stroke="#1a140b"/><path d="M-3.600 13C-4.400 9 -2 7 0 4.500C2 7 4.400 9 3.600 13Z" fill="#6b5430"/></g>' for x in range(28, 820, 16))
beam = f'<path d="{pen.steps(4, BY+6, FW-4, BY+42, 5)}" fill="#15100a"/><path d="{pen.steps(4, BY, FW-4, BY+36, 5)}" fill="url(#st)" stroke="#0a0805"/><rect x="20" y="{BY+5}" width="{FW-40}" height="15" fill="#1c160d"/>{lo_}<g>{pen.wall(Q, 14, BY+21, FW-14, BY+35, 14, .3, 0)}</g>{crack(Q, 180, BY+1, 1.4, 32, 1.4)}{crack(Q, 640, BY+35, -1.7, 30, 1.4)}<path d="M20 {BY+1.200}H{FW-20}M20 {BY+20.500}H{FW-20}" stroke="{PALE}" stroke-opacity=".55"/>'
rip = "".join(f'<ellipse cx="{CX}" cy="{WY+5}" rx="120" ry="9" fill="none" stroke="{GILT}" stroke-width="1.600" opacity="0"><animate attributeName="rx" values="110;390" dur="9s" begin="{-k*3}s" repeatCount="indefinite"/><animate attributeName="ry" values="7;20" dur="9s" begin="{-k*3}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.5;0" dur="9s" begin="{-k*3}s" repeatCount="indefinite"/></ellipse>' for k in range(3))
motes = "".join(f'<circle cx="{n(CX+R.uniform(-330, 330))}" cy="{n(R.uniform(60, 185))}" r="{n(R.uniform(1, 1.9))}" fill="#fff0c0" opacity="0"><animate attributeName="opacity" values="0;.9;0" dur="{(d:=R.uniform(4,7)):.1f}s" begin="{(b:=-R.uniform(0,6)):.1f}s" repeatCount="indefinite"/>{turn(f"0 0;{n(R.uniform(-16,16))} {n(R.uniform(-34,-16))}", d, b)}</circle>' for _ in range(16))
write("angkor-footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {FH}" width="{FW}" height="{FH}" role="img" aria-label="A lotus on still water">
<defs><linearGradient id="pb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0b566"/><stop offset="1" stop-color="#5f4a24"/></linearGradient><linearGradient id="pm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7d794"/><stop offset="1" stop-color="#86682f"/></linearGradient><linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4d3"/><stop offset="1" stop-color="#b98c40"/></linearGradient>
{pen.STONE}<radialGradient id="gl"><stop offset="0" stop-color="{GILT}" stop-opacity=".42"/><stop offset="1" stop-color="{GILT}" stop-opacity="0"/></radialGradient><linearGradient id="ed" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="ends" maskUnits="userSpaceOnUse" x="0" y="0" width="{FW}" height="{FH}"><rect width="{FW}" height="{FH}" fill="url(#ed)"/></mask>
<linearGradient id="dn" gradientUnits="userSpaceOnUse" x1="0" y1="{WY}" x2="0" y2="{FH-6}"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="wat" maskUnits="userSpaceOnUse" x="0" y="{WY}" width="{FW}" height="{FH-WY}"><rect y="{WY}" width="{FW}" height="{FH-WY}" fill="url(#dn)"/></mask></defs>
<ellipse cx="{CX}" cy="130" rx="330" ry="130" fill="url(#gl)"><animate attributeName="opacity" values=".6;1;.6" dur="7s" repeatCount="indefinite"/></ellipse>
<g mask="url(#ends)"><path d="M10 {WY+4}H{FW-10}" stroke="{GILT}" stroke-width="2"/><rect x="10" y="{WY+4}" width="{FW-20}" height="24" fill="#2a2214" opacity=".55"/></g>
<g mask="url(#wat)"><g transform="translate(0 {n(WY*1.6+4)}) scale(1 -.6)"><use href="#lotus"/></g></g>{rip}{side(-1)}{side(1)}
<g id="lotus"><g transform="translate({CX} {WY-3}) scale(2.040)">{flower_}{sepals}</g></g>{beam}{motes}</svg>''')
print({os.path.relpath(os.path.join(d, f), ASSETS): os.path.getsize(os.path.join(d, f)) // 1024 for d, _, fs in os.walk(ASSETS) for f in fs})
