"""Draws the stats of this profile from GitHub's own numbers, in the look of the page (pen.py).
Run: GITHUB_TOKEN=... python3 scripts/stats.py [folder]   (plain Python; .github/workflows/stats.yml does it every six hours)
Writes year.svg, languages.svg, rank.svg and views.svg. Sources: GitHub's GraphQL API, committers.top for the rank, u8views.com for the views."""
import datetime as D, json, os, re, sys, urllib.request
from pen import ASSETS, BRONZE, GOLD, PALE, button, n, panel, shine, text, turn, write

LOGIN = "RaksaOC"; OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ASSETS, "stats"); SOFT = "#b9ab8b"
KEEP = f"https://raw.githubusercontent.com/{LOGIN}/{LOGIN}/output/stats.json"                          # the last run: its numbers are used when another site is down

def get(url, body=None, head={}):
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body else None, {"User-Agent": "profile-stats", **head}), timeout=30) as r: return r.read().decode()
def ask(query, **values):
    a = json.loads(get("https://api.github.com/graphql", {"query": query, "variables": {"login": LOGIN, **values}}, {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]}))
    if a.get("errors"): raise SystemExit(a["errors"][0]["message"])
    return a["data"]["user"]

# ---------------------------------------------------------------- the numbers
me = ask("""query($login:String!){user(login:$login){contributionsCollection{contributionYears contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){nodes{languages(first:12,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}""")
year = me["contributionsCollection"]["contributionCalendar"]; days = {}
for y in me["contributionsCollection"]["contributionYears"]:
    c = ask("query($login:String!,$a:DateTime!,$b:DateTime!){user(login:$login){contributionsCollection(from:$a,to:$b){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}", a=f"{y}-01-01T00:00:00Z", b=f"{y}-12-31T23:59:59Z")
    for w in c["contributionsCollection"]["contributionCalendar"]["weeks"]:
        for d in w["contributionDays"]:
            if d["date"][:4] == str(y): days[d["date"]] = d["contributionCount"]
now = D.datetime.now(D.timezone(D.timedelta(hours=7))).date()                                          # Phnom Penh
days = {D.date.fromisoformat(k): v for k, v in sorted(days.items()) if D.date.fromisoformat(k) <= now}
total, run, best, start = sum(days.values()), 0, (0, now, now), now
for d, v in days.items():
    if v:
        if not run: start = d
        run += 1
        if run > best[0]: best = (run, start, d)
    elif d < now: run = 0                                                                              # today is not over: it doesn't break a streak yet
first = min((d for d, v in days.items() if v), default=now)
MARKUP = {"HTML", "CSS", "SCSS", "Sass", "Less", "Jupyter Notebook", "Vue", "Svelte", "Astro", "EJS", "Handlebars", "Blade", "TeX", "Rich Text Format"}   # what GitHub calls markup, not programming
share = {}; repos = [q for r in me["repositories"]["nodes"] if (q := {e["node"]["name"]: e["size"] for e in r["languages"]["edges"] if e["node"]["name"] not in MARKUP})]
for r in repos:                                                                                        # every repository counts the same, however big its files
    for name, size in r.items(): share[name] = share.get(name, 0) + size / sum(r.values()) / len(repos) * 100
langs = sorted(share.items(), key=lambda q: -q[1])[:6]
def outside(name, find, url):
    """A number from another site; the last one we had when that site is down."""
    try: return int(re.search(find, get(url))[1])
    except Exception:
        try: return int(json.loads(get(KEEP))[name])
        except Exception: return 0
rank = outside("rank", r"#(\d{1,5}) \(public commits\)", f"https://user-badge.committers.top/cambodia/{LOGIN}.svg")
views = outside("views", r">(\d{1,9})</text>", "https://u8views.com/api/v1/github/profiles/123465277/views/total-count.svg")
day = lambda d, y=False: f"{d:%b} {d.day}" + (f", {d.year}" if y else "")

# ---------------------------------------------------------------- the pictures
def card(name, w, h, label, defs, inside):
    write(name, panel(w, h, label, defs, inside), OUT)
petals = lambda a, b, c, k: "".join(f'<path d="M0 {-a}C-{c} {n(-a-6)} -{n(c*.85)} {n(-b+7)} 0 {-b}C{n(c*.85)} {n(-b+7)} {c} {n(-a-6)} 0 {-a}Z" transform="rotate({n(q*360/k)})"/>' for q in range(k))
def medal(x, y, r, dur=50): return f'<circle cx="{x+2}" cy="{y+5}" r="{r+16}" fill="#000" opacity=".4"/><g transform="translate({x} {y})"><g stroke="{GOLD}" stroke-width="1.200">{turn("0;360", dur, 0, "rotate")}<g transform="rotate(11.250)" fill="#4f3f23">{petals(r-6, r+20, 11, 16)}</g><g fill="#7a6236">{petals(r-6, r+15, 11, 16)}</g></g><circle r="{r}" fill="#1a150d" stroke="{GOLD}" stroke-width="2.600"/><circle r="{r-5}" fill="none" stroke="{GOLD}" stroke-width="1.800" stroke-dasharray="0 5" stroke-linecap="round"/></g>'

