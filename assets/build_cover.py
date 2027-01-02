#!/usr/bin/env python3
"""Build KXVN README SVGs from committed brand marks and service logos."""

from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BRAND = ROOT / "brand"
ICONS = ROOT / "icons"
CREW = ROOT / "crew"

FONT = "ui-sans-serif, system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#09080d",
        "bg2": "#120e18",
        "panel": "#16121f",
        "line": "#2d2540",
        "text": "#f4eefe",
        "muted": "#a398b6",
        "dim": "#746a86",
        "accent": "#b58be1",
        "accent2": "#8b5cf6",
        "soft": "#3b2d55",
    },
    "light": {
        "bg": "#f7f4fb",
        "bg2": "#efe8f7",
        "panel": "#ffffff",
        "line": "#ddd3ea",
        "text": "#17121f",
        "muted": "#5c536c",
        "dim": "#7a708c",
        "accent": "#7138a8",
        "accent2": "#6d28d9",
        "soft": "#e8ddf6",
    },
}


def uri(path: Path) -> str:
    raw = path.read_bytes()
    mime = "image/svg+xml" if path.suffix == ".svg" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def icon(name: str) -> str:
    return uri(ICONS / f"{name}.png")


def brand(name: str) -> str:
    return uri(BRAND / name)


def crew(name: str) -> str:
    return uri(CREW / f"{name}-map.png")


def duck(name: str, x: float, y: float, h: float) -> str:
    # map cutouts are 160px tall; width follows the saved aspect
    from PIL import Image

    with Image.open(CREW / f"{name}-map.png") as im:
        w = h * (im.width / im.height)
    return (
        f'  <image href="{crew(name)}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'preserveAspectRatio="xMidYMid meet"/>\n'
    )


def write(name: str, body: str) -> None:
    path = ROOT / name
    path.write_text(body, encoding="utf-8")
    print(f"wrote {name} ({path.stat().st_size} bytes)")


def svg(w: int, h: int, title: str, inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n'
        f"  <title>{title}</title>\n{inner}</svg>\n"
    )


def defs(theme: str, prefix: str) -> str:
    t = THEMES[theme]
    return f'''  <defs>
    <linearGradient id="{prefix}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg"]}"/>
      <stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <filter id="{prefix}-glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <marker id="{prefix}-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 z" fill="{t["accent"]}"/>
    </marker>
    <marker id="{prefix}-arrow-soft" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 z" fill="{t["dim"]}"/>
    </marker>
  </defs>
'''


def node(x, y, w, h, title, sub, t, logo=None, accent=None):
    accent = accent or t["accent"]
    img = ""
    tx = x + 14
    if logo:
        img = f'    <image href="{logo}" x="{x + 10}" y="{y + 10}" width="28" height="28" preserveAspectRatio="xMidYMid meet"/>\n'
        tx = x + 46
    return f'''  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{accent}"/>
{img}    <text x="{tx}" y="{y + 24}" fill="{t["text"]}" font-family="{FONT}" font-size="14" font-weight="700">{title}</text>
    <text x="{tx}" y="{y + 42}" fill="{t["muted"]}" font-family="{MONO}" font-size="11">{sub}</text>
  </g>
'''


def arrow(x1, y1, x2, y2, t, label="", inferred=False, prefix="m"):
    dash = ' stroke-dasharray="5 6"' if inferred else ""
    color = t["dim"] if inferred else t["accent"]
    marker = f"{prefix}-arrow-soft" if inferred else f"{prefix}-arrow"
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2 - 8
    lab = ""
    if label:
        lab = f'  <text x="{mid_x}" y="{mid_y}" text-anchor="middle" fill="{t["muted"]}" font-family="{MONO}" font-size="10">{label}</text>\n'
    pulse = ""
    if not inferred:
        pulse = f'''  <circle r="3" fill="{t["accent"]}" filter="url(#{prefix}-glow)">
    <animateMotion dur="2.4s" repeatCount="indefinite" path="M{x1} {y1} L{x2} {y2}"/>
  </circle>
'''
    return (
        f'  <path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color}" stroke-width="1.6" marker-end="url(#{marker})"{dash}>\n'
        f'    <animate attributeName="stroke-dashoffset" values="0;-22" dur="1.5s" repeatCount="indefinite"/>\n'
        f"  </path>\n{lab}{pulse}"
    )


