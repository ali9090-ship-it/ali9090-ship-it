"""Draws a smooth gradient contribution curve (last 12 months) as contributions.svg.

Chart: weekly totals as a smooth curve, month names with that month's total under the
axis, and the busiest week labelled with its exact dates.
Data: GitHub GraphQL API when GITHUB_TOKEN is set (GitHub Actions), otherwise the public
contributions page (works on your own computer).
Usage:  GH_USER=ali9090-ship-it python generate_graph.py
"""
import os, re, json, math, html, calendar, datetime as dt, urllib.request

USER = os.environ.get("GH_USER", "ali9090-ship-it")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
WEEKS = 52
DAYS = WEEKS * 7
PREVIEW = os.environ.get("PREVIEW") == "1"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contributions.svg")

MONO = "'JetBrains Mono','Fira Code','SF Mono',Consolas,'Courier New',monospace"
SANS = "Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
BG, PANEL = "#0b0713", "#130b26"
P1, P2, P3, PINK = "#7c3aed", "#a78bfa", "#c4b5fd", "#d946ef"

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
        n = re.match(r"(\d+) contribution", m.group(2).strip())
        if m.group(1) in ids:
            out[ids[m.group(1)]] = int(n.group(1)) if n else 0
    return out

def get_counts(days):
    start, end = days[0].isoformat(), days[-1].isoformat()
    data = {}
    if TOKEN:
        try: data = from_graphql(start, end)
        except Exception as e: print("GraphQL failed, using page fallback:", e)
    if not data: data = from_page()
    return [data.get(d.isoformat(), 0) for d in days]

def bezier_path(pts):
    """Monotone cubic curve: smooth, never dips below zero."""
    n = len(pts); xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    dx = [xs[i+1]-xs[i] for i in range(n-1)]; sl = [(ys[i+1]-ys[i])/dx[i] for i in range(n-1)]
    m = [sl[0]] + [0 if sl[i-1]*sl[i] <= 0 else 2/(1/sl[i-1]+1/sl[i]) for i in range(1, n-1)] + [sl[-1]]
    d = f"M{xs[0]:.1f},{ys[0]:.1f}"
    for i in range(n-1):
        h = dx[i]/3
        d += f" C{xs[i]+h:.1f},{ys[i]+m[i]*h:.1f} {xs[i+1]-h:.1f},{ys[i+1]-m[i+1]*h:.1f} {xs[i+1]:.1f},{ys[i+1]:.1f}"
    return d

def a(s): return "" if PREVIEW else s
def esc(s): return html.escape(s, quote=True)
def dlabel(d): return f"{d.strftime('%b')} {d.day}"

