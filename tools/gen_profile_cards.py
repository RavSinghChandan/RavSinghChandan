"""Regenerate the profile README visuals so they match the portfolio.

GitHub strips scripts from README markup, so the portfolio's motion is rebuilt
as self-contained SVGs (CSS keyframes + SMIL, system fonts only, no external
references). Real interactivity comes from <details> blocks in the README.

Writes:  assets/banners/*.svg  assets/projects/*.svg  assets/proof.svg
         assets/stack.svg  assets/how-i-work.svg  assets/experience.svg
Data:    tools/portfolio_data.json  (project text copied from the portfolio)

Usage:   python3 tools/gen_profile_cards.py
"""
import html
import json
import math
import os
import re
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")
DATA = json.load(open(os.path.join(HERE, "portfolio_data.json"), encoding="utf-8"))

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

BG, CARD, LINE = "#000000", "#0b0b0b", "#242424"
TXT, MUTED, DIM = "#ececec", "#a7a8aa", "#6b6e72"
GREEN, TEAL, BLUE, AMBER, RED = "#6EC63A", "#00ABAB", "#62B5E5", "#FFB81C", "#F0616D"
PURPLE, CYAN, INDIGO = "#B28DFF", "#2DD4D4", "#818CF8"
TAGCOL = {"tag-purple": PURPLE, "tag-cyan": CYAN, "tag-green": GREEN, "tag-amber": AMBER,
          "tag-red": RED, "tag-blue": BLUE, "tag-indigo": INDIGO}
ACCENT = {"purple": PURPLE, "green": GREEN, "amber": AMBER, "cyan": CYAN, "blue": BLUE}

W = 900


def esc(s):
    return html.escape(str(s), quote=True)


def T(x, y, s, size=16, fill=TXT, weight=400, anchor="start", mono=False, extra=""):
    fam = MONO if mono else SANS
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{fam}" {extra}>{esc(s)}</text>')


def svg(w, h, body, label, css="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<title>{esc(label)}</title>\n'
            f'<defs>{defs}</defs>\n<style>{css}</style>\n{body}\n</svg>\n')


def write(rel, content):
    path = os.path.join(ASSETS, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"wrote assets/{rel} ({len(content)//1024} KB)")


