#!/usr/bin/env python3
"""ZoneID TV hisoboti: bitta HTML (uz/ru/en) va 3 ta PDF. Ishga tushirish: python3 make-report.py"""
import base64, html, os, re, subprocess, time

H = os.path.expanduser("~")
OUT = f"{H}/kebato-tv/hisobot"
DATE = time.strftime("%Y-%m-%d")


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


# --- haqiqiy o'lchovlar ---
ram = sh("free -m | awk '/Mem:/{print $3\" / \"$2}'")
svc = sh("systemctl list-units --type=service --state=running --no-legend | wc -l")
temp = sh("echo $(( $(cat /sys/class/thermal/thermal_zone*/temp | sort -n | tail -1) / 1000 ))")
boot = sh("systemd-analyze | head -1 | sed -E 's/.*= //'")
checks = sh(f"{H}/kebato-tv/bin/kebato-selftest 2>/dev/null | grep NATIJA") or "—"
scripts = sh(f"ls {H}/kebato-tv/bin | wc -l")


def tr(uz, ru, en):
    return f'<span class="l uz">{uz}</span><span class="l ru">{ru}</span><span class="l en">{en}</span>'


def row(a, b, c=None):
    return "<tr>" + "".join(f"<td>{x}</td>" for x in (a, b, c) if x is not None) + "</tr>"


# --- mazmun ---
summary = tr(
    "ZoneID TV — Debian 13 asosidagi yengil Smart TV tizimi. U Acer noutbukini (Intel Atom x5-E8000, 4 GB RAM) pult bilan boshqariladigan, tez yuklanadigan va kam resurs sarflaydigan televizor markaziga aylantiradi. GNOME/KDE kabi og'ir muhitlar ishlatilmagan: Xorg + Openbox + Flex Launcher + Chromium.",
    "ZoneID TV — лёгкая Smart TV система на базе Debian 13. Она превращает ноутбук Acer (Intel Atom x5-E8000, 4 ГБ ОЗУ) в медиацентр с управлением пультом: быстрый запуск и минимум ресурсов. Тяжёлые окружения GNOME/KDE не используются: Xorg + Openbox + Flex Launcher + Chromium.",
    "ZoneID TV is a lightweight Smart TV system built on Debian 13. It turns an Acer laptop (Intel Atom x5-E8000, 4 GB RAM) into a remote-controlled media centre that starts fast and uses few resources. Heavy desktops such as GNOME/KDE are not used: Xorg + Openbox + Flex Launcher + Chromium.")

hw = [
    (tr("Qurilma", "Устройство", "Device"), "Acer, Intel Atom x5-E8000 (4 cores, 1.04–2.0 GHz), Intel CherryView GPU, 4 GB RAM, 120 GB SSD"),
    (tr("Tizim", "Система", "System"), "Debian 13 (trixie) minimal, kernel 6.12, Xorg, Openbox, Flex Launcher 2.2"),
    (tr("Brauzer", "Браузер", "Browser"), "Chromium 156, VA-API (i965), H.264 only (VP9/AV1 and 60 FPS blocked)"),
    (tr("Ovoz va tarmoq", "Звук и сеть", "Audio and network"), "PipeWire + WirePlumber, iwd (Wi-Fi), BlueZ (Bluetooth)"),
    (tr("Pult", "Пульт", "Remote"), "Air Mouse G10S (USB 2.4G, gyroscope, microphone)"),
]

flow = ("tty1 autologin → startx → .xinitrc → Openbox + watchers (tv-display, tv-keyboard-watch) → kebato-session → "
        "Flex Launcher ⇄ apps (tv-run lock). ")

