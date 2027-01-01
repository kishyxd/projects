#!/usr/bin/env python3
"""Generate KXVN README SVGs. SMIL only — GitHub strips scripts and is safest with SMIL."""

from pathlib import Path

OUT = Path(__file__).resolve().parent

THEMES = {
    "dark": {
        "bg": "#09080d",
        "bg2": "#110e18",
        "panel": "#14111c",
        "line": "#2c243c",
        "hair": "#3b3150",
        "text": "#f3eefc",
        "muted": "#9b90b0",
        "dim": "#6d6380",
        "accent": "#a78bfa",
        "accent2": "#7c3aed",
        "glow": "#8b5cf6",
        "node": "#1a1526",
        "scan": "#ffffff",
        "scan_op": "0.035",
        "shine": "#ddd6fe",
    },
    "light": {
        "bg": "#f6f2fb",
        "bg2": "#efe8f8",
        "panel": "#ffffff",
        "line": "#ddd3ee",
        "hair": "#cbbde0",
        "text": "#17121f",
        "muted": "#5c536c",
        "dim": "#7a708c",
        "accent": "#6d28d9",
        "accent2": "#5b21b6",
        "glow": "#7c3aed",
        "node": "#f3eefc",
        "scan": "#3b215f",
        "scan_op": "0.04",
        "shine": "#7c3aed",
    },
}

FONT = "ui-sans-serif, system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def svg_open(w, h, theme):
    t = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
'''


def defs_common(theme, prefix):
    t = THEMES[theme]
    return f'''  <defs>
    <linearGradient id="{prefix}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg"]}"/>
      <stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <linearGradient id="{prefix}-shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["shine"]}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t["shine"]}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{t["shine"]}" stop-opacity="0"/>
      <animate attributeName="x1" values="-1;1.2" dur="5.5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0;2.2" dur="5.5s" repeatCount="indefinite"/>
    </linearGradient>
    <pattern id="{prefix}-scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="{t["scan"]}" opacity="{t["scan_op"]}"/>
    </pattern>
    <filter id="{prefix}-glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.2" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="{prefix}-soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
'''


def frame(w, h, theme):
    t = THEMES[theme]
    return f'''  <rect width="{w}" height="{h}" fill="url(#{{}}-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{t["line"]}"/>
  <rect width="{w}" height="{h}" fill="url(#{{}}-scan)">
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 4" dur="1.8s" repeatCount="indefinite"/>
  </rect>
