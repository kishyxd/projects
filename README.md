<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="KXVN — Kishy's eXtended Virtual Network" src="./assets/banner-dark.svg" width="100%">
</picture>

Kishy builds and runs **KXVN**: a self-hosted network of sites, media, comics, tools, and a small agent team. The public door is **[kxvn.io](https://kxvn.io)**. Guides live at **[docs.kxvn.io](https://docs.kxvn.io)**.

[kxvn.io](https://kxvn.io) · [FTV Media](https://ftv.kxvn.io) · [Comics](https://comics.kxvn.io) · [Streams](https://media3.kxvn.io) · [Shop](https://shop.kxvn.io) · [MCU dossier](https://mcu.kxvn.io) · [Status](https://status.kxvn.io) · [Docs](https://docs.kxvn.io)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/rule-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/rule-light.svg">
  <img alt="" src="./assets/rule-dark.svg" width="100%">
</picture>

Two always-on machines carry the public stack: a Linux VPS and the G6 home server. A main PC and a MacBook sit on the same fabric for desk work and travel. Nginx fronts the public names. Tailscale is the ops overlay.

### The Box — VPS

| | |
|---|---|
| Hostname | `Hermit` |
| Kernel | Linux 7.x generic |
| CPU | Intel Xeon Gold 6152 — 16 vCPU @ 2.10 GHz, single NUMA domain |
| Memory | 32 GB DDR4 ECC · 11 GB swap |
| Local disk | Boot only. Media lives in object storage, not on the boot volume. |
| Network | Single public IP · Tailscale overlay for ops · direct egress for streaming |
| Role | Public sites, FTV / VAULT, docs, status, shop, and Hermet |
| Tunables | Hermet restarts the rclone mount and the affected containers when the FUSE bind goes stale |

The media stack is reads against warm object storage. Adding boxes adds failure points, so the VPS stays the public origin.

### The Second Box — G6

| | |
|---|---|
| Hostname | `g6-server` |
| CPU | Intel Core i7-13620H — 10 cores / 16 threads |
| Memory | 14 GB DDR5 |
| Storage | Local media and comics storage, no object-storage hop |
| OS | Ubuntu with Hyprland, headless over SSH |
| Role | Comics and manga, Immich, and Ronin |
| Tunables | Watchtower keeps containers current on a nightly 05:00 UTC cycle |

### Desk machines

| Machine | Agent | What it is for |
|---|---|---|
| Main PC | Atlas | Windows upload station. Ships bandwidth in and out of the box and runs the desktop clients. |
| MacBook | Zephyr | Same agent team, away from the desk. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/rule-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/rule-light.svg">
  <img alt="" src="./assets/rule-dark.svg" width="100%">
</picture>

## Agent stack

The assistants are a self-hosted team, Hermet-style: one coordinator, then a resident on each machine. They run from the VPS and the G6, with paid subscriptions where that is the right tool and local models where the work should stay on the box. Caesar routes. The others stay in their lane.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/agents-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/agents-light.svg">
  <img alt="KXVN agents: Caesar, Atlas, Hermet, Zephyr, Ronin, Midas" src="./assets/agents-dark.svg" width="100%">
</picture>

| Agent | Home | Job |
|---|---|---|
| **Caesar** | coordinator | Main dispatcher. Takes the request and routes it to the right machine. |
| **Atlas** | main PC | Desk-side agent for the Windows box. |
| **Hermet** | VPS · 24/7 | Always-on resident for the public stack. Watches queues, nudges stale mounts, and keeps the boring services honest. |
| **Zephyr** | MacBook | Same team, on the laptop. |
| **Ronin** | G6 · 24/7 | Home-server resident. More power for comics, photos, and the heavier local jobs. |
| **Midas** | trading only | Paper-mode research. Returns a plan. Does not run the rest of the stack. |

Hermet is the name people already meet in the docs: send a comics title or a getcomics link, and the shelf updates. The rest of the team is the same idea, split across the machines that actually do the work.

## System acronyms

Every part of the stack carries a short name. The names stuck.

| System | Stands for | What it actually is |
|---|---|---|
| **KXVN** | Kishy's eXtended Virtual Network | The whole stack — every domain, container, and service hanging off one point. |
| **HERMET** | The VPS resident, and the public face of the agent team | Watches queues, runs tasks, and fixes what it can before it becomes a problem. |
| **VAULT** | Video Acquisition and Unified Library Transport | Sonarr, Radarr, SABnzbd, Jellyfin, Prowlarr, qBittorrent, Seerr. Fetches, stores, serves. |
| **SHELF** | Self-hosted Hosting for Entertainment, Literature and Files | Kavita, the signup bridge, and the download pipeline. It is literally a shelf. |

## Featured

| Project | What it is | Stack |
|---|---|---|
| [**kxvn.io**](https://kxvn.io) | Click-to-enter splash with audio, live Discord presence, Spotify now-playing, avatar decorations, mute controls, and Minecraft-style type. The public front door. | HTML / CSS / JS · Lanyard · Nginx |
| **Agent stack** | Self-hosted team across CLI, chat gateways, and shell sessions. Long-term memory, code awareness, and tool use over MCP. Caesar routes; Hermet and Ronin stay up. | Self-hosted agents · MCP · local models + subscriptions |
| [**FTV Media**](https://ftv.kxvn.io) | Movies and TV. Verified library, browser playback, native clients, and requests through Seerr. | Jellyfin · Seerr · Docker |
| [**KXVN Shop**](https://shop.kxvn.io) | Custom 3D-printed objects, designed in the browser and printed on a Bambu Lab P1S. | Made-to-order PETG / PLA · multi-color |
| [**MCU dossier**](https://mcu.kxvn.io) | Scroll-driven field guide to the Doomsday story: World Heart, three Earths, Battleworld. | Static site · KXVN |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/rule-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/rule-light.svg">
  <img alt="" src="./assets/rule-dark.svg" width="100%">
</picture>

## Program map

Caesar sits at the top. Each column is a machine. The nodes under it are the programs that actually live there.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-light.svg">
  <img alt="KXVN program map grouped by VPS, G6, main PC, and MacBook" src="./assets/map-dark.svg" width="100%">
</picture>

### How a title moves

The old thread is the same: a request becomes a search, a grab, an import, and a stream. Hermet sits on that wire.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/thread-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/thread-light.svg">
  <img alt="VAULT media thread from request to watch" src="./assets/thread-dark.svg" width="100%">
</picture>

A comics request takes the G6 path: title or link in, mirrors resolved, file shelved, Kavita scan, series live. Manga comes from MangaDex or torrent packs.

## Live service map

Every container that answers the door, grouped by what it does.

### Media — VAULT

| Service | What it does | Stack |
|---|---|---|
| **Sonarr** | TV brain. Tracks wanted episodes, picks a release, hands off to downloaders. Per-episode first, season packs as fallback. | Sonarr v4 · Docker |
| **Radarr** | Movie twin of Sonarr. Same automation, no season logic. | Radarr v6 · Docker |
| **Prowlarr** | One pane over every indexer. One config change syncs to Sonarr and Radarr. | Prowlarr · Docker |
| **SABnzbd** | Usenet client. PAR2 / RAR work, then clean files to Sonarr and Radarr. | SABnzbd · Docker |
| **qBittorrent** | Torrent sidecar for grabs SABnzbd will not find. | qBittorrent · Docker |
| **Jellyfin** | Library playback for phones, TVs, computers, and media centers. FTV is the public face. | Jellyfin · Docker |
| **Seerr** | Friend-facing request UI. Search, approval, and a webhook back when a title is available. | Jellyseerr · Docker |
| **Tdarr** | Transcode farm. One server and one worker, ready when a heavy batch comes through. | Tdarr · Docker |

FTV Media is the user-facing library. Silo and Jellyfin share accounts, passwords, libraries, and watch history. Seerr uses Jellyfin authentication.

### Comics and photos — SHELF, on the G6

| Service | What it does |
|---|---|
| **Kavita** | Comics and manga reader. Browser reader plus OPDS for Panels on iOS. Live series include Invincible, Jujutsu Kaisen, Old Man Logan, Spider-Man, Batman 1940, Akira, and Sonic. |
| **Mylar3** | Comic series automation. Watches wanted series and grabs new issues. Auth-protected. |
| **Signup bridge** | Self-serve signup at [comics.kxvn.io/signup](https://comics.kxvn.io/signup). Email in, activation link on the page. |
| **Acquisition pipeline** | Agent-driven: a getcomics link or a title in chat, then download, shelf, and scan. |
| **Immich** | Self-hosted photo and video backup. Mobile auto-upload, search, shareable albums. Private; not a public gallery. |

### Productivity and web

| Service | Where | What it does |
|---|---|---|
| **Zipline** | CDN | Self-hosted file host. Drag-and-drop upload and shareable links, restyled, no upstream branding. |
| **Stirling-PDF** | PDF editor | Merge, split, OCR, redact, sign. Login-gated and rebranded. |
| **KXVN Trades** | [trading.kxvn.io](https://trading.kxvn.io) | Paper-mode research. Multi-agent debate returns a plan and never executes. Midas owns this lane. |
| **kxvn.io landing** | [kxvn.io](https://kxvn.io) | Splash page — audio gate, Discord presence, Spotify now-playing, mute controls. |
| **KXVN Shop** | [shop.kxvn.io](https://shop.kxvn.io) | Custom prints from the P1S. Guards, tags, coasters, and made-to-order objects. |
| **MCU dossier** | [mcu.kxvn.io](https://mcu.kxvn.io) | Doomsday field guide. |
| **docs / dashboard / master-control** | various | Internal dashboards and admin tools. Tailscale-only. |

### Operations and observability

| Service | What it does |
|---|---|
| **Uptime Kuma** | Health monitor across the public services. Pings Discord on incident. Public face: [status.kxvn.io](https://status.kxvn.io). |
| **Portainer** | Docker management UI. Backup plan when an agent is quiet. |
| **Glances** | Host metrics: CPU, RAM, disk, network, container breakdown. |
| **ntfy** | Self-hosted push. The webhook target for cron jobs, watchers, and watchdogs. |

### Fun and quick tools

| Service | What it does |
|---|---|
| **Pairdrop** | Local AirDrop substitute. Drag a file across browsers on the same LAN. |
| **Filebrowser** | Web UI for the working directory on the box. |
| **Glance** | Personal home dashboard. RSS, weather, GitHub, one panel at a time. |
| **Spotify Now Bridge** | Tells the splash page what is playing. |
| **Rustdesk** | Self-hosted remote desktop. hbbs and hbbr, no third party in the loop. |
| **LiveKit** | Voice and video server used by voice-channel sessions. |

### Physical layer

| Device | What it does |
|---|---|
| **Home Assistant** | Smart-home hub. Lights, switches, scenes, and the PC power plug. |
| **Main PC** | Upload station. Runs the desktop clients and ships bandwidth in and out of the box. |
| **Bambu Lab P1S** | The printer behind [shop.kxvn.io](https://shop.kxvn.io). Multi-color, made to order. |
| **G6** | Home laptop server. Comics, photos, Ronin. |

## Public entry points

These links are safe to open. Admin panels, downloaders, and backends stay unlisted.

| Public link | What it does |
|---|---|
| [kxvn.io](https://kxvn.io) | Landing page — splash, Discord presence, Spotify now-playing. |
| [kxvn.io/quicklinks](https://kxvn.io/quicklinks/) | FTV Quick Stream — one-tap watch pages for movies and episodes, generated from TMDB. |
| [kxvn.io/cquicklinks](https://kxvn.io/cquicklinks/) | Same listing, tap-to-copy mode. |
| [ftv.kxvn.io](https://ftv.kxvn.io) | FTV Media — the main movies and TV player. |
| [play.kxvn.io](https://play.kxvn.io) | FTV web playback. |
| [swipe.kxvn.io](https://swipe.kxvn.io) | Swipe — poster browsing that queues titles. Login-gated, viewer-only. |
| [comics.kxvn.io](https://comics.kxvn.io) | Kavita comics and manga. [Signup](https://comics.kxvn.io/signup) for an account. |
| [media.kxvn.io](https://media.kxvn.io) | Easy media streaming companion. |
| [media3.kxvn.io](https://media3.kxvn.io) | KXVN Streams — browse TMDB and start watching. Optional [signup](https://media3.kxvn.io/signup) for watchlists. |
| [v2.kxvn.io](https://v2.kxvn.io) | Earlier Streams front. |
| [v3.kxvn.io](https://v3.kxvn.io) | Current Streams generation. |
| [mcu.kxvn.io](https://mcu.kxvn.io) | MCU Doomsday dossier. |
| [shop.kxvn.io](https://shop.kxvn.io) | KXVN Shop — custom 3D prints. |
| [status.kxvn.io](https://status.kxvn.io) | Live service status. |
| [docs.kxvn.io](https://docs.kxvn.io) | Documentation hub, including the FTV, Streams, and Comics guides. |
| [trading.kxvn.io](https://trading.kxvn.io) | Paper-mode trading research. |

A static cover for this repo also lives in [`index.html`](./index.html). GitHub Pages can serve it if Pages is turned on for the repository.

## Recent changes

- **2026-09-30** — KXVN Comics launched at `comics.kxvn.io`: Kavita on the G6, self-serve signup, OPDS for Panels, Mylar3, and an agent-driven acquisition pipeline.
- **2026-09-18** — FTV Quick Stream launched: one-tap watch pages at `kxvn.io/quicklinks` and a clipboard-copy twin at `kxvn.io/cquicklinks`.
- **2026-08-15** — FTV Media accounts synchronized across Silo, Jellyfin, Seerr, and Discord. Password changes mirror both ways; watch history stays in step.
- **2026-08-13** — Discord bot `/media` and `/stat` dashboard. Most commands auto-delete after 30 seconds so channels stay clean. `/collections` shows live in-library counts.
- **2026-08-12** — Unified notifications. Sonarr / Radarr `minimumAge` set to 500 days. Radarr anime profile added. Jellyseerr updated to v3.4.1.

## Repos

| Repo | Visibility | Notes |
|---|---|---|
| [kishyxd/projects](https://github.com/kishyxd/projects) | Public | This cover. |
| [kishyxd/ftv-plezy](https://github.com/kishyxd/ftv-plezy) | Public | FTV client for `ftv.kxvn.io`. Based on Plezy, rebranded, locked to the KXVN server. |
| [kishyxd/swiftly-player](https://github.com/kishyxd/swiftly-player) | Public | Native Jellyfin client. Direct Play / Direct Stream, Picture in Picture, handoff between devices. |
| [kishyxd/silo-apple](https://github.com/kishyxd/silo-apple) | Public | Native iOS, tvOS, and macOS clients for Silo. |
| [kishyxd/silo-android](https://github.com/kishyxd/silo-android) | Public | Native Android phone and Android TV clients for Silo. |
| `kishyxd/services` | Private | Glance, filebrowser, ntfy, Pairdrop, and the rest of the small services. |
| `kishyxd/homeserver` | Private | Infra templates and runbooks. |
| `kishyxd/pdf` | Private | PDF editor. |
| `kishyxd/kxvn-site` | Private | The kxvn.io landing page. |
| `kishyxd/kxvn-dashboard` | Private | Internal dashboard. |
| `kishyxd/discordbot` | Private | KXVN Discord bot and slash commands. |
| `kishyxd/iptv-live` | Private | IPTV playlist proxy and search. |
| `kishyxd/collectr-price` | Private | Pokémon TCG price tracker. |
| `kishyxd/mediav2` | Private | Media discovery PWA. |
| `kishyxd/Master-Control` | Private | Dispatcher and side agents. |
| `kishyxd/ftv-music-player` | Private | FTV music player. |

Source for the private projects stays private. This repo is the public cover.

[kxvn.io](https://kxvn.io) · [docs.kxvn.io](https://docs.kxvn.io)