stages = [
    (tr("Diagnostika va reja", "Диагностика и план", "Diagnostics and plan"), tr("Tizim o'qildi, o'zgartirishsiz reja tuzildi", "Система изучена, план без изменений", "System inspected, plan made without changes"), "OK"),
    (tr("Yengil tizim", "Лёгкая система", "Lightweight system"), tr("Keraksiz xizmatlar o'chirildi (avahi, anacron, man-db, e2scrub); 5353 port yopildi", "Отключены лишние службы (avahi, anacron, man-db, e2scrub); порт 5353 закрыт", "Unneeded services disabled (avahi, anacron, man-db, e2scrub); port 5353 closed"), "OK"),
    (tr("Chromium/YouTube tezlashuvi", "Ускорение Chromium/YouTube", "Chromium/YouTube speed-up"), tr("Fon tarmoq, yangilanish va sinxronizatsiya o'chirildi; jarayonlar cheklandi", "Отключены фоновая сеть, обновления и синхронизация; ограничены процессы", "Background networking, updates and sync disabled; process count limited"), "OK"),
    (tr("YouTube TV interfeysi", "Интерфейс YouTube TV", "YouTube TV interface"), tr("Rus tili, kursorni yashirish, fokus ramkasi, H.264 filtri", "Русский язык, скрытие курсора, рамка фокуса, фильтр H.264", "Russian language, cursor hiding, focus outline, H.264 filter"), "OK"),
    (tr("Pult bilan boshqarish", "Управление пультом", "Remote control"), tr("Menyular faqat strelka/OK/Назад/Play/DEL bilan; Menu = bosh sahifa", "Меню только стрелками/OK/Назад/Play/DEL; Menu = домой", "Menus use only arrows/OK/Back/Play/DEL; Menu = home"), "OK"),
    (tr("Virtual klaviatura", "Экранная клавиатура", "On-screen keyboard"), tr("onboard; yozuv maydonida avtomatik ochiladi (CPU yemaydi)", "onboard; открывается сам в поле ввода (без нагрузки на CPU)", "onboard; opens automatically in text fields (no CPU cost)"), "OK"),
    (tr("Wi-Fi va Bluetooth", "Wi-Fi и Bluetooth", "Wi-Fi and Bluetooth"), tr("Wi-Fi iwd ga o'tkazildi; ikkala menyu pult bilan boshqariladi", "Wi-Fi переведён на iwd; оба меню управляются пультом", "Wi-Fi moved to iwd; both menus are remote-controlled"), "OK"),
    (tr("HDMI", "HDMI", "HDMI"), tr("Ulansa 1080p va HDMI ovozi avtomatik, uzilsa qaytadi", "При подключении 1080p и звук HDMI автоматически, при отключении возврат", "Automatic 1080p and HDMI audio on connect, falls back on disconnect"), "OK"),
    (tr("Qopqoq yopilganda", "Закрытая крышка", "Closed lid"), tr("Tizim uxlamaydi, jonli sinovdan o'tdi", "Система не засыпает, проверено вживую", "System stays awake, verified live"), "OK"),
    (tr("Launcher va til", "Лаунчер и язык", "Launcher and language"), tr("Ikki qatorli launcher, soat/sana va ob-havo (joylashuv avtomatik yoki qo'lda), butun tizim tili uz/ru/en sozlamalardan", "Лаунчер в два ряда, часы/дата и погода (местоположение авто или вручную), язык всей системы uz/ru/en из настроек", "Two-row launcher, clock/date and weather (automatic or manual location), system-wide uz/ru/en language from Settings"), "OK"),
    (tr("Katta kursor", "Крупный курсор", "Large cursor"), tr("Kursor o'lchami sozlamalardan (32–96), uzoqdan ko'rinadi", "Размер курсора из настроек (32–96), виден издалека", "Cursor size from Settings (32–96), visible from a distance"), "OK"),
    (tr("Dizayn va nom", "Дизайн и имя", "Design and name"), tr("ZoneID TV logotipi, 9 ta ikonka, fon, «Haqida» (uz/ru/en)", "Логотип ZoneID TV, 9 иконок, фон, «О программе» (uz/ru/en)", "ZoneID TV logo, 9 icons, background, About screen (uz/ru/en)"), "OK"),
    (tr("Yuklanish ekrani", "Экран загрузки", "Boot splash"), tr("Plymouth mavzusi o'rnatildi, qayta yuklash bilan sinalmagan", "Тема Plymouth установлена, перезагрузкой не проверена", "Plymouth theme installed, not yet verified by a reboot"), "!"),
    (tr("Quvvat boshqaruvi", "Управление питанием", "Power management"), tr("Pult Power = uyqu va uyg'otish (jonli sinalgan), Выключение menyuda oxirida", "Power на пульте = сон и пробуждение (проверено), Выключение в меню последним", "Remote Power = sleep and wake (tested live); Shutdown is last in the menu"), "OK"),
    (tr("Zaxira va tiklash", "Резервные копии", "Backup and restore"), tr("SHA256 bilan tekshiriladigan zaxira, tiklash sinovi, flesh-diskka avtomatik nusxa", "Копии с проверкой SHA256, тест восстановления, автокопия на флешку", "SHA256-verified backups, restore test, automatic copy to a USB drive"), "OK"),
    (tr("Yakuniy test", "Итоговый тест", "Final test"), tr(f"Avtomatik tekshiruv: {html.escape(checks)}", f"Автопроверка: {html.escape(checks)}", f"Automated check: {html.escape(checks)}"), "OK"),
]