def banner(theme: str) -> str:
    t = THEMES[theme]
    p = f"bn-{theme}"
    logo = brand("kxvn-graffiti.png")
    ftv = brand("ftv.png")
    plate = "#0b0712" if theme == "light" else t["bg"]
    return svg(
        1200,
        360,
        "KXVN",
        defs(theme, p)
        + f'''  <rect width="1200" height="360" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="1199" height="359" fill="none" stroke="{t["line"]}"/>
  <rect x="0" y="0" width="8" height="360" fill="{t["accent2"]}"/>
  <text x="48" y="42" fill="{t["muted"]}" font-family="{MONO}" font-size="13" letter-spacing="2.6">KISHY  ·  PROJECTS  ·  KXVN.IO</text>
  <rect x="40" y="62" width="620" height="230" rx="16" fill="{plate}"/>
  <image href="{logo}" x="58" y="78" width="580" height="200" preserveAspectRatio="xMidYMid meet"/>
  <rect x="748" y="70" width="204" height="204" rx="16" fill="#0b0712"/>
  <image href="{ftv}" x="760" y="78" width="180" height="180" preserveAspectRatio="xMidYMid meet"/>
  <text x="850" y="292" text-anchor="middle" fill="{t["muted"]}" font-family="{MONO}" font-size="12">FTV MEDIA</text>
  <text x="48" y="328" fill="{t["accent"]}" font-family="{MONO}" font-size="16">Hermes is the brains · Hermit (VPS) and the G6
    <animate attributeName="opacity" values="0.55;1;0.55" dur="3.2s" repeatCount="indefinite"/>
  </text>
''',
    )


def header(theme: str, key: str, kicker: str, title: str, sub: str, logo_path: Path | None, accent: str, bg: str, duck_name: str | None = None) -> str:
    t = THEMES[theme]
    text = "#f7f2ff" if theme == "dark" or bg.startswith("#0") or bg.startswith("#1") else t["text"]
    muted = "#d7c8ef" if text.startswith("#f") else t["muted"]
    logo = ""
    if logo_path:
        logo = f'  <image href="{uri(logo_path)}" x="28" y="22" width="56" height="56" preserveAspectRatio="xMidYMid meet"/>\n'
        tx = 100
    else:
        tx = 28
    peek = duck(duck_name, 1110, 8, 84) if duck_name else ""
    sub_x = 1096 if duck_name else 1168
    return svg(
        1200,
        100,
        title,
        f'''  <rect width="1200" height="100" fill="{bg}"/>
  <rect x="0" y="0" width="8" height="100" fill="{accent}"/>
{logo}  <text x="{tx}" y="38" fill="{muted}" font-family="{MONO}" font-size="12" letter-spacing="2">{kicker}</text>
  <text x="{tx}" y="68" fill="{text}" font-family="{FONT}" font-size="26" font-weight="700">{title}</text>
  <text x="{sub_x}" y="62" text-anchor="end" fill="{muted}" font-family="{FONT}" font-size="14">{sub}</text>
{peek}''',
    )