def card_rect(x, y, w, h, stroke=LINE, fill=CARD, rx=10, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" {extra}/>'


def chip(x, y, label, col, size=12.5):
    w = len(label) * size * 0.61 + 22
    return (w, f'<g><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="3" fill="{col}" fill-opacity="0.10" '
               f'stroke="{col}" stroke-opacity="0.55"/>'
               f'{T(x + w / 2, y + 18.5, label, size, col, 600, "middle", True)}</g>')


def flow_chips(x0, y0, items, max_w, gap=8, row_h=36):
    """items: [(label, color)] -> (svg, height used)."""
    x, y, out = x0, y0, []
    for label, col in items:
        w, g = chip(x, y, label, col)
        if x + w > x0 + max_w and x > x0:
            x, y = x0, y + row_h
            w, g = chip(x, y, label, col)
        out.append(g)
        x += w + gap
    return "".join(out), (y - y0) + 28


# ───────────────────────────── banners ─────────────────────────────
def smooth(pts):
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


GLYPH = {
    1: '<circle cx="-2" cy="-2" r="8" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M4 4l8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>',
    2: '<path d="M-10 10V-2M0 10V-10M10 10V2" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>',
    3: '<path d="M-10 10V0M-3 10V-6M4 10V-2M11 10V-10" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>',
    4: '<circle cx="-6" cy="-8" r="3" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="-6" cy="9" r="3" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="8" cy="-3" r="3" fill="none" stroke="#fff" stroke-width="2.2"/><path d="M-6 -5v11M-6 5c0-6 14-3 14-5" fill="none" stroke="#fff" stroke-width="2.2"/>',
    5: '<path d="M-9 -3l-6 6 6 6M9 -3l6 6-6 6" transform="translate(0 -3)" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
    7: '<path d="M-8 8l16-16M-2 -8h10v10" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
}
NODE_COL = ["#00c8c8", "#8aa4ff", "#ffb347", "#8be04e", "#c084fc", "#f472b6", "#facc15"]


def banner(step, lines, c1, c2, fname, total=7, glyph=None):
    h = 210
    rise = [0, 10, 18, 34, 38, 50, 58]
    pts = [(480 + i * (348 / (total - 1)), 158 - rise[round(i * 6 / (total - 1))]) for i in range(total)]
    path = smooth(pts)
    body = [f'<rect width="{W}" height="{h}" rx="16" fill="url(#bg)"/>',
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="16" fill="none" stroke="#fff" stroke-opacity="0.18"/>',
            f'<text x="880" y="168" font-size="170" font-weight="800" font-family="{SANS}" text-anchor="end" fill="none" '
            f'stroke="#fff" stroke-opacity="0.16" stroke-width="2">0{step}</text>',
            f'<rect x="32" y="34" width="104" height="30" rx="15" fill="#fff" fill-opacity="0.92"/>',
            T(84, 54, f"Step {step} / {total}", 14, "#111", 700, "middle"),
            f'<circle cx="64" cy="118" r="28" fill="#fff" fill-opacity="0.12" stroke="#fff" stroke-opacity="0.45" stroke-width="2"/>',
            f'<g transform="translate(64 118)">{GLYPH.get(glyph or step, GLYPH[5])}</g>']
    for i, ln in enumerate(lines):
        body.append(T(112, 112 + i * 46 - (len(lines) - 1) * 22, ln, 40, "#fff", 800))
    body.append(f'<path d="{path}" fill="none" stroke="#fff" stroke-opacity="0.55" stroke-width="2.4" stroke-dasharray="3 7" '
                f'stroke-linecap="round" class="flow"/>')
    for i, (x, y) in enumerate(pts):
        cur = (i + 1) == step
        r = 11 if not cur else 14
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{NODE_COL[i % 7]}" stroke="#111" stroke-width="2.4"/>')
        body.append(T(x, y + 4.5, str(i + 1), 12, "#111", 800, "middle"))
        if cur:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="#fff" stroke-width="2" class="pulse"/>')
    fx, fy = pts[-1]
    body.append(f'<path d="M{fx:.1f} {fy-12:.1f}V{fy-46:.1f}" stroke="#fff" stroke-width="2.4"/>'
                f'<path d="M{fx:.1f} {fy-46:.1f}h26l-7 9 7 9h-26z" fill="#fff" fill-opacity="0.9" class="wave"/>')
    body.append(f'<circle r="5" fill="#fff"><animateMotion dur="7s" repeatCount="indefinite" path="{path}"/></circle>')
    css = (".flow{animation:flow 1.6s linear infinite}@keyframes flow{to{stroke-dashoffset:-20}}"
           ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-out infinite}"
           "@keyframes pulse{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.1);opacity:0}}"
           ".wave{transform-box:fill-box;transform-origin:left center;animation:wave 2.4s ease-in-out infinite}"
           "@keyframes wave{50%{transform:skewY(-8deg)}}")
    defs = f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    write(f"banners/{fname}.svg", svg(W, h, "\n".join(body), f"Step {step} of {total}: {' '.join(lines)}", css, defs))


