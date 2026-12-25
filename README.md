<div align="center">

<img src="design/out/kebato-tv-logo-512.png" width="120" alt="ZoneID TV logo">

# ZoneID TV

**Turn an old laptop into a fast, remote-controlled Smart TV.**

![Debian 13](https://img.shields.io/badge/Debian-13_trixie-A81D33?logo=debian&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-Bash-4EAA25?logo=gnubash&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue)
![Languages](https://img.shields.io/badge/UI-UZ%20%7C%20RU%20%7C%20EN-informational)

English · [O'zbekcha](README.uz.md) · [Русский](README.ru.md)

</div>

<p align="center">
  <img src="docs/screenshots/home.jpg" width="48%" alt="Home screen">
  <img src="docs/screenshots/about.jpg" width="48%" alt="About screen">
</p>

## Overview

ZoneID TV is a lightweight Smart TV environment for **Debian 13**. It boots straight into a
10-foot, remote-friendly launcher (no desktop, no mouse), so an old laptop connected over HDMI
behaves like a purpose-built TV box.

## Features

| | |
|---|---|
| **YouTube TV** | TV-style interface, 720p, hardware-accelerated H.264 |
| **Movies** | One-button access to uzmovi.com |
| **Wi-Fi & Bluetooth** | Full menus operated with a plain TV remote (iwd, BlueZ) |
| **HDMI** | Picture and sound switch to the TV automatically on connect; the laptop panel turns off |
| **Sleep mode** | Remote Power button suspends once, any key wakes it |
| **On-screen keyboard** | Opens automatically when a text field gets focus |
| **Launcher** | Two-row grid, clock/date, weather (Open-Meteo, no API key) |
| **Languages** | Uzbek, Russian, English, switchable system-wide |
| **Boot splash** | Custom Plymouth theme |

## Stack

Debian 13 · Xorg · Openbox · GTK 3 (Python) · Chromium · PipeWire · iwd · BlueZ · Onboard · Plymouth

## Repository layout

```
bin/          Launcher, settings, Wi-Fi, Bluetooth, sound, display, backup and self-test scripts
youtube-ext/  Chromium extension (H.264 filter, hidden cursor, on-screen keyboard trigger)
design/       Logo, splash, wallpaper, Plymouth theme and the asset generator
docs/
  report/       Project report (PDF: uz / ru / en, HTML)
  screenshots/  Photos taken from the TV
  system/       Package list, remote key map, service changes
```

## Installation

```bash
# 1. Install packages (see docs/system/packages-manual.txt for the full list)
sudo apt install openbox xorg chromium iwd onboard plymouth python3-gi gir1.2-gtk-3.0 \
                 pipewire-pulse bluez

# 2. Get the project
git clone https://github.com/o1bragimov/zoneid-tv.git ~/kebato-tv

# 3. Verify the setup (read-only)
~/kebato-tv/bin/kebato-selftest
```

Then connect to Wi-Fi from the TV menu and sign in to YouTube.
Scripts keep the internal name `kebato` for historical reasons; the product name is **ZoneID TV**.

## Usage

| Script | Purpose |
|---|---|
| `bin/kebato-session` | Session loop: opens the launcher, reopens it when an app closes |
| `bin/tv-launcher` | Main launcher |
| `bin/tv-settings` | Language, cursor size, weather location |
| `bin/tv-wifi`, `bin/tv-bluetooth`, `bin/tv-sound` | Remote-controlled system menus |
| `bin/tv-display` | HDMI/DP hot-plug handling |
| `bin/kebato-selftest` | Final self-check, changes nothing |
| `bin/kebato-backup`, `bin/kebato-usb-backup` | Settings and full USB backup |
| `bin/kebato-wifi-revert`, `bin/kebato-boot-revert` | Roll back Wi-Fi stack / boot splash |

The tested remote (**G10S**) key map is in [`docs/system/remote-keys-G10S.txt`](docs/system/remote-keys-G10S.txt).

## Screenshots

<p align="center">
  <img src="docs/screenshots/splash.jpg" width="32%" alt="Boot splash">
  <img src="docs/screenshots/keyboard.jpg" width="32%" alt="On-screen keyboard">
  <img src="docs/screenshots/home.jpg" width="32%" alt="Home">
</p>

## Security & privacy

Passwords, Wi-Fi keys and browser cookies are never stored in this repository. `kebato-usb-backup`
deliberately excludes them. Wi-Fi passwords are handled by `iwd` only. See [SECURITY.md](SECURITY.md).

## Contributing

Issues and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).
Release history: [CHANGELOG.md](CHANGELOG.md).

## Author

**Otabek Ibragimov**, Intelligent Systems Engineer, Full-Stack / Backend · Khorezm, Uzbekistan
**ZONEID, Digital Projects Lab** · [zoneid.uz](https://zoneid.uz)

## License

[MIT](LICENSE) © 2026 Otabek Ibragimov / ZONEID