def map_edge(theme: str) -> str:
    t = THEMES[theme]
    p = f"ed-{theme}"
    parts = [
        defs(theme, p),
        f'  <rect width="1200" height="520" fill="url(#{p}-bg)"/>\n',
        f'  <text x="32" y="34" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">EDGE  ·  HOW A REQUEST ENTERS THE STACK</text>\n',
        node(40, 70, 200, 58, "Internet", "public visitors", t, None, t["accent"]),
        node(320, 70, 220, 58, "nginx", "wildcard TLS, *.kxvn.io", t, icon("nginx"), "#009639"),
        node(620, 56, 250, 58, "Hermit public sites", "FTV, shop, docs, status", t, icon("jellyfin"), t["accent"]),
        node(900, 56, 250, 58, "G6 public names", "comics and other G6 apps", t, icon("kavita"), "#f59e0b"),
        node(320, 190, 220, 58, "Tailscale", "Hermit, G6, PC, MacBook", t, None, t["accent2"]),
        node(40, 320, 250, 70, "Hermit (VPS)", "Daffy · public origin", t, None, t["accent"]),
        node(340, 320, 250, 70, "G6", "Donald · Ollama models", t, icon("ollama"), "#111827"),
        node(640, 320, 240, 70, "Main PC", "Scrooge, desk worker", t, None, "#2563eb"),
        node(920, 320, 230, 70, "MacBook", "Howard, away worker", t, None, "#64748b"),
        duck("daffy", 236, 326, 58),
        duck("donald", 528, 326, 58),
        duck("scrooge", 826, 326, 58),
        duck("howard", 1100, 326, 58),
        node(40, 430, 520, 58, "Hermes", "brains across Hermit and the G6", t, brand("kxvn-block.png"), t["accent"]),
        node(600, 430, 550, 58, "Eric", "coordinator · Kishy talks to him", t, None, t["accent2"]),
        duck("eric", 1088, 418, 72),
        arrow(240, 99, 320, 99, t, "HTTPS", prefix=p),
        arrow(540, 99, 620, 85, t, "proxy", prefix=p),
        arrow(870, 85, 900, 85, t, "Tailscale", prefix=p),
        arrow(430, 128, 430, 190, t, "overlay", prefix=p),
        arrow(360, 248, 165, 320, t, "", prefix=p),
        arrow(430, 248, 465, 320, t, "", prefix=p),
        arrow(500, 248, 760, 320, t, "", prefix=p),
        arrow(540, 248, 1035, 320, t, "", prefix=p),
        arrow(165, 390, 165, 430, t, "runs", prefix=p),
        arrow(465, 390, 300, 430, t, "models", prefix=p),
        arrow(560, 459, 600, 459, t, "routes", prefix=p),
        f'  <text x="32" y="508" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Solid lines are known paths. Tailnet-only and admin hosts stay off this public map.</text>\n',
    ]
    return svg(1200, 520, "KXVN edge map", "".join(parts))


def map_request(theme: str) -> str:
    t = THEMES[theme]
    p = f"rq-{theme}"
    parts = [
        defs(theme, p),
        f'  <rect width="1200" height="760" fill="url(#{p}-bg)"/>\n',
        f'  <text x="32" y="34" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">VAULT  ·  REQUEST TO LIBRARY  ·  HERMIT (VPS)</text>\n',
        node(40, 60, 200, 58, "You / Discord", "request a title", t, None, t["accent"]),
        node(300, 60, 220, 58, "Seerr", "Jellyseerr requests", t, icon("jellyseerr"), "#6366f1"),
        node(580, 60, 240, 58, "notify", "fills ping the user", t, None, t["accent"]),
        node(180, 180, 200, 58, "Sonarr", "TV", t, icon("sonarr"), "#00a4dc"),
        node(460, 180, 200, 58, "Radarr", "movies", t, icon("radarr"), "#ffc230"),
        node(760, 180, 200, 58, "Plex request", "Seerr for Plex", t, icon("plex"), "#e5a00d"),
        node(320, 300, 220, 58, "Prowlarr", "indexers", t, icon("prowlarr"), "#e66000"),
        node(180, 420, 220, 58, "SABnzbd", "Usenet", t, icon("sabnzbd"), "#ffd24d"),
        node(460, 420, 220, 58, "qBittorrent", "torrents", t, icon("qbittorrent"), "#2f67ba"),
        node(760, 420, 200, 58, "Bazarr", "subtitles", t, icon("bazarr"), "#000000"),
        node(320, 540, 220, 58, "Library", "imported files", t, None, t["accent"]),
        node(180, 660, 220, 58, "Jellyfin", "FTV playback", t, icon("jellyfin"), "#aa5cc3"),
        node(460, 660, 220, 58, "Plex", "second library face", t, icon("plex"), "#e5a00d"),
        node(760, 660, 200, 58, "Tdarr", "transcode farm", t, icon("tdarr"), "#1e88e5"),
        arrow(240, 89, 300, 89, t, "ask", prefix=p),
        arrow(520, 89, 580, 89, t, "when filled", prefix=p),
        arrow(410, 118, 280, 180, t, "TV", prefix=p),
        arrow(410, 118, 560, 180, t, "movies", prefix=p),
        arrow(760, 118, 860, 180, t, "Plex path", inferred=True, prefix=p),
        arrow(280, 238, 400, 300, t, "search", prefix=p),
        arrow(560, 238, 460, 300, t, "search", prefix=p),
        arrow(400, 358, 290, 420, t, "usenet", prefix=p),
        arrow(460, 358, 570, 420, t, "torrent", inferred=True, prefix=p),
        arrow(290, 478, 400, 540, t, "import", prefix=p),
        arrow(570, 478, 460, 540, t, "import", inferred=True, prefix=p),
        arrow(660, 209, 820, 420, t, "subs", prefix=p),
        arrow(400, 598, 290, 660, t, "play", prefix=p),
        arrow(460, 598, 570, 660, t, "play", prefix=p),
        arrow(540, 569, 760, 689, t, "optional", prefix=p),
        f'  <text x="32" y="744" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Dashed links are inferred from the live map: torrent fallback, Plex request wiring, and qBittorrent import.</text>\n',
    ]
    return svg(1200, 760, "KXVN media request pipeline", "".join(parts))


