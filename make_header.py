"""
Builds assets/header.svg: your GIF as an animated background with
glowing text, scanlines and a flicker on top.

Usage:
    1. Put your GIF at assets/bg.gif (keep it under ~5 MB)
    2. python make_header.py
    3. Commit assets/header.svg
"""
import base64
import pathlib

# ---- customize ----------------------------------------------------------
NAME = "godlyy"
TAGLINE = "lead developer &amp; manager @ lolabot.xyz"
SUBLINE = "bots  /  games  /  tools  /  late-night commits"
ACCENT = "#ff4fa3"      # main glow color
ACCENT_2 = "#8b5cff"    # secondary glow color
WIDTH, HEIGHT = 1200, 420
GIF_PATH = pathlib.Path("assets/bg.gif")
OUT_PATH = pathlib.Path("assets/header.svg")
# -------------------------------------------------------------------------

gif_b64 = base64.b64encode(GIF_PATH.read_bytes()).decode()

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <defs>
    <clipPath id="round"><rect width="{WIDTH}" height="{HEIGHT}" rx="22"/></clipPath>
    <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#05010d" stop-opacity="0.15"/>
      <stop offset="0.55" stop-color="#05010d" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#05010d" stop-opacity="0.92"/>
    </linearGradient>
    <linearGradient id="nameFill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.5" stop-color="{ACCENT}"/>
      <stop offset="1" stop-color="{ACCENT_2}"/>
    </linearGradient>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="2" fill="#000" fill-opacity="0.22"/>
    </pattern>
    <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .name {{ font: 900 108px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; letter-spacing: 6px;
             animation: flicker 6s infinite, rise 1.1s ease-out both; }}
    .tag  {{ font: 600 26px 'Fira Code', Consolas, Menlo, monospace; fill: #fff;
             animation: rise 1.1s .35s ease-out both; }}
    .sub  {{ font: 500 18px 'Fira Code', Consolas, Menlo, monospace; fill: {ACCENT}; opacity: .85;
             animation: rise 1.1s .6s ease-out both; }}
    .bar  {{ animation: sweep 4s linear infinite; }}
    .cursor {{ animation: blink 1s steps(1) infinite; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes flicker {{ 0%,92%,100% {{ opacity: 1; }} 93% {{ opacity: .4; }} 94% {{ opacity: 1; }} 96% {{ opacity: .6; }} 97% {{ opacity: 1; }} }}
    @keyframes sweep {{ from {{ transform: translateY(-60px); }} to {{ transform: translateY({HEIGHT + 60}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>

  <g clip-path="url(#round)">
    <image href="data:image/gif;base64,{gif_b64}" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#shade)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#scan)"/>
    <rect class="bar" width="{WIDTH}" height="40" fill="{ACCENT}" fill-opacity="0.07"/>

    <text class="name" x="60" y="{HEIGHT - 150}" fill="url(#nameFill)" filter="url(#glow)">{NAME}</text>
    <text class="tag" x="64" y="{HEIGHT - 100}">&gt; {TAGLINE}<tspan class="cursor" fill="{ACCENT}"> _</tspan></text>
    <text class="sub" x="64" y="{HEIGHT - 60}">{SUBLINE}</text>
  </g>
  <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="none" stroke="{ACCENT}" stroke-opacity="0.55" stroke-width="2"/>
</svg>
"""

OUT_PATH.write_text(svg, encoding="utf-8")
print(f"wrote {OUT_PATH} ({OUT_PATH.stat().st_size / 1024:.0f} KB)")
