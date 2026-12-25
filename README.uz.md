<div align="center">

<img src="design/out/kebato-tv-logo-512.png" width="120" alt="ZoneID TV logo">

# ZoneID TV

**Eski noutbukni to'laqonli, pult bilan boshqariladigan Smart TV ga aylantiring.**

[English](README.md) · O'zbekcha · [Русский](README.ru.md)

</div>

<p align="center">
  <img src="docs/screenshots/home.jpg" width="48%" alt="Bosh ekran">
  <img src="docs/screenshots/about.jpg" width="48%" alt="Haqida">
</p>

## Tavsif

ZoneID TV: **Debian 13** uchun yengil Smart TV muhiti. Tizim ish stolisiz, sichqonchasiz, to'g'ridan-to'g'ri
pult bilan boshqariladigan launcher'ga yuklanadi. HDMI orqali ulangan eski noutbuk tayyor TV-box kabi ishlaydi.

## Imkoniyatlar

- **YouTube TV**: televizor interfeysi, 720p, apparat tezlashtirish (H.264)
- **Kino**: uzmovi.com bir tugma bilan
- **Wi-Fi va Bluetooth**: oddiy TV pulti bilan boshqariladigan menyu
- **HDMI**: ulansa tasvir va ovoz avtomatik o'tadi, noutbuk ekrani o'chadi
- **Uyqu rejimi**: pultdagi Power bir marta uxlatadi, qayta bosish uyg'otadi
- **Virtual klaviatura**: yozuv maydonida o'zi ochiladi
- **Launcher**: soat, sana, ob-havo (Open-Meteo, kalitsiz)
- **Til**: O'zbekcha, Русский, English (butun tizim bo'yicha)

## Texnologiyalar

Debian 13 · Xorg · Openbox · GTK 3 (Python) · Chromium · PipeWire · iwd · BlueZ · Onboard · Plymouth

## O'rnatish

```bash
sudo apt install openbox xorg chromium iwd onboard plymouth python3-gi gir1.2-gtk-3.0 pipewire-pulse bluez
git clone https://github.com/o1bragimov/zoneid-tv.git ~/kebato-tv
~/kebato-tv/bin/kebato-selftest      # tekshiruv (hech narsani o'zgartirmaydi)
```

To'liq paketlar ro'yxati: [`docs/system/packages-manual.txt`](docs/system/packages-manual.txt).
So'ng TV menyusidan Wi-Fi ga ulaning va YouTube akkauntiga kiring.

## Xavfsizlik

Parollar, Wi-Fi kalitlari va brauzer cookie repoga kiritilmagan. Batafsil: [SECURITY.md](SECURITY.md).

## Muallif

**Otabek Ibragimov**: Intellektual tizimlar muhandisi, Full-Stack / Backend · Xorazm, O'zbekiston
**ZONEID, Digital Projects Lab** · [zoneid.uz](https://zoneid.uz)

## Litsenziya

[MIT](LICENSE)