def map_playback(theme: str) -> str:
    t = THEMES[theme]
    p = f"pb-{theme}"
    parts = [
        defs(theme, p),
        f'  <rect width="1200" height="640" fill="url(#{p}-bg)"/>\n',
        f'  <text x="32" y="34" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">FTV  ·  PLAYBACK ON HERMIT (VPS)  ·  LIVE TV FROM THE G6</text>\n',
        node(470, 70, 260, 70, "Jellyfin", "main FTV server", t, icon("jellyfin"), "#aa5cc3"),
        node(40, 70, 200, 58, "FTV Media", "web playback", t, None, t["accent"]),
        node(40, 150, 200, 58, "Fladder", "branded clients", t, icon("jellyfin"), "#7c3aed"),
        node(40, 230, 200, 58, "native apps", "Silo, Swiftly, FTV", t, None, t["accent2"]),
        node(860, 70, 290, 58, "jfa-go", "invites, password reset", t, None, "#0ea5e9"),
        node(860, 150, 290, 58, "accounts helpers", "branding, Live TV, webhooks", t, None, t["dim"]),
        node(860, 250, 290, 58, "Dispatcharr · G6", "IPTV lists and streams", t, None, "#ef4444"),
        node(860, 330, 290, 58, "guide · G6", "channel guide proxy", t, None, "#f97316"),
        node(40, 360, 250, 58, "KXVN Streams", "Streams site", t, None, t["accent"]),
        node(320, 360, 250, 58, "swipe", "poster picking", t, None, "#ec4899"),
        node(40, 450, 250, 58, "streamystats", "watch stats", t, None, "#22c55e"),
        node(320, 450, 250, 58, "tracearr", "session tracking", t, None, "#14b8a6"),
        node(600, 450, 250, 58, "crosswatch", "history sync", t, None, "#84cc16"),
        node(880, 450, 270, 58, "Discord bridges", "requests, presence, cast", t, None, "#5865f2"),
        arrow(240, 99, 470, 105, t, "play", prefix=p),
        arrow(240, 179, 470, 120, t, "client", prefix=p),
        arrow(240, 259, 470, 130, t, "direct play", prefix=p),
        arrow(860, 99, 730, 105, t, "accounts", prefix=p),
        arrow(860, 279, 730, 120, t, "live TV", prefix=p),
        arrow(1005, 308, 1005, 330, t, "guide", prefix=p),
        arrow(600, 140, 165, 450, t, "watch events", prefix=p),
        f'  <text x="32" y="560" fill="{t["muted"]}" font-family="{FONT}" font-size="14">FTV Media, web playback, and the branded clients all land on the same Jellyfin library.</text>\n',
        f'  <text x="32" y="586" fill="{t["muted"]}" font-family="{FONT}" font-size="14">Live TV is assembled on the G6, then served through Jellyfin.</text>\n',
        f'  <text x="32" y="620" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Stats and Discord helpers sit beside playback. They do not replace the library.</text>\n',
    ]
    return svg(1200, 640, "KXVN FTV playback map", "".join(parts))