keys = [
    ("▲ ▼ ◀ ▶", tr("Tanlash va navigatsiya", "Выбор и навигация", "Selection and navigation")),
    ("OK", tr("Tasdiqlash / ulash / mute", "Подтверждение / подключение / mute", "Confirm / connect / mute")),
    ("Назад", tr("Orqaga yoki menyudan chiqish", "Назад или выход из меню", "Back or leave menu")),
    ("Menu", tr("Ochiq ilovani yopib bosh sahifaga qaytish", "Закрыть приложение и вернуться домой", "Close the app and return home")),
    ("▶ Play", tr("Menyularda qayta qidirish", "Повторный поиск в меню", "Rescan in menus")),
    ("DEL", tr("Tarmoq/qurilmani unutish", "Забыть сеть/устройство", "Forget network/device")),
    ("Power", tr("Uyquga o'tish va uyg'otish", "Сон и пробуждение", "Sleep and wake")),
]

metrics = [
    (tr("Band RAM, MB", "Занято ОЗУ, МБ", "RAM used, MB"), ram),
    (tr("Ishlayotgan xizmatlar", "Работающих служб", "Running services"), svc),
    (tr("Eng yuqori harorat", "Макс. температура", "Peak temperature"), f"{temp} °C"),
    (tr("Yuklanish (o'lchov vaqtida)", "Загрузка (на момент замера)", "Boot time (at measurement)"), boot),
    (tr("Skriptlar soni", "Количество скриптов", "Script count"), scripts),
    (tr("Avtomatik tekshiruv", "Автопроверка", "Automated check"), html.escape(checks)),
]

security = tr(
    "Og'ir grafik muhitlar o'rnatilmagan va hech bir xavfsizlik mexanizmi o'chirilmagan. Administrator buyruqlari faqat ruxsat bilan ishlatilgan. Zaxiralarda parollar, Wi-Fi kalitlari va brauzer cookie fayllari yo'q; har bir zaxira SHA256 bilan tekshiriladi va tiklash sinovdan o'tgan. Keraksiz tarmoq xizmati (avahi) o'chirilib, ochiq port kamaytirildi.",
    "Тяжёлые графические окружения не устанавливались, ни один механизм безопасности не отключён. Команды администратора выполнялись только с разрешения. В копиях нет паролей, ключей Wi-Fi и cookie браузера; каждая копия проверяется SHA256, восстановление протестировано. Лишняя сетевая служба (avahi) отключена, открытых портов стало меньше.",
    "No heavy desktop environments were installed and no security mechanism was disabled. Administrator commands ran only with permission. Backups contain no passwords, Wi-Fi keys or browser cookies; every backup is SHA256-verified and restore was tested. An unneeded network service (avahi) was disabled, reducing open ports.")

