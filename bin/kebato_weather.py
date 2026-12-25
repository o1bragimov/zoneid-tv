"""ZoneID TV: joylashuv (IP bo'yicha avtomatik yoki qo'lda) va ob-havo (Open-Meteo, kalitsiz). Keshlanadi."""
import json, os, time, urllib.parse, urllib.request

CONF = os.path.expanduser("~/.config/kebato-tv/location.json")
CACHE = os.path.expanduser("~/.cache/kebato-tv/weather.json")
UA = {"User-Agent": "ZoneID-TV/1.0"}


def _get(url, timeout=7):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return json.load(r)


def _read(path):
    try:
        return json.load(open(path))
    except (OSError, ValueError):
        return None


def _write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(data, open(path, "w"), ensure_ascii=False)


def detect_ip_location():
    """IP bo'yicha taxminiy joylashuv (shahar darajasida, provayderga bog'liq)."""
    try:
        d = _get("https://ipwho.is/")
        if d.get("success"):
            return {"lat": d["latitude"], "lon": d["longitude"], "city": d.get("city") or "", "country": d.get("country_code") or ""}
    except Exception:
        pass
    try:
        d = _get("https://ipapi.co/json/")
        return {"lat": d["latitude"], "lon": d["longitude"], "city": d.get("city") or "", "country": d.get("country_code") or ""}
    except Exception:
        return None


def get_location(force=False):
    """{"mode","lat","lon","city","country","ts"} yoki None."""
    c = _read(CONF) or {"mode": "auto"}
    if c.get("mode") == "manual" and "lat" in c:
        return c
    if not force and c.get("lat") is not None and time.time() - c.get("ts", 0) < 7 * 86400:
        return c
    d = detect_ip_location()
    if d:
        c = {"mode": "auto", **d, "ts": time.time()}
        _write(CONF, c)
        return c
    return c if c.get("lat") is not None else None


def set_manual(lat, lon, city, country=""):
    _write(CONF, {"mode": "manual", "lat": lat, "lon": lon, "city": city, "country": country, "ts": time.time()})


def set_auto():
    _write(CONF, {"mode": "auto"})
    return get_location(force=True)


def search_city(name, lang="en"):
    q = urllib.parse.urlencode({"name": name, "count": 6, "language": lang, "format": "json"})
    try:
        d = _get("https://geocoding-api.open-meteo.com/v1/search?" + q)
    except Exception:
        return []
    return [{"lat": r["latitude"], "lon": r["longitude"], "city": r.get("name", ""), "country": r.get("country", ""),
             "admin": r.get("admin1", "")} for r in d.get("results", [])]


def get_weather(max_age=1800):
    """{"temp","code","wind","city","ts"} yoki None. Keshdagi qiymat max_age soniyagacha yaroqli."""
    loc = get_location()
    if not loc:
        return None
    c = _read(CACHE)
    if c and c.get("lat") == loc["lat"] and c.get("lon") == loc["lon"] and time.time() - c.get("ts", 0) < max_age:
        return c
    try:
        q = urllib.parse.urlencode({"latitude": loc["lat"], "longitude": loc["lon"], "current": "temperature_2m,weather_code,wind_speed_10m",
                                    "wind_speed_unit": "ms", "timezone": "auto"})
        cur = _get("https://api.open-meteo.com/v1/forecast?" + q)["current"]
        w = {"temp": cur["temperature_2m"], "code": cur["weather_code"], "wind": cur["wind_speed_10m"],
             "lat": loc["lat"], "lon": loc["lon"], "city": loc.get("city", ""), "ts": time.time()}
        _write(CACHE, w)
        return w
    except Exception:
        return c if c and c.get("lat") == loc["lat"] else None


def condition(code):
    """WMO kodi -> (belgi, i18n kaliti)"""
    if code == 0: return "☀", "w_clear"
    if code in (1, 2): return "☀", "w_partly"
    if code == 3: return "☁", "w_cloudy"
    if code in (45, 48): return "≋", "w_fog"
    if code in (51, 53, 55, 56, 57): return "☂", "w_drizzle"
    if code in (61, 63, 65, 66, 67, 80, 81, 82): return "☂", "w_rain"
    if code in (71, 73, 75, 77, 85, 86): return "❄", "w_snow"
    if code in (95, 96, 99): return "⚡", "w_storm"
    return "☁", "w_cloudy"