def render(days, counts):
    W, H = 1200, 510
    L, R, T, B = 96, 1148, 190, 382
    N = len(days)
    total = sum(counts); active = sum(1 for c in counts if c)
    # weekly buckets (each = 7 consecutive days, ending today)
    wk = [sum(counts[i*7:(i+1)*7]) for i in range(WEEKS)]
    wdays = [(days[i*7], days[i*7+6]) for i in range(WEEKS)]
    peak = max(wk)
    step = max(1, math.ceil(max(peak, 1) / 4)); ymax = step * 4
    Xd = lambda k: L + k / (N - 1) * (R - L)          # x for a day index
    Y = lambda v: B - v * (B - T) / ymax
    pts = [(Xd(i*7+3), Y(v)) for i, v in enumerate(wk)]
    line = bezier_path(pts); area = f"{line} L{pts[-1][0]:.1f},{B} L{pts[0][0]:.1f},{B} Z"

    # best day / busiest month
    bi = max(range(N), key=lambda k: counts[k]); best_n, best_d = counts[bi], days[bi]
    months = {}
    for d, c in zip(days, counts): months[(d.year, d.month)] = months.get((d.year, d.month), 0) + c
    bm = max(months, key=months.get)

    # gridlines + y labels
    grid = f'<text x="{L}" y="{T-22}" font-family="{MONO}" font-size="14" fill="#6f648f">CONTRIBUTIONS PER WEEK</text>'
    for k in range(5):
        v = k * step; y = Y(v)
        grid += (f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="#ffffff" stroke-opacity="{.18 if k==0 else .07}" stroke-dasharray="{"0" if k==0 else "4 8"}"/>'
                 f'<text x="{L-16}" y="{y+6:.1f}" text-anchor="end" font-family="{MONO}" font-size="17" fill="#8b7fb0">{v}</text>')

    # date ticks (1st, 8th, 15th, 22nd of every month) + month separators, month names, month totals
    ticks, seps, mlabels = "", "", ""
    for k, d in enumerate(days):
        if d.day in (8, 15, 22): ticks += f'<line x1="{Xd(k):.1f}" y1="{B}" x2="{Xd(k):.1f}" y2="{B+5}" stroke="#ffffff" stroke-opacity=".22"/>'
        if d.day == 1 and k > 0:
            seps += f'<line x1="{Xd(k):.1f}" y1="{T-6}" x2="{Xd(k):.1f}" y2="{B+10}" stroke="#ffffff" stroke-opacity=".10" stroke-dasharray="2 6"/>'
            ticks += f'<line x1="{Xd(k):.1f}" y1="{B}" x2="{Xd(k):.1f}" y2="{B+10}" stroke="{P2}" stroke-opacity=".7"/>'
    segs, start = [], 0
    for k in range(1, N + 1):
        if k == N or days[k].month != days[k-1].month:
            segs.append((start, k - 1)); start = k
    for si, (s, e) in enumerate(segs):
        d = days[s]; cnt = months[(d.year, d.month)]
        x = (Xd(s) + Xd(e)) / 2
        x = min(max(x, L + 22), R + 4)
        mlabels += (f'<text x="{x:.1f}" y="{B+34}" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="700" fill="{P3}">{d.strftime("%b").upper()}</text>'
                    f'<text x="{x:.1f}" y="{B+60}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="800" fill="{"#ffffff" if cnt else "#5b5078"}">{cnt}</text>')
    mlabels += (f'<text x="{L-16}" y="{B+34}" text-anchor="end" font-family="{MONO}" font-size="14" fill="#6f648f">MONTH</text>'
                f'<text x="{L-16}" y="{B+60}" text-anchor="end" font-family="{MONO}" font-size="14" fill="#6f648f">TOTAL</text>')

    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{BG}" stroke="#ffffff" stroke-width="2"/>' for (x, y), v in zip(pts, wk) if v)
    peak_svg = ""
    if peak:
        pi = wk.index(peak); px, py = pts[pi]; s, e = wdays[pi]
        txt = f"{dlabel(s)} – {dlabel(e) if s.month != e.month else e.day} · {peak}"
        lw = len(txt) * 10.2 + 30; lx = min(max(px, L + lw/2), R - lw/2 + 10)
        peak_svg = (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="url(#brand)" filter="url(#glow)"/><circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="#fff"/>'
                    f'<rect x="{lx-lw/2:.1f}" y="{py-52:.1f}" width="{lw:.0f}" height="32" rx="16" fill="url(#brand)"/>'
                    f'<text x="{lx:.1f}" y="{py-31:.1f}" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="800" fill="#fff">{esc(txt)}</text>')
    lx_, ly_ = pts[-1]
    pulse = a(f'<circle cx="{lx_:.1f}" cy="{ly_:.1f}" r="8" fill="none" stroke="{PINK}" stroke-width="2"><animate attributeName="r" values="8;22;8" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0;.9" dur="2.4s" repeatCount="indefinite"/></circle>')
    empty = "" if total else f'<text x="{(L+R)/2}" y="{(T+B)/2}" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#a78bfa">No public contributions yet. Keep building!</text>'

    rng = f"{dlabel(days[0])}, {days[0].year} – {dlabel(days[-1])}, {days[-1].year}"
    last_i = max((k for k in range(N) if counts[k]), default=None)
    last_txt = f"LAST CONTRIBUTION: {dlabel(days[last_i])}" if last_i is not None else "NO CONTRIBUTIONS YET"
    live = (f'<circle cx="46" cy="{H-26}" r="6" fill="#22c55e" filter="url(#glow)">' + a('<animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/>') + '</circle>'
            f'<text x="62" y="{H-21}" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="1.5" fill="#bbf7d0">LIVE</text>'
            f'<text x="112" y="{H-21}" font-family="{MONO}" font-size="14" letter-spacing="1" fill="#8b7fb0">{esc(last_txt)}  ·  AUTO-UPDATES EVERY 30 MIN</text>')
    stats = [("ACTIVE DAYS", str(active)), ("BEST DAY", f"{dlabel(best_d)} · {best_n}" if best_n else "-"),
             ("BUSIEST MONTH", f"{calendar.month_abbr[bm[1]]} · {months[bm]}" if total else "-")]
    sv = ""
    for k, (lab, val) in enumerate(stats):
        x0 = 400 + k * 190
        sv += (f'<text x="{x0}" y="88" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8b7fb0">{lab}</text>'
               f'<text x="{x0}" y="124" font-family="{SANS}" font-size="30" font-weight="800" fill="#ffffff">{esc(val)}</text>')

    body = f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#1b0b3a"/></linearGradient>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="stroke" gradientUnits="userSpaceOnUse" x1="{L}" y1="0" x2="{R}" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset=".5" stop-color="{P2}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P1}" stop-opacity=".55"/><stop offset=".6" stop-color="{PINK}" stop-opacity="0.16"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>
