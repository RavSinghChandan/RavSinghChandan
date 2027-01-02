"""Hero, open-source stats, story, contact cards and footer for the profile README.

Same palette and motion language as gen_profile_cards.py (the portfolio's black
and Deloitte green). Run after it:  python3 tools/gen_profile_extra.py
"""
import base64
import io
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_profile_cards import *  # noqa: F401,F403  (helpers, palette, banner, write)
from gen_profile_cards import (AMBER, BLUE, CARD, GREEN, LINE, MUTED, DIM, MONO, PURPLE, RED, SANS, TEAL, TXT, W,
                               T, banner, card_rect, esc, svg, write)
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTFOLIO_PHOTO = os.path.join(REPO, "..", "portfolio-app", "public", "chandan-photo.jpg")
PHOTO = PORTFOLIO_PHOTO if os.path.exists(PORTFOLIO_PHOTO) else os.path.join(REPO, "chandan.jpeg")

# Open-source numbers shown in the stats card. Update when they change.
MERGED, LIBS = 681, 58
MONTHS = [("Jul", 3), ("Aug", 45), ("Sep", 18), ("Oct", 116), ("Nov", 210), ("Dec", 271), ("Jan", 18)]
TOP_LIBS = "fpdf2 · pypdf · doctr · svglib · marko · fonttools"
FACT_TESTS = 637


def photo_uri(size=300):
    im = Image.open(PHOTO).convert("RGB")
    w, h = im.size
    side = min(w, int(h * 0.78))
    left = (w - side) // 2
    im = im.crop((left, 0, left + side, side)).resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def small_chip(x, y, label, hl_delay=None):
    w = len(label) * 7.4 + 34
    cls = f' class="hlchip" style="animation-delay:{hl_delay}s"' if hl_delay is not None else ""
    return (w, f'<g><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="28" rx="3" fill="#040a04" stroke="{GREEN}" stroke-opacity="0.5"{cls}/>'
               f'<circle cx="{x+14:.0f}" cy="{y+14}" r="3" fill="{GREEN}" fill-opacity="0.8"/>'
               f'{T(x + 24, y + 18.5, label, 12, "#dfe6dc", 500, "start", True)}</g>')


def chip_row(y, labels, delays):
    widths = [len(l) * 7.4 + 34 for l in labels]
    gap = (W - 48 - sum(widths)) / (len(labels) - 1)
    x, out = 24, []
    for l, w, d in zip(labels, widths, delays):
        out.append(small_chip(x, y, l, d)[1])
        x += w + gap
    return "".join(out)


