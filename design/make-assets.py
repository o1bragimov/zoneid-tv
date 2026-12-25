#!/usr/bin/env python3
"""ZoneID TV dizayn aktivlari: launcher ikonkalari (SVG), logotip, fon (PNG).
Ishga tushirish: python3 ~/kebato-tv/design/make-assets.py
Natija: ~/.config/flex-launcher/icons/*.svg, ~/kebato-tv/design/out/*.png, ~/.local/share/icons/..."""
import math, os
import cairo

HOME = os.path.expanduser("~")
ICONS = f"{HOME}/.config/flex-launcher/icons"
OUT = f"{HOME}/kebato-tv/design/out"
APPICON = f"{HOME}/.local/share/icons/hicolor/scalable/apps"
for d in (ICONS, OUT, APPICON):
    os.makedirs(d, exist_ok=True)

BG, TILE, EDGE, ACC, FG = "#101827", "#1E293B", "#334155", "#38BDF8", "#FFFFFF"


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def arc(cx, cy, r, a0, a1):
    x0, y0 = pt(cx, cy, r, a0); x1, y1 = pt(cx, cy, r, a1)
    return f"M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"


def stroke(d, color=FG, w=12):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
            f'<rect x="12" y="12" width="232" height="232" rx="56" fill="{TILE}" stroke="{EDGE}" stroke-width="4"/>'
            f'{body}</svg>')


tv_screen = (f'<rect x="48" y="64" width="160" height="104" rx="22" fill="none" stroke="{FG}" stroke-width="12"/>'
             + stroke("M96 198h64", FG, 12) + stroke("M128 168v30", FG, 12))
play = f'<path d="M114 98v36l32-18z" fill="{ACC}" stroke="{ACC}" stroke-width="10" stroke-linejoin="round"/>'

teeth = "".join(stroke(f"M{pt(128,128,48,a)[0]:.1f} {pt(128,128,48,a)[1]:.1f}L{pt(128,128,70,a)[0]:.1f} {pt(128,128,70,a)[1]:.1f}", FG, 18)
                 for a in range(0, 360, 45))

icons = {
    "youtube-tv": tv_screen + play,
    "youtube": (f'<circle cx="128" cy="128" r="66" fill="none" stroke="{FG}" stroke-width="12"/>'
                f'<ellipse cx="128" cy="128" rx="28" ry="66" fill="none" stroke="{ACC}" stroke-width="10"/>'
                + stroke("M62 128h132", ACC, 10)),
    "sound": (f'<path d="M62 106h34l46-36v116l-46-36H62z" fill="{FG}" stroke="{FG}" stroke-width="8" stroke-linejoin="round"/>'
              + stroke("M168 106a30 30 0 0 1 0 44", ACC, 12) + stroke("M186 84a58 58 0 0 1 0 88", ACC, 12)),
    "system": (teeth + f'<circle cx="128" cy="128" r="46" fill="{TILE}" stroke="{FG}" stroke-width="14"/>'
               f'<circle cx="128" cy="128" r="16" fill="{ACC}"/>'),
    "wifi": (stroke(arc(128, 180, 36, -135, -45), FG, 14) + stroke(arc(128, 180, 70, -135, -45), FG, 14)
             + stroke(arc(128, 180, 104, -135, -45), FG, 14) + f'<circle cx="128" cy="180" r="12" fill="{ACC}"/>'),
    "bluetooth": stroke("M92 92L164 164L128 198V58L164 92L92 164", ACC, 14),
    "power": stroke("M88 82a64 64 0 1 0 80 0", FG, 16) + stroke("M128 44v82", ACC, 16),
    "restart": stroke("M176 90A64 64 0 1 0 192 134", FG, 16) + stroke("M184 52v44h-44", ACC, 16),
    "info": (f'<circle cx="128" cy="128" r="66" fill="none" stroke="{FG}" stroke-width="12"/>'
             f'<circle cx="128" cy="92" r="9" fill="{ACC}"/>' + stroke("M128 120v54", ACC, 14)),
    "movie": (f'<rect x="52" y="64" width="152" height="128" rx="22" fill="none" stroke="{FG}" stroke-width="12"/>'
              + stroke("M88 70v116", FG, 9) + stroke("M168 70v116", FG, 9)
              + f'<path d="M116 108v40l30-20z" fill="{ACC}" stroke="{ACC}" stroke-width="10" stroke-linejoin="round"/>'),
    "settings": (stroke("M64 88h128", FG, 10) + stroke("M64 128h128", FG, 10) + stroke("M64 168h128", FG, 10)
                 + f'<circle cx="104" cy="88" r="16" fill="{TILE}" stroke="{ACC}" stroke-width="9"/>'
                 f'<circle cx="152" cy="128" r="16" fill="{TILE}" stroke="{ACC}" stroke-width="9"/>'
                 f'<circle cx="92" cy="168" r="16" fill="{TILE}" stroke="{ACC}" stroke-width="9"/>'),
    "sleep": (f'<path d="M158 58A72 72 0 1 0 198 156A58 58 0 0 1 158 58Z" fill="{FG}" stroke="{FG}" stroke-width="6" stroke-linejoin="round"/>'
              f'<circle cx="190" cy="88" r="9" fill="{ACC}"/>'),
}
for name, body in icons.items():
    open(f"{ICONS}/{name}.svg", "w").write(svg(body))