# the year: a tower for every week, as tall as its days with a contribution (0 to 7), standing at the water
W, H, X0, X1, BASE, TALL = 840, 396, 42, 798, 334, 104
weeks = [(w["contributionDays"][0]["date"], sum(d["contributionCount"] > 0 for d in w["contributionDays"])) for w in year["weeks"]]; active = sum(v for _, v in weeks); span = sum(len(w["contributionDays"]) for w in year["weeks"]); step = (X1 - X0) / len(weeks); a = step * .39
towers, months, seen = "", "", None
for i, (d, v) in enumerate(weeks):
    x = X0 + step * (i + .5); h = max(2.5, v / 7 * TALL); m = D.date.fromisoformat(d); k = min(h * .5, 9)
    towers += f"M{n(x-a)} {BASE}V{n(BASE-h+k)}Q{n(x-a)} {n(BASE-h+k*.45)} {n(x)} {n(BASE-h)}Q{n(x+a)} {n(BASE-h+k*.45)} {n(x+a)} {n(BASE-h+k)}V{BASE}Z"
    if m.month != seen and (i == 0 or m.day <= 7):
        if i < len(weeks) - 2 and i: months += text(f"{m:%b}", x, H - 14, 13.5)
        seen = m.month
stat = lambda x, big, a_, b_: f'<path d="{text(big, x, 92, 46)}" fill="{PALE}"/><path d="{text(a_, x, 122, 18.5)}" fill="{GOLD}"/><path d="{text(b_, x, 144, 14)}" fill="{SOFT}"/>'
water = "".join(f'<path d="M-40 {n(BASE+5+i*7)}q10 {n(-1.2-i*.5)} 20 0{"t20 0"*46}" fill="none" stroke="{PALE if i%2 else "#0f1213"}" stroke-width="1.300" opacity="{.22 if i%2 else .75}">{turn("0 0;40 0" if i%2 else "0 0;-40 0", 3.4+i*.6)}</path>' for i in range(5))
card("year.svg", W, H, f"{run} days in a row now, {best[0]} days at best, {total} contributions since {day(first, True)}; {year['totalContributions']} in the last year, active on {active} of {span} days", f'''{shine("g", 330, 510, 6)}<linearGradient id="t" gradientUnits="userSpaceOnUse" x1="0" y1="{BASE-TALL}" x2="0" y2="{BASE}"><stop offset="0" stop-color="{PALE}"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#8d6c33"/></linearGradient><clipPath id="c"><rect x="{X0-8}" y="{BASE}" width="{X1-X0+16}" height="32"/></clipPath><linearGradient id="f" gradientUnits="userSpaceOnUse" x1="0" y1="{BASE}" x2="0" y2="{BASE+32}"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="{BASE}" width="{W}" height="32"><rect y="{BASE}" width="{W}" height="32" fill="url(#f)"/></mask>''',
f'''{stat(150, f"{total:,}", "Contributions", f"since {day(first, True)}")}{stat(690, str(best[0]), "Longest streak", f"{day(best[1])} to {day(best[2], best[2].year != now.year)}")}
{medal(420, 82, 42)}<path d="{text(str(run), 420, 97, 42 if run < 100 else 34)}" fill="url(#g)"/><path d="{text("days in a row", 420, 168, 18.5)}" fill="{GOLD}"/><path d="M262 34V150M578 34V150" stroke="{BRONZE}" stroke-width="1.200"/>
<path d="{text("Active days, week by week", X0, 206, 15.5, 0, "start")}" fill="{SOFT}"/><path d="{text(f"{active} of the last {span} days", X1, 206, 15.5, 0, "end")}" fill="{SOFT}"/>
<path d="{towers}" fill="url(#t)"/><g clip-path="url(#c)"><g mask="url(#m)"><path d="{towers}" fill="{GOLD}" transform="translate(0 {n(BASE*1.35)}) scale(1 -.35)"/></g>{water}</g><path d="M{X0-8} {BASE}H{X1+8}" stroke="{GOLD}" stroke-width="1.500"/><path d="{months}" fill="{SOFT}"/>''')

# languages: one gold, ranked, the name and the number beside each bar
rows = ""
for i, (name, v) in enumerate(langs):
    y = 76 + i * 33; L = max(6, v / langs[0][1] * 250); rows += f'<path d="{text("".join(c if 31 < ord(c) < 127 else " " for c in name)[:17], 30, y+6, 17, 0, "start")}" fill="{PALE}"/><rect x="188" y="{y-5}" width="250" height="10" rx="5" fill="#2a2418"/><rect x="188" y="{y-5}" width="{n(L)}" height="10" rx="5" fill="url(#g)"/><path d="{text(f"{v:.0f}%", 506, y+6, 17, 0, "end")}" fill="{SOFT}"/>'
card("languages.svg", 536, 276, "Languages in my public repositories: " + ", ".join(f"{a} {b:.0f}%" for a, b in langs), shine("g", 188, 438, 7), f'<path d="{text("Languages", 30, 42, 21, .4, "start")}" fill="{GOLD}"/><path d="{text(f"across {len(repos)} public repos", 506, 41, 14, 0, "end")}" fill="{SOFT}"/>{rows}')

# the place in Cambodia
card("rank.svg", 292, 276, f"Number {rank} in Cambodia by GitHub contributions, from committers.top" if rank else "Rank in Cambodia, on committers.top", shine("g", 90, 200, 6, -2), f'{medal(146, 104, 50, 60)}<path d="{text(f"#{rank}" if rank else "KH", 146, 119, 40)}" fill="url(#g)"/><path d="{text("in Cambodia", 146, 212, 21)}" fill="{GOLD}"/><path d="{text("GitHub Contributions", 146, 238, 15.5)}" fill="{SOFT}"/>')
button("views.svg", f"{views} profile views" if views else "Profile views", f"{views:,} views" if views else "Profile views", None, True, OUT)
write("stats.json", json.dumps({"updated": str(now), "rank": rank, "views": views, "streak": run, "longest": best[0], "total": total, "year": year["totalContributions"], "languages": {a: round(b, 1) for a, b in langs}}, indent=1), OUT)
print(open(os.path.join(OUT, "stats.json")).read())
