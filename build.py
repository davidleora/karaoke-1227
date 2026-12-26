import json, math, sys, urllib.parse
from datetime import datetime, timezone, timedelta
from html import escape as e
from html.parser import HTMLParser
from data import SHOPS, KANTO
G = json.load(open("geo.json")) | KANTO["geo"]
S = (35.6896, 139.7006)
DIRS = ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"]

def way(lat, lon):
    p1, p2, dl = math.radians(S[0]), math.radians(lat), math.radians(lon - S[1])
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    km = 6371 * 2 * math.asin(math.sqrt(a))
    b = math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) % 360
    return km, b, DIRS[round(b / 45) % 8]

yen = lambda n: f"¥{n:,}"
def four(p, extra=0): return None if None in p else p[0] * 2 + p[1] * 2 + extra
BIG = 9999999

MAX_KM = 40
SHOPS = [s for s in SHOPS if way(G[s["id"]]["lat"], G[s["id"]]["lon"])[0] <= MAX_KM]

rows = []
for s in SHOPS:
    c = s.get("coupon")
    if "room" in s:
        base, tot = [s["room"] / 4] * 2, s["room"]
        cp, ct = [c["room"] / 4] * 2, c["room"]
    else:
        base, tot = s["base"], four(s["base"], s.get("extra", 0))
        cp, ct = (c["prices"], four(c["prices"])) if c else (None, None)
    rows.append((ct or tot or BIG, s, base, tot, cp, ct))
rows.sort(key=lambda r: r[0])

def price(b, c, about=False, bar=0, alt=None, hint=""):
    if b is None: return f'<b class="p">Ask shop</b>' + (f'<small>{hint}</small>' if hint else '')
    a = "about " if about else ""
    r = lambda n: yen(math.ceil(n))
    if alt: return f'<span class="w"><b class="p">{a}{r(b)}</b></span><span class="w"><i>{alt[0]}</i><span class="p">{a}{r(alt[1])}</span></span>'
    if bar: return f'<span class="w"><b class="p">{r(b)}</b></span><span class="w"><i>With drink bar</i><span class="p">about {r(b + bar)}</span></span>'
    if c is None: return f'<b class="p">{a}{r(b)}</b>'
    return f'<span class="w"><i>With coupon</i><b class="p hot">{r(c)}</b></span><span class="w"><i>Without</i><b class="p">{a}{r(b)}</b></span>'

tr = []
for n, (_, s, base, tot, cp, ct) in enumerate(rows, 1):
    g = G[s["id"]]; km, b, d = way(g["lat"], g["lon"])
    q = urllib.parse.quote(s["name"].replace("West Exit", "").strip() + " " + g["addr"])
    c = s.get("coupon"); ab = s.get("about")
    walk = f'<small>{s["walk"] / 1000:.1f} km from the station</small>' if s.get("walk", 0) > 1000 else ""
    deal = []
    al = s.get("alt"); alt = [(al[0], v) for v in (al[1][0], al[1][1], four(al[1]))] if al else [None] * 3
    if c: deal.append(f'<a href="{e(c["url"])}">{e(c["name"])}</a><small>{e(c["note"])}</small>')
    if s.get("need"): deal.append(f'<small>{e(s["need"])}</small>')
    deal = "".join(deal) or '<small>None</small>'
    st, en = s["plan"]
    plan = f'<b>{st}</b>' + (f'<small>{"for " + en if "hours" in en else "until " + en}</small>' if en else "")
    tel = f'<a class="btn" href="tel:{s["tel"].replace("-", "")}">{s["tel"]}</a>'
    book = f'<a class="btn go" href="{e(s["book"])}">Book online</a>' if s["book"] else ""
    ask = "<small>Ask if they take bookings</small>" if s["id"] == "bunko" else ""
    dist = f"{km:.1f}" if km >= 1 else f"{km:.1f}"
    lo = cp or base
    start = 0 if st == "Any time" else 99 if st == "Ask" else int(st[:2])
    tr.append(f'''<tr data-total="{ct or tot or BIG}" data-adult="{lo[0] or BIG}" data-student="{lo[1] or BIG}" data-start="{start}" data-km="{km:.2f}" data-place="{e(s["name"])}" data-station="{e(s["station"])}" data-coupon="{0 if c else 1 if s.get("need") else 2}" data-drinks="{e(s["drinks"])}" data-book="{0 if s["book"] else 1}">
<th scope="row"><span class="h"><span class="n">{n}</span><a href="{e(s["page"])}">{e(s["name"])}</a></span></th>
<td>{e(s["station"])}{walk}</td>
<td >{plan}</td>
<td >{price(base[0], cp and cp[0], bar=s.get("bar", 0), alt=alt[0], hint=s.get("hint", ("", ""))[0])}</td>
<td >{price(base[1], cp and cp[1], ab, s.get("bar", 0), alt[1], s.get("hint", ("", ""))[1])}</td>
<td  class="tot">{price(tot, ct, ab, 4 * s.get("bar", 0), alt[2])}</td>
<td >{deal}</td>
<td >{e(s["drinks"])}</td>
<td ><a class="btn map" href="https://www.google.com/maps/search/?api=1&amp;query={q}"><svg viewBox="0 0 20 20" aria-hidden="true" style="transform:rotate({b:.0f}deg)"><path d="M10 2l6 15-6-3.4L4 17z"/></svg><span>{dist} km {d}</span></a></td>
<td ><span class="acts">{book}{tel}{ask}</span></td>
</tr>''')
now = datetime.now(timezone(timedelta(hours=9)))
html = open("template.html", encoding="utf-8").read().replace("{{ROWS}}", "\n".join(tr)).replace("{{UPDATED}}", f"{now.month}/{now.day} {now:%H:%M}")

class P(HTMLParser):
    V = {"meta", "link", "br", "input", "path"}
    def __init__(s): super().__init__(); s.st = []; s.rows = s.cells = 0
    def handle_starttag(s, t, a):
        s.rows += t == "tr"; s.cells += t in ("td", "th")
        if t not in s.V: s.st.append(t)
    def handle_endtag(s, t):
        if t in s.V: return
        assert s.st and s.st[-1] == t, (t, s.st[-3:]); s.st.pop()
p = P(); p.feed(html); assert not p.st, p.st
assert p.rows == len(SHOPS) + 1 and p.cells == 10 * p.rows, (p.rows, p.cells)
open("index.html", "w", encoding="utf-8").write(html)
print(len(rows), sum(r[3] is not None for r in rows))
for r in rows[:12]: print(r[1]["name"], r[3])