def map_g6(theme: str) -> str:
    t = THEMES[theme]
    p = f"g6-{theme}"
    parts = [
        defs(theme, p),
        f'  <rect width="1200" height="760" fill="url(#{p}-bg)"/>\n',
        f'  <rect x="24" y="48" width="1152" height="292" rx="16" fill="none" stroke="{t["soft"]}"/>\n',
        f'  <text x="40" y="72" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">G6  ·  HOME SERVER  ·  DONALD  ·  OLLAMA FOR HERMES</text>\n',
        duck("donald", 1104, 6, 70),
        node(40, 88, 260, 58, "Jellyfin retro", "local media + Wasabi mount", t, icon("jellyfin"), "#aa5cc3"),
        node(330, 88, 250, 58, "Immich", "photos, ML, library", t, icon("immich"), "#4250af"),
        node(610, 88, 250, 58, "Kavita", "comics and manga", t, icon("kavita"), "#f59e0b"),
        node(890, 88, 260, 58, "Mylar3", "comic downloads", t, icon("mylar"), "#111827"),
        node(40, 168, 260, 58, "RomM", "retro library", t, icon("romm"), "#7c3aed"),
        node(330, 168, 250, 58, "Dispatcharr", "IPTV lists and streams", t, None, "#ef4444"),
        node(610, 168, 250, 58, "Ollama", "Hermes local models", t, icon("ollama"), "#111827"),
        node(890, 168, 260, 58, "Bambu P1S", "printer, camera, alerts", t, brand("shop-mark.png"), "#a855f7"),
        node(40, 248, 260, 58, "Syncthing", "file sync", t, icon("syncthing"), "#0891b2"),
        node(330, 248, 250, 58, "AdGuard Home", "LAN DNS", t, icon("adguard-home"), "#68bc71"),
        node(610, 248, 250, 58, "Watchtower", "image updates", t, icon("watchtower"), "#2c3e50"),
        node(890, 248, 260, 58, "Beszel agent", "metrics to the hub", t, icon("beszel"), "#111827"),
        f'  <rect x="24" y="368" width="1152" height="188" rx="16" fill="none" stroke="{t["soft"]}"/>\n',
        f'  <text x="40" y="392" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">HERMIT (VPS)  ·  DAFFY  ·  PUBLISHES AND HUBS OVER TAILSCALE</text>\n',
        duck("daffy", 1096, 366, 58),
        node(40, 456, 360, 70, "Hermit nginx", "publishes G6 names over Tailscale", t, icon("nginx"), "#009639"),
        node(430, 456, 340, 70, "Home Assistant", "Hermit hub for printer and bridges", t, icon("home-assistant"), "#18bcf2"),
        node(800, 456, 270, 70, "Beszel hub", "likely on Hermit", t, icon("beszel"), "#111827"),
        arrow(890, 117, 860, 117, t, "shelf", prefix=p),
        f'  <path d="M220 340 L220 368" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>\n',
        f'  <path d="M600 340 L600 368" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>\n',
        f'  <path d="M975 340 L975 368" fill="none" stroke="{t["dim"]}" stroke-width="1.6" stroke-dasharray="5 6"/>\n',
        arrow(220, 404, 220, 456, t, "", prefix=p),
        arrow(600, 404, 600, 456, t, "", prefix=p),
        arrow(975, 404, 975, 456, t, "", inferred=True, prefix=p),
        f'  <text x="232" y="436" fill="{t["muted"]}" font-family="{MONO}" font-size="10">public names</text>\n',
        f'  <text x="612" y="436" fill="{t["muted"]}" font-family="{MONO}" font-size="10">printer</text>\n',
        f'  <text x="987" y="436" fill="{t["muted"]}" font-family="{MONO}" font-size="10">metrics</text>\n',
        f'  <text x="32" y="592" fill="{t["text"]}" font-family="{FONT}" font-size="16" font-weight="700">What stays on the G6</text>\n',
        f'  <text x="32" y="620" fill="{t["muted"]}" font-family="{FONT}" font-size="14">Comics, photos, retro play, IPTV assembly, and Ollama stay here. Hermit publishes the public names.</text>\n',
        f'  <text x="32" y="648" fill="{t["muted"]}" font-family="{FONT}" font-size="14">Hermes uses Ollama on the G6 for local models. Donald is the home-server worker under that brain.</text>\n',
        f'  <text x="32" y="684" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Dashed Beszel hub placement is inferred. Remote-control tools and admin panels are omitted.</text>\n',
        f'  <text x="32" y="712" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Immich is a private photo library, not a public gallery.</text>\n',
    ]
    return svg(1200, 760, "KXVN G6 service map", "".join(parts))