# Ilova ikonkasi (logotip): gradient plitka + televizor
logo = ('<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0EA5E9"/>'
        '<stop offset="1" stop-color="#6366F1"/></linearGradient></defs>'
        '<rect width="512" height="512" rx="112" fill="url(#g)"/>'
        '<rect x="96" y="130" width="320" height="208" rx="44" fill="none" stroke="#fff" stroke-width="24"/>'
        '<path d="M192 396h128" stroke="#fff" stroke-width="24" stroke-linecap="round"/>'
        '<path d="M256 338v58" stroke="#fff" stroke-width="24" stroke-linecap="round"/>'
        '<path d="M228 196v76l66-38z" fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round"/></svg>')
open(f"{APPICON}/kebato-tv.svg", "w").write(logo)
open(f"{OUT}/kebato-tv-logo.svg", "w").write(logo)


# --- PNG (cairo) ---
def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        c.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    c.close_path()


def draw_logo(c, x, y, s):
    """Logotip (s = tomon uzunligi) x,y burchagiga chiziladi."""
    c.save(); c.translate(x, y); c.scale(s / 512, s / 512)
    g = cairo.LinearGradient(0, 0, 512, 512); g.add_color_stop_rgb(0, *rgb("#0EA5E9")); g.add_color_stop_rgb(1, *rgb("#6366F1"))
    rrect(c, 0, 0, 512, 512, 112); c.set_source(g); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect(c, 96, 130, 320, 208, 44); c.stroke()
    c.move_to(192, 396); c.line_to(320, 396); c.stroke(); c.move_to(256, 338); c.line_to(256, 396); c.stroke()
    c.set_line_width(20); c.move_to(228, 196); c.line_to(228, 272); c.line_to(294, 234); c.close_path(); c.fill_preserve(); c.stroke()
    c.restore()


def wordmark(c, x, y, size):
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgb(1, 1, 1); c.move_to(x, y); c.show_text("ZoneID ")
    w = c.get_current_point()[0]; c.set_source_rgb(*rgb(ACC)); c.move_to(w, y); c.show_text("TV")


def background(w, h, path):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb("#0B1220")); g.add_color_stop_rgb(1, *rgb("#162033"))
    c.set_source(g); c.paint()
    r = cairo.RadialGradient(w * 0.85, h * 0.95, 0, w * 0.85, h * 0.95, w * 0.6)
    r.add_color_stop_rgba(0, *rgb(ACC), 0.20); r.add_color_stop_rgba(1, *rgb(ACC), 0)
    c.set_source(r); c.paint()
    m = h * 0.05; draw_logo(c, m, m, h * 0.085); wordmark(c, m + h * 0.105, m + h * 0.062, h * 0.05)
    s.write_to_png(path)


background(1920, 1080, f"{OUT}/background-1080.png")


def splash(w, h, path):
    """Yuklanish ekrani: markazda logotip va yozuv."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s)
    c.set_source_rgb(*rgb(BG)); c.paint()
    r = cairo.RadialGradient(w / 2, h * 0.45, 0, w / 2, h * 0.45, h * 0.7)
    r.add_color_stop_rgba(0, *rgb(ACC), 0.16); r.add_color_stop_rgba(1, *rgb(ACC), 0)
    c.set_source(r); c.paint()
    L = h * 0.26; draw_logo(c, (w - L) / 2, h * 0.28, L)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(h * 0.075)
    ext = c.text_extents("ZoneID TV"); wordmark(c, (w - ext.width) / 2, h * 0.68, h * 0.075)
    s.write_to_png(path)


splash(1920, 1080, f"{OUT}/splash-1080.png")
splash(1366, 768, f"{OUT}/splash-768.png")
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 512, 512); c = cairo.Context(s); draw_logo(c, 0, 0, 512); s.write_to_png(f"{OUT}/kebato-tv-logo-512.png")
print("tayyor:", sorted(os.listdir(OUT)), sorted(f for f in os.listdir(ICONS)))

# Muallif rasmi: doira shaklida (zoneid.uz/about dagi rasm)
_a = f"{HOME}/kebato-tv/design/author-raw.png"
if os.path.exists(_a):
    src = cairo.ImageSurface.create_from_png(_a); N = 240
    o = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); c = cairo.Context(o)
    c.arc(N / 2, N / 2, N / 2 - 6, 0, 2 * math.pi); c.clip()
    c.scale(N / src.get_width(), N / src.get_height()); c.set_source_surface(src, 0, 0); c.paint()
    c = cairo.Context(o); c.identity_matrix(); c.arc(N / 2, N / 2, N / 2 - 4, 0, 2 * math.pi)
    c.set_source_rgb(*rgb(ACC)); c.set_line_width(6); c.stroke()
    o.write_to_png(f"{OUT}/author-circle.png")
