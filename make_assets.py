"""Generates the SVG artwork for Mohd Ali's GitHub profile README.
Run:  python make_assets.py   -> writes the .svg files next to this script.
Edit the DATA blocks (skills, projects, certificates ...) and re-run."""
import os, html, textwrap

PREVIEW = os.environ.get("PREVIEW") == "1"      # static mode for local previews only
OUT = os.path.dirname(os.path.abspath(__file__))

MONO = "'JetBrains Mono','Fira Code','SF Mono',Consolas,'Courier New',monospace"
SANS = "Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
BG, PANEL = "#0b0713", "#130b26"
P1, P2, P3, PINK = "#7c3aed", "#a78bfa", "#c4b5fd", "#d946ef"

def esc(s): return html.escape(s, quote=True)
def save(name, svg): open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)
def svg_wrap(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{body}</svg>')
def anim(s): return "" if PREVIEW else s

DEFS = f'''
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#1b0b3a"/></linearGradient>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{P3}"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<filter id="blur60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
'''

def card(W, H, inner, title, r=22):
    body = (f'<defs>{DEFS}</defs><rect width="{W}" height="{H}" rx="{r}" fill="url(#bg)"/>'
            f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="{r-1}" fill="none" stroke="url(#brand)" stroke-width="2.5"/>{inner}')
    return svg_wrap(W, H, body, title)

def chip(x, y, t, h=38, size=16, filled=False, fam=None):
    fam = fam or MONO
    w = len(t) * size * 0.7 + 32
    if filled:
        r = f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="url(#brand)"/>'
        c = "#fff"
    else:
        r = f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="{P1}" fill-opacity=".16" stroke="{P2}" stroke-opacity=".55"/>'
        c = P3
    return r + f'<text x="{x+w/2:.0f}" y="{y+h/2+size*0.35:.0f}" text-anchor="middle" font-family="{fam}" font-size="{size}" font-weight="700" fill="{c}">{esc(t)}</text>', w

# ───────────────────────── BANNER ─────────────────────────
def banner():
    W, H = 1200, 420
    bars = [70, 110, 85, 135, 105, 150, 125]
    bx0, base = 800, 306
    bar_svg = ""
    for i, h in enumerate(bars):
        x = bx0 + i * 44
        alt = [h * .55, h * 1.12, h * .8]
        vh = ";".join(f"{v:.0f}" for v in [h] + alt + [h]); vy = ";".join(f"{base - v:.0f}" for v in [h] + alt + [h])
        a = anim(f'<animate attributeName="height" values="{vh}" dur="{4+i*0.35:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{vy}" dur="{4+i*0.35:.2f}s" repeatCount="indefinite"/>')
        bar_svg += f'<rect x="{x}" y="{base-h}" width="30" height="{h}" rx="6" fill="url(#brand)" opacity="{0.55+0.06*i:.2f}">{a}</rect>'
    pts = " ".join(f"{bx0+15+i*44},{base-h-20-(i%3)*5}" for i, h in enumerate(bars))
    chips = ""
    for ry, row in [(252, ["EXCEL", "POWER BI", "PYTHON", "TABLEAU"]), (298, ["POSTGRESQL", "MICROSOFT FABRIC"])]:
        x = 60
        for t in row:
            c, w = chip(x, ry, t, size=16); chips += c; x += w + 12
    body = f'''<defs>{DEFS}
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".045"/></pattern>
<clipPath id="r"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="180" cy="350" r="190" fill="{P1}" opacity=".35" filter="url(#blur60)">{anim('<animate attributeName="cx" values="180;320;180" dur="14s" repeatCount="indefinite"/>')}</circle>
<circle cx="1050" cy="350" r="170" fill="{PINK}" opacity=".22" filter="url(#blur60)">{anim('<animate attributeName="cy" values="350;260;350" dur="11s" repeatCount="indefinite"/>')}</circle>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<text x="60" y="88" font-family="{MONO}" font-size="21" fill="{P2}">&gt; hello, world<tspan>_{anim('<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>')}</tspan></text>
<text x="56" y="182" font-family="{SANS}" font-size="84" font-weight="900" letter-spacing="3" fill="url(#name)">MOHD ALI</text>
<text x="60" y="228" font-family="{SANS}" font-size="25" fill="#e9defc">Turning raw data into insights, dashboards and models.</text>
{chips}
<rect x="60" y="352" width="300" height="42" rx="21" fill="#052e16" fill-opacity=".55" stroke="#22c55e" stroke-opacity=".6"/>
<circle cx="86" cy="373" r="7" fill="#22c55e" filter="url(#glow)">{anim('<animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/>')}</circle>
<text x="106" y="379" font-family="{MONO}" font-size="17" font-weight="700" fill="#bbf7d0">OPEN TO INTERNSHIPS</text>
<rect x="760" y="70" width="380" height="290" rx="20" fill="{PANEL}" fill-opacity=".85" stroke="{P2}" stroke-opacity=".4"/>
<circle cx="786" cy="96" r="6" fill="#f472b6"/><circle cx="806" cy="96" r="6" fill="#fbbf24"/><circle cx="826" cy="96" r="6" fill="#4ade80"/>
<text x="852" y="102" font-family="{MONO}" font-size="16" fill="#9ca3af">insights.dashboard</text>
<line x1="780" y1="{base+8}" x2="1120" y2="{base+8}" stroke="#ffffff" stroke-opacity=".12"/>
{bar_svg}
<polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="700" filter="url(#glow)" opacity=".9">{anim('<animate attributeName="stroke-dashoffset" values="700;0" dur="3.5s" repeatCount="indefinite"/>')}</polyline>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="27" fill="none" stroke="url(#brand)" stroke-opacity=".55" stroke-width="2"/>
</g>'''
    save("banner.svg", svg_wrap(W, H, body, "Mohd Ali: Data Analytics, Data Science and AI/ML. Open to internships."))

# ───────────────────────── SECTION HEADERS ─────────────────────────
def header(fname, num, title, sub=""):
    W, H = 1200, 84
    start = 96 + len(title) * 24 + 30
    body = f'''<defs>{DEFS}
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P2}"/><stop offset="1" stop-color="{P1}" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="10" width="72" height="64" rx="16" fill="url(#brand)"/>
<text x="36" y="52" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="#fff">{num}</text>
<text x="96" y="40" font-family="{SANS}" font-size="32" font-weight="800" letter-spacing="3" fill="#ffffff">{esc(title)}</text>
<text x="98" y="66" font-family="{MONO}" font-size="16" fill="{P2}">{esc(sub)}</text>
<rect x="{start}" y="40" width="{W-6-start}" height="3" rx="1.5" fill="url(#ln)"/>
{anim(f'<circle r="5" fill="#fff" filter="url(#glow)"><animateMotion dur="4s" repeatCount="indefinite" path="M{start},41.5 H{W-6}"/></circle>')}'''
    save(fname, svg_wrap(W, H, body, title))

# ───────────────────────── ABOUT (code window) ─────────────────────────
def terminal():
    W = 1200
    K, N, S, C, PN = "#f0abfc", "#ffffff", "#a5f3fc", "#6b7280", "#9ca3af"
    lines = [
        [("# about_me.py", C)],
        [("class ", K), ("MohdAli", "#fde68a"), (":", PN)],
        [("    role       = ", N), ('"3rd-year B.E. CSE (AI & ML) student"', S)],
        [("    college    = ", N), ('"M.H. Saboo Siddik College of Engineering"', S)],
        [("    cgpa       = ", N), ("8.5", "#fde68a")],
        [("    location   = ", N), ('"Mumbai, India"', S)],
        [("    experience = ", N), ('"Data Analyst Intern @ Thiranex"', S)],
        [("    focus      = [", N), ('"Data Analytics"', S), (", ", PN), ('"Business Intelligence"', S), (", ", PN), ('"AI/ML"', S), ("]", N)],
        [("    tools      = [", N), ('"Excel"', S), (", ", PN), ('"Power BI"', S), (", ", PN), ('"Python"', S), (", ", PN), ('"SQL"', S), ("]", N)],
        [("", N)],
        [("    def ", K), ("mission", "#93c5fd"), ("(self):", PN)],
        [("        return ", K), ('"turn raw data into meaningful insights"', S)],
        [("", N)],
        [("    open_to    = ", N), ('"Internships"', S)],
    ]
    lh, top = 36, 100
    H = top + len(lines) * lh + 24
    rows = ""
    for i, parts in enumerate(lines):
        spans = "".join(f'<tspan fill="{c}">{esc(t).replace(" ", "&#160;")}</tspan>' for t, c in parts)
        op = "1" if PREVIEW else "0"
        a = anim(f'<animate attributeName="opacity" from="0" to="1" begin="{0.25*i:.2f}s" dur="0.4s" fill="freeze"/>')
        y = top + i * lh
        rows += (f'<text x="40" y="{y}" font-family="{MONO}" font-size="19" fill="#4b5563" opacity="{op}">{a}{i+1:>2}</text>'
                 f'<text x="92" y="{y}" font-family="{MONO}" font-size="21" opacity="{op}" xml:space="preserve">{spans}{a}</text>')
    body = f'''<defs>{DEFS}</defs>
<rect width="{W}" height="{H}" rx="22" fill="#0d0818"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="url(#brand)" stroke-opacity=".6" stroke-width="2"/>
<rect width="{W}" height="54" rx="22" fill="{PANEL}"/><rect y="30" width="{W}" height="24" fill="{PANEL}"/>
<circle cx="34" cy="27" r="7" fill="#f472b6"/><circle cx="58" cy="27" r="7" fill="#fbbf24"/><circle cx="82" cy="27" r="7" fill="#4ade80"/>
<text x="{W/2}" y="33" text-anchor="middle" font-family="{MONO}" font-size="17" fill="#9ca3af">about_me.py</text>{rows}'''
    save("about.svg", svg_wrap(W, H, body, "About Mohd Ali: third-year B.E. CSE (AI and ML) student at M.H. Saboo Siddik College of Engineering, Mumbai. Data Analyst Intern at Thiranex. Open to internships."))

# ───────────────────────── GLANCE TILES ─────────────────────────
def glance():
    W, H = 1200, 150
    tiles = [("LEVEL", "3rd Year"), ("DEGREE", "CSE · AI & ML"), ("BASED IN", "Mumbai, India"), ("OPEN TO", "Internships")]
    tw, gap, out = 282, 24, ""
    for i, (k, v) in enumerate(tiles):
        x = i * (tw + gap)
        d = anim(f'<animate attributeName="opacity" values=".55;1;.55" begin="{i*0.6}s" dur="3.6s" repeatCount="indefinite"/>')
        out += (f'<rect x="{x+1}" y="1" width="{tw-2}" height="{H-2}" rx="22" fill="url(#bg)" stroke="url(#brand)" stroke-width="2.5"/>'
                f'<circle cx="{x+34}" cy="42" r="6" fill="{PINK}">{d}</circle>'
                f'<text x="{x+50}" y="48" font-family="{MONO}" font-size="17" font-weight="700" letter-spacing="2" fill="{P2}">{k}</text>'
                f'<text x="{x+28}" y="108" font-family="{SANS}" font-size="28" font-weight="800" fill="#fff">{esc(v)}</text>')
    save("glance.svg", svg_wrap(W, H, f"<defs>{DEFS}</defs>{out}", "At a glance: third year, B.E. CSE AI and ML, based in Mumbai, open to internships"))

# ───────────────────────── TICKER ─────────────────────────
def ticker():
    W, H = 1200, 70
    items = ["EXCEL", "POWER BI", "PYTHON", "TABLEAU", "POSTGRESQL", "MICROSOFT FABRIC", "SQL", "PANDAS", "NUMPY", "SCIKIT-LEARN", "MATPLOTLIB", "SEABORN", "GIT"]
    x, row = 0, ""
    for t in items:
        c, w = chip(x, 14, t, h=42, size=18); row += c; x += w + 16
    sw = x
    a = anim(f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{sw:.0f} 0" dur="40s" repeatCount="indefinite"/>')
    body = f"""<defs>{DEFS}
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>
<g mask="url(#m)"><g>{a}{row}<g transform="translate({sw:.0f},0)">{row}</g><g transform="translate({2*sw:.0f},0)">{row}</g></g></g>"""
    save("ticker.svg", svg_wrap(W, H, body, "Skills: Excel, Power BI, Python, Tableau, PostgreSQL, Microsoft Fabric, SQL, Pandas, NumPy, Scikit-learn"))

# ───────────────────────── OBJECTIVE ─────────────────────────
def objective():
    W, H = 1200, 260
    lines = ["To start my career in a data-driven role where I analyse real",
             "business problems, build dashboards and models that support",
             "decisions, and keep growing under experienced mentors.",
             "Also open to open-source collaboration on data and ML projects."]
    t = "".join(f'<text x="150" y="{78+i*40}" font-family="{SANS}" font-size="26" fill="{"#e9defc" if i<3 else P3}">{esc(l)}</text>' for i, l in enumerate(lines))
    inner = f'<text x="36" y="150" font-family="Georgia,serif" font-size="150" font-weight="700" fill="url(#brand)" opacity=".9">&#8220;</text>{t}'
    save("objective.svg", card(W, H, inner, "", 24).replace('aria-label=""', 'aria-label="Career objective"'))

# ───────────────────────── SKILLS (from resume + your main tools) ─────────────────────────
SKILLS = [
    ("LANGUAGES", ["Python", "SQL"]),
    ("ANALYTICS TOOLS", ["Excel", "Power BI", "Tableau", "Microsoft Fabric"]),
    ("DATABASE", ["PostgreSQL"]),
    ("DATA & ML", ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn"]),
    ("CORE SKILLS", ["Data Cleaning", "EDA", "Data Visualization", "Dashboard Development", "Statistical Analysis", "Machine Learning"]),
    ("DEV TOOLS", ["Git", "GitHub", "VS Code", "Jupyter Notebook"]),
]
def skills():
    W, x0, maxx, ch, gap = 1200, 270, 1160, 42, 12
    y, out = 36, ""
    for cat, items in SKILLS:
        x, line, top, placed = x0, 0, y, ""
        for t in items:
            w = len(t) * 11.2 + 36
            if x + w > maxx: x, line = x0, line + 1
            cy = top + line * (ch + 10)
            placed += (f'<rect x="{x:.0f}" y="{cy}" width="{w:.0f}" height="{ch}" rx="12" fill="url(#brand)"/>'
                       f'<text x="{x+w/2:.0f}" y="{cy+27}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="#fff">{esc(t)}</text>')
            x += w + gap
        rh = (line + 1) * (ch + 10) - 10
        out += (f'<text x="40" y="{top+ch/2+6}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1.5" fill="{P2}">{esc(cat)}</text>' + placed +
                f'<line x1="40" y1="{top+rh+16}" x2="{W-40}" y2="{top+rh+16}" stroke="#ffffff" stroke-opacity=".07"/>')
        y = top + rh + 34
    H = y + 6
    save("skills.svg", card(W, H, out, "Skills: Python, SQL, Excel, Power BI, Tableau, Microsoft Fabric, PostgreSQL, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Git, GitHub, VS Code, Jupyter Notebook"))

# ───────────────────────── WORKFLOW ─────────────────────────
def pipeline():
    W, H = 1200, 250
    nodes = [("CLEAN", "Missing values,", "duplicates, formats"), ("EXPLORE", "EDA, distributions,", "correlations"),
             ("ANALYSE", "SQL queries,", "statistics"), ("VISUALIZE", "Power BI, Excel,", "Tableau, Matplotlib"), ("COMMUNICATE", "Clear insights and", "recommendations")]
    xs = [120 + i * 240 for i in range(5)]
    out = f'<line x1="{xs[0]}" y1="70" x2="{xs[-1]}" y2="70" stroke="{P2}" stroke-opacity=".7" stroke-width="3" stroke-dasharray="10 10">{anim(chr(60)+"animate attributeName=\"stroke-dashoffset\" values=\"0;-40\" dur=\"1.2s\" repeatCount=\"indefinite\"/"+chr(62))}</line>'
    for i, (x, (t, a, b)) in enumerate(zip(xs, nodes)):
        ring = anim(f'<circle cx="{x}" cy="70" r="40" fill="none" stroke="{PINK}" stroke-width="2"><animate attributeName="r" values="40;58;40" begin="{i*0.5}s" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0;.7" begin="{i*0.5}s" dur="3s" repeatCount="indefinite"/></circle>')
        out += (ring + f'<circle cx="{x}" cy="70" r="40" fill="{BG}" stroke="url(#brand)" stroke-width="4"/>'
                f'<text x="{x}" y="80" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="#fff">{i+1}</text>'
                f'<text x="{x}" y="150" text-anchor="middle" font-family="{SANS}" font-size="23" font-weight="800" letter-spacing="1.5" fill="#fff">{t}</text>'
                f'<text x="{x}" y="182" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#a1a1aa">{esc(a)}</text>'
                f'<text x="{x}" y="206" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#a1a1aa">{esc(b)}</text>')
    save("pipeline.svg", svg_wrap(W, H, f"<defs>{DEFS}</defs>{out}", "My data workflow: clean, explore, analyse, visualize, communicate"))

# ───────────────────────── AI/ML CARDS ─────────────────────────
def aiml():
    W, H = 1200, 200
    items = [("SUPERVISED", "Regression and classification with Scikit-learn"), ("UNSUPERVISED", "Clustering and pattern discovery"),
             ("EVALUATION", "Train/test split, metrics and validation"), ("END TO END", "Data, cleaning, modelling, evaluation, insight")]
    tw, gap, out = 282, 24, ""
    for i, (t, d) in enumerate(items):
        x = i * (tw + gap)
        out += (f'<rect x="{x+1}" y="1" width="{tw-2}" height="{H-2}" rx="22" fill="url(#bg)" stroke="url(#brand)" stroke-width="2.5"/>'
                f'<rect x="{x+28}" y="30" width="44" height="6" rx="3" fill="url(#brand)"/>'
                f'<text x="{x+28}" y="78" font-family="{MONO}" font-size="21" font-weight="800" letter-spacing="1.5" fill="#fff">{t}</text>')
        for j, l in enumerate(textwrap.wrap(d, 25)):
            out += f'<text x="{x+28}" y="{112+j*27}" font-family="{SANS}" font-size="19" fill="#c9bfe3">{esc(l)}</text>'
    save("aiml.svg", svg_wrap(W, H, f"<defs>{DEFS}</defs>{out}", "AI and ML focus: supervised learning, unsupervised learning, model evaluation, end-to-end workflow"))

# ───────────────────────── PROJECTS (from resume) ─────────────────────────
PROJECTS = [
    ("p-taxi.svg", "01", "Taxi Ride Analysis Dashboard", ["POWER BI", "POWER QUERY", "DAX"],
     ["Built an interactive Power BI dashboard to analyze taxi rides, revenue, trip distance, payment methods, locations, and passenger trends.",
      "Cleaned and transformed raw data using Power Query and developed calculated measures and KPIs using DAX."]),
    ("p-customer.svg", "02", "Customer Behavior Analysis", ["PYTHON", "SQL", "POWER BI", "JUPYTER"],
     ["Data analytics project showcasing customer behavior analysis using Python, SQL, and Power BI."]),
    ("p-sql.svg", "03", "SQL Music Store Analysis", ["SQL"],
     ["Analyzed a relational music-store database using SQL to extract business insights from sales, customer, artist, genre, and purchase data.",
      "Used joins, aggregations, subqueries, filtering, and sorting to answer business questions and identify important trends."]),
    ("p-vrinda.svg", "04", "Vrinda Store Annual Sales Dashboard", ["EXCEL", "PIVOT TABLES", "PIVOT CHARTS"],
     ["Created an interactive Excel dashboard to analyze sales, orders, customer demographics, sales channels, order status, and top-performing states.",
      "Used Pivot Tables, Pivot Charts, slicers, data cleaning, and formatting to transform retail data into actionable business insights."]),
]
def projects():
    W = 1200
    for fname, num, title, tags, bullets in PROJECTS:
        tagsvg, x = "", 40
        for t in tags:
            c, w = chip(x, 96, t, h=34, size=15); tagsvg += c; x += w + 10
        y, bsvg = 190, ""
        for b in bullets:
            bsvg += f'<circle cx="52" cy="{y-6}" r="5" fill="{PINK}"/>'
            for l in textwrap.wrap(b, 94):
                bsvg += f'<text x="72" y="{y}" font-family="{SANS}" font-size="20" fill="#d9d0ee">{esc(l)}</text>'; y += 30
            y += 10
        H = y + 36
        inner = (f'<text x="40" y="42" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="2" fill="{P2}">PROJECT {num}</text>'
                 f'<text x="40" y="82" font-family="{SANS}" font-size="34" font-weight="800" fill="#fff">{esc(title)}</text>{tagsvg}'
                 f'<line x1="40" y1="148" x2="{W-40}" y2="148" stroke="#ffffff" stroke-opacity=".08"/>{bsvg}'
                 f'<text x="{W-40}" y="{H-22}" text-anchor="end" font-family="{MONO}" font-size="17" font-weight="700" fill="{P2}">VIEW ON GITHUB  →</text>')
        save(fname, card(W, H, inner, f"Project {num}: {title}. " + " ".join(bullets)))

# ───────────────────────── EDUCATION (from resume) ─────────────────────────
def education():
    W = 1200
    items = [("2024 – 2028", "B.E. Computer Science Engineering (AI & ML)", "M.H. Saboo Siddik College of Engineering · Mumbai, India", True, "8.5", "CGPA"),
             ("2022 – 2024", "Higher Secondary Certificate (HSC), Class XII", "Rais High School and Jr. College · Maharashtra, India", False, "75.17%", "PERCENTAGE"),
             ("2021 – 2022", "Secondary School Certificate (SSC), Class X", "Rasi High School · Maharashtra, India", False, "83.80%", "PERCENTAGE")]
    out, step, top = "", 112, 36
    out += f'<line x1="64" y1="{top+22}" x2="64" y2="{top+22+step*2}" stroke="{P2}" stroke-opacity=".5" stroke-width="3" stroke-dasharray="6 6"/>'
    for i, (yr, t, sub, cur, val, lab) in enumerate(items):
        y = top + i * step
        ring = anim(f'<circle cx="64" cy="{y+22}" r="14" fill="none" stroke="{PINK}" stroke-width="2"><animate attributeName="r" values="14;26;14" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0;.8" dur="2.6s" repeatCount="indefinite"/></circle>') if cur else ""
        out += (ring + f'<circle cx="64" cy="{y+22}" r="14" fill="{BG}" stroke="url(#brand)" stroke-width="4"/>'
                f'<text x="112" y="{y+14}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1.5" fill="{P2}">{yr}</text>'
                f'<text x="112" y="{y+50}" font-family="{SANS}" font-size="28" font-weight="800" fill="#fff">{esc(t)}</text>'
                f'<text x="112" y="{y+82}" font-family="{SANS}" font-size="21" fill="#c9bfe3">{esc(sub)}</text>'
                f'<text x="{W-40}" y="{y+46}" text-anchor="end" font-family="{SANS}" font-size="44" font-weight="900" fill="url(#name)">{val}</text>'
                f'<text x="{W-40}" y="{y+72}" text-anchor="end" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="2" fill="{P2}">{lab}</text>')
    H = top + step * 2 + 112
    save("edu.svg", card(W, H, out, "Education: B.E. Computer Science Engineering (AI and ML) 2024 to 2028, CGPA 8.5, M.H. Saboo Siddik College of Engineering; HSC 2022 to 2024, 75.17 percent, Rais High School and Jr. College; SSC 2021 to 2022, 83.80 percent, Rasi High School"))

# ───────────────────────── EXPERIENCE (from resume) ─────────────────────────
def experience():
    W = 1200
    role, org, when = "Data Analyst Intern", "Thiranex · Remote", "JUNE 2026 – JULY 2026"
    bullets = ["Worked on data analytics projects involving data cleaning, visualization, and dashboard creation using Excel, SQL, Power BI, and Tableau.",
               "Analyzed real-world datasets and presented meaningful insights through interactive dashboards and visual reports."]
    y, bsvg = 150, ""
    for b in bullets:
        bsvg += f'<circle cx="52" cy="{y-6}" r="5" fill="{PINK}"/>'
        for l in textwrap.wrap(b, 94):
            bsvg += f'<text x="72" y="{y}" font-family="{SANS}" font-size="21" fill="#d9d0ee">{esc(l)}</text>'; y += 31
        y += 10
    H = y + 24
    inner = (f'<text x="40" y="66" font-family="{SANS}" font-size="36" font-weight="800" fill="#fff">{role}</text>'
             f'<text x="{W-40}" y="62" text-anchor="end" font-family="{MONO}" font-size="19" font-weight="700" fill="{P2}">{when}</text>'
             f'<text x="40" y="104" font-family="{SANS}" font-size="24" font-weight="600" fill="{P3}">{org}</text>'
             f'<line x1="40" y1="122" x2="{W-40}" y2="122" stroke="#ffffff" stroke-opacity=".08"/>{bsvg}')
    save("exp.svg", card(W, H, inner, "Experience: Data Analyst Intern at Thiranex, remote, June 2026 to July 2026. " + " ".join(bullets)))

# ───────────────────────── CERTIFICATIONS (from resume) ─────────────────────────
CERTS = [  # (file, title, issuer, date, id, verify-link or None)
    ("cert-1.svg", "Certificate Program in Artificial Intelligence & Machine Learning", "Skill India and NSDC via Internshala Trainings · Grade A", "10 AUG 2026", "zznme0ezr3xx7k8q", True),
    ("cert-2.svg", "Data Analytics Job Simulation", "Deloitte Australia via Forage", "7 JUL 2026", "", False),
    ("cert-3.svg", "Data Analytics Internship", "Thiranex · 08 Jun – 07 Jul 2026", "JUL 2026", "THX-JUN0826-1264", True),
    ("cert-4.svg", "Basics of Data Analytics", "Physics Wallah and Microsoft", "13 JUN 2026", "", True),
    ("cert-5.svg", "Data Analytics Course", "Tutedude", "26 JUN 2026", "TD-ANSA-DA-1711", False),
]
def certs():
    W, H = 1200, 112
    for fname, title, issuer, date, cid, verify in CERTS:
        right = f'<text x="{W-36}" y="42" text-anchor="end" font-family="{MONO}" font-size="17" font-weight="800" letter-spacing="1.5" fill="{P3}">{date}</text>'
        if cid: right += f'<text x="{W-36}" y="68" text-anchor="end" font-family="{MONO}" font-size="14" fill="#8b7fb0">ID {cid}</text>'
        if verify: right += f'<text x="{W-36}" y="94" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="800" letter-spacing="1.5" fill="{PINK}">VERIFY CREDENTIAL  →</text>'
        inner = (f'<circle cx="58" cy="{H/2}" r="24" fill="url(#brand)"/><path d="M47 {H/2} l8 9 l15 -17" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<text x="102" y="{H/2-6}" font-family="{SANS}" font-size="24" font-weight="800" fill="#fff">{esc(title)}</text>'
                 f'<text x="102" y="{H/2+26}" font-family="{SANS}" font-size="19" fill="{P3}">{esc(issuer)}</text>{right}')
        save(fname, card(W, H, inner, f"Certification: {title}. {issuer}. {date.title()}.", 20))

# ───────────────────────── LEARNING ─────────────────────────
def learning():
    W, H = 1200, 130
    out, x = f'<text x="40" y="46" font-family="{MONO}" font-size="17" font-weight="700" letter-spacing="2" fill="{P2}">GOING DEEPER THROUGH MY B.E. (AI &amp; ML)</text>', 40
    for t in ["Machine Learning", "Artificial Intelligence", "Business Intelligence", "Advanced Analytics"]:
        c, w = chip(x, 66, t, h=44, size=20, fam=SANS); out += c; x += w + 14
    save("learn.svg", card(W, H, out, "Currently learning: Machine Learning, Artificial Intelligence, Business Intelligence, Advanced Analytics"))

# ───────────────────────── CTA + FOOTER ─────────────────────────
def cta():
    W, H = 1200, 230
    body = f'''<defs>{DEFS}<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="1050" cy="40" r="200" fill="{P1}" opacity=".35" filter="url(#blur60)">{anim('<animate attributeName="opacity" values=".25;.5;.25" dur="5s" repeatCount="indefinite"/>')}</circle></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="25" fill="none" stroke="url(#brand)" stroke-width="3"/>
<text x="{W/2}" y="92" text-anchor="middle" font-family="{SANS}" font-size="46" font-weight="900" fill="url(#name)">Let's turn data into decisions.</text>
<text x="{W/2}" y="140" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#e9defc">Open to Data Analyst, Data Science, AI/ML and BI internships,</text>
<text x="{W/2}" y="172" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#e9defc">entry-level roles, and open-source collaboration.</text>'''
    save("cta.svg", svg_wrap(W, H, body, "Open to internships and collaboration. Let's connect."))

def footer():
    W, H = 1200, 120
    d1 = "M0,60 C200,20 400,100 600,60 C800,20 1000,100 1200,60 V120 H0Z"; d1b = "M0,60 C200,100 400,20 600,60 C800,100 1000,20 1200,60 V120 H0Z"
    d2 = "M0,75 C250,40 450,110 700,75 C900,45 1050,100 1200,75 V120 H0Z"; d2b = "M0,75 C250,110 450,40 700,75 C900,105 1050,50 1200,75 V120 H0Z"
    body = f'''<defs>{DEFS}</defs>
<path d="{d1}" fill="{P1}" fill-opacity=".45">{anim(f'<animate attributeName="d" dur="8s" repeatCount="indefinite" values="{d1};{d1b};{d1}"/>')}</path>
<path d="{d2}" fill="{PINK}" fill-opacity=".3">{anim(f'<animate attributeName="d" dur="11s" repeatCount="indefinite" values="{d2};{d2b};{d2}"/>')}</path>
<text x="{W/2}" y="96" text-anchor="middle" font-family="{MONO}" font-size="18" fill="#e9defc">Thanks for stopping by.</text>'''
    save("footer.svg", svg_wrap(W, H, body, "Footer wave"))

# ───────────────────────── CONTACT TILES (links from resume) ─────────────────────────
CONTACTS = [
    ("c-github.svg", "GITHUB", "ali9090-ship-it", "github"),
    ("c-linkedin.svg", "LINKEDIN", "mohdali-cse", "linkedin"),
    ("c-email.svg", "EMAIL", "ansariali0006@gmail.com", "email"),
    ("c-portfolio.svg", "PORTFOLIO", "mohdaliportfolio.vercel.app", "globe"),
]
GH_PATH = "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"

def contacts():
    W, H = 300, 150
    for i, (fname, label, value, icon) in enumerate(CONTACTS):
        cx, cy = 52, 52
        if icon == "github":
            g = f'<path d="{GH_PATH}" fill="#fff" transform="translate({cx-15},{cy-15}) scale(1.875)"/>'
        elif icon == "linkedin":
            g = f'<text x="{cx}" y="{cy+10}" text-anchor="middle" font-family="{SANS}" font-size="29" font-weight="900" fill="#fff">in</text>'
        elif icon == "email":
            g = (f'<rect x="{cx-15}" y="{cy-11}" width="30" height="22" rx="4" fill="none" stroke="#fff" stroke-width="2.6"/>'
                 f'<polyline points="{cx-14},{cy-9} {cx},{cy+3} {cx+14},{cy-9}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
        else:
            g = (f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="#fff" stroke-width="2.6"/>'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="6" ry="14" fill="none" stroke="#fff" stroke-width="2.2"/>'
                 f'<line x1="{cx-14}" y1="{cy}" x2="{cx+14}" y2="{cy}" stroke="#fff" stroke-width="2.2"/>')
        glow = anim(f'<animate attributeName="stroke-opacity" values=".55;1;.55" begin="{i*0.7}s" dur="3.4s" repeatCount="indefinite"/>')
        ring = anim(f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{PINK}" stroke-width="2"><animate attributeName="r" values="28;42;28" begin="{i*0.7}s" dur="3.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0;.7" begin="{i*0.7}s" dur="3.4s" repeatCount="indefinite"/></circle>')
        body = f"""<defs>{DEFS}</defs>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="22" fill="url(#bg)" stroke="url(#brand)" stroke-width="2.5">{glow}</rect>
{ring}<circle cx="{cx}" cy="{cy}" r="28" fill="url(#brand)"/>{g}
<text x="{W-26}" y="58" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="1.5" fill="{P2}">OPEN  →</text>
<text x="26" y="110" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="2.5" fill="{P2}">{label}</text>
<text x="26" y="136" font-family="{SANS}" font-size="17" font-weight="700" fill="#fff">{esc(value)}</text>"""
        save(fname, svg_wrap(W, H, body, f"{label.title()}: {value}"))

# ───────────────────────── THANK-YOU FOOTER ─────────────────────────
def footer():
    W, H = 1200, 300
    stars = [(90, 60, 1.0, 0.0), (230, 130, .7, .8), (360, 52, .8, 1.6), (520, 168, .6, .4), (700, 46, .9, 1.2),
             (860, 150, .7, 2.0), (1000, 64, 1.0, .6), (1110, 140, .8, 1.4), (150, 190, .6, 2.2), (1070, 196, .6, 1.0)]
    st = ""
    for x, y, sc, d in stars:
        tw = anim(f'<animate attributeName="opacity" values=".15;1;.15" begin="{d}s" dur="3s" repeatCount="indefinite"/>')
        st += f'<path d="M0,-10 L2.6,-2.6 L10,0 L2.6,2.6 L0,10 L-2.6,2.6 L-10,0 L-2.6,-2.6Z" fill="{P3}" transform="translate({x},{y}) scale({sc*1.1})" opacity="{0.8 if PREVIEW else 0.15}">{tw}</path>'
    w1 = "M0,236 C200,206 400,266 600,236 C800,206 1000,266 1200,236 V300 H0Z"
    w1b = "M0,236 C200,266 400,206 600,236 C800,266 1000,206 1200,236 V300 H0Z"
    w2 = "M0,256 C250,226 450,286 700,256 C900,230 1050,282 1200,256 V300 H0Z"
    w2b = "M0,256 C250,286 450,226 700,256 C900,282 1050,230 1200,256 V300 H0Z"
    beat = anim(f'<animateTransform attributeName="transform" type="scale" values="1;1.25;1" dur="1.4s" repeatCount="indefinite" additive="sum"/>')
    body = f"""<defs>{DEFS}<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="200" cy="120" r="200" fill="{P1}" opacity=".32" filter="url(#blur60)"/>
<circle cx="1020" cy="110" r="190" fill="{PINK}" opacity=".22" filter="url(#blur60)"/>
{st}
<text x="{W/2}" y="122" text-anchor="middle" font-family="{SANS}" font-size="60" font-weight="900" fill="url(#name)">Thank you for visiting!</text>
<text x="{W/2}" y="174" text-anchor="middle" font-family="{SANS}" font-size="25" fill="#e9defc">Come back soon. I'm always building something new with data.</text>
<path d="{w1}" fill="{P1}" fill-opacity=".5">{anim(f'<animate attributeName="d" dur="7s" repeatCount="indefinite" values="{w1};{w1b};{w1}"/>')}</path>
<path d="{w2}" fill="{PINK}" fill-opacity=".32">{anim(f'<animate attributeName="d" dur="10s" repeatCount="indefinite" values="{w2};{w2b};{w2}"/>')}</path>
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="25" fill="none" stroke="url(#brand)" stroke-width="2.5"/>"""
    save("footer.svg", svg_wrap(W, H, body, "Thank you for visiting! Come back soon."))

if __name__ == "__main__":
    banner(); glance(); terminal(); skills(); projects(); education(); experience(); certs(); cta(); contacts(); footer()
    for f, n, t, sub in [("h-about.svg", "01", "ABOUT ME", "who I am"), ("h-skills.svg", "02", "TECH STACK", "what I work with"),
                         ("h-projects.svg", "03", "FEATURED PROJECTS", "selected work"), ("h-experience.svg", "04", "EXPERIENCE", "where I've worked"),
                         ("h-education.svg", "05", "EDUCATION", "where I study"), ("h-certs.svg", "06", "CERTIFICATIONS", "credentials"),
                         ("h-activity.svg", "07", "GITHUB ACTIVITY", "consistency over time"), ("h-connect.svg", "08", "CONNECT", "let's talk")]:
        header(f, n, t, sub)
    print("done")
