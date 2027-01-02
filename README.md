<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="KXVN — Kishy's eXtended Virtual Network" src="./assets/banner-dark.svg" width="100%">
</picture>

Kishy builds and runs **KXVN**. **Hermes** is the brains for everything: a self-hosted agent on **Hermit (VPS)** and on the G6, using subscriptions where that is the right tool and local models through Ollama on the G6. The public door is **[kxvn.io](https://kxvn.io)**. Guides live at **[docs.kxvn.io](https://docs.kxvn.io)**.

Kishy took the ducks he grew up with, put them in his **NEED MONEY FOR PORSCHE** hoodie, and locked the crew in a vault. The vault has a **WORK HARDER** sign. Now they run the servers and the machines. Hermes is still the brains. Kishy talks to **Eric**. Eric hands the work down.

<table>
  <tr>
    <td align="center" width="16%"><img src="./assets/crew/eric.png" width="108" alt="Eric"><br><strong>Eric</strong><br>Coordinator</td>
    <td align="center" width="16%"><img src="./assets/crew/scrooge.png" width="108" alt="Scrooge"><br><strong>Scrooge</strong><br>Main PC</td>
    <td align="center" width="16%"><img src="./assets/crew/daffy.png" width="108" alt="Daffy"><br><strong>Daffy</strong><br>Hermit (VPS)</td>
    <td align="center" width="16%"><img src="./assets/crew/howard.png" width="108" alt="Howard"><br><strong>Howard</strong><br>MacBook</td>
    <td align="center" width="16%"><img src="./assets/crew/donald.png" width="108" alt="Donald"><br><strong>Donald</strong><br>G6</td>
    <td align="center" width="16%"><img src="./assets/crew/launchpad.png" width="108" alt="Launchpad"><br><strong>Launchpad</strong><br>Trading only</td>
  </tr>
</table>

[kxvn.io](https://kxvn.io) · [FTV Quick Stream](https://kxvn.io/ftvstream/) · FTV Media · Comics · KXVN Streams · KXVN Shop · [MCU dossier](https://mcu.kxvn.io) · Status · [Docs](https://docs.kxvn.io)

## Machines

Two always-on boxes carry the stack. Nginx on Hermit is the public edge. Tailscale joins Hermit, the G6, the main PC, and the MacBook.

### Hermit (VPS)

| | |
|---|---|
| Worker | Daffy |
| Hostname | `Hermit` |
| Kernel | Linux 7.x generic |
| CPU | Intel Xeon Gold 6152 — 16 vCPU @ 2.10 GHz, single NUMA domain |
| Memory | 32 GB DDR4 ECC · 11 GB swap |
| Local disk | Boot only. Media lives in object storage, not on the boot volume. |
| Network | Public HTTPS edge · Tailscale overlay for ops · direct egress for streaming |
| Role | Public sites, FTV / VAULT, docs, status, shop, and Hermes |
| Tunables | Hermes restarts the rclone mount and the affected containers when the FUSE bind goes stale |

### G6

| | |
|---|---|
| Worker | Donald |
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
| Main PC | Scrooge | Windows upload station. Ships bandwidth in and out of Hermit and runs the desktop clients. |
| MacBook | Howard | Same Hermes team, away from the desk. |

## Hermes

Hermes is the self-hosted brain. It runs on Hermit (VPS) and the G6. Eric coordinates. Scrooge, Daffy, Howard, Donald, and Launchpad are workers under that brain, each tied to a machine or a lane.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/agents-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/agents-light.svg">
  <img alt="Hermes, the self-hosted brain, with Eric coordinating Scrooge, Daffy, Howard, Donald, and Launchpad" src="./assets/agents-dark.svg" width="100%">
</picture>

Send Hermes a comics title or a getcomics link and the G6 shelf updates. The workers stay in their lane; Hermes is the one that sees the whole board.

## System acronyms

| System | Stands for | What it actually is |
|---|---|---|
| **KXVN** | Kishy's eXtended Virtual Network | The whole stack — every domain, container, and service hanging off one point. |
| **HERMES** | The self-hosted agent | Brains for the stack, running on Hermit (VPS) and the G6. |
| **VAULT** | Video Acquisition and Unified Library Transport | Sonarr, Radarr, SABnzbd, Jellyfin, Prowlarr, qBittorrent, Seerr. Fetches, stores, serves. |
| **SHELF** | Self-hosted Hosting for Entertainment, Literature and Files | Kavita, Mylar3, and the comics signup bridge on the G6. |

## Catalog

Every live piece, as a short tile. A link means the door is public. Admin panels, downloaders, and tailnet-only hosts stay unlisted.

### Media and FTV

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-media-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-media-light.svg">
  <img alt="VAULT media" src="./assets/head-media-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/jellyfin.png" width="32" height="32" alt=""><br><strong>Jellyfin</strong><br>Main FTV library and playback.</td>
    <td width="33%" valign="top"><img src="./assets/icons/fladder.png" width="32" height="32" alt=""><br><strong>Fladder</strong><br>Branded Jellyfin client path.</td>
    <td width="33%" valign="top"><img src="./assets/icons/plex.png" width="32" height="32" alt=""><br><strong>Plex</strong><br>Second library face, with its own request path.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/seerr.png" width="32" height="32" alt=""><br><strong>Seerr</strong><br>Friend-facing request UI.</td>
    <td valign="top"><img src="./assets/icons/plexreq.png" width="32" height="32" alt=""><br><strong>Plex request</strong><br>Seerr path that feeds the Plex library.</td>
    <td valign="top"><img src="./assets/icons/notify.png" width="32" height="32" alt=""><br><strong>Request notify</strong><br>Pings the user when a request fills.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/sonarr.png" width="32" height="32" alt=""><br><strong>Sonarr</strong><br>TV brain. Tracks wanted episodes.</td>
    <td valign="top"><img src="./assets/icons/radarr.png" width="32" height="32" alt=""><br><strong>Radarr</strong><br>Movie twin of Sonarr.</td>
    <td valign="top"><img src="./assets/icons/prowlarr.png" width="32" height="32" alt=""><br><strong>Prowlarr</strong><br>One pane over every indexer.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/sabnzbd.png" width="32" height="32" alt=""><br><strong>SABnzbd</strong><br>Usenet client.</td>
    <td valign="top"><img src="./assets/icons/qbittorrent.png" width="32" height="32" alt=""><br><strong>qBittorrent</strong><br>Torrent sidecar.</td>
    <td valign="top"><img src="./assets/icons/bazarr.png" width="32" height="32" alt=""><br><strong>Bazarr</strong><br>Subtitles for Sonarr and Radarr.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/tdarr.png" width="32" height="32" alt=""><br><strong>Tdarr</strong><br>Transcode farm.</td>
    <td valign="top"><img src="./assets/icons/dispatcharr.png" width="32" height="32" alt=""><br><strong>Dispatcharr</strong><br>IPTV lists and streams on the G6.</td>
    <td valign="top"><img src="./assets/icons/iptv.png" width="32" height="32" alt=""><br><strong>Live TV</strong><br>Jellyfin IPTV instance and stream proxy.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/guide.png" width="32" height="32" alt=""><br><strong>Guide</strong><br>Channel guide and stream proxy on the G6.</td>
    <td valign="top"><img src="./assets/icons/starlite.png" width="32" height="32" alt=""><br><strong>Starlite relay</strong><br>Channel logos for live TV.</td>
    <td valign="top"><img src="./assets/icons/jfago.png" width="32" height="32" alt=""><br><strong>jfa-go</strong><br>Invites and password reset for Jellyfin.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/helpers.png" width="32" height="32" alt=""><br><strong>Account helpers</strong><br>Branding, Live TV new-user, password webhook.</td>
    <td valign="top"><img src="./assets/icons/discord.png" width="32" height="32" alt=""><br><strong>Jellyfin RPC</strong><br>Discord rich presence from playback.</td>
    <td valign="top"><img src="./assets/icons/discord.png" width="32" height="32" alt=""><br><strong>Presence bridge</strong><br>Headless Discord presence.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/brand/kxvn-block.png" width="32" height="32" alt=""><br><strong>KXVN Streams</strong><br>Streams site for the FTV library.</td>
    <td valign="top"><img src="./assets/icons/aiostreams.png" width="32" height="32" alt=""><br><strong>AIOStreams</strong><br>Streams addon behind KXVN Streams.</td>
    <td valign="top"><img src="./assets/icons/jellyfin.png" width="32" height="32" alt=""><br><strong>Media companion</strong><br>Easy media streaming companion.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/streamystats.png" width="32" height="32" alt=""><br><strong>Streamystats</strong><br>Watch stats, with local embeddings.</td>
    <td valign="top"><img src="./assets/icons/tracearr.png" width="32" height="32" alt=""><br><strong>Tracearr</strong><br>Session tracking.</td>
    <td valign="top"><img src="./assets/icons/crosswatch.png" width="32" height="32" alt=""><br><strong>Crosswatch</strong><br>Watch-history sync.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/swiparr.png" width="32" height="32" alt=""><br><strong>Swiparr</strong><br>Poster picking that queues titles.<br><a href="https://swipe.kxvn.io">swipe.kxvn.io</a></td>
    <td valign="top"><img src="./assets/icons/anchorr.png" width="32" height="32" alt=""><br><strong>Anchorr</strong><br>Discord request bot.</td>
    <td valign="top"><img src="./assets/icons/cast.png" width="32" height="32" alt=""><br><strong>Cast</strong><br>Cast control for playback.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/spotify.png" width="32" height="32" alt=""><br><strong>Spotify bridge</strong><br>Now-playing for the media widgets.</td>
    <td valign="top"><img src="./assets/icons/ftv-tile.png" width="32" height="32" alt=""><br><strong>Quick Stream</strong><br>One-tap watch pages.<br><a href="https://kxvn.io/ftvstream/">kxvn.io/ftvstream</a></td>
    <td valign="top"><img src="./assets/icons/moon.png" width="32" height="32" alt=""><br><strong>Moon</strong><br>Another public playback door onto Jellyfin.</td>
  </tr>
</table>

FTV Media is the user-facing library. Silo and Jellyfin share accounts, passwords, libraries, and watch history. Seerr uses Jellyfin authentication.

### Library and archives

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-library-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-library-light.svg">
  <img alt="Library and archives" src="./assets/head-library-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/immich.png" width="32" height="32" alt=""><br><strong>Immich</strong><br>Private photo and video library, with on-box ML.</td>
    <td width="33%" valign="top"><img src="./assets/icons/kavita.png" width="32" height="32" alt=""><br><strong>Kavita</strong><br>Comics and manga reader, plus OPDS.</td>
    <td width="33%" valign="top"><img src="./assets/icons/kavita.png" width="32" height="32" alt=""><br><strong>Comics signup</strong><br>Self-serve Kavita accounts.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/mylar.png" width="32" height="32" alt=""><br><strong>Mylar3</strong><br>Comic series automation. Downloads land on the shelf.</td>
    <td valign="top"><img src="./assets/icons/romm.png" width="32" height="32" alt=""><br><strong>RomM</strong><br>Retro library with metadata, browser play, and download.</td>
    <td valign="top"><img src="./assets/icons/jellyfin.png" width="32" height="32" alt=""><br><strong>Jellyfin retro</strong><br>Second Jellyfin. Local media plus the Wasabi mount.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/wasabi.png" width="32" height="32" alt=""><br><strong>Wasabi mount</strong><br>Cloud bucket behind the retro library.</td>
    <td valign="top"></td>
    <td valign="top"></td>
  </tr>
</table>

Immich is a private photo library, not a public gallery.

### Tools

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-tools-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-tools-light.svg">
  <img alt="Tools" src="./assets/head-tools-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/metube.png" width="32" height="32" alt=""><br><strong>MeTube</strong><br>yt-dlp downloads from a web UI.</td>
    <td width="33%" valign="top"><img src="./assets/icons/convertx.png" width="32" height="32" alt=""><br><strong>ConvertX</strong><br>File conversion.</td>
    <td width="33%" valign="top"><img src="./assets/icons/stirling-pdf.png" width="32" height="32" alt=""><br><strong>Stirling PDF</strong><br>Merge, split, OCR, redact, sign. Login-gated.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/zipline.png" width="32" height="32" alt=""><br><strong>Zipline</strong><br>Self-hosted file host.</td>
    <td valign="top"><img src="./assets/icons/pairdrop.png" width="32" height="32" alt=""><br><strong>PairDrop</strong><br>Local browser file drop.</td>
    <td valign="top"><img src="./assets/icons/filebrowser.png" width="32" height="32" alt=""><br><strong>Filebrowser</strong><br>Web UI for files on the box.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/snapotter.png" width="32" height="32" alt=""><br><strong>Snapotter</strong><br>Image tool on Hermit.</td>
    <td valign="top"></td>
    <td valign="top"></td>
  </tr>
</table>

### AI

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-ai-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-ai-light.svg">
  <img alt="AI" src="./assets/head-ai-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/hermes.png" width="32" height="32" alt=""><br><strong>Hermes</strong><br>The brains. Chat, shell, queues, and repairs.</td>
    <td width="33%" valign="top"><img src="./assets/crew/eric-icon.png" width="32" height="32" alt=""><br><strong>Eric</strong><br>Coordinator. Kishy talks to him.</td>
    <td width="33%" valign="top"><img src="./assets/icons/lobehub.png" width="32" height="32" alt=""><br><strong>LobeHub</strong><br>Self-hosted chat UI, with its own gateway.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/searxng.png" width="32" height="32" alt=""><br><strong>SearXNG</strong><br>Search backend for LobeHub.</td>
    <td valign="top"><img src="./assets/icons/ollama.png" width="32" height="32" alt=""><br><strong>Ollama</strong><br>Local models for Hermes on the G6.</td>
    <td valign="top"><img src="./assets/crew/scrooge-icon.png" width="32" height="32" alt=""><br><strong>Scrooge</strong><br>Desk worker on the main PC.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/crew/daffy-icon.png" width="32" height="32" alt=""><br><strong>Daffy</strong><br>Runs Hermit, the always-on VPS.</td>
    <td valign="top"><img src="./assets/crew/howard-icon.png" width="32" height="32" alt=""><br><strong>Howard</strong><br>Away worker on the MacBook.</td>
    <td valign="top"><img src="./assets/crew/donald-icon.png" width="32" height="32" alt=""><br><strong>Donald</strong><br>Home-server worker on the G6.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/crew/launchpad-icon.png" width="32" height="32" alt=""><br><strong>Launchpad</strong><br>Trading lane only. Returns a plan.</td>
    <td valign="top"></td>
    <td valign="top"></td>
  </tr>
</table>

### Sites and apps

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-sites-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-sites-light.svg">
  <img alt="Sites and apps" src="./assets/head-sites-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/brand/kxvn-graffiti.png" width="32" height="32" alt=""><br><strong>kxvn.io</strong><br>Splash page with audio, Discord, and Spotify.<br><a href="https://kxvn.io">kxvn.io</a></td>
    <td width="33%" valign="top"><img src="./assets/brand/shop-mark.png" width="32" height="32" alt=""><br><strong>KXVN Shop</strong><br>Custom prints from the P1S.</td>
    <td width="33%" valign="top"><img src="./assets/brand/mcu.svg" width="32" height="32" alt=""><br><strong>MCU dossier</strong><br>Doomsday field guide.<br><a href="https://mcu.kxvn.io">mcu.kxvn.io</a></td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/docs.png" width="32" height="32" alt=""><br><strong>Docs</strong><br>Documentation hub.<br><a href="https://docs.kxvn.io">docs.kxvn.io</a></td>
    <td valign="top"><img src="./assets/icons/headroom.png" width="32" height="32" alt=""><br><strong>Headroom</strong><br>Usage dashboard.</td>
    <td valign="top"><img src="./assets/icons/opengym.png" width="32" height="32" alt=""><br><strong>Gym</strong><br>opengym training app.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/wishlist.png" width="32" height="32" alt=""><br><strong>Wishlist</strong><br>Public wishlist.</td>
    <td valign="top"><img src="./assets/icons/sign.png" width="32" height="32" alt=""><br><strong>Sign</strong><br>Signing app.</td>
    <td valign="top"><img src="./assets/icons/cs2.png" width="32" height="32" alt=""><br><strong>CS2</strong><br>Static CS2 site.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/calc.png" width="32" height="32" alt=""><br><strong>Calc</strong><br>Calculator site.</td>
    <td valign="top"><img src="./assets/icons/vision.png" width="32" height="32" alt=""><br><strong>Vision</strong><br>Vision site.</td>
    <td valign="top"><img src="./assets/icons/ui.png" width="32" height="32" alt=""><br><strong>UI</strong><br>Interface kit.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/projects.png" width="32" height="32" alt=""><br><strong>Projects</strong><br>Public projects site.</td>
    <td valign="top"><img src="./assets/icons/business.png" width="32" height="32" alt=""><br><strong>Business</strong><br>Business site.</td>
    <td valign="top"><img src="./assets/icons/quicklinks.png" width="32" height="32" alt=""><br><strong>FTV Quick Stream</strong><br>Watch listing with the newer stream UI.<br><a href="https://kxvn.io/ftvstream/">kxvn.io/ftvstream</a></td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/nothing.png" width="32" height="32" alt=""><br><strong>Nothing</strong><br>Static site served from the G6.</td>
    <td valign="top"><img src="./assets/icons/gev.png" width="32" height="32" alt=""><br><strong>GEV</strong><br>App published from the G6.</td>
    <td valign="top"></td>
  </tr>
</table>

### Home and print

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-home-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-home-light.svg">
  <img alt="Home and print" src="./assets/head-home-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/home-assistant.png" width="32" height="32" alt=""><br><strong>Home Assistant</strong><br>Lights, switches, scenes, and the printer stack.</td>
    <td width="33%" valign="top"><img src="./assets/icons/mosquitto.png" width="32" height="32" alt=""><br><strong>Mosquitto</strong><br>MQTT into Home Assistant.</td>
    <td width="33%" valign="top"><img src="./assets/icons/bambu-lab.png" width="32" height="32" alt=""><br><strong>Bambu P1S</strong><br>The printer behind the shop.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/printwatch.png" width="32" height="32" alt=""><br><strong>Print watcher</strong><br>Print-end alerts from the P1S.</td>
    <td valign="top"><img src="./assets/icons/discord.png" width="32" height="32" alt=""><br><strong>Print log</strong><br>Discord log of finished prints.</td>
    <td valign="top"><img src="./assets/icons/bambu-lab.png" width="32" height="32" alt=""><br><strong>Camera bridge</strong><br>Camera and MQTT events forwarded to Home Assistant.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/flipper.png" width="32" height="32" alt=""><br><strong>Flipper bridge</strong><br>Flipper Zero events into Home Assistant.</td>
    <td valign="top"></td>
    <td valign="top"></td>
  </tr>
</table>

### Monitoring and infra

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-ops-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-ops-light.svg">
  <img alt="Ops and monitoring" src="./assets/head-ops-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/uptime-kuma.png" width="32" height="32" alt=""><br><strong>Uptime Kuma</strong><br>Health monitor.</td>
    <td width="33%" valign="top"><img src="./assets/icons/beszel.png" width="32" height="32" alt=""><br><strong>Beszel</strong><br>Host metrics. The G6 agent reports to the hub.</td>
    <td width="33%" valign="top"><img src="./assets/icons/glances.png" width="32" height="32" alt=""><br><strong>Glances</strong><br>Live host metrics.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/grafana.png" width="32" height="32" alt=""><br><strong>Grafana</strong><br>Charts over the host metrics.</td>
    <td valign="top"><img src="./assets/icons/plausible.png" width="32" height="32" alt=""><br><strong>Plausible</strong><br>Site analytics.</td>
    <td valign="top"><img src="./assets/icons/glance.png" width="32" height="32" alt=""><br><strong>Glance</strong><br>Personal home dashboard.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/homarr.png" width="32" height="32" alt=""><br><strong>Homarr</strong><br>Second personal dashboard.</td>
    <td valign="top"><img src="./assets/icons/ntfy.png" width="32" height="32" alt=""><br><strong>ntfy</strong><br>Push for jobs, watchers, and watchdogs.</td>
    <td valign="top"><img src="./assets/icons/livekit.png" width="32" height="32" alt=""><br><strong>LiveKit</strong><br>Voice and video for Hermes sessions.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/backblaze.png" width="32" height="32" alt=""><br><strong>B2 backups</strong><br>rclone copies off to Backblaze B2.</td>
    <td valign="top"><img src="./assets/icons/rclone.png" width="32" height="32" alt=""><br><strong>rclone</strong><br>Object-storage mounts for media and backups.</td>
    <td valign="top"><img src="./assets/icons/syncthing.png" width="32" height="32" alt=""><br><strong>Syncthing</strong><br>File sync across devices.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/sunshine.png" width="32" height="32" alt=""><br><strong>Sunshine</strong><br>Game and desktop streaming from the G6.</td>
    <td valign="top"><img src="./assets/icons/adguard-home.png" width="32" height="32" alt=""><br><strong>AdGuard Home</strong><br>LAN DNS filtering on the G6.</td>
    <td valign="top"><img src="./assets/icons/watchtower.png" width="32" height="32" alt=""><br><strong>Watchtower</strong><br>Nightly container updates on the G6.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/nginx.png" width="32" height="32" alt=""><br><strong>nginx</strong><br>Public edge and wildcard TLS on Hermit.</td>
    <td valign="top"><img src="./assets/icons/caddy.png" width="32" height="32" alt=""><br><strong>Caddy</strong><br>Fronts the internal dashboard stack.</td>
    <td valign="top"><img src="./assets/icons/tailscale.png" width="32" height="32" alt=""><br><strong>Tailscale</strong><br>Joins Hermit, the G6, and the desk machines.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/samba.png" width="32" height="32" alt=""><br><strong>Samba</strong><br>LAN file share.</td>
    <td valign="top"><img src="./assets/icons/floppy.png" width="32" height="32" alt=""><br><strong>Floppy</strong><br>Small storage helper on Hermit.</td>
    <td valign="top"><img src="./assets/icons/diagram.png" width="32" height="32" alt=""><br><strong>Homelab diagram</strong><br>Internal map of the stack.</td>
  </tr>
  <tr>
    <td valign="top"><img src="./assets/icons/rackpeek.png" width="32" height="32" alt=""><br><strong>RackPeek</strong><br>Rack and host overview.</td>
    <td valign="top"><img src="./assets/icons/twindesk.png" width="32" height="32" alt=""><br><strong>TwinDesk</strong><br>File and clipboard continuity with the PC and iPhone.</td>
    <td valign="top"></td>
  </tr>
</table>

### Trading

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/head-trade-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/head-trade-light.svg">
  <img alt="Trading" src="./assets/head-trade-dark.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="33%" valign="top"><img src="./assets/icons/trades.png" width="32" height="32" alt=""><br><strong>KXVN Trades</strong><br>Paper-mode research. Returns a plan.</td>
    <td width="33%" valign="top"><img src="./assets/icons/legend.png" width="32" height="32" alt=""><br><strong>Legend desk</strong><br>Mirror of the legend trading desk.</td>
    <td width="33%" valign="top"><img src="./assets/icons/solana.png" width="32" height="32" alt=""><br><strong>Solana desk</strong><br>Paper desk and its dashboard.</td>
  </tr>
</table>

Launchpad owns this lane. The desks stay high level here: research and a plan.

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

FTV Media, web playback, Fladder, and the native apps all land on Jellyfin. Invites and password resets go through jfa-go. Live TV is assembled on the G6, then served through Jellyfin.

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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/map-ops-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/map-ops-light.svg">
  <img alt="Monitoring, notifications, and Home Assistant" src="./assets/map-ops-dark.svg" width="100%">
</picture>

## Public entry points

These links are safe to open. Admin panels, downloaders, and tailnet-only hosts stay unlisted.

| Public link | What it does |
|---|---|
| [kxvn.io](https://kxvn.io) | Landing page. |
| [kxvn.io/ftvstream](https://kxvn.io/ftvstream/) | FTV Quick Stream. |
| [swipe.kxvn.io](https://swipe.kxvn.io) | Swipe. Login-gated, viewer-only. |
| [mcu.kxvn.io](https://mcu.kxvn.io) | MCU dossier. |
| [docs.kxvn.io](https://docs.kxvn.io) | Documentation hub. |

A static cover for this repo also lives in [`index.html`](./index.html).

## Recent changes

- **2026-09-30** — KXVN Comics launched. Send Hermes a getcomics link or a title and the G6 shelf updates.
- **2026-09-18** — FTV Quick Stream launched.
- **2026-08-15** — FTV Media accounts synchronized across Silo, Jellyfin, Seerr, and Discord.
- **2026-08-13** — Discord bot `/media` and `/stat` dashboard.
- **2026-08-12** — Unified notifications. Jellyseerr updated to v3.4.1.

## Repos

| Repo | Visibility | Notes |
|---|---|---|
| [kishyxd/projects](https://github.com/kishyxd/projects) | Public | This cover. |
| [kishyxd/ftv-plezy](https://github.com/kishyxd/ftv-plezy) | Public | FTV client for FTV Media. |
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
