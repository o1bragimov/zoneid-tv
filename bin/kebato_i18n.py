"""ZoneID TV: umumiy til moduli (uz / ru / en). Til ~/.config/kebato-tv/lang faylida saqlanadi."""
import os

LANGS = ["uz", "ru", "en"]
CONF = os.path.expanduser("~/.config/kebato-tv/lang")
NAMES = {"uz": "O'zbekcha", "ru": "Русский", "en": "English"}


def get_lang():
    try:
        v = open(CONF).read().strip()
        return v if v in LANGS else "ru"
    except OSError:
        return "ru"


def set_lang(code):
    os.makedirs(os.path.dirname(CONF), exist_ok=True)
    open(CONF, "w").write(code)


S = {
    # --- launcher menyulari ---
    "m_yttv":      {"uz": "YouTube TV", "ru": "YouTube TV", "en": "YouTube TV"},
    "m_youtube":   {"uz": "YouTube (brauzer)", "ru": "YouTube (обычный)", "en": "YouTube (browser)"},
    "m_movies":    {"uz": "Kino", "ru": "Кино", "en": "Movies"},
    "m_sound":     {"uz": "Ovoz", "ru": "Звук", "en": "Sound"},
    "m_system":    {"uz": "Tizim", "ru": "Система", "en": "System"},
    "m_wifi":      {"uz": "Wi-Fi", "ru": "Wi-Fi", "en": "Wi-Fi"},
    "m_bt":        {"uz": "Bluetooth", "ru": "Bluetooth", "en": "Bluetooth"},
    "m_sleep":     {"uz": "Uyqu rejimi", "ru": "Сон", "en": "Sleep"},
    "m_reboot":    {"uz": "Qayta yuklash", "ru": "Перезагрузка", "en": "Restart"},
    "m_settings":  {"uz": "Sozlamalar", "ru": "Настройки", "en": "Settings"},
    "m_about":     {"uz": "Dastur haqida", "ru": "О программе", "en": "About"},
    "m_shutdown":  {"uz": "O'chirish", "ru": "Выключение", "en": "Shut down"},
    "confirm":     {"uz": "Tasdiqlash uchun OK ni yana bosing", "ru": "Нажмите OK ещё раз для подтверждения", "en": "Press OK again to confirm"},
    "back_hint":   {"uz": "Orqaga — Назад", "ru": "Назад — кнопка Назад", "en": "Back — Back button"},
    # --- sana ---
    "wd": {"uz": ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"],
           "ru": ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"],
           "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]},
    "mo": {"uz": ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"],
           "ru": ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"],
           "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]},
    # --- ob-havo ---
    "w_clear":   {"uz": "Ochiq", "ru": "Ясно", "en": "Clear"},
    "w_partly":  {"uz": "Qisman bulutli", "ru": "Переменная облачность", "en": "Partly cloudy"},
    "w_cloudy":  {"uz": "Bulutli", "ru": "Пасмурно", "en": "Overcast"},
    "w_fog":     {"uz": "Tuman", "ru": "Туман", "en": "Fog"},
    "w_drizzle": {"uz": "Mayda yomg'ir", "ru": "Морось", "en": "Drizzle"},
    "w_rain":    {"uz": "Yomg'ir", "ru": "Дождь", "en": "Rain"},
    "w_snow":    {"uz": "Qor", "ru": "Снег", "en": "Snow"},
    "w_storm":   {"uz": "Momaqaldiroq", "ru": "Гроза", "en": "Thunderstorm"},
    "w_none":    {"uz": "Ob-havo mavjud emas", "ru": "Погода недоступна", "en": "Weather unavailable"},
    "w_wind":    {"uz": "shamol", "ru": "ветер", "en": "wind"},
    "w_ms":      {"uz": "m/s", "ru": "м/с", "en": "m/s"},
    # --- sozlamalar ---
    "s_title":   {"uz": "Sozlamalar", "ru": "Настройки", "en": "Settings"},
    "s_lang":    {"uz": "Til", "ru": "Язык", "en": "Language"},
    "s_cursor":  {"uz": "Kursor o'lchami", "ru": "Размер курсора", "en": "Cursor size"},
    "s_loc":     {"uz": "Ob-havo joylashuvi", "ru": "Местоположение для погоды", "en": "Weather location"},
    "s_auto":    {"uz": "Avtomatik", "ru": "Автоматически", "en": "Automatic"},
    "s_manual":  {"uz": "Qo'lda", "ru": "Вручную", "en": "Manual"},
    "s_hint":    {"uz": "◀ ▶ o'zgartirish   OK — tanlash   Назад/Menu — chiqish", "ru": "◀ ▶ изменить   OK — выбрать   Назад/Menu — выход", "en": "◀ ▶ change   OK — select   Back/Menu — exit"},
    "s_restart": {"uz": "Kursor o'lchami qayta kirgandan keyin to'liq qo'llanadi", "ru": "Размер курсора полностью применится после перезахода", "en": "Cursor size fully applies after you sign in again"},
    "s_search":  {"uz": "Shahar nomini kiriting va OK bosing", "ru": "Введите название города и нажмите OK", "en": "Type a city name and press OK"},
    "s_found":   {"uz": "Topilmadi", "ru": "Не найдено", "en": "Not found"},
    "s_detect":  {"uz": "Aniqlanmoqda…", "ru": "Определяется…", "en": "Detecting…"},
    "s_small":   {"uz": "Kichik", "ru": "Малый", "en": "Small"},
    "s_medium":  {"uz": "O'rta", "ru": "Средний", "en": "Medium"},
    "s_large":   {"uz": "Katta", "ru": "Большой", "en": "Large"},
    "s_xlarge":  {"uz": "Juda katta", "ru": "Очень большой", "en": "Extra large"},
    # --- Wi-Fi / Bluetooth / Ovoz ---
    "scan":      {"uz": "↻  Qayta qidirish", "ru": "↻  Искать снова", "en": "↻  Scan again"},
    "net_hint":  {"uz": "OK — tanlash   ▶ — qayta qidirish   DEL — unutish   Назад/Menu — chiqish",
                  "ru": "OK — выбрать   ▶ — искать снова   DEL — забыть   Назад/Menu — выход",
                  "en": "OK — select   ▶ — rescan   DEL — forget   Back/Menu — exit"},
    "connected_to": {"uz": "Ulangan: ", "ru": "Подключено: ", "en": "Connected: "},
    "not_connected": {"uz": "Ulanmagan", "ru": "Нет подключения", "en": "Not connected"},
    "scanning":  {"uz": "Qidirilmoqda…", "ru": "Поиск…", "en": "Scanning…"},
    "no_net":    {"uz": "Tarmoq topilmadi. «Qayta qidirish» ni tanlang.", "ru": "Сети не найдены. Выберите «Искать снова».", "en": "No networks found. Choose “Scan again”."},
    "no_dev":    {"uz": "Wi-Fi adapteri yoki iwd topilmadi.", "ru": "Wi-Fi адаптер или iwd не найден.", "en": "Wi-Fi adapter or iwd not found."},
    "pw_for":    {"uz": "Parol: ", "ru": "Пароль: ", "en": "Password: "},
    "cancel":    {"uz": "Bekor", "ru": "Отмена", "en": "Cancel"},
    "connect":   {"uz": "Ulash", "ru": "Подключить", "en": "Connect"},
    "disconnecting": {"uz": "Uzilmoqda…", "ru": "Отключение…", "en": "Disconnecting…"},
    "connecting": {"uz": "Ulanmoqda: ", "ru": "Подключение: ", "en": "Connecting: "},
    "failed":    {"uz": "Ulanib bo'lmadi (parolni tekshiring).", "ru": "Не удалось подключиться (проверьте пароль).", "en": "Could not connect (check the password)."},
    "done":      {"uz": "Tayyor.", "ru": "Готово.", "en": "Done."},
    "cancelled": {"uz": "Bekor qilindi.", "ru": "Отменено.", "en": "Cancelled."},
    "forgetting": {"uz": "Unutilmoqda…", "ru": "Удаление…", "en": "Forgetting…"},
    "secured":   {"uz": "[parol] ", "ru": "[пароль] ", "en": "[secured] "},
    "bt_on":     {"uz": "◉  Bluetooth: yoqilgan — o'chirish", "ru": "◉  Bluetooth: включён — выключить", "en": "◉  Bluetooth: on — turn off"},
    "bt_off":    {"uz": "◉  Bluetooth: o'chiq — yoqish", "ru": "◉  Bluetooth: выключен — включить", "en": "◉  Bluetooth: off — turn on"},
    "bt_off_msg": {"uz": "Bluetooth o'chiq. Yuqoridagi qatorni tanlang.", "ru": "Bluetooth выключен. Выберите верхнюю строку.", "en": "Bluetooth is off. Choose the top row."},
    "found":     {"uz": "Topildi: ", "ru": "Найдено: ", "en": "Found: "},
    "no_devices": {"uz": "Qurilma topilmadi. «Qayta qidirish» ni tanlang.", "ru": "Устройства не найдены. Выберите «Искать снова».", "en": "No devices found. Choose “Scan again”."},
    "scanning8": {"uz": "Qidirilmoqda (8 soniya)…", "ru": "Поиск (8 секунд)…", "en": "Scanning (8 seconds)…"},
    "paired":    {"uz": "juftlangan", "ru": "сопряжено", "en": "paired"},
    "new":       {"uz": "yangi", "ru": "новое", "en": "new"},
    "conn_tag":  {"uz": "● ulangan", "ru": "● подключено", "en": "● connected"},
    "pairing":   {"uz": "Juftlanmoqda: ", "ru": "Сопряжение: ", "en": "Pairing: "},
    "pair_fail": {"uz": "Juftlash bajarilmadi (qurilmani juftlash rejimiga o'tkazing).", "ru": "Не удалось сопрячь (переведите устройство в режим сопряжения).", "en": "Pairing failed (put the device in pairing mode)."},
    "conn_fail": {"uz": "Ulanib bo'lmadi.", "ru": "Не удалось подключить.", "en": "Could not connect."},
    "snd_hint":  {"uz": "◀ ▶ ovoz   OK — mute/yoqish   ▶ Play — asosiy chiqish   Назад/Menu — chiqish",
                  "ru": "◀ ▶ громкость   OK — mute/включить   ▶ Play — основной выход   Назад/Menu — выход",
                  "en": "◀ ▶ volume   OK — mute/unmute   ▶ Play — make default   Back/Menu — exit"},
    "mute":      {"uz": "MUTE (ovoz o'chiq)", "ru": "MUTE (звук выключен)", "en": "MUTE (sound off)"},
}


def t(key, lang=None):
    d = S[key]
    v = d.get(lang or get_lang())
    return v if v is not None else d["ru"]