# ───────────────────────────── hero ─────────────────────────────
def hero():
    h = 530
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="#000"/>',
         f'<rect width="{W}" height="{h}" rx="16" fill="url(#g1)"/><rect width="{W}" height="{h}" rx="16" fill="url(#g2)"/>',
         f'<rect width="{W}" height="{h}" rx="16" fill="url(#grid)"/>',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="16" fill="none" stroke="{GREEN}" stroke-opacity="0.22"/>']
    b.append(chip_row(14, ["users", "web app", "gateway", "agent graph", "guardrails"], [0, 1.4, 2.8, 4.2, 5.6]))
    b.append(chip_row(488, ["production", "edge", "deploy", "container", "data"], [7, 8.4, 9.8, 11.2, 12.6]))
    # left column
    b.append(f'<rect x="40" y="96" width="350" height="34" rx="6" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.5"/>'
             f'<circle cx="58" cy="113" r="4" fill="{GREEN}" class="blink"/>' + T(72, 118, "Cyber Team · Deloitte USI · Bengaluru", 13, "#e8efe4", 500, "start", True))
    b.append(T(38, 214, "Chandan Kumar", 70, "#ffffff", 800))
    b.append(T(40, 262, "Cyber AI Engineer", 28, GREEN, 700))
    b.append(T(40, 308, "I take AI from problem to production.", 23, "#f0f0f0", 400))
    lines = ["Multi-Agent Orchestration with LangGraph", "Hybrid RAG: FAISS + BM25 + HyDE + CRAG", "G1–G5 production guardrails, built and running",
             "SSE Streaming · Kafka · Redis · JWT Auth", f"{FACT_TESTS} tests passing in under 4 s"]
    for i, ln in enumerate(lines):
        b.append(f'<g class="cyc" style="animation-delay:{i*3}s">{T(40, 346, "▸ " + ln, 15, MUTED, 400, "start", True)}</g>')
    stats = [("370", "+", "MERGED PRS"), ("3", "", "LIVE AI PRODUCTS"), (str(FACT_TESTS), "+", "TESTS PASSING")]
    xs = [40, 190, 380]
    for (n, plus, lab), x in zip(stats, xs):
        b.append(T(x, 416, n, 40, "#fff", 800) + T(x + len(n) * 23 + 1, 416, plus, 40, GREEN, 800) + T(x, 440, lab, 11, MUTED, 600, "start", True, 'letter-spacing="1.2"'))
    for x in (170, 360):
        b.append(f'<path d="M{x} 388V440" stroke="{LINE}"/>')
    # photo
    cx, cy = 690, 148
    b.append(f'<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{GREEN}" stroke-opacity="0.5" stroke-dasharray="3 8" class="spin"/>'
             f'<circle cx="{cx}" cy="{cy}" r="72" fill="none" stroke="{GREEN}" stroke-width="3" class="pulse2"/>'
             f'<clipPath id="ph"><circle cx="{cx}" cy="{cy}" r="66"/></clipPath>'
             f'<image href="{photo_uri()}" x="{cx-66}" y="{cy-66}" width="132" height="132" clip-path="url(#ph)" preserveAspectRatio="xMidYMid slice"/>')
    # live panel
    px, py, pw, ph = 500, 236, 380, 240
    b.append(card_rect(px, py, pw, ph, "#1d3a14", "#080b08", 10))
    b.append(f'<circle cx="{px+16}" cy="{py+19}" r="4" fill="{GREEN}" class="blink"/>' + T(px + 28, py + 24, "LIVE NOW", 12, "#e6e6e6", 700, "start", True, 'letter-spacing="1.4"'))
    b.append(f'<rect x="{px+pw/2-30}" y="{py+34}" width="60" height="24" rx="4" fill="none" stroke="{GREEN}" stroke-opacity="0.7"/>' + T(px + pw / 2, py + 51, "You", 12, "#e6e6e6", 600, "middle", True))
    cols = [("Aura", "live", None), ("Aaina", "live", 1), ("Poultry", "live", 2), ("GitHub", f"{MERGED} PRs", 3)]
    palette = [GREEN, TEAL, BLUE, AMBER, PURPLE, "#f472b6", RED]
    for i, (name, status, g) in enumerate(cols):
        cx0 = px + 14 + i * 90
        b.append(f'<path d="M{px+pw/2} {py+58}V{py+68}H{cx0+39}V{py+76}" fill="none" stroke="{GREEN}" stroke-opacity="0.45"/>')
        b.append(f'<rect x="{cx0}" y="{py+76}" width="78" height="100" rx="5" fill="#070d07" stroke="{GREEN}" stroke-opacity="0.55"/>')
        rows = 7 if i == 3 else 4
        cols_n = 8
        for k in range(rows * cols_n):
            r, c = k // cols_n, k % cols_n
            b.append(f'<rect x="{cx0+8+c*8.6:.1f}" y="{py+82+r*8.6:.1f}" width="6.4" height="6.4" rx="1" fill="{palette[(k*5+i)%7]}" class="sq s{k%9}"/>')
        b.append(T(cx0 + 39, py + 164, name, 12, "#e6e6e6", 600, "middle", True))
        b.append(f'<circle cx="{cx0+16}" cy="{py+192}" r="3.5" fill="{GREEN}" class="blink"/>' + T(cx0 + 24, py + 196, status, 11, MUTED, 400, "start", True))
    b.append(f'<path d="M{px+12} {py+208}H{px+pw-12}" stroke="{LINE}"/>')
    for i, (lbl, t) in enumerate([("umap #1373", "just now"), ("camelot #889", "1 h ago"), ("babel #1510", "2 h ago")]):
        b.append(f'<g class="cyc3" style="animation-delay:{i*3}s"><rect x="{px+12}" y="{py+h-h+ph-12}" width="0" height="0"/>'
                 + T(px + 12, py + 230, "MERGED", 11, PURPLE, 700, "start", True)
                 + T(px + 76, py + 230, lbl, 12, "#e0e0e0", 500, "start", True) + T(px + pw - 12, py + 230, t, 11, MUTED, 400, "end", True) + "</g>")
    css = (".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}"
           ".hlchip{animation:hlc 14s ease-in-out infinite}@keyframes hlc{0%,6%,100%{stroke-opacity:.4;fill:#040a04}2%,4%{stroke-opacity:1;fill:#0f2a08}}"
           ".cyc{opacity:0;animation:cyc 15s linear infinite}@keyframes cyc{0%{opacity:0}2%,18%{opacity:1}20%,100%{opacity:0}}"
           ".cyc3{opacity:0;animation:cyc3 9s linear infinite}@keyframes cyc3{0%{opacity:0}3%,30%{opacity:1}33%,100%{opacity:0}}"
           ".spin{transform-box:fill-box;transform-origin:center;animation:spin 26s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".pulse2{animation:p2 3s ease-in-out infinite}@keyframes p2{50%{stroke-opacity:.35}}"
           ".sq{animation:sq 3.6s ease-in-out infinite}@keyframes sq{0%,100%{opacity:.35}50%{opacity:1}}"
           + "".join(f".s{k}{{animation-delay:{k*0.35:.2f}s}}" for k in range(9)))
    defs = (f'<radialGradient id="g1" cx="0.12" cy="0.25" r="0.55"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.20"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="g2" cx="0.85" cy="0.9" r="0.5"><stop offset="0" stop-color="{TEAL}" stop-opacity="0.16"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>'
            f'<pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0V34" fill="none" stroke="{GREEN}" stroke-opacity="0.07"/></pattern>')
    write("hero.svg", svg(W, h + 0, "\n".join(b), "Chandan Kumar, Cyber AI Engineer, Deloitte USI cyber team. I take AI from problem to production.", css, defs))