'''.replace("{}", "{p}")  # placeholder unused; rewritten below


def write(name, body):
    path = OUT / name
    path.write_text(body, encoding="utf-8")
    print(f"wrote {path.name} ({path.stat().st_size} bytes)")


def banner(theme):
    t = THEMES[theme]
    p = f"bn-{theme}"
    w, h = 1200, 340
    phrases = [
        "self-hosted media, comics, and tools",
        "agents on the VPS and the G6",
        "subscriptions plus local models",
        "one network under kxvn.io",
    ]
    phrase_xml = []
    n = len(phrases)
    slot = 1 / n
    for i, phrase in enumerate(phrases):
        start = i * slot
        fade_in = start + 0.03
        hold = start + slot - 0.05
        end = min(start + slot, 0.999)
        # First phrase stays visible at rest so the poster frame is never blank.
        base = "1" if i == 0 else "0"
        if i == 0:
            phrase_xml.append(
                f'''    <text x="72" y="268" fill="{t["accent"]}" font-family="{MONO}" font-size="18" letter-spacing="0.4" opacity="1">{phrase}
      <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;{hold:.3f};{end:.3f};0.97;1" dur="{n * 3.2:.1f}s" repeatCount="indefinite"/>
    </text>'''
            )
        else:
            phrase_xml.append(
                f'''    <text x="72" y="268" fill="{t["accent"]}" font-family="{MONO}" font-size="18" letter-spacing="0.4" opacity="{base}">{phrase}
      <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{start:.3f};{fade_in:.3f};{hold:.3f};{end:.3f}" dur="{n * 3.2:.1f}s" repeatCount="indefinite"/>
    </text>'''
            )
    caret = f'''    <rect x="468" y="252" width="8" height="18" fill="{t["accent"]}">
      <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/>
    </rect>'''

    return f'''{svg_open(w, h, theme)}  <title>KXVN — Kishy projects</title>
{defs_common(theme, p)}
  <rect width="{w}" height="{h}" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{t["line"]}"/>
  <rect width="{w}" height="{h}" fill="url(#{p}-scan)">
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 4" dur="1.8s" repeatCount="indefinite"/>
  </rect>
  <rect x="0" y="0" width="6" height="{h}" fill="{t["accent2"]}"/>
  <text x="72" y="58" fill="{t["muted"]}" font-family="{MONO}" font-size="13" letter-spacing="3.2">KISHY  ·  PROJECTS  ·  KXVN.IO</text>
  <text x="72" y="168" fill="{t["text"]}" font-family="{FONT}" font-size="92" font-weight="700" letter-spacing="10">KXVN</text>
  <text x="72" y="168" fill="url(#{p}-shine)" font-family="{FONT}" font-size="92" font-weight="700" letter-spacing="10">KXVN</text>
  <rect x="72" y="188" width="168" height="2" fill="{t["accent"]}">
    <animate attributeName="width" values="48;168;168;48" keyTimes="0;0.35;0.8;1" dur="6s" repeatCount="indefinite"/>
  </rect>
  <text x="72" y="222" fill="{t["muted"]}" font-family="{FONT}" font-size="20">Kishy's eXtended Virtual Network</text>
{chr(10).join(phrase_xml)}
{caret}
  <g transform="translate(980 78)">
    <circle cx="70" cy="70" r="54" fill="none" stroke="{t["hair"]}" stroke-width="1"/>
    <circle cx="70" cy="70" r="54" fill="none" stroke="{t["accent"]}" stroke-width="1.4" stroke-dasharray="18 220" filter="url(#{p}-glow)">
      <animateTransform attributeName="transform" type="rotate" from="0 70 70" to="360 70 70" dur="9s" repeatCount="indefinite"/>
    </circle>
    <circle cx="70" cy="70" r="6" fill="{t["accent"]}">
      <animate attributeName="r" values="5;7;5" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="70" y="148" text-anchor="middle" fill="{t["dim"]}" font-family="{MONO}" font-size="11" letter-spacing="2">ALWAYS ON</text>
  </g>
</svg>
'''


def rule(theme):
    t = THEMES[theme]
    p = f"rl-{theme}"
    w, h = 1200, 28
    return f'''{svg_open(w, h, theme)}  <title>KXVN divider</title>
  <defs>
    <linearGradient id="{p}-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t["accent"]}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>
      <animate attributeName="x1" values="-0.4;0.2;-0.4" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0.8;1.4;0.8" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="{t["bg"]}"/>
  <rect x="0" y="13" width="{w}" height="1" fill="{t["line"]}"/>
  <rect x="0" y="13" width="{w}" height="1.5" fill="url(#{p}-line)"/>
