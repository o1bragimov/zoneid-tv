<div align="center">

<img src="design/out/kebato-tv-logo-512.png" width="120" alt="ZoneID TV logo">

# ZoneID TV

**Превратите старый ноутбук в быстрый Smart TV с управлением пультом.**

[English](README.md) · [O'zbekcha](README.uz.md) · Русский

</div>

<p align="center">
  <img src="docs/screenshots/home.jpg" width="48%" alt="Главный экран">
  <img src="docs/screenshots/about.jpg" width="48%" alt="О системе">
</p>

## Описание

ZoneID TV: лёгкая среда Smart TV для **Debian 13**. Система загружается сразу в лаунчер для пульта,
без рабочего стола и мыши. Старый ноутбук, подключённый по HDMI, работает как готовая ТВ-приставка.

## Возможности

- **YouTube TV**: интерфейс для телевизора, 720p, аппаратное ускорение (H.264)
- **Кино**: uzmovi.com одной кнопкой
- **Wi-Fi и Bluetooth**: меню, управляемые обычным ТВ-пультом
- **HDMI**: при подключении изображение и звук переключаются автоматически, экран ноутбука гаснет
- **Спящий режим**: Power на пульте усыпляет, повторное нажатие будит
- **Виртуальная клавиатура**: открывается сама в поле ввода
- **Лаунчер**: часы, дата, погода (Open-Meteo, без ключа)
- **Языки**: O'zbekcha, Русский, English (для всей системы)

## Стек

Debian 13 · Xorg · Openbox · GTK 3 (Python) · Chromium · PipeWire · iwd · BlueZ · Onboard · Plymouth

## Установка

```bash
sudo apt install openbox xorg chromium iwd onboard plymouth python3-gi gir1.2-gtk-3.0 pipewire-pulse bluez
git clone https://github.com/o1bragimov/zoneid-tv.git ~/kebato-tv
~/kebato-tv/bin/kebato-selftest      # проверка (ничего не меняет)
```

Полный список пакетов: [`docs/system/packages-manual.txt`](docs/system/packages-manual.txt).
Затем подключитесь к Wi-Fi из меню ТВ и войдите в аккаунт YouTube.

## Безопасность

Пароли, ключи Wi-Fi и cookie браузера в репозиторий не попадают. Подробнее: [SECURITY.md](SECURITY.md).

## Автор

**Отабек Ибрагимов**: инженер интеллектуальных систем, Full-Stack / Backend · Хорезм, Узбекистан
**ZONEID, Digital Projects Lab** · [zoneid.uz](https://zoneid.uz)

## Лицензия

[MIT](LICENSE)
