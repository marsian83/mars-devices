import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "art", "generic")

DEFS = """<defs>
<linearGradient id="body" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1ECE3"/><stop offset="1" stop-color="#CFC6B6"/></linearGradient>
<linearGradient id="side" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D3CABB"/><stop offset="1" stop-color="#B3A998"/></linearGradient>
<linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46413D"/><stop offset="1" stop-color="#26231F"/></linearGradient>
<linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A3632"/><stop offset="1" stop-color="#151311"/></linearGradient>
<radialGradient id="shadow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#000" stop-opacity="0.32"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>"""

RUST = "#C2562A"


def shadow(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#shadow)"/>'


def bud(x, y, flip):
    s = -1 if flip else 1
    return f"""<g transform="translate({x} {y}) scale({s} 1)">
<path d="M-6 -30 C14 -34 30 -18 28 2 C26 22 8 32 -8 28 C-22 24 -28 8 -24 -8 C-21 -20 -16 -28 -6 -30 Z" fill="url(#body)"/>
<path d="M-24 -6 C-34 -8 -40 0 -38 8 C-36 16 -28 18 -22 14 Z" fill="url(#dark)"/>
<ellipse cx="8" cy="-4" rx="9" ry="7" fill="#FFFFFF" opacity="0.35"/>
</g>"""


SHAPES = {
    "earbuds": shadow(128, 222, 104, 13) + """
<rect x="62" y="44" width="132" height="104" rx="46" fill="url(#side)"/>
<rect x="62" y="38" width="132" height="98" rx="44" fill="url(#body)"/>
<path d="M66 84 H190" stroke="#B9AF9E" stroke-width="2.5"/>
<circle cx="128" cy="112" r="3.5" fill="#RUST"/>""" + bud(74, 190, False) + bud(182, 190, True),
    "headphones": shadow(128, 216, 86, 12) + """
<path d="M58 142 C58 70 88 38 128 38 C168 38 198 70 198 142" fill="none" stroke="url(#side)" stroke-width="16" stroke-linecap="round"/>
<path d="M66 96 C78 62 100 50 128 50 C156 50 178 62 190 96" fill="none" stroke="url(#dark)" stroke-width="7" stroke-linecap="round"/>
<rect x="38" y="122" width="52" height="84" rx="24" fill="url(#body)"/>
<rect x="74" y="130" width="20" height="68" rx="10" fill="url(#dark)"/>
<rect x="166" y="122" width="52" height="84" rx="24" fill="url(#body)"/>
<rect x="162" y="130" width="20" height="68" rx="10" fill="url(#dark)"/>
<circle cx="56" cy="186" r="3" fill="#RUST"/>""",
    "neckband": shadow(128, 214, 90, 12) + """
<path d="M54 92 C54 168 202 168 202 92" fill="none" stroke="url(#side)" stroke-width="22" stroke-linecap="round"/>
<path d="M54 92 C54 160 202 160 202 92" fill="none" stroke="url(#body)" stroke-width="16" stroke-linecap="round"/>
<path d="M54 84 C46 120 70 150 84 176" fill="none" stroke="url(#dark)" stroke-width="3"/>
<path d="M202 84 C210 120 186 150 172 176" fill="none" stroke="url(#dark)" stroke-width="3"/>
<circle cx="86" cy="186" r="13" fill="url(#body)"/><circle cx="80" cy="192" r="7" fill="url(#dark)"/>
<circle cx="170" cy="186" r="13" fill="url(#body)"/><circle cx="176" cy="192" r="7" fill="url(#dark)"/>
<circle cx="128" cy="150" r="3" fill="#RUST"/>""",
    "open-ear": shadow(128, 212, 88, 12) + """
<g transform="translate(76 0)">
<path d="M-6 70 C-34 72 -38 120 -20 150" fill="none" stroke="url(#side)" stroke-width="10" stroke-linecap="round"/>
<rect x="-18" y="120" width="40" height="72" rx="20" fill="url(#body)"/>
<circle cx="-2" cy="84" r="20" fill="url(#body)"/><circle cx="2" cy="88" r="9" fill="url(#dark)"/>
</g>
<g transform="translate(180 0) scale(-1 1)">
<path d="M-6 70 C-34 72 -38 120 -20 150" fill="none" stroke="url(#side)" stroke-width="10" stroke-linecap="round"/>
<rect x="-18" y="120" width="40" height="72" rx="20" fill="url(#body)"/>
<circle cx="-2" cy="84" r="20" fill="url(#body)"/><circle cx="2" cy="88" r="9" fill="url(#dark)"/>
</g>""",
    "speaker": shadow(128, 206, 98, 13) + """
<rect x="34" y="72" width="188" height="128" rx="40" fill="url(#side)"/>
<rect x="34" y="64" width="188" height="122" rx="38" fill="url(#body)"/>
<rect x="52" y="80" width="152" height="90" rx="26" fill="url(#dark)"/>
""" + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#5A544E"/>' for y in range(94, 160, 11) for x in range(68, 192, 11)) + """
<path d="M88 64 C88 40 168 40 168 64" fill="none" stroke="url(#side)" stroke-width="8" stroke-linecap="round"/>
<circle cx="128" cy="178" r="3" fill="#RUST"/>""",
    "watch": shadow(128, 220, 60, 10) + """
<rect x="96" y="24" width="64" height="208" rx="22" fill="url(#side)"/>
<circle cx="128" cy="128" r="62" fill="url(#body)"/>
<circle cx="128" cy="128" r="50" fill="url(#screen)"/>
<rect x="186" y="116" width="10" height="24" rx="4" fill="url(#side)"/>
<path d="M128 96 V128 L150 140" fill="none" stroke="#E8E2D6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="128" cy="128" r="4" fill="#RUST"/>""",
    "band": shadow(128, 220, 50, 9) + """
<rect x="104" y="24" width="48" height="208" rx="20" fill="url(#side)"/>
<rect x="94" y="72" width="68" height="112" rx="34" fill="url(#body)"/>
<rect x="104" y="84" width="48" height="88" rx="24" fill="url(#screen)"/>
<rect x="118" y="112" width="20" height="5" rx="2.5" fill="#E8E2D6"/>
<rect x="118" y="124" width="14" height="5" rx="2.5" fill="#RUST"/>""",
    "tracker": shadow(128, 206, 72, 12) + """
<rect x="60" y="64" width="136" height="136" rx="44" fill="url(#side)"/>
<rect x="60" y="56" width="136" height="136" rx="44" fill="url(#body)"/>
<circle cx="168" cy="86" r="13" fill="url(#dark)"/>
<circle cx="128" cy="132" r="22" fill="none" stroke="#B9AF9E" stroke-width="4"/>
<circle cx="128" cy="132" r="5" fill="#RUST"/>""",
    "controller": shadow(128, 206, 100, 13) + """
<path d="M70 76 H186 C214 76 230 104 234 140 C238 176 222 196 204 192 C188 188 178 166 162 160 H94 C78 166 68 188 52 192 C34 196 18 176 22 140 C26 104 42 76 70 76 Z" fill="url(#body)"/>
<path d="M62 112 h10 v-10 h10 v10 h10 v10 h-10 v10 h-10 v-10 h-10 z" fill="url(#dark)"/>
<circle cx="180" cy="104" r="7" fill="url(#dark)"/><circle cx="196" cy="120" r="7" fill="url(#dark)"/>
<circle cx="164" cy="120" r="7" fill="url(#dark)"/><circle cx="180" cy="136" r="7" fill="#RUST"/>
<circle cx="102" cy="146" r="13" fill="url(#dark)"/><circle cx="154" cy="146" r="13" fill="url(#dark)"/>""",
    "keyboard": shadow(128, 192, 112, 12) + """
<path d="M20 160 L36 92 H220 L236 160 Z" fill="url(#side)"/>
<path d="M22 152 L38 86 H218 L234 152 Z" fill="url(#body)"/>
""" + "".join(
        f'<path d="M{44 + c * 15.5 + (2 - r) * 4.6 - r * 0.0} {96 + r * 15} h12 l-1.2 11 h-12 z" fill="url(#dark)" opacity="0.85"/>'
        for r in range(3) for c in range(11)) + """
<path d="M70 144 h116 l-1.2 4 h-116 z" fill="url(#dark)" opacity="0.85"/>""",
    "mouse": shadow(128, 216, 56, 11) + """
<path d="M128 34 C170 34 186 74 186 128 C186 182 162 210 128 210 C94 210 70 182 70 128 C70 74 86 34 128 34 Z" fill="url(#body)"/>
<path d="M128 36 V104" stroke="#B9AF9E" stroke-width="2.5"/>
<rect x="122" y="60" width="12" height="26" rx="6" fill="url(#dark)"/>
<circle cx="128" cy="180" r="3" fill="#RUST"/>""",
    "other": shadow(128, 206, 72, 12) + """
<rect x="70" y="52" width="116" height="148" rx="34" fill="url(#side)"/>
<rect x="70" y="46" width="116" height="146" rx="34" fill="url(#body)"/>
<circle cx="128" cy="112" r="28" fill="url(#dark)"/>
<circle cx="128" cy="112" r="7" fill="#RUST"/>""",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, body in SHAPES.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">'
               f'{DEFS}{body.replace("#RUST", RUST)}</svg>\n')
        with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
            f.write(svg)


main()