# ───────────────────────────── open source stats ─────────────────────────────
def oss_stats():
    h = 292
    b = [card_rect(0, 0, W, h, LINE, CARD, 12), f'<rect width="4" height="{h}" rx="2" fill="{GREEN}"/>',
         T(36, 50, "MERGED INTO AI / ML LIBRARIES", 12, MUTED, 700, "start", True, 'letter-spacing="1.6"'),
         T(34, 130, str(MERGED), 84, GREEN, 800, "start", True),
         T(40, 166, "merged pull requests", 20, "#f2f2f2", 700),
         T(40, 198, f"across {LIBS} libraries", 17, MUTED, 400),
         T(40, 238, "fpdf2 · pypdf · doctr", 14, "#cfd6cb", 400, "start", True), T(40, 258, "svglib · marko · fonttools", 14, "#cfd6cb", 400, "start", True)]
    mx = max(v for _, v in MONTHS)
    bx, base, bh = 440, 228, 150
    step = min(66, (W - 30 - bx) // len(MONTHS))
    bw = min(48, step - 10)
    b.append(T(bx, 50, "MERGED PRS PER MONTH · SINCE JUL 2026", 12, MUTED, 700, "start", True, 'letter-spacing="1.6"'))
    b.append(f'<path d="M{bx-8} {base}H{W-30}" stroke="{LINE}"/>')
    cols = [TEAL, BLUE, AMBER, PURPLE, GREEN, TEAL]
    for i, (m, v) in enumerate(MONTHS):
        x = bx + i * step
        hh = max(4, v / mx * bh)
        b.append(f'<rect x="{x}" y="{base-hh:.1f}" width="{bw}" height="{hh:.1f}" rx="3" fill="{cols[i % len(cols)]}" fill-opacity="{0.55 + 0.45*(i/(len(MONTHS) - 1)):.2f}" class="bar2" style="animation-delay:{i*0.18}s"/>')
        b.append(T(x + bw / 2, base - hh - 8, str(v), 15, "#fff", 700, "middle", True))
        b.append(T(x + bw / 2, base + 20, m, 12, MUTED, 500, "middle", True))
    css = (".bar2{transform-box:fill-box;transform-origin:bottom;animation:bar2 1.3s cubic-bezier(.2,.8,.2,1)}@keyframes bar2{from{transform:scaleY(0)}}")
    write("oss-stats.svg", svg(W, h, "\n".join(b), f"{MERGED} merged pull requests across {LIBS} libraries, per month: " + ", ".join(f"{m} {v}" for m, v in MONTHS), css))


def txtai():
    h = 210
    b = [card_rect(0, 0, W, h, "#1d3a14", "#070b07", 12), f'<rect width="4" height="{h}" rx="2" fill="{GREEN}"/>',
         f'<rect x="32" y="26" width="236" height="32" rx="16" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.6"/>',
         f'<circle cx="52" cy="42" r="9" fill="none" stroke="{GREEN}" stroke-width="2"/>' + T(52, 46, "t", 11, GREEN, 800, "middle", True),
         T(68, 47, "txtai · V9.15.0 CONTRIBUTOR", 12, "#e6e6e6", 700, "start", True),
         f'<circle cx="38" cy="86" r="3.5" fill="{GREEN}" class="blink"/>' + T(48, 90, "COMMUNITY RECOGNITION", 11.5, GREEN, 600, "start", True, 'letter-spacing="1.4"'),
         T(32, 130, "Recognised by ", 28, "#fff", 800) + T(32 + 14 * 15.3, 130, "txtai", 28, GREEN, 800)]
    for i, t in enumerate(["Featured in the v9.15.0 release", "2 PRs credited: #1408, #1422", "LinkedIn recommendation from its creator"]):
        b.append(f'<circle cx="42" cy="{154+i*19}" r="7" fill="none" stroke="{GREEN}" class="ck" style="animation-delay:{i*0.6}s"/>'
                 f'<path d="M38.5 {154+i*19}l2.5 2.6 4.5-5" fill="none" stroke="{GREEN}" stroke-width="1.8"/>' + T(58, 158 + i * 19, t, 14, "#d9d9d9"))
    b.append(f'<rect x="470" y="22" width="408" height="166" rx="8" fill="#0b0f0b" stroke="{LINE}"/>')
    b.append(T(490, 50, "LINKEDIN RECOMMENDATION", 11, MUTED, 700, "start", True, 'letter-spacing="1.4"'))
    b.append(T(490, 74, "From David Mezzetti, creator of txtai", 15, "#fff", 700))
    for i, q in enumerate(["“a solid software engineer”", "“diligent in his work”", "“rapidly addressed all feedback as requested”"]):
        b.append(f'<rect x="490" y="{88+i*30}" width="{len(q)*7.6+22:.0f}" height="24" rx="12" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.45" class="q" style="animation-delay:{i*0.8}s"/>'
                 + T(501, 105 + i * 30, q, 12.5, "#e3ecde", 400, "start", True))
    css = (".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}"
           ".ck{animation:ck 3.6s ease-in-out infinite}@keyframes ck{0%,100%{stroke-opacity:.3}25%{stroke-opacity:1}}"
           ".q{animation:q 4.8s ease-in-out infinite}@keyframes q{0%,100%{stroke-opacity:.3}25%{stroke-opacity:.9}}")
    write("txtai.svg", svg(W, h, "\n".join(b), "Recognised by txtai: featured in the v9.15.0 release, two PRs credited, LinkedIn recommendation from its creator", css))


# ───────────────────────────── story ─────────────────────────────
def story():
    chapters = [("B", "First Chapter", "B.Tech", "2018", RED), ("S", "Software Engineering", "Java · Spring Boot", "2022", TEAL),
                ("A", "The AI Shift", "Python · LLMs · RAG", "2023–25", AMBER), ("O", "Open Source", "Real PRs", "2025–26", GREEN),
                ("D", "Deloitte USI", "Cyber AI & Security", "NOW", BLUE)]
    strip_h, cw = 132, W / 5
    b = [f'<rect width="{W}" height="{strip_h}" rx="10" fill="{CARD}" stroke="{LINE}"/>']
    for i, (ic, t, sub, yr, col) in enumerate(chapters):
        x = i * cw
        b.append(f'<rect x="{x+1}" y="1" width="{cw-2}" height="{strip_h-2}" rx="9" fill="{col}" fill-opacity="0.08"/>')
        b.append(f'<rect x="{x+cw/2-22}" y="16" width="44" height="44" rx="10" fill="#0e0e0e" stroke="{col}" stroke-opacity="0.8"/>' + T(x + cw / 2, 46, ic, 20, col, 800, "middle"))
        b.append(T(x + cw / 2, 82, t, 12.5, "#f0f0f0", 700, "middle"))
        b.append(T(x + cw / 2, 99, sub if len(sub) < 24 else sub[:22] + "…", 10.5, MUTED, 400, "middle", True))
        b.append(f'<rect x="{x+cw/2-27}" y="107" width="54" height="17" rx="3" fill="#000" stroke="{col}" stroke-opacity="0.6" class="yr" style="animation-delay:{i*0.7}s"/>' + T(x + cw / 2, 119, yr, 10.5, col, 700, "middle", True))
        if i < 4:
            b.append(T(x + cw, 45, "›", 20, DIM, 400, "middle"))
    y0 = strip_h + 22
    ch = 300
    b.append(card_rect(0, y0, W, ch, LINE, CARD, 12))
    b.append(f'<clipPath id="pc"><rect x="22" y="{y0+22}" width="236" height="{ch-44}" rx="10"/></clipPath>'
             f'<image href="{photo_uri(360)}" x="22" y="{y0+22}" width="236" height="{ch-44}" clip-path="url(#pc)" preserveAspectRatio="xMidYMin slice"/>'
             f'<rect x="22" y="{y0+22}" width="236" height="{ch-44}" rx="10" fill="none" stroke="{GREEN}" stroke-width="2" class="pulse2"/>')
    b.append(f'<path d="M290 {y0+38}h20" stroke="{GREEN}" stroke-width="2"/>' + T(320, y0 + 43, "STORY", 11.5, GREEN, 700, "start", True, 'letter-spacing="1.6"'))
    b.append(T(288, y0 + 94, "Backend → Forward Deployed", 36, "#fff", 800))
    b.append(T(290, y0 + 132, "4 years in banking and aviation. Now AI people use.", 18, "#d4d4d4"))
    stats = [("4+", "YEARS"), ("3", "LIVE AI PRODUCTS"), ("370+", "MERGED PRS"), ("M.S.", "IIT PATNA · AI & CYBER SECURITY")]
    xs = [290, 392, 556, 690]
    for (n, lab), x in zip(stats, xs):
        b.append(T(x, y0 + 214, n, 36, GREEN, 800, "start", True))
        lines = [lab] if len(lab) < 18 else ["IIT PATNA ·", "AI & CYBER SECURITY"]
        for k, ln in enumerate(lines):
            b.append(T(x, y0 + 238 + k * 15, ln, 10.5, MUTED, 600, "start", True, 'letter-spacing="1"'))
    for x in (374, 538, 672):
        b.append(f'<path d="M{x} {y0+176}V{y0+252}" stroke="{LINE}"/>')
    css = ".pulse2{animation:p2 3s ease-in-out infinite}@keyframes p2{50%{stroke-opacity:.3}}.yr{animation:yr 4s ease-in-out infinite}@keyframes yr{0%,100%{stroke-opacity:.35}25%{stroke-opacity:1}}"
    write("story.svg", svg(W, y0 + ch + 2, "\n".join(b), "My story: B.Tech, software engineering, the AI shift, open source, Deloitte USI and IIT Patna", css))


# ───────────────────────────── contact + footer ─────────────────────────────
CONTACTS = [
    ("email", "EMAIL", "ravchandan15@gmail.com", "@", GREEN),
    ("linkedin", "LINKEDIN", "rav-chandan-kumar-singh", "in", "#4DA3FF"),
    ("github", "GITHUB", "RavSinghChandan", "GH", "#e6e6e6"),
    ("youtube", "YOUTUBE", "@aiwithrav", "▶", RED),
    ("instagram", "INSTAGRAM", "@ai_with_rav", "IG", "#f472b6"),
    ("resume", "RESUME", "Download the PDF", "↓", GREEN),
]


def contact_cards():
    for key, label, value, glyph, col in CONTACTS:
        h = 88
        b = [card_rect(0.5, 0.5, 283, h - 1, LINE, CARD, 10),
             f'<rect x="18" y="22" width="44" height="44" rx="10" fill="#0e0e0e" stroke="{col}" stroke-opacity="0.6"/>',
             T(40, 51, glyph, 17 if len(glyph) > 1 else 20, col, 800, "middle", True),
             T(78, 40, label, 10.5, MUTED, 600, "start", True, 'letter-spacing="1.4"'),
             T(78, 62, value, 14.5, "#f2f2f2", 600, "start", False),
             f'<rect x="0.5" y="0.5" width="283" height="{h-1}" rx="10" fill="none" stroke="{col}" class="glow"/>']
        css = ".glow{stroke-opacity:0;animation:gl 4s ease-in-out infinite}@keyframes gl{50%{stroke-opacity:.55}}"
        write(f"contact/{key}.svg", svg(284, h, "\n".join(b), f"{label.title()}: {value}", css))


def footer():
    h = 352
    b = [f'<rect width="{W}" height="{h}" rx="14" fill="#000"/><rect width="{W}" height="3" fill="url(#bar)"/>',
         f'<circle cx="36" cy="40" r="5" fill="{GREEN}" class="blink"/>' + T(50, 45, "OPEN TO ROLES", 13, GREEN, 700, "start", True, 'letter-spacing="1.6"'),
         f'<rect x="604" y="20" width="270" height="38" rx="19" fill="#0b0b0b" stroke="{LINE}"/>' + T(622, 44, "ravchandan15@gmail.com", 13.5, "#fff", 600, "start", True)
         + f'<rect x="808" y="26" width="58" height="26" rx="13" fill="{GREEN}"/>' + T(837, 43, "COPY", 11, "#0a0a0a", 800, "middle", True),
         f'<text x="450" y="152" font-size="92" font-weight="800" font-family="{SANS}" text-anchor="middle" fill="none" stroke="{GREEN}" stroke-opacity="0.75" stroke-width="1.6" '
         f'stroke-dasharray="1400" class="draw">CHANDAN  KUMAR</text>',
         f'<path d="M36 186H{W-36}" stroke="{LINE}"/>']
    b.append(f'<clipPath id="fc"><circle cx="62" cy="236" r="24"/></clipPath><image href="{photo_uri(120)}" x="38" y="212" width="48" height="48" clip-path="url(#fc)"/>'
             f'<circle cx="62" cy="236" r="25" fill="none" stroke="{GREEN}" stroke-width="2"/>')
    b.append(T(100, 228, "Chandan Kumar", 16, "#fff", 700) + T(100, 248, "Software Engineer II", 13, MUTED))
    b.append(f'<rect x="100" y="260" width="116" height="24" rx="4" fill="#111" stroke="{LINE}"/>' + T(158, 276, "Deloitte USI", 12, "#e6e6e6", 600, "middle")
             + f'<rect x="224" y="260" width="96" height="24" rx="4" fill="#111" stroke="{LINE}"/>' + T(272, 276, "IIT Patna M.S.", 12, "#e6e6e6", 600, "middle"))
    nav = ["Projects", "Proof", "Experience", "How I Work", "Open Source", "Story", "Contact"]
    for i, n in enumerate(nav):
        col, row = i // 3, i % 3
        b.append(T(400 + col * 110, 216 + row * 28, n, 14, "#d4d4d4"))
    b.append(f'<path d="M36 {h-44}H{W-36}" stroke="{LINE}"/>' + T(36, h - 18, "© 2026 Chandan Kumar · Bengaluru, India", 12.5, MUTED))
    css = (".blink{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}"
           ".draw{animation:draw 5s ease-in-out infinite alternate}@keyframes draw{from{stroke-dashoffset:1400}to{stroke-dashoffset:0}}")
    defs = f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset="0.6" stop-color="{TEAL}"/><stop offset="1" stop-color="#1F7A0B"/></linearGradient>'
    write("footer.svg", svg(W, h, "\n".join(b), "Footer: Chandan Kumar, Software Engineer II at Deloitte USI, IIT Patna M.S., open to roles", css, defs))


# ───────────────────────────── section heads ─────────────────────────────
HEADS = {
    "projects": ("PROJECTS", "Systems I've Built", "Two flagship AI platforms"),
    "proof": ("PROOF", "Engineering Proof", "every number is measured on the live products"),
    "opensource": ("OPEN SOURCE", "Open Source", "%d merged PRs · %s" % (MERGED, TOP_LIBS)),
}


def section_heads():
    for key, (kick, title, sub) in HEADS.items():
        h = 150
        b = [f'<rect width="{W}" height="{h}" rx="12" fill="#000"/>',
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="12" fill="none" stroke="{LINE}"/>',
             f'<rect x="32" y="30" width="30" height="2" fill="{GREEN}"/>' + T(74, 36, kick, 12, GREEN, 700, "start", True, 'letter-spacing="2"'),
             T(32, 90, title, 46, "#ffffff", 800, "start", False, 'class="rise"'),
             T(32, 122, sub, 17, MUTED, 400, "start", False, 'class="rise2"'),
             f'<rect x="32" y="136" width="120" height="3" rx="1.5" fill="{GREEN}" class="uline"/>']
        css = (".rise{animation:rise .9s ease-out}@keyframes rise{from{opacity:0;transform:translateY(8px)}}"
               ".rise2{animation:rise .9s .15s ease-out}"
               ".uline{transform-box:fill-box;transform-origin:left;animation:ul 3.5s ease-in-out infinite alternate}@keyframes ul{from{transform:scaleX(.25)}to{transform:scaleX(1)}}")
        write(f"heads/{key}.svg", svg(W, h, "\n".join(b), f"{kick}: {title}", css))


# ───────────────────────────── Google and Meta ─────────────────────────────
# Counts come from tools/bigtech.json, written by tools/refresh_bigtech.py (oss_sync.py runs it).
GOOGLE_G = ('<path fill="#4285F4" d="M23.49 12.27c0-.79-.07-1.54-.19-2.27H12v4.51h6.47c-.29 1.48-1.14 2.73-2.4 3.58v3h3.86c2.26-2.09 3.56-5.17 3.56-8.82z"/>'
            '<path fill="#34A853" d="M12 24c3.24 0 5.95-1.08 7.93-2.91l-3.86-3c-1.08.72-2.45 1.16-4.07 1.16-3.13 0-5.78-2.11-6.73-4.96H1.29v3.09C3.26 21.3 7.31 24 12 24z"/>'
            '<path fill="#FBBC05" d="M5.27 14.29c-.25-.72-.38-1.49-.38-2.29s.14-1.57.38-2.29V6.62H1.29C.47 8.24 0 10.06 0 12s.47 3.76 1.29 5.38l3.98-3.09z"/>'
            '<path fill="#EA4335" d="M12 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C17.95 1.19 15.24 0 12 0 7.31 0 3.26 2.7 1.29 6.62l3.98 3.09C6.22 6.86 8.87 4.75 12 4.75z"/>')
META_D = ("M6.915 4.03c-1.968 0-3.683 1.28-4.871 3.113C.704 9.208 0 11.883 0 14.449c0 .706.07 1.369.21 1.973a6.624 6.624 0 0 0 .265.86 5.297 5.297 0 0 0 .371.761c.696 1.159 1.818 1.927 3.593 1.927 1.497 0 2.633-.671 3.965-2.444.76-1.012 1.144-1.626 2.663-4.32l.756-1.339.186-.325c.061.1.121.196.183.3l2.152 3.595c.724 1.21 1.665 2.556 2.47 3.314 1.046.987 1.992 1.22 3.06 1.22 1.075 0 1.876-.355 2.455-.843a3.743 3.743 0 0 0 .81-.973c.542-.939.861-2.127.861-3.745 0-2.72-.681-5.357-2.084-7.45-1.282-1.912-2.957-2.93-4.716-2.93-1.047 0-2.088.467-3.053 1.308-.652.57-1.257 1.29-1.82 2.05-.69-.875-1.335-1.547-1.958-2.056-1.182-.966-2.315-1.303-3.454-1.303zm10.16 2.053c1.147 0 2.188.758 2.992 1.999 1.132 1.748 1.647 4.195 1.647 6.4 0 1.548-.368 2.9-1.839 2.9-.58 0-1.027-.23-1.664-1.004-.496-.601-1.343-1.878-2.832-4.358l-.617-1.028a44.908 44.908 0 0 0-1.255-1.98c.07-.109.141-.224.211-.327 1.12-1.667 2.118-2.602 3.358-2.602zm-10.201.553c1.265 0 2.058.791 2.675 1.446.307.327.737.871 1.234 1.579l-1.02 1.566c-.757 1.163-1.882 3.017-2.837 4.338-1.191 1.649-1.81 1.817-2.486 1.817-.524 0-1.038-.237-1.383-.794-.263-.426-.464-1.13-.464-2.046 0-2.221.63-4.535 1.66-6.088.454-.687.964-1.226 1.533-1.533a2.264 2.264 0 0 1 1.088-.285z")
META_LOGO = f'<path fill="#0866FF" d="{META_D}"/>'


CLOUD_LOGO = ('<g transform="translate(0 2.34) scale(0.09375)"><path fill="#EA4335" d="M170.2517,56.8186 L192.5047,34.5656 L193.9877,25.1956 C153.4367,-11.6774 88.9757,-7.4964 52.4207,33.9196 C42.2667,45.4226 34.7337,59.7636 30.7167,74.5726 L38.6867,73.4496 L83.1917,66.1106 L86.6277,62.5966 C106.4247,40.8546 139.8977,37.9296 162.7557,56.4286 L170.2517,56.8186 Z"/><path fill="#4285F4" d="M224.2048,73.9182 C219.0898,55.0822 208.5888,38.1492 193.9878,25.1962 L162.7558,56.4282 C175.9438,67.2042 183.4568,83.4382 183.1348,100.4652 L183.1348,106.0092 C198.4858,106.0092 210.9318,118.4542 210.9318,133.8052 C210.9318,149.1572 198.4858,161.2902 183.1348,161.2902 L127.4638,161.2902 L121.9978,167.2242 L121.9978,200.5642 L127.4638,205.7952 L183.1348,205.7952 C223.0648,206.1062 255.6868,174.3012 255.9978,134.3712 C256.1858,110.1682 244.2528,87.4782 224.2048,73.9182"/><path fill="#34A853" d="M71.8704,205.7957 L127.4634,205.7957 L127.4634,161.2897 L71.8704,161.2897 C67.9094,161.2887 64.0734,160.4377 60.4714,158.7917 L52.5844,161.2117 L30.1754,183.4647 L28.2234,191.0387 C40.7904,200.5277 56.1234,205.8637 71.8704,205.7957"/><path fill="#FBBC05" d="M71.8704,61.4255 C31.9394,61.6635 -0.2366,94.2275 0.0014,134.1575 C0.1344,156.4555 10.5484,177.4455 28.2234,191.0385 L60.4714,158.7915 C46.4804,152.4705 40.2634,136.0055 46.5844,122.0155 C52.9044,108.0255 69.3704,101.8085 83.3594,108.1285 C89.5244,110.9135 94.4614,115.8515 97.2464,122.0155 L129.4944,89.7685 C115.7734,71.8315 94.4534,61.3445 71.8704,61.4255"/></g>')


def bigtech():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bigtech.json")) as fh:
        data = json.load(fh)
    pw, ph, py = 408, 218, 70
    h = 336 + 2 * (ph + 12)

    def img(name, mime):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", name), "rb") as fh:
            uri = f"data:{mime};base64," + base64.b64encode(fh.read()).decode()
        return f'<image href="{uri}" width="46" height="46" preserveAspectRatio="xMidYMid meet"/>'

    b = [card_rect(0, 0, W, h, LINE, CARD, 12), f'<rect width="4" height="{h}" rx="2" fill="{GREEN}"/>',
         T(36, 44, "MERGED INTO GOOGLE, GOOGLE CLOUD, META, AWS AND HUGGING FACE OPEN SOURCE", 12, MUTED, 700, "start", True, 'letter-spacing="1.6"')]
    total = sum(sum(v["merged"].values()) for v in data.values())
    parts = [("Google", GOOGLE_G, 2.1), ("Google Cloud", CLOUD_LOGO, 2.1), ("Meta", META_LOGO, 2.3),
             ("AWS", img("aws-logo.jpg", "image/jpeg"), 1), ("Hugging Face", img("huggingface-logo.svg", "image/svg+xml"), 1)]
    for k, (name, logo, scale) in enumerate(parts):
        x, py = 36 + (k % 2) * (pw + 12), 70 + (k // 2) * (ph + 12)
        cw = W - 72 if k == len(parts) - 1 and k % 2 == 0 else pw  # an odd last card takes the row
        info = data[name]
        n = sum(info["merged"].values())
        b.append(card_rect(x, py, cw, ph, "#1d3a14", "#070b07", 10))
        b.append(f'<g transform="translate({x+26},{py+26}) scale({scale})">{logo}</g>')
        b.append(T(x + 92, py + 62, name, 26, "#fff", 800))
        b.append(T(x + 28, py + 150, str(n), 76, GREEN, 800, "start", True))
        b.append(T(x + 32, py + 178, "merged pull requests", 15, "#f2f2f2", 700))
        b.append(T(x + 32, py + 200, "in " + name + " repositories", 13, MUTED, 400))
        rx_ = x + 198
        b.append(T(rx_, py + 112, "MERGED IN", 11, MUTED, 700, "start", True, 'letter-spacing="1.4"'))
        for i, (repo, c) in enumerate(list(info["merged"].items())[:5]):
            y = py + 132 + i * 20
            b.append(f'<circle cx="{rx_+5}" cy="{y-5}" r="3.5" fill="{GREEN}"/>')
            b.append(T(rx_ + 16, y, repo.replace("professional-services-", ""), 13, "#e6e6e6", 500, "start", True)
                     + (T(x + cw - 10, y, f"x{c}", 14, GREEN, 700, "end", True) if c > 1 else ""))
    foot = "Under review:  " + "  ·  ".join(f'{info["open"]} in {nm}' for nm, info in data.items() if info["open"])
    b.append(T(36, h - 20, foot, 12.5, MUTED, 400, "start", True))
    alt = (f"{total} pull requests merged into Google, Google Cloud, Meta, AWS and Hugging Face open source: "
           + ", ".join(f"{sum(v['merged'].values())} in {k} ({', '.join(v['merged'])})" for k, v in data.items()))
    write("bigtech.svg", svg(W, h, "\n".join(b), alt))
    readme = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md")
    with open(readme) as fh:
        text = fh.read()
    text = re.sub(r'(src="\./assets/bigtech\.svg" width="880" alt=")[^"]*', lambda m: m.group(1) + alt, text)
    with open(readme, "w") as fh:
        fh.write(text)


def main():
    section_heads()
    oss_stats()
    bigtech()
    txtai()
    footer()


if __name__ == "__main__":
    main()
