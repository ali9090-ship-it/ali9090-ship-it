"""Draws a smooth gradient contribution curve (last 30 days) as contributions.svg.

Data source (no extra libraries needed):
  1. GitHub GraphQL API when GITHUB_TOKEN is set (used inside GitHub Actions)
  2. the public contributions page as a fallback (works on your own computer)
Usage:  GH_USER=ali9090-ship-it python generate_graph.py
"""
import os, re, json, math, html, datetime as dt, urllib.request

USER = os.environ.get("GH_USER", "ali9090-ship-it")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
DAYS = 31
PREVIEW = os.environ.get("PREVIEW") == "1"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contributions.svg")

MONO = "'JetBrains Mono','Fira Code','SF Mono',Consolas,'Courier New',monospace"
SANS = "Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
BG, PANEL = "#0b0713", "#130b26"
P1, P2, P3, PINK = "#7c3aed", "#a78bfa", "#c4b5fd", "#d946ef"

# ───────────── data ─────────────
def http(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")

def from_graphql(start, end):
    q = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
      contributionsCollection(from:$from,to:$to){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": q, "variables": {"login": USER, "from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"}}).encode()
    res = json.loads(http("https://api.github.com/graphql", body,
                          {"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "profile-graph"}))
    weeks = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}

def from_page():
    h = http(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "Mozilla/5.0"})
    ids = {m.group(2): m.group(1) for m in re.finditer(r'data-date="(\d{4}-\d{2}-\d{2})"\s+id="(contribution-day-component-\d+-\d+)"', h)}
    out = {}
    for m in re.finditer(r'for="(contribution-day-component-\d+-\d+)"[^>]*>([^<]*)</tool-tip>', h):
        t = m.group(2).strip()
        n = re.match(r"(\d+) contribution", t)
        if m.group(1) in ids:
            out[ids[m.group(1)]] = int(n.group(1)) if n else 0
    return out

def get_counts(days):
    start, end = days[0].isoformat(), days[-1].isoformat()
    data = {}
    if TOKEN:
        try: data = from_graphql(start, end)
        except Exception as e: print("GraphQL failed, using page fallback:", e)
    if not data:
        data = from_page()
    return [data.get(d.isoformat(), 0) for d in days]

# ───────────── smoothing (monotone cubic: no overshoot below zero) ─────────────
def bezier_path(pts):
    n = len(pts)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    dx = [xs[i+1]-xs[i] for i in range(n-1)]
    sl = [(ys[i+1]-ys[i])/dx[i] for i in range(n-1)]
    m = [sl[0]] + [0 if sl[i-1]*sl[i] <= 0 else 2/(1/sl[i-1]+1/sl[i]) for i in range(1, n-1)] + [sl[-1]]
    d = f"M{xs[0]:.1f},{ys[0]:.1f}"
    for i in range(n-1):
        h = dx[i]/3
        d += f" C{xs[i]+h:.1f},{ys[i]+m[i]*h:.1f} {xs[i+1]-h:.1f},{ys[i+1]-m[i+1]*h:.1f} {xs[i+1]:.1f},{ys[i+1]:.1f}"
    return d

def a(s): return "" if PREVIEW else s
def esc(s): return html.escape(s, quote=True)

# ───────────── render ─────────────
def render(days, counts):
    W, H = 1200, 470
    L, R, T, B = 96, 1148, 176, 396
    total, peak = sum(counts), max(counts)
    active = sum(1 for c in counts if c)
    step = max(1, math.ceil(max(peak, 1) / 4)); ymax = step * 4
    X = lambda i: L + i * (R - L) / (len(counts) - 1)
    Y = lambda v: B - v * (B - T) / ymax
    pts = [(X(i), Y(c)) for i, c in enumerate(counts)]
    line = bezier_path(pts)
    area = f"{line} L{R},{B} L{L},{B} Z"

    grid = ""
    for k in range(5):
        v = k * step; y = Y(v)
        grid += (f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="#ffffff" stroke-opacity="{.16 if k==0 else .07}" stroke-dasharray="{"0" if k==0 else "4 8"}"/>'
                 f'<text x="{L-16}" y="{y+6:.1f}" text-anchor="end" font-family="{MONO}" font-size="17" fill="#8b7fb0">{v}</text>')
    xl = ""
    for i, d in enumerate(days):
        if i % 3 == 0 or i == len(days) - 1:
            if i == len(days) - 1 and (len(days) - 1) % 3 == 1: continue
            xl += f'<text x="{X(i):.1f}" y="{B+34}" text-anchor="middle" font-family="{MONO}" font-size="16" fill="#8b7fb0">{d.strftime("%b")} {d.day}</text>'

    dots = ""
    for i, c in enumerate(counts):
        if c: dots += f'<circle cx="{X(i):.1f}" cy="{Y(c):.1f}" r="4.5" fill="{BG}" stroke="#ffffff" stroke-width="2"/>'
    pi = counts.index(peak) if peak else None
    peak_svg = ""
    if peak:
        px, py = X(pi), Y(peak)
        lw = 24 + len(str(peak)) * 12
        peak_svg = (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="url(#brand)" filter="url(#glow)"/><circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="#fff"/>'
                    f'<rect x="{px-lw/2:.1f}" y="{py-48:.1f}" width="{lw}" height="30" rx="15" fill="url(#brand)"/>'
                    f'<text x="{px:.1f}" y="{py-27:.1f}" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="800" fill="#fff">{peak}</text>')
    lx, ly = pts[-1]
    pulse = a(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="8" fill="none" stroke="{PINK}" stroke-width="2"><animate attributeName="r" values="8;22;8" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0;.9" dur="2.4s" repeatCount="indefinite"/></circle>')
    empty = "" if total else f'<text x="{(L+R)/2}" y="{(T+B)/2}" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#a78bfa">No public contributions in the last 30 days yet. Keep building!</text>'
    first, last = days[0], days[-1]
    rng = f'{first.strftime("%b")} {first.day} – {last.strftime("%b")} {last.day}, {last.year}'

    stats = [("ACTIVE DAYS", str(active)), ("BEST DAY", str(peak))]
    sx, sv = "", ""
    sxp = 520
    for k, (lab, val) in enumerate(stats):
        x0 = sxp + k * 190
        sv += (f'<text x="{x0}" y="88" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8b7fb0">{lab}</text>'
               f'<text x="{x0}" y="124" font-family="{SANS}" font-size="34" font-weight="800" fill="#ffffff">{val}</text>')

    body = f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#1b0b3a"/></linearGradient>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="stroke" gradientUnits="userSpaceOnUse" x1="{L}" y1="0" x2="{R}" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset=".5" stop-color="{P2}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P1}" stop-opacity=".55"/><stop offset=".6" stop-color="{PINK}" stop-opacity=".16"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>
<linearGradient id="num" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath>
</defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="1080" cy="40" r="190" fill="{P1}" opacity=".30" filter="url(#blur60)"/><circle cx="120" cy="470" r="170" fill="{PINK}" opacity=".16" filter="url(#blur60)"/></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="25" fill="none" stroke="url(#brand)" stroke-width="2.5"/>
<text x="40" y="56" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="2.5" fill="{P2}">CONTRIBUTION ACTIVITY</text>
<text x="40" y="104" font-family="{SANS}" font-size="30" font-weight="800" fill="#ffffff">Last 30 days</text>
<text x="40" y="136" font-family="{MONO}" font-size="17" fill="#8b7fb0">{esc(rng)}</text>
{sv}
<text x="{W-40}" y="124" text-anchor="end" font-family="{SANS}" font-size="64" font-weight="900" fill="url(#num)">{total}</text>
<text x="{W-40}" y="56" text-anchor="end" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8b7fb0">TOTAL CONTRIBUTIONS</text>
{grid}{xl}
<path d="{area}" fill="url(#fill)">{a('<animate attributeName="opacity" from="0" to="1" begin="0.8s" dur="1.4s" fill="freeze"/>')}</path>
<path d="{line}" pathLength="1" fill="none" stroke="url(#stroke)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="0" filter="url(#glow)">{a('<animate attributeName="stroke-dashoffset" from="1" to="0" dur="2.2s" fill="freeze"/>')}</path>
{dots}{peak_svg}{pulse}{empty}'''
    title = f"Contribution curve for the last 30 days ({rng}): {total} contributions, {active} active days, best day {peak}."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>{body}</svg>')

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [today - dt.timedelta(days=DAYS - 1 - i) for i in range(DAYS)]
    counts = get_counts(days)
    open(OUT, "w", encoding="utf-8").write(render(days, counts))
    print("wrote", OUT, "| total:", sum(counts), "| counts:", counts)
