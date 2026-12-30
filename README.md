<p align="center">
  <img src="docs/images/banner.svg" alt="Docker Templates" width="900"/>
</p>

# Unraid Docker Templates

<p><a href="LICENSE"><img src="https://img.shields.io/github/license/GeiserX/docker-templates?style=flat-square" alt="License"></a></p>

Unraid Community Applications templates for the [drumsergio](https://hub.docker.com/u/drumsergio) Docker images. Add the repository once and every image below installs from the Apps tab.

## Quick start

In Unraid open Apps, Settings, and add this URL under Template repositories:

```
https://github.com/GeiserX/docker-templates
```

## Templates

| Template | Image | Description |
|----------|-------|-------------|
| [GenieACS](https://github.com/GeiserX/genieacs-container) | `drumsergio/genieacs` | TR-069 (CWMP) Auto Configuration Server |
| [Archive-TG](https://github.com/GeiserX/Archive-TG) | `drumsergio/telegram-archive` | Automated Telegram message & media backup |
| [Archive-TG Viewer](https://github.com/GeiserX/Archive-TG) | `drumsergio/telegram-archive-viewer` | Web viewer for Archive-TG backups |
| [Duplicacy CLI Cron](https://github.com/GeiserX/duplicacy-cli-cron) | `drumsergio/duplicacy-cli-cron` | Duplicacy CLI with cron-scheduled S3 backups |
| [Audio Transcode Watcher](https://github.com/GeiserX/audio-transcode-watcher) | `drumsergio/audio-transcoder` | FFmpeg audio transcoding (FLAC to ALAC/MP3/AAC) |
| [CashPilotClub](https://github.com/GeiserX/CashPilot) | `drumsergio/cashpilot` | Passive income orchestrator (UI) |
| [CashPilotClub Worker](https://github.com/GeiserX/CashPilot) | `drumsergio/cashpilot-worker` | Passive income container manager (worker) |
| [CashPilotClub Socket Proxy](https://github.com/GeiserX/CashPilot) | `drumsergio/cashpilot-socket-proxy` | Filtered Docker socket for the CashPilotClub worker (install before the worker) |
| [Way-CMS](https://github.com/GeiserX/Way-CMS) | `drumsergio/way-cms` | Editor for the files of a static website, with live preview |
| [Paperless Telegram Bot](https://github.com/GeiserX/paperless-telegram-bot) | `drumsergio/paperless-telegram-bot` | Telegram bot for Paperless-NGX |
| [Quality Gate Encoder](https://github.com/GeiserX/quality-gate-encoder) (formerly Jellyfin Encoder) | `drumsergio/quality-gate-encoder` | Video transcoding for Jellyfin with HW acceleration |
| [Nginx Mailer](https://github.com/GeiserX/nginx-mailer) | `drumsergio/nginx-mailer` | Static sites with SMTP contact form |
| [Telegram Delay Channel Cloner](https://github.com/GeiserX/telegram-delay-channel-cloner) (archived) | `drumsergio/telegram-delay-channel-cloner` | Delayed Telegram channel relay bot |
| [LynxPrompt](https://github.com/GeiserX/LynxPrompt) | `drumsergio/lynxprompt` | AI config management platform |
| [Telegram slskd Local Bot](https://github.com/GeiserX/telegram-slskd-local-bot) | `drumsergio/telegram-slskd-local-bot` | Telegram bot for Soulseek/slskd music |
| [Jellyfin Telegram Channel Sync](https://github.com/GeiserX/jellyfin-telegram-channel-sync) | `drumsergio/jellyfin-telegram-channel-sync` | Sync Jellyfin user access with Telegram |
| [vettarr](https://github.com/GeiserX/vettarr) | `drumsergio/vettarr` | Checks Seerr requests for films and series against your household's rules, then approves, declines or asks you (replaces Media Triage) |
| [Pumperly](https://github.com/GeiserX/Pumperly) | `drumsergio/pumperly` | Fuel price & EV route planner |
| [Duplicacy Exporter](https://github.com/GeiserX/duplicacy-exporter) | `drumsergio/duplicacy-exporter` | Prometheus exporter for Duplicacy metrics |
| [Wayback-Diff](https://github.com/GeiserX/Wayback-Diff) (formerly Website-Diff) | `drumsergio/wayback-diff` | Web page comparison with Wayback Machine support |
| [Web Mirror](https://github.com/GeiserX/web-mirror) | `drumsergio/web-mirror` | Script to save a website for offline reading; you edit it for your site |
| [akou](https://github.com/GeiserX/akou) | `drumsergio/akou` | Self-hosted transcription server with speaker labels and an OpenAI-compatible endpoint |

## Useful tools & discounts

These pair well with the templates, on your own Unraid server or somewhere else:

- **[Unraid](https://unraid.net/pricing?via=b4de8c)** — the NAS and Docker/VM OS these templates are built for; add this repository once and every image installs from the Community Applications tab.
- **[Hostinger VPS](https://www.hostinger.com/vps-hosting?REFERRALCODE=ZETQINFOOMAB)** — a Docker-ready Linux VPS for the same containers; **up to 20% off** your first 12+ month plan (code `ZETQINFOOMAB`).
- **[Webdock](https://webdock.io/?via=d447af)** — EU-hosted VPS servers for a small Docker host.
- **[Railway](https://railway.com?referralCode=QfZlHJ)** — run one of these images with no server to look after; **$20 credit** when you upgrade to a paid plan.
- **[CashPilotClub](https://github.com/GeiserX/CashPilot)** — another project by the same author: a self-hosted dashboard that puts idle homelab hardware to work.
- More tools and discounts across GeiserX projects: **[geiserx.github.io/referrals](https://geiserx.github.io/referrals/)**.

<sub>Some links above may be affiliate links — if you use them, the author may earn a small commission at no extra cost to you, which helps keep this project maintained. Direct support: [GitHub Sponsors](https://github.com/sponsors/geiserx) · [Buy Me a Coffee](https://www.buymeacoffee.com/geiser).</sub>

## License

[GPL-3.0-or-later](LICENSE)