def map_ops(theme: str) -> str:
    t = THEMES[theme]
    p = f"op-{theme}"
    parts = [
        defs(theme, p),
        f'  <rect width="1200" height="520" fill="url(#{p}-bg)"/>\n',
        f'  <text x="32" y="34" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2">OPS  ·  MONITORING ON HERMIT (VPS)  ·  HOME</text>\n',
        node(40, 70, 250, 58, "Uptime Kuma", "public health checks", t, icon("uptime-kuma"), "#5cdd8b"),
        node(330, 70, 250, 58, "Status page", "what visitors see", t, brand("status.png"), "#5cdd8b"),
        node(620, 70, 250, 58, "Beszel", "host metrics hub", t, icon("beszel"), "#111827"),
        node(910, 70, 240, 58, "Glances / Grafana", "live host and charts", t, icon("grafana"), "#f46800"),
        node(40, 190, 250, 58, "ntfy", "push for jobs and watchdogs", t, icon("ntfy"), "#317f6f"),
        node(330, 190, 250, 58, "Home Assistant", "lights, plugs, printer", t, icon("home-assistant"), "#18bcf2"),
        node(620, 190, 250, 58, "Mosquitto", "MQTT into Home Assistant", t, None, "#3c5280"),
        node(910, 190, 240, 58, "G6 printer / bridges", "alerts and camera events", t, brand("shop-mark.png"), "#a855f7"),
        node(40, 310, 250, 58, "Zipline", "file host", t, icon("zipline"), "#1f2937"),
        node(330, 310, 250, 58, "Stirling PDF", "PDF tools", t, icon("stirling-pdf"), "#e11d48"),
        node(620, 310, 250, 58, "Glance / Homarr", "personal dashboards", t, None, t["accent"]),
        node(910, 310, 240, 58, "Plausible", "site analytics", t, None, "#5850ec"),
        arrow(290, 99, 330, 99, t, "status", prefix=p),
        arrow(910, 219, 870, 219, t, "MQTT", prefix=p),
        arrow(620, 219, 580, 219, t, "home", prefix=p),
        f'  <text x="32" y="420" fill="{t["muted"]}" font-family="{FONT}" font-size="14">Kuma watches the public doors and feeds the status page. ntfy is the quiet channel for jobs that finish or fail.</text>\n',
        f'  <text x="32" y="452" fill="{t["muted"]}" font-family="{FONT}" font-size="14">Home Assistant is the house hub. The G6 printer stack reports into it.</text>\n',
        f'  <text x="32" y="492" fill="{t["dim"]}" font-family="{MONO}" font-size="11">Admin panels stay unlisted. This map only shows the ops pieces that explain how the stack stays up.</text>\n',
    ]
    return svg(1200, 520, "KXVN monitoring map", "".join(parts))