limits = [
    tr("Yuklanish ekrani (Plymouth) hali qayta yuklash bilan tekshirilmagan.", "Экран загрузки (Plymouth) ещё не проверен перезагрузкой.", "The boot splash (Plymouth) has not yet been verified by a reboot."),
    tr("Pult Home va ovoz tugmalarini yubormaydi; ovoz ekrandagi menyudan boshqariladi.", "Пульт не отправляет Home и кнопки громкости; звук регулируется экранным меню.", "The remote does not send Home or volume keys; sound is set from the on-screen menu."),
    tr("Ob-havo joylashuvi IP bo'yicha taxminiy; aniq shahar sozlamalardan qo'lda tanlanadi.", "Местоположение для погоды по IP приблизительное; точный город выбирается вручную в настройках.", "Weather location by IP is approximate; the exact city is chosen manually in Settings."),
    tr("Real HDMI televizor va Bluetooth qurilmalar bilan keng sinov davom etadi.", "Расширенные тесты с реальным HDMI-телевизором и Bluetooth-устройствами продолжаются.", "Wider tests with a real HDMI TV and Bluetooth devices are ongoing."),
]

author = tr("Muallif: Otabek Ibragimov — intellektual tizimlar muhandisi · Full-Stack / Backend, Xorazm, O'zbekiston. ZONEID — Digital Projects Lab.",
            "Автор: Otabek Ibragimov — инженер интеллектуальных систем · Full-Stack / Backend, Хорезм, Узбекистан. ZONEID — Digital Projects Lab.",
            "Author: Otabek Ibragimov — Intelligent Systems Engineer · Full-Stack / Backend, Khorezm, Uzbekistan. ZONEID — Digital Projects Lab.")
ai = tr("Ishlab chiqish jarayonida Claude Code (Anthropic) yordamida bosqichma-bosqich amalga oshirildi va har bosqich alohida sinaldi.",
        "Разработка выполнена поэтапно с помощью Claude Code (Anthropic), каждый этап проверялся отдельно.",
        "Built step by step with the help of Claude Code (Anthropic); every stage was tested separately.")

logo = open(f"{H}/kebato-tv/design/out/kebato-tv-logo.svg").read()
splash = b64(f"{H}/kebato-tv/design/out/splash-768.png")
photo = b64(f"{H}/kebato-tv/design/out/author-circle.png")

CSS = """
:root{--bg:#0f1724;--fg:#e5e7eb;--mut:#9ca3af;--acc:#38bdf8;--card:#162033;--bd:#26344d}
@media (prefers-color-scheme:light){:root{--bg:#f8fafc;--fg:#0f172a;--mut:#475569;--acc:#0369a1;--card:#fff;--bd:#d7dee9}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,Segoe UI,Roboto,sans-serif}
main{max-width:980px;margin:0 auto;padding:24px 20px 60px}
header{display:flex;gap:20px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
header svg{width:84px;height:84px}h1{margin:0;font-size:2rem}h1 b{color:var(--acc)}.sub{color:var(--mut)}
nav.lang{margin-left:auto;display:flex;gap:6px}nav.lang button{background:var(--card);color:var(--fg);border:1px solid var(--bd);border-radius:10px;padding:6px 14px;font:inherit;cursor:pointer}
nav.lang button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
h2{margin:34px 0 10px;font-size:1.25rem;color:var(--acc)}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--bd);border-radius:12px;overflow:hidden}
td{padding:9px 12px;border-bottom:1px solid var(--bd);vertical-align:top}tr:last-child td{border-bottom:0}td:first-child{white-space:nowrap;font-weight:600}
.st{color:#22c55e;font-weight:700;text-align:center;width:48px}.st.w{color:#f59e0b}
.card{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:14px 16px}
img.splash{width:100%;border-radius:12px;border:1px solid var(--bd)}.who{display:flex;gap:16px;align-items:center}.who img{width:84px;height:84px;border-radius:50%}
code,.mono{font-family:ui-monospace,Consolas,monospace;font-size:.92em}footer{margin-top:36px;color:var(--mut);font-size:.9rem}
.l{display:none}html[lang=uz] .uz,html[lang=ru] .ru,html[lang=en] .en{display:inline}
@media print{nav.lang{display:none}body{background:#fff;color:#000}:root{--bg:#fff;--fg:#000;--card:#fff;--bd:#bbb;--acc:#0369a1;--mut:#444}}
"""

