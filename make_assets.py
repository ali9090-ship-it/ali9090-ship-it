"""Generates the self-hosted SVG artwork for the GitHub profile README.
Run:  python make_assets.py      (writes into ./assets)
Edit the DATA section below to change text, then re-run and commit assets/."""
import os, html

PREVIEW = os.environ.get("PREVIEW") == "1"   # static mode for quick local previews only
OUT = "assets"
os.makedirs(OUT, exist_ok=True)

MONO = "'JetBrains Mono','Fira Code','SF Mono',Consolas,'Courier New',monospace"
SANS = "Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
BG, PANEL = "#0b0713", "#130b26"
P1, P2, P3, PINK = "#7c3aed", "#a78bfa", "#c4b5fd", "#d946ef"

def esc(s): return html.escape(s, quote=True)
def save(name, svg): open(f"{OUT}/{name}", "w", encoding="utf-8").write(svg)
def svg_wrap(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{body}</svg>')

COMMON_DEFS = f'''
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#1b0b3a"/></linearGradient>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P1}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{P3}"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<filter id="blur60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
'''

# ───────────────────────── BANNER ─────────────────────────
def banner():
    W, H = 1200, 400
    bars = [70, 110, 85, 135, 105, 150, 125]
    bx0, base = 800, 292
    bar_svg = ""
    for i, h in enumerate(bars):
        x = bx0 + i * 44
        alt = [h * .55, h * 1.12, h * .8, h]
        vals_h = ";".join(f"{v:.0f}" for v in [h] + alt[:3] + [h])
        vals_y = ";".join(f"{base - v:.0f}" for v in [h] + alt[:3] + [h])
        anim = "" if PREVIEW else (f'<animate attributeName="height" values="{vals_h}" dur="{4+i*0.35:.2f}s" repeatCount="indefinite"/>'
                                   f'<animate attributeName="y" values="{vals_y}" dur="{4+i*0.35:.2f}s" repeatCount="indefinite"/>')
        bar_svg += f'<rect x="{x}" y="{base-h}" width="30" height="{h}" rx="6" fill="url(#brand)" opacity="{0.55+0.06*i:.2f}">{anim}</rect>'
    line_anim = "" if PREVIEW else '<animate attributeName="stroke-dashoffset" values="700;0" dur="3.5s" repeatCount="indefinite"/>'
    pts = " ".join(f"{bx0+15+i*44},{base-h-20 - (i%3)*5}" for i, h in enumerate(bars))
    orb1 = "" if PREVIEW else '<animate attributeName="cx" values="180;320;180" dur="14s" repeatCount="indefinite"/>'
    orb2 = "" if PREVIEW else '<animate attributeName="cy" values="330;240;330" dur="11s" repeatCount="indefinite"/>'
    pulse = "" if PREVIEW else '<animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/><animate attributeName="r" values="7;10;7" dur="1.6s" repeatCount="indefinite"/>'
    cursor = "" if PREVIEW else '<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>'
    chips, cx = "", 60
    for t in ["SQL", "PYTHON", "POWER BI", "MACHINE LEARNING"]:
        w = len(t) * 12.5 + 36
        chips += (f'<rect x="{cx}" y="262" width="{w:.0f}" height="38" rx="19" fill="{P1}" fill-opacity=".16" stroke="{P2}" stroke-opacity=".55"/>'
                  f'<text x="{cx+w/2:.0f}" y="287" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="700" fill="{P3}">{t}</text>')
        cx += w + 14
    body = f'''<defs>{COMMON_DEFS}
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".045"/></pattern>
<clipPath id="r"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="180" cy="330" r="190" fill="{P1}" opacity=".35" filter="url(#blur60)">{orb1}</circle>
<circle cx="1050" cy="330" r="170" fill="{PINK}" opacity=".22" filter="url(#blur60)">{orb2}</circle>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<text x="60" y="88" font-family="{MONO}" font-size="21" fill="{P2}">&gt; hello, world<tspan>_<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>
<text x="56" y="182" font-family="{SANS}" font-size="84" font-weight="900" letter-spacing="3" fill="url(#name)">MOHD ALI</text>
<text x="60" y="228" font-family="{SANS}" font-size="25" fill="#e9defc">Turning raw data into insights, dashboards and models.</text>
{chips}
<rect x="60" y="326" width="440" height="42" rx="21" fill="#052e16" fill-opacity=".55" stroke="#22c55e" stroke-opacity=".6"/>
<circle cx="86" cy="347" r="7" fill="#22c55e" filter="url(#glow)">{pulse}</circle>
<text x="106" y="353" font-family="{MONO}" font-size="17" font-weight="700" fill="#bbf7d0">OPEN TO INTERNSHIPS · 2027</text>
<g>
<rect x="760" y="60" width="380" height="280" rx="20" fill="{PANEL}" fill-opacity=".85" stroke="{P2}" stroke-opacity=".4"/>
<circle cx="786" cy="86" r="6" fill="#f472b6"/><circle cx="806" cy="86" r="6" fill="#fbbf24"/><circle cx="826" cy="86" r="6" fill="#4ade80"/>
<text x="852" y="92" font-family="{MONO}" font-size="16" fill="#9ca3af">insights.dashboard</text>
<line x1="780" y1="{base+6}" x2="1120" y2="{base+6}" stroke="#ffffff" stroke-opacity=".12"/>
{bar_svg}
<polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="700" stroke-dashoffset="0" filter="url(#glow)" opacity=".9">{line_anim}</polyline>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="27" fill="none" stroke="url(#brand)" stroke-opacity=".55" stroke-width="2"/>
</g>'''
    save("banner.svg", svg_wrap(W, H, body, "Mohd Ali: Data Analytics, Data Science and AI/ML"))

# ───────────────────────── SECTION HEADERS ─────────────────────────
def header(fname, num, title, sub=""):
    W, H = 1200, 84
    tw = len(title) * 24 + 8
    dot = "" if PREVIEW else f'<circle r="5" fill="#fff" filter="url(#glow)"><animateMotion dur="4s" repeatCount="indefinite" path="M{110+tw+24},42 H{W-6}"/></circle>'
    body = f'''<defs>{COMMON_DEFS}
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P2}" stop-opacity=".9"/><stop offset="1" stop-color="{P1}" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="10" width="72" height="64" rx="16" fill="url(#brand)"/>
<text x="36" y="52" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="#fff">{num}</text>
<text x="96" y="40" font-family="{SANS}" font-size="32" font-weight="800" letter-spacing="3" fill="#ffffff">{esc(title)}</text>
<text x="98" y="66" font-family="{MONO}" font-size="16" fill="{P2}">{esc(sub)}</text>
<line x1="{110+tw+24}" y1="42" x2="{W-6}" y2="42" stroke="url(#ln)" stroke-width="2"/>
{dot}'''
    save(fname, svg_wrap(W, H, body, title))

# ───────────────────────── TERMINAL "ABOUT" CARD ─────────────────────────
def terminal():
    W = 1200
    K, N, S, C, PN = "#f0abfc", "#ffffff", "#a5f3fc", "#6b7280", "#9ca3af"
    lines = [
        [("# about_me.py", C)],
        [("class ", K), ("MohdAli", "#fde68a"), (":", PN)],
        [("    role     = ", N), ('"3rd-year B.E. CSE (AI & ML) student"', S)],
        [("    location = ", N), ('"Mumbai, India"', S)],
        [("    focus    = [", N), ('"Data Analytics"', S), (", ", PN), ('"Business Intelligence"', S), (",", PN)],
        [("                ", N), ('"Data Science"', S), (", ", PN), ('"Machine Learning"', S), (", ", PN), ('"AI"', S), ("]", N)],
        [("    tools    = [", N), ('"Python"', S), (", ", PN), ('"SQL"', S), (", ", PN), ('"Power BI"', S), ("]", N)],
        [("", N)],
        [("    def ", K), ("mission", "#93c5fd"), ("(self):", PN)],
        [("        return ", K), ('"turn raw data into meaningful insights"', S)],
        [("", N)],
        [("    open_to  = ", N), ('"Internships and placements, 2027"', S)],
    ]
    lh, top = 36, 96
    H = top + len(lines) * lh + 30
    rows = ""
    for i, parts in enumerate(lines):
        spans = "".join(f'<tspan fill="{c}">{esc(t).replace(" ", "&#160;")}</tspan>' for t, c in parts)
        op = "1" if PREVIEW else "0"
        anim = "" if PREVIEW else f'<animate attributeName="opacity" from="0" to="1" begin="{0.25*i:.2f}s" dur="0.4s" fill="freeze"/>'
        y = top + i * lh
        rows += (f'<text x="40" y="{y}" font-family="{MONO}" font-size="19" fill="#4b5563" opacity="{op}">{anim}{i+1:>2}</text>'
                 f'<text x="92" y="{y}" font-family="{MONO}" font-size="21" opacity="{op}" xml:space="preserve">{spans}{anim}</text>')
    body = f'''<defs>{COMMON_DEFS}</defs>
<rect width="{W}" height="{H}" rx="22" fill="#0d0818"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="url(#brand)" stroke-opacity=".6" stroke-width="2"/>
<rect width="{W}" height="54" rx="22" fill="{PANEL}"/><rect y="30" width="{W}" height="24" fill="{PANEL}"/>
<circle cx="34" cy="27" r="7" fill="#f472b6"/><circle cx="58" cy="27" r="7" fill="#fbbf24"/><circle cx="82" cy="27" r="7" fill="#4ade80"/>
<text x="{W/2}" y="33" text-anchor="middle" font-family="{MONO}" font-size="17" fill="#9ca3af">about_me.py</text>
{rows}'''
    save("about.svg", svg_wrap(W, H, body, "About Mohd Ali, shown as a Python class"))

# ───────────────────────── SKILLS ─────────────────────────
def skills():
    W = 1200
    # (category, [core], [working])  Only your listed skills. Edit the "working" lists to match reality.
    rows = [
        ("PROGRAMMING", ["Python", "SQL"], ["Java", "C", "C++"]),
        ("DATA ANALYTICS", ["Excel", "Pandas", "NumPy", "Data Cleaning", "EDA", "Statistics"], []),
        ("VISUALIZATION", ["Power BI", "Matplotlib", "Seaborn"], ["Tableau"]),
        ("MACHINE LEARNING", ["Scikit-learn", "Regression", "Classification", "Clustering", "Feature Engineering", "Model Evaluation"], []),
        ("DATABASES", ["MySQL"], ["PostgreSQL", "MongoDB"]),
        ("TOOLS", ["Git", "GitHub", "VS Code", "Jupyter Notebook", "Google Colab"], []),
        ("WEB", [], ["HTML", "CSS", "JavaScript", "React"]),
    ]
    x0, maxx, ch, gap = 270, 1160, 42, 12
    y = 70
    out = ""
    for cat, core, work in rows:
        chips = [(t, True) for t in core] + [(t, False) for t in work]
        x, line, rowtop = x0, 0, y
        placed = ""
        for t, is_core in chips:
            w = len(t) * 11.2 + 36
            if x + w > maxx:
                x, line = x0, line + 1
            cy = rowtop + line * (ch + 10)
            if is_core:
                placed += (f'<rect x="{x:.0f}" y="{cy}" width="{w:.0f}" height="{ch}" rx="12" fill="url(#brand)"/>'
                           f'<text x="{x+w/2:.0f}" y="{cy+27}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="#fff">{esc(t)}</text>')
            else:
                placed += (f'<rect x="{x:.0f}" y="{cy}" width="{w:.0f}" height="{ch}" rx="12" fill="none" stroke="{P2}" stroke-opacity=".7" stroke-dasharray="5 4"/>'
                           f'<text x="{x+w/2:.0f}" y="{cy+27}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="600" fill="{P3}">{esc(t)}</text>')
            x += w + gap
        rh = (line + 1) * (ch + 10) - 10
        out += (f'<text x="40" y="{rowtop+ch/2+6}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1.5" fill="{P2}">{cat}</text>'
                f'<line x1="40" y1="{rowtop+rh+16}" x2="{W-40}" y2="{rowtop+rh+16}" stroke="#ffffff" stroke-opacity=".07"/>' + placed)
        y = rowtop + rh + 34
    H = y + 56
    legend = (f'<rect x="{W-420}" y="22" width="22" height="22" rx="6" fill="url(#brand)"/>'
              f'<text x="{W-390}" y="39" font-family="{SANS}" font-size="17" fill="#e5e7eb">Core skills</text>'
              f'<rect x="{W-270}" y="22" width="22" height="22" rx="6" fill="none" stroke="{P2}" stroke-dasharray="4 3"/>'
              f'<text x="{W-240}" y="39" font-family="{SANS}" font-size="17" fill="#e5e7eb">Working knowledge</text>')
    body = f'''<defs>{COMMON_DEFS}</defs>
<rect width="{W}" height="{H}" rx="22" fill="url(#bg)"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="url(#brand)" stroke-opacity=".5" stroke-width="2"/>
{legend}{out}'''
    save("skills.svg", svg_wrap(W, H, body, "Technical skills grouped by category"))

# ───────────────────────── DATA PIPELINE ─────────────────────────
def pipeline():
    W, H = 1200, 250
    nodes = [("CLEAN", "Missing values,", "duplicates, formats"), ("EXPLORE", "EDA, distributions,", "correlations"),
             ("ANALYSE", "SQL queries,", "statistics"), ("VISUALIZE", "Power BI, Matplotlib,", "Seaborn"), ("COMMUNICATE", "Clear insights and", "recommendations")]
    xs = [120 + i * 240 for i in range(5)]
    dash_anim = "" if PREVIEW else '<animate attributeName="stroke-dashoffset" values="0;-40" dur="1.2s" repeatCount="indefinite"/>'
    out = f'<line x1="{xs[0]}" y1="70" x2="{xs[-1]}" y2="70" stroke="{P2}" stroke-opacity=".7" stroke-width="3" stroke-dasharray="10 10">{dash_anim}</line>'
    for i, (x, (t, a, b)) in enumerate(zip(xs, nodes)):
        ring = "" if PREVIEW else (f'<circle cx="{x}" cy="70" r="40" fill="none" stroke="{PINK}" stroke-width="2">'
                                   f'<animate attributeName="r" values="40;58;40" begin="{i*0.5}s" dur="3s" repeatCount="indefinite"/>'
                                   f'<animate attributeName="opacity" values=".7;0;.7" begin="{i*0.5}s" dur="3s" repeatCount="indefinite"/></circle>')
        out += (ring + f'<circle cx="{x}" cy="70" r="40" fill="{BG}" stroke="url(#brand)" stroke-width="4"/>'
                f'<text x="{x}" y="80" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="#fff">{i+1}</text>'
                f'<text x="{x}" y="150" text-anchor="middle" font-family="{SANS}" font-size="23" font-weight="800" letter-spacing="1.5" fill="#fff">{t}</text>'
                f'<text x="{x}" y="182" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#a1a1aa">{esc(a)}</text>'
                f'<text x="{x}" y="206" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#a1a1aa">{esc(b)}</text>')
    save("pipeline.svg", svg_wrap(W, H, f"<defs>{COMMON_DEFS}</defs>{out}", "My data workflow: clean, explore, analyse, visualize, communicate"))

# ───────────────────────── PROJECT CARDS ─────────────────────────
def project(fname, num, title, desc, tags):
    W, H = 1200, 170
    chips, x = "", 150
    for t in tags:
        w = len(t) * 11.5 + 32
        chips += (f'<rect x="{x}" y="118" width="{w:.0f}" height="34" rx="17" fill="{P1}" fill-opacity=".18" stroke="{P2}" stroke-opacity=".5"/>'
                  f'<text x="{x+w/2:.0f}" y="141" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{P3}">{esc(t)}</text>')
        x += w + 12
    shine = "" if PREVIEW else f'<rect x="-300" y="0" width="160" height="{H}" fill="url(#sh)" transform="skewX(-20)"><animate attributeName="x" values="-300;1500" dur="6s" repeatCount="indefinite"/></rect>'
    body = f'''<defs>{COMMON_DEFS}
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>{shine}</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none" stroke="url(#brand)" stroke-width="2.5"/>
<text x="40" y="112" font-family="{SANS}" font-size="84" font-weight="900" fill="none" stroke="url(#brand)" stroke-width="2">{num}</text>
<text x="150" y="62" font-family="{SANS}" font-size="35" font-weight="800" fill="#fff">{esc(title)}</text>
<text x="150" y="96" font-family="{SANS}" font-size="21" fill="#c9bfe3">{esc(desc)}</text>
{chips}'''
    save(fname, svg_wrap(W, H, body, f"Project: {title}"))

# ───────────────────────── CTA + FOOTER ─────────────────────────
def cta():
    W, H = 1200, 230
    glow = "" if PREVIEW else '<animate attributeName="opacity" values=".25;.5;.25" dur="5s" repeatCount="indefinite"/>'
    body = f'''<defs>{COMMON_DEFS}<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="1050" cy="40" r="200" fill="{P1}" opacity=".35" filter="url(#blur60)">{glow}</circle></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="25" fill="none" stroke="url(#brand)" stroke-width="3"/>
<text x="{W/2}" y="92" text-anchor="middle" font-family="{SANS}" font-size="46" font-weight="900" fill="url(#name)">Let's turn data into decisions.</text>
<text x="{W/2}" y="140" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#e9defc">Open to Data Analyst, Data Science, AI/ML and BI internships,</text>
<text x="{W/2}" y="172" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#e9defc">entry-level roles, and open-source collaboration.</text>'''
    save("cta.svg", svg_wrap(W, H, body, "Open to internships and collaboration. Let's connect."))

def footer():
    W, H = 1200, 120
    a1 = "" if PREVIEW else '<animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0,60 C200,20 400,100 600,60 C800,20 1000,100 1200,60 V120 H0Z;M0,60 C200,100 400,20 600,60 C800,100 1000,20 1200,60 V120 H0Z;M0,60 C200,20 400,100 600,60 C800,20 1000,100 1200,60 V120 H0Z"/>'
    a2 = "" if PREVIEW else '<animate attributeName="d" dur="11s" repeatCount="indefinite" values="M0,75 C250,40 450,110 700,75 C900,45 1050,100 1200,75 V120 H0Z;M0,75 C250,110 450,40 700,75 C900,105 1050,50 1200,75 V120 H0Z;M0,75 C250,40 450,110 700,75 C900,45 1050,100 1200,75 V120 H0Z"/>'
    body = f'''<defs>{COMMON_DEFS}</defs>
<path d="M0,60 C200,20 400,100 600,60 C800,20 1000,100 1200,60 V120 H0Z" fill="{P1}" fill-opacity=".45">{a1}</path>
<path d="M0,75 C250,40 450,110 700,75 C900,45 1050,100 1200,75 V120 H0Z" fill="{PINK}" fill-opacity=".3">{a2}</path>
<text x="{W/2}" y="96" text-anchor="middle" font-family="{MONO}" font-size="18" fill="#e9defc">Thanks for stopping by.</text>'''
    save("footer.svg", svg_wrap(W, H, body, "Footer wave"))


# ───────────────────────── AT-A-GLANCE TILES ─────────────────────────
def glance():
    W, H = 1200, 150
    tiles = [("LEVEL", "3rd Year"), ("DEGREE", "CSE · AI & ML"), ("BASED IN", "Mumbai, India"), ("TARGET", "Internship 2027")]
    tw, gap = 282, 24
    out = ""
    for i, (k, v) in enumerate(tiles):
        x = i * (tw + gap)
        d = "" if PREVIEW else f'<animate attributeName="opacity" values=".55;1;.55" begin="{i*0.6}s" dur="3.6s" repeatCount="indefinite"/>'
        out += (f'<rect x="{x+1}" y="1" width="{tw-2}" height="{H-2}" rx="22" fill="url(#bg)" stroke="url(#brand)" stroke-width="2.5"/>'
                f'<circle cx="{x+34}" cy="42" r="6" fill="{PINK}" filter="url(#glow)">{d}</circle>'
                f'<text x="{x+50}" y="48" font-family="{MONO}" font-size="17" font-weight="700" letter-spacing="2" fill="{P2}">{k}</text>'
                f'<text x="{x+28}" y="108" font-family="{SANS}" font-size="28" font-weight="800" fill="#fff">{esc(v)}</text>')
    save("glance.svg", svg_wrap(W, H, f"<defs>{COMMON_DEFS}</defs>{out}", "At a glance: third year, B.E. CSE AI and ML, Mumbai, targeting internships in 2027"))

# ───────────────────────── SKILL TICKER ─────────────────────────
def ticker():
    W, H = 1200, 70
    items = ["PYTHON", "SQL", "PANDAS", "NUMPY", "POWER BI", "SCIKIT-LEARN", "MATPLOTLIB", "SEABORN", "MYSQL", "EDA", "STATISTICS", "EXCEL", "GIT"]
    x, row = 0, ""
    for t in items:
        w = len(t) * 12.5 + 44
        row += (f'<rect x="{x:.0f}" y="14" width="{w:.0f}" height="42" rx="21" fill="{P1}" fill-opacity=".16" stroke="{P2}" stroke-opacity=".5"/>'
                f'<text x="{x+w/2:.0f}" y="41" text-anchor="middle" font-family="{MONO}" font-size="18" font-weight="700" fill="{P3}">{t}</text>')
        x += w + 16
    sw = x
    anim = "" if PREVIEW else f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{sw:.0f} 0" dur="38s" repeatCount="indefinite"/>'
    body = f"""<defs>{COMMON_DEFS}
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>
<g mask="url(#m)"><g>{anim}{row}<g transform="translate({sw:.0f},0)">{row}</g><g transform="translate({2*sw:.0f},0)">{row}</g></g></g>"""
    save("ticker.svg", svg_wrap(W, H, body, "Skills ticker: Python, SQL, Pandas, NumPy, Power BI, Scikit-learn and more"))

# ───────────────────────── OBJECTIVE CARD ─────────────────────────
def objective():
    W, H = 1200, 260
    lines = ["To start my career in a data-driven role where I analyse real",
             "business problems, build dashboards and models that support",
             "decisions, and keep growing under experienced mentors.",
             "Also open to open-source collaboration on data and ML projects."]
    t = "".join(f'<text x="150" y="{78+i*40}" font-family="{SANS}" font-size="26" fill="{"#e9defc" if i<3 else P3}">{esc(l)}</text>' for i, l in enumerate(lines))
    body = f"""<defs>{COMMON_DEFS}</defs>
<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="23" fill="none" stroke="url(#brand)" stroke-width="3"/>
<text x="36" y="150" font-family="Georgia,serif" font-size="150" font-weight="700" fill="url(#brand)" opacity=".9">&#8220;</text>{t}"""
    save("objective.svg", svg_wrap(W, H, body, "Career objective: a data-driven role analysing real business problems, building dashboards and models, growing under mentors, open to open-source collaboration"))

if __name__ == "__main__":
    glance(); ticker(); objective(); banner(); terminal(); skills(); pipeline(); cta(); footer()
    for f, n, t, s in [("h-about.svg", "01", "ABOUT ME", "who I am"), ("h-objective.svg", "02", "CAREER OBJECTIVE", "where I'm headed"),
                       ("h-skills.svg", "03", "TECH STACK", "what I work with"), ("h-data.svg", "04", "DATA WORKFLOW", "how I approach analysis"),
                       ("h-aiml.svg", "05", "AI / ML FOCUS", "what I'm building towards"), ("h-projects.svg", "06", "FEATURED PROJECTS", "selected work"),
                       ("h-education.svg", "07", "EDUCATION", "where I study"), ("h-certs.svg", "08", "CERTIFICATIONS", "verified credentials"),
                       ("h-experience.svg", "09", "EXPERIENCE", "where I am today"), ("h-learning.svg", "10", "CURRENTLY LEARNING", "what's next"),
                       ("h-stats.svg", "11", "GITHUB STATS", "activity at a glance"), ("h-activity.svg", "12", "CONTRIBUTIONS", "consistency over time"),
                       ("h-connect.svg", "13", "CONNECT", "let's talk")]:
        header(f, n, t, s)
    project("p1.svg", "01", "Customer Shopping Behavior Analysis", "Understanding buying patterns and customer segments from shopping data.", ["DATA ANALYTICS", "EDA"])
    project("p2.svg", "02", "SQL Music Store Analysis", "Business questions answered with SQL on a music store database.", ["SQL", "DATA ANALYTICS"])
    project("p3.svg", "03", "AMS: Academic Management System", "A system for managing academic records.", ["SOFTWARE", "DATABASE"])
    print("done")