def agents(theme: str) -> str:
    t = THEMES[theme]
    p = f"ag-{theme}"
    workers = [
        ("scrooge", "SCROOGE", "Main PC", "Uploads and clients."),
        ("daffy", "DAFFY", "Hermit (VPS)", "Always-on origin."),
        ("howard", "HOWARD", "MacBook", "Away from the desk."),
        ("donald", "DONALD", "G6", "Ollama lives here."),
        ("launchpad", "LAUNCHPAD", "Trading lane", "Research only."),
    ]
    cards = []
    gap = 12
    card_w = (1200 - 48 - gap * 4) / 5
    for i, (key, name, role, note) in enumerate(workers):
        x = 24 + i * (card_w + gap)
        cards.append(f'''  <g>
    <rect x="{x:.1f}" y="468" width="{card_w:.1f}" height="168" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <rect x="{x:.1f}" y="468" width="5" height="168" fill="{t["accent"]}">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.8s" begin="{0.18 * i:.2f}s" repeatCount="indefinite"/>
    </rect>
{duck(key, x + card_w - 78, 476, 92)}    <text x="{x + 16:.1f}" y="590" fill="{t["text"]}" font-family="{FONT}" font-size="16" font-weight="700" letter-spacing="1.1">{name}</text>
    <text x="{x + 16:.1f}" y="610" fill="{t["accent"]}" font-family="{MONO}" font-size="11">{role}</text>
    <text x="{x + 16:.1f}" y="628" fill="{t["muted"]}" font-family="{FONT}" font-size="12">{note}</text>
  </g>''')
        cx = x + card_w / 2
        cards.append(
            f'  <path d="M600 430 L600 448 L{cx:.1f} 448 L{cx:.1f} 468" fill="none" stroke="{t["accent"]}" stroke-width="1.4"/>\n'
        )
    return svg(
        1200,
        660,
        "Hermes agent roster",
        defs(theme, p)
        + f'''  <rect width="1200" height="660" fill="url(#{p}-bg)"/>
  <rect x="0.5" y="0.5" width="1199" height="659" fill="none" stroke="{t["line"]}"/>
  <rect x="0" y="0" width="8" height="660" fill="{t["accent2"]}"/>
  <rect x="28" y="24" width="80" height="80" rx="12" fill="#0b0712"/>
  <image href="{brand("kxvn-block.png")}" x="32" y="28" width="72" height="72" preserveAspectRatio="xMidYMid meet"/>
  <text x="124" y="50" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="2.4">SELF-HOSTED BRAIN</text>
  <text x="124" y="88" fill="{t["text"]}" font-family="{FONT}" font-size="36" font-weight="700">HERMES</text>
  <text x="124" y="116" fill="{t["accent"]}" font-family="{FONT}" font-size="15">The brains for everything · subscriptions plus Ollama local models</text>
  <text x="1168" y="52" text-anchor="end" fill="{t["accent"]}" font-family="{MONO}" font-size="13" letter-spacing="2">VAULT  ·  WORK HARDER</text>
  <g>
    <rect x="28" y="148" width="560" height="100" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <rect x="28" y="148" width="5" height="100" fill="{t["accent"]}"/>
    <text x="52" y="186" fill="{t["text"]}" font-family="{FONT}" font-size="18" font-weight="700">Hermit (VPS)</text>
    <text x="52" y="212" fill="{t["muted"]}" font-family="{MONO}" font-size="12">Hermes host · public edge · Daffy on the box</text>
{duck("daffy", 500, 154, 88)}  </g>
  <g>
    <rect x="612" y="148" width="560" height="100" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>
    <rect x="612" y="148" width="5" height="100" fill="#f59e0b"/>
    <image href="{icon("ollama")}" x="632" y="176" width="36" height="36" preserveAspectRatio="xMidYMid meet"/>
    <text x="680" y="186" fill="{t["text"]}" font-family="{FONT}" font-size="18" font-weight="700">G6</text>
    <text x="680" y="212" fill="{t["muted"]}" font-family="{MONO}" font-size="12">Ollama local models · Donald on the box</text>
{duck("donald", 1078, 154, 88)}  </g>
  <path d="M308 248 L308 278 L600 278 L600 302" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>
  <path d="M892 248 L892 278 L600 278" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>
  <circle r="3.2" fill="{t["accent"]}" filter="url(#{p}-glow)">
    <animateMotion dur="2.6s" repeatCount="indefinite" path="M308 248 L308 278 L600 278 L600 302"/>
  </circle>
  <circle r="3.2" fill="{t["accent"]}" filter="url(#{p}-glow)">
    <animateMotion dur="2.6s" begin="0.8s" repeatCount="indefinite" path="M892 248 L892 278 L600 278 L600 302"/>
  </circle>
  <g>
    <rect x="300" y="302" width="600" height="128" rx="12" fill="{t["panel"]}" stroke="{t["accent"]}"/>
{duck("eric", 318, 314, 104)}    <text x="470" y="352" fill="{t["text"]}" font-family="{FONT}" font-size="22" font-weight="700" letter-spacing="1.4">ERIC</text>
    <text x="470" y="378" fill="{t["muted"]}" font-family="{MONO}" font-size="12">coordinator under Hermes</text>
    <text x="470" y="400" fill="{t["muted"]}" font-family="{FONT}" font-size="13">Kishy talks to Eric. Eric hands the work down.</text>
  </g>
  <text x="980" y="462" text-anchor="end" fill="{t["muted"]}" font-family="{MONO}" font-size="12" letter-spacing="1.6">WORKERS UNDER HERMES</text>
{chr(10).join(cards)}
''',
    )


