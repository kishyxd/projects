<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="KXVN — Kishy's eXtended Virtual Network" src="./assets/banner-dark.svg" width="100%">
</picture>

Kishy builds and runs **KXVN**. **Hermes** is the brains for everything: a self-hosted agent on **Hermit (VPS)** and on the G6, using subscriptions where that is the right tool and local models through Ollama on the G6. The public door is **[kxvn.io](https://kxvn.io)**. Guides live at **[docs.kxvn.io](https://docs.kxvn.io)**.

[kxvn.io](https://kxvn.io) · [FTV Media](https://ftv.kxvn.io) · [Comics](https://comics.kxvn.io) · [Streams](https://media3.kxvn.io) · [Shop](https://shop.kxvn.io) · [MCU dossier](https://mcu.kxvn.io) · [Status](https://status.kxvn.io) · [Docs](https://docs.kxvn.io)

## Machines

Two always-on boxes carry the stack. Nginx on Hermit is the public edge. Tailscale joins Hermit, the G6, the main PC, and the MacBook.

### Hermit (VPS)

| | |
|---|---|
| Hostname | `Hermit` |
| Kernel | Linux 7.x generic |
| CPU | Intel Xeon Gold 6152 — 16 vCPU @ 2.10 GHz, single NUMA domain |
| Memory | 32 GB DDR4 ECC · 11 GB swap |
| Local disk | Boot only. Media lives in object storage, not on the boot volume. |
| Network | Single public IP · Tailscale overlay for ops · direct egress for streaming |
| Role | Public sites, FTV / VAULT, docs, status, shop, and Hermes |
| Tunables | Hermes restarts the rclone mount and the affected containers when the FUSE bind goes stale |

### G6

| | |
|---|---|
| Hostname | `g6-server` |
| CPU | Intel Core i7-13620H — 10 cores / 16 threads |
| Memory | 14 GB DDR5 |
| Storage | Local media and comics storage, plus a Wasabi mount for the retro library |
| OS | Ubuntu with Hyprland, headless over SSH |
| Role | Comics, photos, retro Jellyfin, IPTV assembly, Ollama, and the P1S |
| Tunables | Watchtower keeps containers current on a nightly cycle |

### Desk machines

| Machine | Worker | What it is for |
|---|---|---|
| Main PC | Atlas | Windows upload station. Ships bandwidth in and out of Hermit and runs the desktop clients. |
| MacBook | Zephyr | Same Hermes team, away from the desk. |

## Hermes

Hermes is the self-hosted brain. It runs on Hermit (VPS) and the G6. Caesar coordinates. Atlas, Zephyr, Ronin, and Midas are workers under that brain, each tied to a machine or a lane.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/agents-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/agents-light.svg">
  <img alt="Hermes, the self-hosted brain, with Caesar coordinating Atlas, Zephyr, Ronin, and Midas" src="./assets/agents-dark.svg" width="100%">
</picture>

| Name | Home | Job |
|---|---|---|
| **Hermes** | Hermit (VPS) + G6 | The brains. Chat, shell, queues, comics requests, and the boring repairs. |
| **Caesar** | coordinator | Routes work to the right worker. |
| **Atlas** | Main PC | Desk-side worker for the Windows box. |
| **Zephyr** | MacBook | Same team, on the laptop. |
| **Ronin** | G6 | Home-server worker. Ollama local models live here. |
| **Midas** | trading only | Paper-mode research. Returns a plan. Does not run the rest of the stack. |

Send Hermes a comics title or a getcomics link and the G6 shelf updates. The workers stay in their lane; Hermes is the one that sees the whole board.

## System acronyms

| System | Stands for | What it actually is |
|---|---|---|
| **KXVN** | Kishy's eXtended Virtual Network | The whole stack — every domain, container, and service hanging off one point. |
| **HERMES** | The self-hosted agent | Brains for the stack, running on Hermit (VPS) and the G6. |
| **VAULT** | Video Acquisition and Unified Library Transport | Sonarr, Radarr, SABnzbd, Jellyfin, Prowlarr, qBittorrent, Seerr. Fetches, stores, serves. |
| **SHELF** | Self-hosted Hosting for Entertainment, Literature and Files | Kavita, Mylar3, and the comics signup bridge on the G6. |

## Featured

| Project | What it is | Stack |
|---|---|---|
| [**kxvn.io**](https://kxvn.io) | Click-to-enter splash with audio, live Discord presence, Spotify now-playing, avatar decorations, mute controls, and Minecraft-style type. | HTML / CSS / JS · Lanyard · Nginx |
| **Hermes** | Self-hosted agent across CLI, chat gateways, and shell sessions. Long-term memory, code awareness, and tool use over MCP. | Hermes · MCP · subscriptions + Ollama |
| [**FTV Media**](https://ftv.kxvn.io) | Movies and TV. Verified library, browser playback, native clients, and requests through Seerr. | Jellyfin · Seerr · Docker |
| [**KXVN Shop**](https://shop.kxvn.io) | Custom 3D-printed objects, designed in the browser and printed on a Bambu Lab P1S. | Made-to-order PETG / PLA · multi-color |
| [**MCU dossier**](https://mcu.kxvn.io) | Scroll-driven field guide to the Doomsday story. | Static site · KXVN |

## How it connects

The maps below follow the live service map. Solid arrows are known paths. Dashed arrows are inferred.

### Edge

Internet hits nginx on Hermit. Public sites terminate there. G6 names are published through that same nginx over Tailscale.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-edge-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-edge-light.svg">
  <img alt="Edge map: internet to nginx to Hermit and G6" src="./assets/map-edge-dark.svg" width="100%">
</picture>

### Media request pipeline

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-media-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-media-light.svg">
  <img alt="VAULT media" src="./assets/head-media-dark.svg" width="100%">
</picture>

A request lands in Seerr, splits to Sonarr or Radarr, searches through Prowlarr, downloads, imports, and becomes a library title. Bazarr fills subtitles. Tdarr transcodes when a file needs it. Plex has its own request face.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-request-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-request-light.svg">
  <img alt="Media request pipeline from Seerr to Jellyfin and Plex" src="./assets/map-request-dark.svg" width="100%">
</picture>

### Playback and FTV

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-ftv-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-ftv-light.svg">
  <img alt="FTV playback" src="./assets/head-ftv-dark.svg" width="100%">
</picture>

FTV, play, Fladder, and the native apps all land on Jellyfin. Invites and password resets go through jfa-go. Live TV is assembled on the G6, then served through Jellyfin.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-playback-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-playback-light.svg">
  <img alt="FTV playback, live TV, accounts, and stats" src="./assets/map-playback-dark.svg" width="100%">
</picture>

### G6

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-g6-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-g6-light.svg">
  <img alt="G6 home server" src="./assets/head-g6-dark.svg" width="100%">
</picture>

Comics, photos, retro play, IPTV, and local models stay on the G6. Hermit only publishes the public names.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-g6-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-g6-light.svg">
  <img alt="G6 services and Tailscale links to Hermit" src="./assets/map-g6-dark.svg" width="100%">
</picture>

### Monitoring and home

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-ops-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-ops-light.svg">
  <img alt="Ops and monitoring" src="./assets/head-ops-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-ops-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-ops-light.svg">
  <img alt="Monitoring, notifications, and Home Assistant" src="./assets/map-ops-dark.svg" width="100%">
</picture>

## Live service map

### Media — VAULT, on Hermit

| Service | What it does |
|---|---|
| **Seerr** | Friend-facing request UI. Search, approval, and a ping when a title is available. |
| **Sonarr** | TV brain. Tracks wanted episodes and hands off to downloaders. |
| **Radarr** | Movie twin of Sonarr. |
| **Prowlarr** | One pane over every indexer. Syncs to Sonarr and Radarr. |
| **SABnzbd** | Usenet client. |
| **qBittorrent** | Torrent sidecar. |
| **Bazarr** | Subtitles for Sonarr and Radarr. |
| **Jellyfin** | Library playback. FTV is the public face. |
| **Plex** | Second library face, with its own request path. |
| **Tdarr** | Transcode farm. |

FTV Media is the user-facing library. Silo and Jellyfin share accounts, passwords, libraries, and watch history. Seerr uses Jellyfin authentication.

### Playback extras

| Service | What it does |
|---|---|
| **jfa-go** | Invites and password reset for Jellyfin. |
| **Fladder** | Branded Jellyfin client path. |
| **Dispatcharr** | IPTV lists and streams on the G6, feeding Jellyfin and TV clients. |
| **media3** | Streams site. |
| **swipe** | Poster browsing that queues titles. |
| **streamystats / tracearr / crosswatch** | Watch stats, session tracking, and history sync. |

### Comics, photos, retro — G6

| Service | What it does |
|---|---|
| **Kavita** | Comics and manga reader. Browser reader plus OPDS for Panels on iOS. |
| **Mylar3** | Comic series automation. Downloads land in the comics library, then Kavita scans. |
| **Signup bridge** | Self-serve signup at [comics.kxvn.io/signup](https://comics.kxvn.io/signup). |
| **Immich** | Private photo and video library, with on-box machine learning. Not a public gallery. |
| **RomM** | Retro library with metadata, browser play, and download. |
| **Jellyfin retro** | Second Jellyfin. Local media plus the Wasabi mount. |
| **Ollama** | Local models for Hermes on the G6. |

### Shop and sites

| Service | Where | What it does |
|---|---|---|
| **KXVN Shop** | [shop.kxvn.io](https://shop.kxvn.io) | Custom prints from the P1S. |
| **MCU dossier** | [mcu.kxvn.io](https://mcu.kxvn.io) | Doomsday field guide. |
| **kxvn.io landing** | [kxvn.io](https://kxvn.io) | Splash page — audio gate, Discord presence, Spotify now-playing. |
| **Zipline** | CDN | Self-hosted file host. |
| **Stirling-PDF** | PDF editor | Merge, split, OCR, redact, sign. Login-gated. |
| **KXVN Trades** | [trading.kxvn.io](https://trading.kxvn.io) | Paper-mode research. Midas owns this lane. |

### Operations

| Service | What it does |
|---|---|
| **Uptime Kuma** | Health monitor. Public face: [status.kxvn.io](https://status.kxvn.io). |
| **Beszel** | Host metrics. The G6 agent reports to the hub. |
| **Glances / Grafana** | Live host metrics and charts. |
| **ntfy** | Push for jobs, watchers, and watchdogs. |
| **Home Assistant** | Lights, switches, scenes, and the printer stack. |
| **Bambu Lab P1S** | The printer behind the shop. Print alerts and camera events report toward Home Assistant. |

## Public entry points

These links are safe to open. Admin panels, downloaders, and tailnet-only hosts stay unlisted.

| Public link | What it does |
|---|---|
| [kxvn.io](https://kxvn.io) | Landing page. |
| [kxvn.io/quicklinks](https://kxvn.io/quicklinks/) | FTV Quick Stream. |
| [kxvn.io/cquicklinks](https://kxvn.io/cquicklinks/) | Same listing, tap-to-copy mode. |
| [ftv.kxvn.io](https://ftv.kxvn.io) | FTV Media. |
| [play.kxvn.io](https://play.kxvn.io) | FTV web playback. |
| [swipe.kxvn.io](https://swipe.kxvn.io) | Swipe. Login-gated, viewer-only. |
| [comics.kxvn.io](https://comics.kxvn.io) | Kavita. [Signup](https://comics.kxvn.io/signup) for an account. |
| [media.kxvn.io](https://media.kxvn.io) | Easy media streaming companion. |
| [media3.kxvn.io](https://media3.kxvn.io) | KXVN Streams. Optional [signup](https://media3.kxvn.io/signup). |
| [mcu.kxvn.io](https://mcu.kxvn.io) | MCU dossier. |
| [shop.kxvn.io](https://shop.kxvn.io) | KXVN Shop. |
| [status.kxvn.io](https://status.kxvn.io) | Live service status. |
| [docs.kxvn.io](https://docs.kxvn.io) | Documentation hub. |
| [trading.kxvn.io](https://trading.kxvn.io) | Paper-mode trading research. |

A static cover for this repo also lives in [`index.html`](./index.html).

## Recent changes

- **2026-09-30** — KXVN Comics launched at `comics.kxvn.io`. Send Hermes a getcomics link or a title and the G6 shelf updates.
- **2026-09-18** — FTV Quick Stream launched.
- **2026-08-15** — FTV Media accounts synchronized across Silo, Jellyfin, Seerr, and Discord.
- **2026-08-13** — Discord bot `/media` and `/stat` dashboard.
- **2026-08-12** — Unified notifications. Jellyseerr updated to v3.4.1.

## Repos

| Repo | Visibility | Notes |
|---|---|---|
| [kishyxd/projects](https://github.com/kishyxd/projects) | Public | This cover. |
| [kishyxd/ftv-plezy](https://github.com/kishyxd/ftv-plezy) | Public | FTV client for `ftv.kxvn.io`. |
| [kishyxd/swiftly-player](https://github.com/kishyxd/swiftly-player) | Public | Native Jellyfin client. |
| [kishyxd/silo-apple](https://github.com/kishyxd/silo-apple) | Public | Native Apple clients for Silo. |
| [kishyxd/silo-android](https://github.com/kishyxd/silo-android) | Public | Native Android clients for Silo. |
| `kishyxd/services` | Private | Small services. |
| `kishyxd/homeserver` | Private | Infra templates and runbooks. |
| `kishyxd/pdf` | Private | PDF editor. |
| `kishyxd/kxvn-site` | Private | The kxvn.io landing page. |
| `kishyxd/kxvn-dashboard` | Private | Internal dashboard. |
| `kishyxd/discordbot` | Private | KXVN Discord bot. |
| `kishyxd/iptv-live` | Private | IPTV playlist proxy and search. |
| `kishyxd/collectr-price` | Private | Pokémon TCG price tracker. |
| `kishyxd/mediav2` | Private | Media discovery PWA. |
| `kishyxd/Master-Control` | Private | Dispatcher and side agents. |
| `kishyxd/ftv-music-player` | Private | FTV music player. |

Source for the private projects stays private. This repo is the public cover.

[kxvn.io](https://kxvn.io) · [docs.kxvn.io](https://docs.kxvn.io)
