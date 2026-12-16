"""Generate the animated 3D project cards used in README.md.

Run:  python scripts/make_cards.py      -> writes assets/card-*.svg
Edit the CARDS list below to change text, numbers or colours. Pure SVG (CSS + SMIL), so the animations play on GitHub.
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
W, H = 480, 310

CARDS = [
    {
        "file": "card-clario.svg", "glyph": "helix", "a1": "#2dd4bf", "a2": "#22c55e",
        "title": "Clario", "subtitle": "Clinical NLP for patient symptom diaries",
        "chip": "AMD Developer Hackathon · 2026",
        "tiles": [("0.69", "F1 (from 0.36)"), ("5.3 GB", "GGUF, CPU-only"), ("2,992", "synthetic diaries")],
        "tags": ["Gemma 4", "LoRA", "vLLM", "llama.cpp", "FastAPI"],
        "cta": None,
    },
    {
        "file": "card-interview-bot.svg", "glyph": "globe", "a1": "#bb9af7", "a2": "#7aa2f7",
        "title": "AI Interview Bot", "subtitle": "LLM interviewer with live face proctoring",
        "chip": "NLP · Computer vision · Real-time",
        "tiles": [("99.0%", "face verification"), ("4 fps", "live proctoring"), ("12.2%", "speech WER")],
        "tags": ["Gemini", "ArcFace", "MediaPipe", "FastAPI", "React"],
        "cta": "View repository →",
    },
    {
        "file": "card-emotion.svg", "glyph": "atom", "a1": "#f472b6", "a2": "#fb923c",
        "title": "Emotion Recognition", "subtitle": "Multimodal face + EEG deep learning",
        "chip": "Team project · Deep learning",
        "tiles": [("3.13M", "CNN–BiLSTM params"), ("58.9%", "FER-2013 accuracy"), ("0.883", "macro ROC-AUC")],
        "tags": ["TensorFlow", "BiLSTM", "FER-2013", "DREAMER"],
        "cta": "See evaluation →",
    },
    {
        "file": "card-mess-billing.svg", "glyph": "stack", "a1": "#fbbf24", "a2": "#22d3ee",
        "title": "Mess Billing System", "subtitle": "Production billing backend for SMVDU",
        "chip": "Backend developer · 2025–26",
        "tiles": [("200+", "active users"), ("70%", "less manual work"), ("AWS", "EC2 deployment")],
        "tags": ["Java", "Backend", "AWS EC2", "Automation"],
        "cta": "View repository →",
    },
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- 3D glyphs (centred on cx, cy)
def helix(cx, cy, a1, a2):
    """Rotating DNA double helix: dot x-position, size and opacity follow sin/cos of the rotation angle."""
    n, dur, out = 11, 4.0, []
    steps = [k / 16 for k in range(17)]
    for i in range(n):
        y = cy - 45 + i * 9
        begin = -(i * 0.36) % dur
        xs1 = ";".join(f"{cx + 28 * math.sin(2 * math.pi * t):.1f}" for t in steps)
        xs2 = ";".join(f"{cx - 28 * math.sin(2 * math.pi * t):.1f}" for t in steps)
        r1 = ";".join(f"{3.2 + 1.6 * math.cos(2 * math.pi * t):.2f}" for t in steps)
        r2 = ";".join(f"{3.2 - 1.6 * math.cos(2 * math.pi * t):.2f}" for t in steps)
        o1 = ";".join(f"{0.65 + 0.35 * math.cos(2 * math.pi * t):.2f}" for t in steps)
        o2 = ";".join(f"{0.65 - 0.35 * math.cos(2 * math.pi * t):.2f}" for t in steps)
        common = f'dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite"'
        out.append(
            f'<line y1="{y}" y2="{y}" stroke="url(#g)" stroke-width="1.4" opacity=".45">'
            f'<animate attributeName="x1" values="{xs1}" {common}/><animate attributeName="x2" values="{xs2}" {common}/></line>'
            f'<circle cy="{y}" fill="{a1}" filter="url(#glow)"><animate attributeName="cx" values="{xs1}" {common}/>'
            f'<animate attributeName="r" values="{r1}" {common}/><animate attributeName="opacity" values="{o1}" {common}/></circle>'
            f'<circle cy="{y}" fill="{a2}" filter="url(#glow)"><animate attributeName="cx" values="{xs2}" {common}/>'
            f'<animate attributeName="r" values="{r2}" {common}/><animate attributeName="opacity" values="{o2}" {common}/></circle>')
    return "".join(out)


def globe(cx, cy, a1, a2):
    """Wireframe globe with rotating meridians, a face-scan line and scanner corner brackets."""
    R, out = 46, []
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#sphere)" stroke="{a2}" stroke-opacity=".6"/>')
    for dy in (-28, -14, 0, 14, 28):
        w = math.sqrt(R * R - dy * dy)
        out.append(f'<ellipse cx="{cx}" cy="{cy + dy}" rx="{w:.1f}" ry="{w * 0.18:.1f}" fill="none" stroke="{a2}" stroke-opacity=".35"/>')
    steps = [k / 16 for k in range(17)]
    for k in range(4):
        vals = ";".join(f"{abs(R * math.cos(2 * math.pi * t)):.1f}" for t in steps)
        ops = ";".join(f"{0.25 + 0.6 * abs(math.cos(2 * math.pi * t)):.2f}" for t in steps)
        out.append(f'<ellipse cx="{cx}" cy="{cy}" ry="{R}" fill="none" stroke="{a1}" stroke-width="1.3">'
                   f'<animate attributeName="rx" values="{vals}" dur="6s" begin="-{k * 1.5}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="stroke-opacity" values="{ops}" dur="6s" begin="-{k * 1.5}s" repeatCount="indefinite"/></ellipse>')
    out.append(f'<rect x="{cx - R}" width="{2 * R}" height="3" rx="1.5" fill="{a1}" filter="url(#glow)" opacity=".9">'
               f'<animate attributeName="y" values="{cy - R};{cy + R - 3};{cy - R}" dur="2.8s" repeatCount="indefinite"/></rect>')
    b, s = R + 9, 12
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x0, y0 = cx + dx * b, cy + dy * b
        out.append(f'<path d="M{x0} {y0 - dy * s}V{y0}H{x0 - dx * s}" fill="none" stroke="{a1}" stroke-width="2.2" stroke-linecap="round"/>')
    return "".join(out)


def atom(cx, cy, a1, a2):
    """Three tilted 3D orbits with electrons and a pulsing core."""
    out = [f'<circle cx="{cx}" cy="{cy}" r="13" fill="url(#core)" filter="url(#glow)">'
           f'<animate attributeName="r" values="11;15;11" dur="2.4s" repeatCount="indefinite"/></circle>']
    for k, ang in enumerate((0, 60, 120)):
        pid = f"orb{k}"
        out.append(f'<g transform="rotate({ang} {cx} {cy})">'
                   f'<path id="{pid}" d="M{cx - 50} {cy}a50 17 0 1 0 100 0a50 17 0 1 0 -100 0" fill="none" stroke="url(#g)" stroke-width="1.4" opacity=".7"/>'
                   f'<circle r="4.2" fill="{a1 if k % 2 else a2}" filter="url(#glow)">'
                   f'<animateMotion dur="{2.6 + k * 0.7:.1f}s" repeatCount="indefinite" begin="-{k}s"><mpath href="#{pid}"/></animateMotion>'
                   f'<animate attributeName="r" values="4.5;2.5;4.5" dur="{2.6 + k * 0.7:.1f}s" begin="-{k}s" repeatCount="indefinite"/></circle></g>')
    return "".join(out)


def stack(cx, cy, a1, a2):
    """Isometric server blocks that float apart and back together, with blinking status LEDs."""
    out, w, h, d = [], 46, 26, 13
    for i, (top, side1, side2) in enumerate(((a1, "#b45309", "#78350f"), (a2, "#0e7490", "#164e63"), (a1, "#b45309", "#78350f"))):
        y = cy + 30 - i * 26
        float_vals = f"0 0;0 {-4 - i * 3};0 0"
        out.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="{float_vals}" dur="3.2s" '
            f'begin="-{i * 0.5}s" repeatCount="indefinite"/>'
            f'<path d="M{cx} {y - h / 2}L{cx + w} {y}L{cx} {y + h / 2}L{cx - w} {y}Z" fill="{top}" opacity=".95"/>'
            f'<path d="M{cx - w} {y}L{cx} {y + h / 2}L{cx} {y + h / 2 + d}L{cx - w} {y + d}Z" fill="{side1}"/>'
            f'<path d="M{cx + w} {y}L{cx} {y + h / 2}L{cx} {y + h / 2 + d}L{cx + w} {y + d}Z" fill="{side2}"/>'
            f'<circle cx="{cx + 14}" cy="{y + h / 2 + 3}" r="1.8" fill="#a7f3d0"><animate attributeName="opacity" values="1;.2;1" dur="{1 + i * .4:.1f}s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{cx + 22}" cy="{y + h / 2 - 1}" r="1.8" fill="#fde68a"><animate attributeName="opacity" values=".2;1;.2" dur="{1.3 + i * .3:.1f}s" repeatCount="indefinite"/></circle>'
            f'</g>')
    return "".join(out)


GLYPHS = {"helix": helix, "globe": globe, "atom": atom, "stack": stack}


# ---------------------------------------------------------------- card
def card(c):
    a1, a2 = c["a1"], c["a2"]
    x0, y0, cw, ch = 12, 12, W - 24, H - 34
    gx, gy = 392, 84
    p = []
    p.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(c['title'])}">
<title>{esc(c['title'])}: {esc(c['subtitle'])}</title>
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
  <linearGradient id="border" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
    <stop offset="0" stop-color="{a1}"/><stop offset=".35" stop-color="{a2}" stop-opacity=".15"/>
    <stop offset=".65" stop-color="{a2}" stop-opacity=".15"/><stop offset="1" stop-color="{a1}"/>
    <animateTransform attributeName="gradientTransform" type="rotate" values="0 {W / 2} {H / 2};360 {W / 2} {H / 2}" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1d2e"/><stop offset="1" stop-color="#0d0f1a"/></linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="floorfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  <mask id="floormask"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#floorfade)"/></mask>
  <radialGradient id="sphere" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="{a1}" stop-opacity=".35"/><stop offset="1" stop-color="{a2}" stop-opacity=".03"/></radialGradient>
  <radialGradient id="core" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></radialGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{a1}" stop-opacity=".35"/><stop offset="1" stop-color="{a1}" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
  <clipPath id="clip"><rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="18"/></clipPath>
</defs>
<style>
  .card {{ animation: float 6s ease-in-out infinite; }}
  .shadow {{ animation: shadow 6s ease-in-out infinite; transform-origin: {W / 2}px {H - 10}px; }}
  .tile {{ opacity: 0; animation: rise .8s cubic-bezier(.2,.8,.2,1) forwards; }}
  .t1 {{ animation-delay: .25s; }} .t2 {{ animation-delay: .45s; }} .t3 {{ animation-delay: .65s; }}
  .tag {{ opacity: 0; animation: rise .6s ease-out forwards; }}
  .num {{ font: 800 21px {FONT}; fill: url(#g); }}
  .lbl {{ font: 500 11px {FONT}; fill: #9aa5ce; }}
  .h  {{ font: 800 25px {FONT}; fill: #ffffff; }}
  .s  {{ font: 500 13px {FONT}; fill: #a9b1d6; }}
  .chip {{ font: 600 10.5px {FONT}; fill: {a1}; letter-spacing: .4px; }}
  .tg {{ font: 600 10.5px {FONT}; fill: #c0caf5; }}
  .cta {{ font: 700 11.5px {FONT}; fill: {a1}; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
  @keyframes shadow {{ 0%,100% {{ transform: scaleX(1); opacity: .55; }} 50% {{ transform: scaleX(.86); opacity: .3; }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
</style>
<ellipse class="shadow" cx="{W / 2}" cy="{H - 10}" rx="{cw / 2 - 30}" ry="7" fill="{a1}" opacity=".5" filter="url(#soft)"/>
<g class="card">
  <rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="18" fill="url(#bg)"/>
  <g clip-path="url(#clip)">''')

    # perspective grid floor scrolling toward the viewer
    vx, horizon, bottom = W / 2, 196, y0 + ch
    floor = [f'<g mask="url(#floormask)" opacity=".22" stroke="{a2}" stroke-width="1">']
    for k in range(-9, 10):
        floor.append(f'<line x1="{vx + k * 14}" y1="{horizon}" x2="{vx + k * 95}" y2="{bottom}"/>')
    for k in range(6):
        floor.append(f'<line x1="{x0}" x2="{x0 + cw}" y1="{horizon}" y2="{horizon}">'
                     f'<animate attributeName="y1" values="{horizon};{bottom}" keyTimes="0;1" keySplines=".6 0 1 1" calcMode="spline" dur="3s" begin="-{k * 0.5}s" repeatCount="indefinite"/>'
                     f'<animate attributeName="y2" values="{horizon};{bottom}" keyTimes="0;1" keySplines=".6 0 1 1" calcMode="spline" dur="3s" begin="-{k * 0.5}s" repeatCount="indefinite"/></line>')
    floor.append("</g>")
    p.append("".join(floor))

    # halo + 3D glyph
    p.append(f'<circle cx="{gx}" cy="{gy}" r="70" fill="url(#halo)"/>')
    p.append(GLYPHS[c["glyph"]](gx, gy, a1, a2))

    # light sweep
    p.append(f'<rect y="{y0}" width="120" height="{ch}" fill="url(#shine)" transform="skewX(-20)">'
             f'<animate attributeName="x" values="-200;{W + 200}" dur="5.5s" repeatCount="indefinite"/></rect>')
    p.append("</g>")

    # text
    chip_w = len(c["chip"]) * 6.1 + 20
    p.append(f'<rect x="34" y="34" width="{chip_w:.0f}" height="20" rx="10" fill="{a1}" fill-opacity=".12" stroke="{a1}" stroke-opacity=".45"/>')
    p.append(f'<text class="chip" x="{34 + chip_w / 2:.0f}" y="48" text-anchor="middle">{esc(c["chip"])}</text>')
    p.append(f'<text class="h" x="34" y="88">{esc(c["title"])}</text>')
    p.append(f'<text class="s" x="34" y="110">{esc(c["subtitle"])}</text>')

    # metric tiles
    tw, th, ty = 128, 64, 130
    for i, (num, lbl) in enumerate(c["tiles"]):
        tx = 34 + i * (tw + 12)
        p.append(f'<g class="tile t{i + 1}"><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="#ffffff" fill-opacity=".04" stroke="url(#g)" stroke-opacity=".5"/>'
                 f'<text class="num" x="{tx + 14}" y="{ty + 31}" filter="url(#glow)">{esc(num)}</text>'
                 f'<text class="lbl" x="{tx + 14}" y="{ty + 50}">{esc(lbl)}</text></g>')

    # tags
    tx, tyy = 34, 214
    for i, t in enumerate(c["tags"]):
        w = len(t) * 6.4 + 18
        p.append(f'<g class="tag" style="animation-delay:{0.8 + i * 0.1:.1f}s"><rect x="{tx:.0f}" y="{tyy}" width="{w:.0f}" height="22" rx="7" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".12"/>'
                 f'<text class="tg" x="{tx + w / 2:.0f}" y="{tyy + 15}" text-anchor="middle">{esc(t)}</text></g>')
        tx += w + 8
    if c["cta"]:
        p.append(f'<text class="cta" x="{x0 + cw - 22}" y="{y0 + ch - 16}" text-anchor="end">{esc(c["cta"])}'
                 f'<animate attributeName="opacity" values="1;.55;1" dur="2s" repeatCount="indefinite"/></text>')

    # animated neon border (glow + crisp)
    p.append(f'<rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="18" fill="none" stroke="url(#border)" stroke-width="4" opacity=".55" filter="url(#soft)"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="18" fill="none" stroke="url(#border)" stroke-width="1.6"/>')
    p.append("</g></svg>")
    return "\n".join(p)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for c in CARDS:
        with open(os.path.join(OUT, c["file"]), "w", encoding="utf-8") as f:
            f.write(card(c))
        print("wrote", c["file"])