def main() -> None:
    headers = {
        "head-media": ("VAULT", "Media request and library", "Hermit (VPS)", ICONS / "jellyfin.png", "#aa5cc3", "#1a1024"),
        "head-ftv": ("FTV", "Playback, live TV, accounts", "Jellyfin", BRAND / "ftv.png", "#c084fc", "#140f1c"),
        "head-g6": ("G6", "Comics, photos, retro, local models", "Donald", ICONS / "kavita.png", "#f59e0b", "#1a1408", "donald"),
        "head-shop": ("SHOP", "Custom 3D prints", "P1S", BRAND / "shop-mark.png", "#a855f7", "#0b0712"),
        "head-mcu": ("MCU", "Doomsday field dossier", "mcu.kxvn.io", BRAND / "mcu.svg", "#c8a951", "#070908"),
        "head-ops": ("OPS", "Status, alerts, home", "always on", ICONS / "uptime-kuma.png", "#5cdd8b", "#0b1410"),
        "head-library": ("SHELF", "Photos, comics, retro archives", "G6", ICONS / "immich.png", "#4250af", "#0c1020"),
        "head-tools": ("TOOLS", "Convert, fetch, host, share", "Hermit (VPS)", ICONS / "convertx.png", "#38bdf8", "#071018"),
        "head-ai": ("AI", "Hermes, LobeHub, local models", "Hermit + G6", ICONS / "ollama.png", "#b58be1", "#100c18"),
        "head-sites": ("SITES", "Public apps and static doors", "kxvn.io", BRAND / "kxvn-block.png", "#b58be1", "#100c18"),
        "head-home": ("HOME", "House, printer, bridges", "P1S", ICONS / "bambu-lab.png", "#a855f7", "#120814"),
        "head-trade": ("TRADES", "Paper-mode desks", "Launchpad", ICONS / "trades.png", "#eab308", "#141006", "launchpad"),
        "head-agents": ("HERMES", "The brains for everything", "Eric coordinates", BRAND / "kxvn-block.png", "#b58be1", "#100c18", "eric"),
    }
    for theme in ("dark", "light"):
        write(f"banner-{theme}.svg", banner(theme))
        write(f"agents-{theme}.svg", agents(theme))
        write(f"map-edge-{theme}.svg", map_edge(theme))
        write(f"map-request-{theme}.svg", map_request(theme))
        write(f"map-playback-{theme}.svg", map_playback(theme))
        write(f"map-g6-{theme}.svg", map_g6(theme))
        write(f"map-ops-{theme}.svg", map_ops(theme))
        for key, spec in headers.items():
            kicker, title, sub, logo, accent, bg, *rest = spec
            duck_name = rest[0] if rest else None
            # light headers keep the project's own dark plate so logos stay true
            write(f"{key}-{theme}.svg", header(theme, key, kicker, title, sub, logo, accent, bg, duck_name))


if __name__ == "__main__":
    main()