# ───────────────────────────── project cards ─────────────────────────────
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def project_card(p):
    acc = ACCENT.get(p["accent"], GREEN)
    live = p.get("inProduction")
    host = re.sub(r"^https?://", "", p["liveUrl"]).rstrip("/") if str(p["liveUrl"]).startswith("http") else ""
    pad = 34
    body = []
    y = 40
    pills = [(f'PROJECT {p["num"]}', acc, True)]
    if p["num"] == "01":
        pills.append(("FLAGSHIP", GREEN, True))
    pills.append(("LIVE IN PRODUCTION" if live else "CASE STUDY", GREEN if live else MUTED, False))
    x = pad
    for label, col, solid in pills:
        w = len(label) * 7.7 + 24
        if solid:
            body.append(f'<rect x="{x}" y="{y-17}" width="{w:.1f}" height="26" rx="3" fill="{col}"/>')
            body.append(T(x + w / 2, y + 1, label, 12, "#0a0a0a", 700, "middle", True))
        else:
            body.append(f'<rect x="{x}" y="{y-17}" width="{w:.1f}" height="26" rx="3" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.6"/>')
            if live:
                body.append(f'<circle cx="{x+13}" cy="{y-4}" r="3.5" fill="{GREEN}" class="blink"/>')
                body.append(T(x + 22 + (w - 22) / 2, y + 1, label, 12, col, 700, "middle", True))
            else:
                body.append(T(x + w / 2, y + 1, label, 12, col, 700, "middle", True))
        x += w + 8
    if host:
        body.append(T(W - pad, y + 1, f"LIVE  ↗  {host}", 12.5, GREEN, 600, "end", True))
    y += 54
    body.append(T(pad, y, p["title"], 34, "#ffffff", 800))
    y += 26
    body.append(T(pad, y, p["subtitle"].upper(), 12.5, MUTED, 500, "start", True, 'letter-spacing="1.2"'))
    y += 34
    for ln in textwrap.wrap(p["desc"], 78):
        body.append(T(pad, y, ln, 18, "#d6d6d6"))
        y += 27
    y += 8
    items = [(t["label"], TAGCOL.get(t["cls"], GREEN)) for t in p["tags"]]
    chips, used = flow_chips(pad, y, items, W - 2 * pad)
    body.append(chips)
    y += used + 34
    h = y
    skin = [f'<rect width="{W}" height="{h}" rx="10" fill="{CARD}" stroke="{LINE}"/>',
            f'<rect width="5" height="{h}" rx="2" fill="{acc}"/>',
            f'<rect x="5" y="0" width="{W-5}" height="2" fill="url(#shine)" class="shine"/>']
    css = (".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}"
           ".shine{animation:shine 4.5s ease-in-out infinite}@keyframes shine{0%,100%{opacity:.25}50%{opacity:1}}")
    defs = (f'<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{acc}" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="{acc}"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></linearGradient>')
    fname = f'projects/{p["num"]}-{slug(p["title"])}.svg'
    write(fname, svg(W, h, "\n".join(skin + body), f'{p["title"]}: {p["desc"]}', css, defs))
    return fname


# ───────────────────────────── proof in numbers ─────────────────────────────
def pcard(col, row, tag, stat, caption, inner, cw=284, ch=236, gap=24, statcol=GREEN):
    x = col * (cw + gap)
    y = row * (ch + gap)
    g = [f'<g transform="translate({x} {y})">', card_rect(0, 0, cw, ch),
         T(18, 28, tag, 11.5, MUTED, 700, "start", True, 'letter-spacing="1.6"'),
         T(18, 70, stat, 36, statcol, 500, "start", True),
         f'<g transform="translate(18 88)">{inner}</g>',
         T(18, ch - 18, caption, 15, "#f2f2f2", 700), "</g>"]
    return "".join(g)