</svg>
'''


def agents(theme):
    t = THEMES[theme]
    p = f"ag-{theme}"
    w, h = 1200, 210
    cards = [
        ("CAESAR", "coordinator", "routes the work"),
        ("ATLAS", "main PC", "desk machine"),
        ("HERMET", "VPS · 24/7", "always reachable"),
        ("ZEPHYR", "MacBook", "on the move"),
        ("RONIN", "G6 · 24/7", "more power at home"),
        ("MIDAS", "trading only", "stays in its lane"),
    ]
    parts = []
    gap = 16
    card_w = (w - 48 - gap * 5) / 6
    for i, (name, role, note) in enumerate(cards):
        x = 24 + i * (card_w + gap)
        delay = 0.18 * i
        parts.append(f'''  <g>
    <rect x="{x:.1f}" y="58" width="{card_w:.1f}" height="124" rx="8" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <rect x="{x:.1f}" y="58" width="3" height="124" fill="{t["accent"]}">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.8s" begin="{delay:.2f}s" repeatCount="indefinite"/>
    </rect>
    <text x="{x + 16:.1f}" y="92" fill="{t["text"]}" font-family="{FONT}" font-size="16" font-weight="700" letter-spacing="1.2">{name}</text>
    <text x="{x + 16:.1f}" y="118" fill="{t["accent"]}" font-family="{MONO}" font-size="11">{role}</text>
    <text x="{x + 16:.1f}" y="148" fill="{t["muted"]}" font-family="{FONT}" font-size="12">{note}</text>
  </g>''')
    return f'''{svg_open(w, h, theme)}  <title>KXVN agent team</title>
{defs_common(theme, p)}
  <rect width="{w}" height="{h}" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{t["line"]}"/>
  <text x="24" y="34" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2.4">AGENT STACK  ·  SELF-HOSTED</text>
{chr(10).join(parts)}
</svg>
'''


def node(x, y, w, h, label, sub, t, glow_id, delay="0s"):
    return f'''  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{t["node"]}" stroke="{t["hair"]}"/>
    <circle cx="{x + 14}" cy="{y + h/2}" r="3.4" fill="{t["accent"]}" filter="url(#{glow_id})">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.2s" begin="{delay}" repeatCount="indefinite"/>
    </circle>
    <text x="{x + 26}" y="{y + 18}" fill="{t["text"]}" font-family="{FONT}" font-size="12" font-weight="600">{label}</text>
    <text x="{x + 26}" y="{y + 33}" fill="{t["dim"]}" font-family="{MONO}" font-size="10">{sub}</text>
  </g>'''


def program_map(theme):
    t = THEMES[theme]
    p = f"mp-{theme}"
    w, h = 1200, 700
    # column geometry
    cols = [
        (36, "VPS", "HERMET · 24/7", [
            ("kxvn.io", "front door"),
            ("VAULT / FTV", "movies and TV"),
            ("Streams", "quick watch"),
            ("docs · status", "guides and health"),
            ("shop · MCU", "prints and dossier"),
            ("MIDAS", "trading only"),
        ]),
        (324, "G6", "RONIN · 24/7", [
            ("SHELF / Kavita", "comics and manga"),
            ("Mylar3", "issue watch"),
            ("Immich", "photo library"),
            ("signup bridge", "comics accounts"),
        ]),
        (612, "MAIN PC", "ATLAS", [
            ("upload station", "in and out of the box"),
            ("Home Assistant", "lights and plugs"),
            ("desktop sessions", "local work"),
        ]),
        (900, "MACBOOK", "ZEPHYR", [
            ("away sessions", "same agent team"),
            ("review and notes", "on the move"),
        ]),
    ]

    lines = []
    nodes = []
    # Caesar
    cx, cy = 600, 78
    nodes.append(f'''  <g>
    <rect x="492" y="52" width="216" height="52" rx="8" fill="{t["panel"]}" stroke="{t["accent"]}" filter="url(#{p}-glow)"/>
    <text x="600" y="74" text-anchor="middle" fill="{t["text"]}" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="1.6">CAESAR</text>
    <text x="600" y="92" text-anchor="middle" fill="{t["accent"]}" font-family="{MONO}" font-size="11">coordinator · routes work</text>
  </g>''')

    for i, (x, device, agent, items) in enumerate(cols):
        col_cx = x + 132
        # connector from Caesar
        path = f"M{cx} 104 C {cx} 150, {col_cx} 140, {col_cx} 176"
        lines.append(f'''  <path d="{path}" fill="none" stroke="{t["accent"]}" stroke-width="1.4" stroke-dasharray="5 7" opacity="0.85">
    <animate attributeName="stroke-dashoffset" values="0;-24" dur="1.4s" repeatCount="indefinite"/>
  </path>
  <circle r="3.2" fill="{t["accent"]}" filter="url(#{p}-glow)">
    <animateMotion dur="{2.4 + i * 0.25:.2f}s" repeatCount="indefinite" path="{path}"/>
  </circle>''')
        nodes.append(f'''  <g>
    <rect x="{x}" y="176" width="264" height="48" rx="8" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <text x="{x + 16}" y="196" fill="{t["text"]}" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="1.4">{device}</text>
    <text x="{x + 16}" y="214" fill="{t["accent"]}" font-family="{MONO}" font-size="11">{agent}</text>
  </g>''')
        y = 244
        prev_y = 224
        for j, (label, sub) in enumerate(items):
            path2 = f"M{col_cx} {prev_y} L{col_cx} {y}"
            lines.append(f'''  <path d="{path2}" fill="none" stroke="{t["hair"]}" stroke-width="1.2" stroke-dasharray="3 6">
    <animate attributeName="stroke-dashoffset" values="0;-18" dur="1.6s" repeatCount="indefinite"/>
  </path>''')
            nodes.append(node(x, y, 264, 44, label, sub, t, f"{p}-glow", f"{0.15 * (i + j):.2f}s"))
            prev_y = y + 44
            y += 58

    return f'''{svg_open(w, h, theme)}  <title>KXVN program map</title>
{defs_common(theme, p)}
  <rect width="{w}" height="{h}" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{t["line"]}"/>
  <rect width="{w}" height="{h}" fill="url(#{p}-scan)">
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 4" dur="2.2s" repeatCount="indefinite"/>
  </rect>
  <text x="36" y="32" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2.4">PROGRAM MAP  ·  DEVICES AND THE WORK THAT LIVES ON THEM</text>
{chr(10).join(lines)}
{chr(10).join(nodes)}
  <text x="36" y="678" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Caesar routes. Hermet and Ronin stay up. Atlas and Zephyr take the machines people actually sit at. Midas only trades.</text>