<linearGradient id="num" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="1080" cy="40" r="190" fill="{P1}" opacity=".30" filter="url(#blur60)"/><circle cx="120" cy="470" r="170" fill="{PINK}" opacity=".16" filter="url(#blur60)"/></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="25" fill="none" stroke="url(#brand)" stroke-width="2.5"/>
<text x="40" y="56" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="2.5" fill="{P2}">CONTRIBUTION ACTIVITY</text>
<text x="40" y="104" font-family="{SANS}" font-size="30" font-weight="800" fill="#ffffff">Last 12 months</text>
<text x="40" y="136" font-family="{MONO}" font-size="16" fill="#8b7fb0">{esc(rng)}</text>
{sv}
<text x="{W-40}" y="56" text-anchor="end" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8b7fb0">TOTAL CONTRIBUTIONS</text>
<text x="{W-40}" y="124" text-anchor="end" font-family="{SANS}" font-size="64" font-weight="900" fill="url(#num)">{total}</text>
{grid}{seps}
<path d="{area}" fill="url(#fill)">{a('<animate attributeName="opacity" from="0" to="1" begin="0.8s" dur="1.4s" fill="freeze"/>')}</path>
<path d="{line}" pathLength="1" fill="none" stroke="url(#stroke)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="0" filter="url(#glow)">{a('<animate attributeName="stroke-dashoffset" from="1" to="0" dur="2.4s" fill="freeze"/>')}</path>
{ticks}{dots}{peak_svg}{pulse}{mlabels}{empty}{live}'''
    title = (f"Contribution curve for the last 12 months ({rng}): {total} contributions on {active} active days. "
             f"Best day {dlabel(best_d)} with {best_n}. Busiest month {calendar.month_name[bm[1]]} with {months[bm]}.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>{body}</svg>')

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [today - dt.timedelta(days=DAYS - 1 - i) for i in range(DAYS)]
    counts = get_counts(days)
    open(OUT, "w", encoding="utf-8").write(render(days, counts))
    print("wrote", OUT, "| total:", sum(counts), "| active days:", sum(1 for c in counts if c))