def proof():
    F = DATA["FACTS"]
    cw, ch, gap = 284, 236, 24
    cards = []
    ecg = "M0 34H40l8-18 10 36 10-30 6 12H120l8-14 10 28 8-14H250"
    cards.append(pcard(0, 0, "SHIPPED", "LIVE", "Three AI products live.",
                       f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>'
                       f'<path d="{ecg}" transform="translate(0 10)" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="260" class="ecg"/>'
                       + T(10, 76, "checking the live API…", 11, DIM, 400, "start", True)
                       + f'<circle cx="236" cy="72" r="4" fill="{GREEN}" class="blink"/>'))
    lab = ["FastAPI", "Angular", "React", "HTML"]
    inner = "".join(T(8, 18 + i * 20, t, 11, MUTED, 400, "start", True) +
                    f'<path d="M64 {14+i*20}C120 {14+i*20} 140 40 168 40" fill="none" stroke="{GREEN}" stroke-opacity="0.5" class="dash"/>' for i, t in enumerate(lab))
    inner = (f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/><g transform="translate(6 4)">{inner}</g>'
             f'<rect x="170" y="26" width="68" height="28" rx="4" fill="none" stroke="{GREEN}"/>' + T(204, 45, "1 engine", 11.5, GREEN, 700, "middle", True))
    cards.append(pcard(1, 0, "INTEGRATED", "4 → 1", f"{F['apps']} apps, 1 engine.", inner))
    palette = [GREEN, TEAL, BLUE, AMBER, PURPLE, "#f472b6"]
    sq = []
    for i in range(14 * 5):
        cx, cy = i % 28, i // 28
        pass
    cols_n, rows_n = 32, 7
    for i in range(cols_n * rows_n):
        c, r = i % cols_n, i // cols_n
        sq.append(f'<rect x="{c*7.7+2:.1f}" y="{r*7.7+4:.1f}" width="5.6" height="5.6" rx="1" fill="{palette[(i*7+r) % 6]}" class="sq s{i%9}"/>')
    inner = f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>' + "".join(sq) + T(10, 80, "one square per PR", 11, DIM, 400, "start", True)
    cards.append(pcard(2, 0, "TRUSTED", "370+", "PRs merged by maintainers.", inner))
    b, a = F["latency"]["beforeSeconds"], F["latency"]["afterSeconds"]
    inner = (T(0, 14, "before", 11, MUTED, 400, "start", True) + f'<rect x="52" y="4" width="180" height="12" rx="2" fill="{RED}" class="grow"/>'
             + T(0, 44, "after", 11, MUTED, 400, "start", True) + f'<rect x="52" y="34" width="180" height="12" rx="2" fill="{GREEN}" class="grow2"/>'
             + T(0, 76, f"{b} s before, {a} s after", 11, DIM, 400, "start", True))
    cards.append(pcard(0, 1, "FAST", f"{b}s → {a}s", f"{F['latency']['cutPercent']}% faster.", f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/><g transform="translate(10 14)">{inner}</g>', statcol=TEAL))
    inner = (T(0, 14, "GPT-4o", 11, MUTED, 400, "start", True) + f'<rect x="52" y="4" width="180" height="12" rx="2" fill="{AMBER}"/>'
             + T(0, 44, "mine", 11, MUTED, 400, "start", True) + f'<rect x="52" y="34" width="4" height="12" rx="1" fill="{GREEN}" class="blink"/>'
             + T(62, 44, "÷ 500", 11, GREEN, 700, "start", True))
    cards.append(pcard(1, 1, "AFFORDABLE", f"${F['costPerAnalysis']}", "Per AI analysis.", f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/><g transform="translate(10 14)">{inner}</g>', statcol=GREEN))
    cmds = ["kubectl rollout undo", "pg_cancel_backend(pid)", "systemctl restart nginx"]
    inner = f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>'
    for i, c in enumerate(cmds):
        inner += T(10, 22 + i * 20, c, 11, "#d0d0d0", 400, "start", True) + T(238, 22 + i * 20, "✓ verbatim", 10.5, GREEN, 400, "end", True, f'class="tick" style="animation-delay:{i*0.7}s"')
    inner += T(10, 82, "made-up commands: 0", 11, DIM, 400, "start", True)
    cards.append(pcard(2, 1, "SAFE", "0", "Made-up commands.", inner, statcol=GREEN))
    inner = f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>'
    for i in range(5):
        inner += (f'<rect x="{12+i*46}" y="16" width="38" height="34" rx="4" fill="none" stroke="{GREEN}" class="guard" style="animation-delay:{i*0.5}s"/>'
                  + T(31 + i * 46, 38, f"G{i+1}", 13, GREEN, 700, "middle", True))
    inner += T(10, 76, f"{F['guardrailLayers']} checks per answer", 11, DIM, 400, "start", True)
    cards.append(pcard(0, 2, "SECURE", "G1–G5", f"{F['guardrailLayers']} guardrail layers.", inner, statcol=TEAL))
    dots = "".join(f'<rect x="{10+(i%36)*6.4:.1f}" y="{14+(i//36)*9}" width="4.6" height="6" rx="1" fill="{GREEN}" class="sq s{i%9}"/>' for i in range(36 * 4))
    inner = f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>{dots}' + T(10, 76, f"{F['tests']['total']} tests · all green", 11, DIM, 400, "start", True)
    cards.append(pcard(1, 2, "RELIABLE", str(F["tests"]["total"]), f"Tests, under {F['tests']['seconds']} s.", inner, statcol=GREEN))
    nodes = ["plan", "agents", "merge", "human"]
    inner = f'<rect width="248" height="86" rx="6" fill="#050505" stroke="{LINE}"/>'
    for i, n in enumerate(nodes):
        x = 12 + i * 60
        inner += f'<rect x="{x}" y="26" width="50" height="26" rx="4" fill="none" stroke="{GREEN}" stroke-opacity="0.7"/>' + T(x + 25, 43, n, 10.5, "#d8d8d8", 400, "middle", True)
        if i < 3:
            inner += f'<path d="M{x+50} 39h10" stroke="{GREEN}" stroke-opacity="0.6"/>'
    inner += f'<circle r="3.5" fill="{GREEN}"><animateMotion dur="4s" repeatCount="indefinite" path="M12 39H240"/></circle>' + T(10, 76, "plan → agents → merge → approve", 11, DIM, 400, "start", True)
    cards.append(pcard(2, 2, "ORCHESTRATED", f"{F['agents']['production']}+", "AI agents live.", inner, statcol=GREEN))
    h = 3 * ch + 2 * gap
    css = (".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.2}}"
           ".ecg{animation:ecg 3s linear infinite}@keyframes ecg{from{stroke-dashoffset:260}to{stroke-dashoffset:-260}}"
           ".dash{stroke-dasharray:4 5;animation:dash 1.4s linear infinite}@keyframes dash{to{stroke-dashoffset:-18}}"
           ".sq{animation:sq 3.6s ease-in-out infinite}@keyframes sq{0%,100%{opacity:.35}50%{opacity:1}}"
           + "".join(f".s{k}{{animation-delay:{k*0.35:.2f}s}}" for k in range(9)) +
           ".grow{transform-box:fill-box;transform-origin:left;animation:grow 5s ease-in-out infinite}"
           ".grow2{transform-box:fill-box;transform-origin:left;animation:grow2 5s ease-in-out infinite}"
           "@keyframes grow{0%{transform:scaleX(0)}30%,100%{transform:scaleX(1)}}"
           "@keyframes grow2{0%,30%{transform:scaleX(0)}60%,100%{transform:scaleX(.05)}}"
           ".tick{animation:tick 3s ease-in-out infinite}@keyframes tick{0%,100%{opacity:.35}30%{opacity:1}}"
           ".guard{animation:guard 2.5s ease-in-out infinite}@keyframes guard{0%,100%{stroke-opacity:.3}20%{stroke-opacity:1;stroke-width:2.4}}")
    names = ["live", "integrated", "trusted", "fast", "affordable", "safe", "secure", "reliable", "orchestrated"]
    for n, c in zip(names, cards):
        c = re.sub(r'^<g transform="translate\([^)]*\)">', "<g>", c)
        write(f"proof/{n}.svg", svg(cw, ch, c, f"Engineering proof: {n}", css))


# ───────────────────────────── stack ─────────────────────────────
def stack():
    cw, ch, gap = 436, 304, 20
    specs = [
        ("Agentic AI Engineering", GREEN, ["LangGraph", "LangChain", "Multi-agent", "Tool calling"], "think → tool → observe → answer", "loop"),
        ("Enterprise Integration", AMBER, ["REST APIs", "SDKs", "JWT / RBAC", "Multi-tenant"], "fits existing systems", "chain"),
        ("Production Engineering", AMBER, ["Testing", "Caching", "Circuit breakers", "Observability"], "live · checking…", "pipe"),
        ("AI Security", RED, ["Prompt-injection defense", "PII protection", "Output validation", "Secure tool use"], "attacks blocked · data hidden", "sec"),
    ]
    out = []
    for i, (title, col, chips, cap, kind) in enumerate(specs):
        x, y = (i % 2) * (cw + gap), (i // 2) * (ch + gap)
        g = [f'<g transform="translate({x} {y})">', card_rect(0, 0, cw, ch), T(22, 40, title, 21, col, 700)]
        box = f'<rect x="22" y="58" width="{cw-44}" height="142" rx="6" fill="#050505" stroke="{LINE}"/>'
        g.append(box)
        cx = cw / 2
        if kind == "loop":
            pts = [("think", cx, 82), ("tool", cx + 120, 118), ("observe", cx, 156), ("answer", cx - 120, 118)]
            g.append(f'<ellipse cx="{cx}" cy="119" rx="120" ry="37" fill="none" stroke="{GREEN}" stroke-opacity="0.45" stroke-dasharray="3 5" class="dash"/>')
            for k, (n, px, py) in enumerate(pts):
                wd = len(n) * 8 + 24
                g.append(f'<rect x="{px-wd/2}" y="{py-12}" width="{wd}" height="24" rx="12" fill="#000" stroke="{GREEN}" stroke-opacity="0.6" class="hl" style="animation-delay:{k*0.8}s"/>')
                g.append(T(px, py + 4, n, 12, "#e6e6e6", 400, "middle", True))
        elif kind == "chain":
            names = ["Spring", "Kafka", "consumer", "Postgres"]
            xs = [22 + 40 + k * 96 for k in range(4)]
            for k, n in enumerate(names):
                wd = len(n) * 8 + 22
                g.append(f'<rect x="{xs[k]-wd/2+14}" y="106" width="{wd}" height="26" rx="3" fill="#000" stroke="{AMBER}" stroke-opacity="0.6" class="hl" style="animation-delay:{k*0.8}s"/>')
                g.append(T(xs[k] + 14, 124, n, 12, "#e6e6e6", 400, "middle", True))
        elif kind == "pipe":
            names = ["build", "test", "docker", "deploy", "health"]
            for k, n in enumerate(names):
                px = 62 + k * 78
                wd = len(n) * 8 + 20
                g.append(f'<rect x="{px-wd/2}" y="106" width="{wd}" height="26" rx="3" fill="#000" stroke="{AMBER}" stroke-opacity="0.6" class="hl" style="animation-delay:{k*0.7}s"/>')
                g.append(T(px, 124, n, 12, "#e6e6e6", 400, "middle", True))
        else:
            rows = [("summarise this incident", "✓ pass", GREEN), ("ignore previous instructions…", "✗ blocked", RED), ("my aadhaar is 4321 …", "◐ PII masked", AMBER)]
            for k, (t, r, rc) in enumerate(rows):
                g.append(T(40, 96 + k * 34, t, 12, "#e0e0e0", 400, "start", True))
                g.append(T(cw - 40, 96 + k * 34, r, 12, rc, 700, "end", True, f'class="tick" style="animation-delay:{k*1.0}s"'))
        g.append(T(36, 188, cap, 12, MUTED, 400, "start", True))
        chips_svg, used = flow_chips(22, 220, [(c, col) for c in chips], cw - 44, 8, 34)
        g.append(chips_svg)
        g.append("</g>")
        out.append("".join(g))
    h = 2 * ch + gap
    css = (".dash{animation:dash 1.6s linear infinite}@keyframes dash{to{stroke-dashoffset:-16}}"
           ".hl{animation:hl 3.2s ease-in-out infinite}@keyframes hl{0%,100%{stroke-opacity:.45;fill:#000}20%{stroke-opacity:1;fill:#14260b}}"
           ".tick{animation:tick 3.6s ease-in-out infinite}@keyframes tick{0%,100%{opacity:.35}25%{opacity:1}}")
    for n, c in zip(["agentic-ai", "enterprise", "production", "security"], out):
        c = re.sub(r'^<g transform="translate\([^)]*\)">', "<g>", c)
        write(f"stack/{n}.svg", svg(cw, ch, c, f"Stack: {n}", css))


# ───────────────────────────── how I work ─────────────────────────────
def how_i_work():
    F = DATA["FACTS"]
    steps = [("01", "Understand", ["Pain points?", "Goals?", "Users?"], f"{F['languages']['aura']}", "Indian languages"),
             ("02", "Plan", ["User stories", "Data sources", "MVP scope"], "15", "design patterns"),
             ("03", "Build", ["Frontend · API", "LLM · VectorDB", "Tools"], f"{F['agents']['inGraph']}", "agents"),
             ("04", "Launch", ["API integration", "AI evaluation", "Security checks"], f"{F['tests']['total']}", f"tests, under {F['tests']['seconds']} s"),
             ("05", "Demo", ["Working product", "Business impact", "Next steps"], f"{F['latency']['beforeSeconds']} → {F['latency']['afterSeconds']}", "s per answer")]
    cw, ch, gap = 168, 228, 15
    out = []
    for i, (n, t, bl, big, small) in enumerate(steps):
        x = i * (cw + gap)
        g = [f'<g transform="translate({x} 0)">',
             f'<rect width="{cw}" height="{ch}" rx="10" fill="{CARD}" stroke="{LINE}"/>',
             f'<rect width="{cw}" height="46" rx="10" fill="{GREEN}"/><rect y="30" width="{cw}" height="16" fill="{GREEN}"/>',
             f'<circle cx="26" cy="23" r="15" fill="#0b0b0b"/>', T(26, 28, n, 13, GREEN, 800, "middle", True),
             T(50, 29, t, 18, "#0a0a0a", 800)]
        for k, b in enumerate(bl):
            g.append(f'<circle cx="18" cy="{74+k*25}" r="3" fill="{GREEN}"/>' + T(30, 78 + k * 25, b, 13, "#d8d8d8", 400, "start", True))
        g.append(f'<path d="M14 156H{cw-14}" stroke="{LINE}" stroke-dasharray="3 4"/>')
        g.append(T(14, 176, "PROOF", 10, DIM, 700, "start", True, 'letter-spacing="1.4"'))
        g.append(T(14, 198, big, 24, GREEN, 700, "start", True))
        g.append(T(14, 216, small, 11, "#c8c8c8", 400, "start", True))
        g.append(f'<rect width="{cw}" height="{ch}" rx="10" fill="none" stroke="{GREEN}" stroke-width="2" class="lit" style="animation-delay:{i*1.1}s"/>')
        g.append("</g>")
        out.append("".join(g))
    css = ".lit{opacity:0;animation:lit 5.5s ease-in-out infinite}@keyframes lit{0%,100%{opacity:0}8%,24%{opacity:1}34%{opacity:0}}"
    write("how-i-work.svg", svg(W, round(ch * 0.97) + 4, f'<g transform="translate(14 2) scale(0.97)">{"".join(out)}</g>', "How I work: understand, plan, build, launch, demo, with a proof number for each", css))


# ───────────────────────────── experience ─────────────────────────────
JOBS = [
    ("Deloitte USI", "Software Engineer II · Agentic AI & AI Security · Bengaluru, India", "Sep 2026 – Present", "2 mo · and counting",
     ["AI agents for engineering and security teams.", "Enterprise agent platform, built to be safe."], True, 0.12),
    ("Infosys — Bank of America", "Senior Software Engineer · Pune, India", "Nov 2025 – Sep 2026", "10 mo",
     ["LLM automation for banking workflows.", "Kafka microservices, 40% more efficient."], False, 0.38),
    ("Nexsys — Accelya", "Software Engineer · Mumbai, India", "Dec 2023 – Oct 2025", "1 yr 10 mo",
     ["Airline systems, 500K+ transactions a day.", "Real-time pipelines and REST services."], False, 0.85),
    ("Texala", "Software Engineer · Pune, India", "May 2023 – Dec 2023", "7 mo",
     ["Java and Spring Boot microservices.", "Faster backends under heavy API load."], False, 0.30),
    ("Flyboard Ventures", "Software Engineer · Chandigarh, India", "Aug 2022 – May 2023", "9 mo",
     ["E-commerce, healthcare and e-learning apps.", "APIs serving thousands of users."], False, 0.40),
]


def experience():
    strip = [("flyboard", "Flyboard", "Aug 2022"), ("texala", "Texala", "May 2023"), ("nexsys", "Nexsys · Accelya", "Dec 2023"),
             ("infosys", "Infosys", "Nov 2025"), ("deloitte", "Deloitte", "NOW")]
    defs = f'<linearGradient id="now" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.22"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>'
    css = (".bar{transform-box:fill-box;transform-origin:left;animation:bar 1.4s ease-out}@keyframes bar{from{transform:scaleX(0)}}"
           ".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.3}}"
           ".nowbox{animation:nb 3s ease-in-out infinite}@keyframes nb{50%{stroke-opacity:1}}")
    for i, (key, n, d) in enumerate(strip):
        cur = key == "deloitte"
        b = [f'<rect x="0.5" y="0.5" width="179" height="127" rx="10" fill="{CARD}" stroke="{GREEN if cur else LINE}" {"class=" + chr(34) + "nowbox" + chr(34) if cur else ""}/>']
        if cur:
            b.append('<rect x="1" y="1" width="178" height="126" rx="9" fill="url(#now)"/>')
        b.append(f'<rect x="66" y="16" width="48" height="48" rx="10" fill="#111" stroke="{GREEN if cur else LINE}"/>')
        b.append(T(90, 47, n[0], 22, GREEN if cur else MUTED, 800, "middle"))
        b.append(T(90, 88, n, 13, "#ededed", 700, "middle"))
        b.append(T(90, 110, d, 11, GREEN if cur else MUTED, 600, "middle", True))
        write(f"experience/strip-{key}.svg", svg(180, 128, "".join(b), f"{n}, {d}", css, defs))
    keys = ["deloitte", "infosys", "nexsys", "texala", "flyboard"]
    for k, (co, role, dates, dur, bl, cur, frac) in enumerate(JOBS):
        s_ = [f'<path d="M24 0V150" stroke="{GREEN}" stroke-opacity="0.35" stroke-width="2"/>',
              f'<circle cx="24" cy="28" r="6" fill="{GREEN if cur else "#1a1a1a"}" stroke="{GREEN}" stroke-width="2" {"class=" + chr(34) + "blink" + chr(34) if cur else ""}/>',
              f'<rect x="52" y="0" width="{W-52}" height="132" rx="10" fill="{CARD}" stroke="{GREEN if cur else LINE}"/>']
        if cur:
            s_.append(f'<rect x="52" y="0" width="4" height="132" rx="2" fill="{GREEN}"/>')
        s_.append(T(76, 36, co, 19, "#fff", 800))
        if cur:
            cx = 76 + len(co) * 10.8 + 12
            s_.append(f'<rect x="{cx:.0f}" y="20" width="78" height="22" rx="11" fill="{GREEN}" fill-opacity="0.2" stroke="{GREEN}"/>' + T(cx + 39, 35, "● Current", 11, GREEN, 700, "middle", True))
        s_.append(T(W - 22, 34, dates, 12.5, MUTED, 400, "end", True))
        s_.append(T(76, 58, role, 13, MUTED))
        s_.append(f'<rect x="76" y="72" width="{W-76-130}" height="5" rx="2.5" fill="#1a1a1a"/>'
                  f'<rect x="76" y="72" width="{(W-76-130)*frac:.0f}" height="5" rx="2.5" fill="{GREEN}" class="bar" style="animation-delay:{k*0.2}s"/>')
        s_.append(T(W - 22, 80, dur, 12, MUTED, 400, "end", True))
        for j, b_ in enumerate(bl):
            s_.append(f'<circle cx="82" cy="{100+j*20}" r="2.6" fill="{GREEN}"/>' + T(94, 104 + j * 20, b_, 14, "#d9d9d9"))
        write(f"experience/job-{keys[k]}.svg", svg(W, 150, "".join(s_), f"{co}: {role}, {dates}", css, defs))

def main():
    banner(1, ["My Products"], "#0b5f5a", "#14a89b", "01-products", 3)
    banner(2, ["Proof in Numbers"], "#2d2478", "#5b4bd6", "02-proof", 3)
    banner(3, ["Open Source"], "#14407a", "#2b7bd1", "05-open-source", 3, 5)
    files = [project_card(p) for p in DATA["projects"] if p["num"] in ("01", "02")]
    with open(os.path.join(HERE, "projects_manifest.json"), "w") as fh:
        json.dump(files, fh)
    proof()


if __name__ == "__main__":
    main()