</svg>
'''


def media_thread(theme):
    t = THEMES[theme]
    p = f"md-{theme}"
    w, h = 1200, 280
    steps = [
        (40, "request", "chat or Seerr"),
        (230, "index", "Prowlarr"),
        (420, "grab", "SAB / qBit"),
        (610, "import", "Sonarr / Radarr"),
        (800, "library", "FTV / Jellyfin"),
        (990, "watch", "you"),
    ]
    bits = []
    for i, (x, title, sub) in enumerate(steps):
        bits.append(f'''  <g>
    <rect x="{x}" y="108" width="160" height="72" rx="8" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <text x="{x + 16}" y="138" fill="{t["text"]}" font-family="{FONT}" font-size="15" font-weight="700">{title}</text>
    <text x="{x + 16}" y="160" fill="{t["muted"]}" font-family="{MONO}" font-size="11">{sub}</text>
  </g>''')
        if i < len(steps) - 1:
            x1 = x + 160
            x2 = steps[i + 1][0]
            path = f"M{x1} 144 L{x2} 144"
            bits.append(f'''  <path d="{path}" fill="none" stroke="{t["accent"]}" stroke-width="1.5" stroke-dasharray="5 6">
    <animate attributeName="stroke-dashoffset" values="0;-22" dur="1.2s" repeatCount="indefinite"/>
  </path>
  <circle r="3.4" fill="{t["accent"]}" filter="url(#{p}-glow)">
    <animateMotion dur="2.6s" begin="{i * 0.35:.2f}s" repeatCount="indefinite" path="{path}"/>
  </circle>''')
    return f'''{svg_open(w, h, theme)}  <title>KXVN media thread</title>
{defs_common(theme, p)}
  <rect width="{w}" height="{h}" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{t["line"]}"/>
  <text x="40" y="40" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2.4">MEDIA THREAD  ·  VAULT</text>
  <text x="40" y="68" fill="{t["text"]}" font-family="{FONT}" font-size="18">A request becomes a file, then a stream.</text>
  <text x="40" y="92" fill="{t["dim"]}" font-family="{FONT}" font-size="13">Hermet sits on the same wire: queue watch, mount bounce, status reap.</text>
{chr(10).join(bits)}
  <text x="40" y="230" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Comics take the same shape on the G6: title in, Kavita scan, series live.</text>
  <text x="40" y="252" fill="{t["dim"]}" font-family="{MONO}" font-size="11">FTV is the verified library. Streams is the one-tap catalog.</text>
</svg>
'''


def main():
    for theme in ("dark", "light"):
        write(f"banner-{theme}.svg", banner(theme))
        write(f"rule-{theme}.svg", rule(theme))
        write(f"agents-{theme}.svg", agents(theme))
        write(f"map-{theme}.svg", program_map(theme))
        write(f"thread-{theme}.svg", media_thread(theme))


if __name__ == "__main__":
    main()
