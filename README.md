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
| [Telegram Archive](https://github.com/GeiserX/Telegram-Archive) | `drumsergio/telegram-archive` | Automated Telegram message & media backup |
| [Telegram Archive Viewer](https://github.com/GeiserX/Telegram-Archive) | `drumsergio/telegram-archive-viewer` | Web viewer for Telegram Archive backups |
| [Duplicacy CLI Cron](https://github.com/GeiserX/duplicacy-cli-cron) | `drumsergio/duplicacy-cli-cron` | Duplicacy CLI with cron-scheduled S3 backups |
| [Audio Transcode Watcher](https://github.com/GeiserX/audio-transcode-watcher) | `drumsergio/audio-transcoder` | FFmpeg audio transcoding (FLAC to ALAC/MP3/AAC) |
| [CashPilot](https://github.com/GeiserX/CashPilot) | `drumsergio/cashpilot` | Passive income orchestrator (UI) |
| [CashPilot Worker](https://github.com/GeiserX/CashPilot) | `drumsergio/cashpilot-worker` | Passive income container manager (worker) |
| [CashPilot Socket Proxy](https://github.com/GeiserX/CashPilot) | `codeswhat/sockguard` | Filtered Docker socket for the CashPilot worker (install before the worker) |
| [Way-CMS](https://github.com/GeiserX/Way-CMS) | `drumsergio/way-cms` | Static website CMS with live editor |
| [Paperless Telegram Bot](https://github.com/GeiserX/paperless-telegram-bot) | `drumsergio/paperless-telegram-bot` | Telegram bot for Paperless-NGX |
| [Quality Gate Encoder](https://github.com/GeiserX/quality-gate-encoder) (formerly Jellyfin Encoder) | `drumsergio/quality-gate-encoder` | Video transcoding for Jellyfin with HW acceleration |
| [Nginx Mailer](https://github.com/GeiserX/nginx-mailer) | `drumsergio/nginx-mailer` | Static sites with SMTP contact form |
| [Telegram Delay Channel Cloner](https://github.com/GeiserX/telegram-delay-channel-cloner) (archived) | `drumsergio/telegram-delay-channel-cloner` | Delayed Telegram channel relay bot |
| [LynxPrompt](https://github.com/GeiserX/LynxPrompt) | `drumsergio/lynxprompt` | AI config management platform |
| [Telegram slskd Local Bot](https://github.com/GeiserX/telegram-slskd-local-bot) | `drumsergio/telegram-slskd-local-bot` | Telegram bot for Soulseek/slskd music |
| [Jellyfin Telegram Channel Sync](https://github.com/GeiserX/jellyfin-telegram-channel-sync) | `drumsergio/jellytelegram-sync` | Sync Jellyfin user access with Telegram |
| [vettarr](https://github.com/GeiserX/vettarr) | `drumsergio/vettarr` | Media request triage: rules, review, delivery to qBittorrent, Radarr, Sonarr or Seerr (replaces Media Triage) |
| [Pumperly](https://github.com/GeiserX/Pumperly) | `drumsergio/pumperly` | Fuel price & EV route planner |
| [Duplicacy Exporter](https://github.com/GeiserX/duplicacy-exporter) | `ghcr.io/geiserx/duplicacy-exporter` | Prometheus exporter for Duplicacy metrics |
| [Wayback-Diff](https://github.com/GeiserX/Wayback-Diff) (formerly Website-Diff) | `drumsergio/website-diff` | Web page comparison with Wayback Machine support |
| [Web Mirror](https://github.com/GeiserX/web-mirror) | `drumsergio/web-mirror` | Mirror webpages for offline access |
| [akou](https://github.com/GeiserX/akou) | `drumsergio/akou` | Self-hosted transcription server with speaker labels and an OpenAI-compatible endpoint |

## Support this project

**Disclosure.** The links in the list below are affiliate links: if you sign up through them, the maintainer earns a commission at no extra cost to you.

- [Hostinger VPS](https://www.hostinger.com/vps-hosting?REFERRALCODE=ZETQINFOOMAB): 20% off your first plan with code `ZETQINFOOMAB`, for a VPS for the same containers when they need to run off your Unraid box.
- [Railway](https://railway.com?referralCode=QfZlHJ): $20 of starter credit when you move to a paid plan, to run one of these images with no server to look after.
- [pCloud](https://partner.pcloud.com/r/159820): encrypted cloud storage for off-site copies of your appdata backups (up to 10 GB free).
- [Seeed Studio](https://www.seeedstudio.com/?ref=z9chjIn): mini PCs and single-board computers for a small home server. Its referral promotions vary and are not always on.

See every offer and more ways to support GeiserX at [geiserx.github.io/referrals](https://geiserx.github.io/referrals/).

[CashPilot](https://github.com/GeiserX/CashPilot) is a self-hosted dashboard that runs passive-income apps on hardware you already have. What it earns depends on your country, ISP and hardware. Its sign-up links are referral links that also support these projects.

A star on GitHub helps other people find the project. You can also back the work on [GitHub Sponsors](https://github.com/sponsors/geiserx), [Patreon](https://www.patreon.com/geiser) or [Buy Me a Coffee](https://www.buymeacoffee.com/geiser).

## License

[GPL-3.0-or-later](LICENSE)
