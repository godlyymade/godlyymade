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
KANA = "ゴッドリー"   # katakana for godlyy, shown vertically on the right
TAGLINE = "lead developer &amp; manager @ lolabot.xyz"
SUBLINE = "bots  /  games  /  tools  /  3am commits"
ACCENT = "#ff1f3d"     # thin red accent
GRAYSCALE = True       # turns your GIF black & white for the dark look
WIDTH, HEIGHT = 1200, 420
GIF_PATH = pathlib.Path("assets/bg.gif")
OUT_PATH = pathlib.Path("assets/header.svg")
# -------------------------------------------------------------------------

gif_b64 = base64.b64encode(GIF_PATH.read_bytes()).decode()
gray = 'filter="url(#bw)"' if GRAYSCALE else ""
# stack the katakana vertically (long-vowel mark becomes a vertical bar)
kana_tspans = "".join(
    f'<tspan x="{WIDTH - 72}" dy="{0 if i == 0 else 46}">{"︱" if ch == "ー" else ch}</tspan>'
    for i, ch in enumerate(KANA)
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <defs>
    <clipPath id="round"><rect width="{WIDTH}" height="{HEIGHT}" rx="18"/></clipPath>
    <filter id="bw"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.15" intercept="-0.08"/><feFuncG type="linear" slope="1.15" intercept="-0.08"/><feFuncB type="linear" slope="1.15" intercept="-0.08"/></feComponentTransfer></filter>
    <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#000" stop-opacity="0.35"/>
      <stop offset="0.5" stop-color="#000" stop-opacity="0.6"/>
      <stop offset="1" stop-color="#000" stop-opacity="0.97"/>
    </linearGradient>
    <linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#000" stop-opacity="0.85"/>
      <stop offset="0.45" stop-color="#000" stop-opacity="0"/>
    </linearGradient>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="2" fill="#000" fill-opacity="0.35"/>
    </pattern>
    <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .name {{ font: 900 112px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; letter-spacing: 8px; fill: #fff;
             animation: flicker 7s infinite, rise 1.1s ease-out both; }}
    .ghost {{ font: 900 112px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; letter-spacing: 8px; fill: {ACCENT}; opacity: 0;
              animation: glitch 7s infinite; }}
    .tag  {{ font: 600 25px 'Fira Code', Consolas, Menlo, monospace; fill: #f2f2f2; animation: rise 1.1s .35s ease-out both; }}
    .sub  {{ font: 500 17px 'Fira Code', Consolas, Menlo, monospace; fill: #8a8a8a; animation: rise 1.1s .6s ease-out both; }}
    .kana {{ font: 800 40px 'Hiragino Sans', 'Yu Gothic', 'Noto Sans JP', 'Meiryo', sans-serif; fill: #fff; opacity: .9; }}
    .tiny {{ font: 600 12px 'Fira Code', Consolas, monospace; fill: #6b6b6b; letter-spacing: 3px; }}
    .bar  {{ animation: sweep 5s linear infinite; }}
    .cursor {{ animation: blink 1s steps(1) infinite; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes flicker {{ 0%,92%,100% {{ opacity: 1; }} 93% {{ opacity: .3; }} 94% {{ opacity: 1; }} 96% {{ opacity: .55; }} 97% {{ opacity: 1; }} }}
    @keyframes glitch {{ 0%,92%,98%,100% {{ opacity: 0; transform: none; }} 93% {{ opacity: .8; transform: translate(-6px,2px); }} 95% {{ opacity: .6; transform: translate(5px,-2px); }} 97% {{ opacity: .4; transform: translate(-3px,0); }} }}
    @keyframes sweep {{ from {{ transform: translateY(-60px); }} to {{ transform: translateY({HEIGHT + 60}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>

  <g clip-path="url(#round)">
    <rect width="{WIDTH}" height="{HEIGHT}" fill="#000"/>
    <image href="data:image/gif;base64,{gif_b64}" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice" {gray}/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#shade)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#side)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#scan)"/>
    <rect class="bar" width="{WIDTH}" height="50" fill="#fff" fill-opacity="0.04"/>

    <text class="tiny" x="62" y="52">// 神 · PROFILE.EXE · ONLINE</text>
    <rect x="62" y="64" width="46" height="3" fill="{ACCENT}"/>

    <text class="ghost" x="60" y="{HEIGHT - 150}">{NAME}</text>
    <text class="name" x="60" y="{HEIGHT - 150}" filter="url(#glow)">{NAME}</text>
    <text class="tag" x="64" y="{HEIGHT - 100}">&gt; {TAGLINE}<tspan class="cursor" fill="{ACCENT}"> _</tspan></text>
    <text class="sub" x="64" y="{HEIGHT - 60}">{SUBLINE}</text>

    <text class="kana" x="{WIDTH - 72}" y="78" text-anchor="middle">{kana_tspans}</text>
    <rect x="{WIDTH - 54}" y="{HEIGHT - 120}" width="3" height="70" fill="{ACCENT}"/>
  </g>
  <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="2"/>
</svg>
"""

OUT_PATH.write_text(svg, encoding="utf-8")
print(f"wrote {OUT_PATH} ({OUT_PATH.stat().st_size / 1024:.0f} KB)")