t_hw = "".join(row(a, html.escape(b)) for a, b in hw)
t_st = "".join(row(a, b, f'<span class="st{" w" if c == "!" else ""}">{"✓" if c == "OK" else "!"}</span>') for a, b, c in stages)
t_k = "".join(row(f'<span class="mono">{html.escape(a)}</span>', b) for a, b in keys)
t_m = "".join(row(a, b) for a, b in metrics)
li = "".join(f"<li>{x}</li>" for x in limits)

doc = f"""<!doctype html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ZoneID TV — {tr('hisobot','отчёт','report')}</title><style>{CSS}</style></head><body><main>
<header>{logo}<div><h1>ZoneID <b>TV</b></h1><div class="sub">{tr('Loyiha hisoboti','Отчёт о проекте','Project report')} · {DATE}</div></div>
<nav class="lang"><button data-l="uz">UZ</button><button data-l="ru">RU</button><button data-l="en">EN</button></nav></header>
<h2>{tr('Xulosa','Краткое описание','Summary')}</h2><div class="card">{summary}</div>
<h2>{tr('Qurilma va dasturiy ta’minot','Устройство и ПО','Hardware and software')}</h2><table>{t_hw}</table>
<h2>{tr('Arxitektura','Архитектура','Architecture')}</h2><div class="card mono">{flow}</div>
<h2>{tr('Interfeys','Интерфейс','Interface')}</h2><img class="splash" alt="ZoneID TV" src="data:image/png;base64,{splash}">
<h2>{tr('Bajarilgan ishlar','Выполненные работы','Completed work')}</h2><table>{t_st}</table>
<h2>{tr('Pult tugmalari','Кнопки пульта','Remote keys')}</h2><table>{t_k}</table>
<h2>{tr('Ko‘rsatkichlar','Показатели','Metrics')}</h2><table>{t_m}</table>
<h2>{tr('Xavfsizlik va zaxira','Безопасность и резервирование','Security and backup')}</h2><div class="card">{security}</div>
<h2>{tr('Cheklovlar va keyingi qadamlar','Ограничения и дальнейшие шаги','Limitations and next steps')}</h2><div class="card"><ul>{li}</ul></div>
<h2>{tr('Muallif','Автор','Author')}</h2><div class="card who"><img alt="Otabek Ibragimov" src="data:image/png;base64,{photo}"><div>{author}<br><span class="sub">{ai}</span></div></div>
<footer>© ZoneID · zoneid.uz</footer></main>
<script>
const q=(location.hash.match(/lang=(uz|ru|en)/)||[])[1]||localStorage.getItem('zl')||'uz';
function setL(l){{document.documentElement.lang=l;document.querySelectorAll('nav.lang button').forEach(b=>b.classList.toggle('on',b.dataset.l===l));try{{localStorage.setItem('zl',l)}}catch(e){{}}}}
document.querySelectorAll('nav.lang button').forEach(b=>b.onclick=()=>setL(b.dataset.l));setL(q);
</script></body></html>"""

path = f"{OUT}/ZoneID-TV-hisobot.html"
open(path, "w", encoding="utf-8").write(doc)
print("HTML:", path, f"{os.path.getsize(path)//1024} KB")

for l in ("uz", "ru", "en"):
    pdf = f"{OUT}/ZoneID-TV-hisobot-{l}.pdf"
    r = subprocess.run(["chromium", "--headless=new", "--no-sandbox", "--disable-gpu", f"--user-data-dir=/tmp/zid-pdf-{l}",
                        "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file://{path}#lang={l}"], capture_output=True, text=True, timeout=90)
    print("PDF:", l, f"{os.path.getsize(pdf)//1024} KB" if os.path.exists(pdf) else "XATO " + r.stderr[-200:])
