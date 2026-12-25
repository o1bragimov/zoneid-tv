# ZoneID TV

**UZ:** Eski noutbukni to'laqonli Smart TV ga aylantiradigan yengil va tezkor tizim (Debian 13).
**RU:** Лёгкая и быстрая система, превращающая старый ноутбук в полноценный Smart TV (Debian 13).
**EN:** A lightweight, fast system that turns an old laptop into a full Smart TV (Debian 13).

![Home](docs/screenshots/home-screen.jpg)

## Imkoniyatlar / Features
- YouTube TV: televizor interfeysi, 720p, apparat tezlashtirish (H.264)
- Kino: uzmovi.com bir tugma bilan
- Wi-Fi va Bluetooth: to'liq pult bilan boshqariladigan menyu
- HDMI: ulansa tasvir va ovoz avtomatik o'tadi
- Uyqu rejimi: pultdagi Power bir marta uxlatadi, qayta bosish uyg'otadi
- Virtual klaviatura yozuv maydonida o'zi ochiladi
- Til: UZ / RU / EN

## Texnologiyalar
Debian 13 · Xorg · Openbox · Flex Launcher · Chromium · PipeWire · iwd · GTK3 (Python)

## Tarkibi
| Papka | Nima |
|---|---|
| `bin/` | Launcher, sozlamalar, Wi-Fi, Bluetooth, ovoz, ob-havo, zaxira skriptlari |
| `youtube-ext/` | YouTube TV Chromium kengaytmasi |
| `design/` | Logo, splash, fon, Plymouth mavzusi |
| `docs/hisobot/` | Hisobot (PDF uz/ru/en, HTML) |
| `docs/screenshots/` | TV ekranidan suratlar |
| `docs/paketlar-qolda-ornatilgan.txt` | Qo'lda o'rnatilgan paketlar |

## O'rnatish (yangi Debian 13 ga)
1. `sudo apt install $(cat docs/paketlar-qolda-ornatilgan.txt)`
2. Bu reponi `~/kebato-tv` ga nusxalang.
3. Wi-Fi ga ulaning va YouTube akkauntiga kiring.

## Pult (G10S)
Aniqlangan tugmalar: `pult-tugmalari.txt`.

## Screenshots
| | |
|---|---|
| ![](docs/screenshots/about-screen-1.jpg) | ![](docs/screenshots/virtual-keyboard.jpg) |
| ![](docs/screenshots/splash.jpg) | ![](docs/screenshots/about-screen-wide.jpg) |

## Muallif
Otabek Ibragimov: ZONEID, Digital Projects Lab, [zoneid.uz](https://zoneid.uz)

> Eslatma: parollar, Wi-Fi kalitlari va brauzer cookie repoga kiritilmagan.
