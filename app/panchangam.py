from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from . import astronomy as astro
from .holidays import holidays_for, next_festival
from .places import default_place, nearest_place

TAMIL_MONTHS = [
    ("சித்திரை", "Chithirai"),
    ("வைகாசி", "Vaikasi"),
    ("ஆனி", "Aani"),
    ("ஆடி", "Aadi"),
    ("ஆவணி", "Aavani"),
    ("புரட்டாசி", "Purattasi"),
    ("ஐப்பசி", "Aippasi"),
    ("கார்த்திகை", "Karthigai"),
    ("மார்கழி", "Margazhi"),
    ("தை", "Thai"),
    ("மாசி", "Maasi"),
    ("பங்குனி", "Panguni"),
]

WEEKDAYS = [
    ("திங்கள்", "Monday"),
    ("செவ்வாய்", "Tuesday"),
    ("புதன்", "Wednesday"),
    ("வியாழன்", "Thursday"),
    ("வெள்ளி", "Friday"),
    ("சனி", "Saturday"),
    ("ஞாயிறு", "Sunday"),
]

TITHIS = [
    "Pratipada",
    "Dwitiya",
    "Tritiya",
    "Chaturthi",
    "Panchami",
    "Sashti",
    "Sapthami",
    "Ashtami",
    "Navami",
    "Dasami",
    "Ekadasi",
    "Dwadasi",
    "Trayodasi",
    "Chaturdasi",
    "Pournami",
    "Pratipada",
    "Dwitiya",
    "Tritiya",
    "Chaturthi",
    "Panchami",
    "Sashti",
    "Sapthami",
    "Ashtami",
    "Navami",
    "Dasami",
    "Ekadasi",
    "Dwadasi",
    "Trayodasi",
    "Chaturdasi",
    "Amavasai",
]

NAKSHATRAS = [
    ("அஸ்வினி", "Aswini"),
    ("பரணி", "Bharani"),
    ("கார்த்திகை", "Karthigai"),
    ("ரோகிணி", "Rohini"),
    ("மிருகசீரிடம்", "Mrigasiram"),
    ("திருவாதிரை", "Thiruvathirai"),
    ("புனர்பூசம்", "Punarpoosam"),
    ("பூசம்", "Poosam"),
    ("ஆயில்யம்", "Ayilyam"),
    ("மகம்", "Magam"),
    ("பூரம்", "Pooram"),
    ("உத்திரம்", "Uthiram"),
    ("ஹஸ்தம்", "Hastham"),
    ("சித்திரை", "Chithirai"),
    ("சுவாதி", "Swathi"),
    ("விசாகம்", "Visakam"),
    ("அனுஷம்", "Anusham"),
    ("கேட்டை", "Kettai"),
    ("மூலம்", "Moolam"),
    ("பூராடம்", "Pooradam"),
    ("உத்திராடம்", "Uthiradam"),
    ("திருவோணம்", "Thiruvonam"),
    ("அவிட்டம்", "Avittam"),
    ("சதயம்", "Sathayam"),
    ("பூரட்டாதி", "Poorattathi"),
    ("உத்திரட்டாதி", "Uthirattathi"),
    ("ரேவதி", "Revathi"),
]

YOGAS = [
    "Vishkambha",
    "Prithi",
    "Ayushman",
    "Saubhagya",
    "Sobhana",
    "Atiganda",
    "Sukarma",
    "Dhriti",
    "Shoola",
    "Ganda",
    "Vriddhi",
    "Dhruva",
    "Vyaghata",
    "Harshana",
    "Vajra",
    "Siddhi",
    "Vyatipata",
    "Variyan",
    "Parigha",
    "Shiva",
    "Siddha",
    "Sadhya",
    "Shubha",
    "Shukla",
    "Brahma",
    "Indra",
    "Vaidhriti",
]

KARANAS = [
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Bava",
    "Balava",
    "Kaulava",
    "Taitila",
    "Garaja",
    "Vanija",
    "Vishti",
    "Shakuni",
    "Chatushpada",
    "Naga",
    "Kimstughna",
]

# Period index 1–8 of the daytime. Python weekday: Mon=0 … Sun=6
RAHU = {6: 8, 0: 2, 1: 7, 2: 5, 3: 6, 4: 4, 5: 3}
YAMA = {6: 5, 0: 4, 1: 3, 2: 2, 3: 1, 4: 7, 5: 6}
# Gulika / Kuligai as used by Drik-style panchangams (Wed = 4th eighth).
KULIGAI = {6: 7, 0: 6, 1: 5, 2: 4, 3: 3, 4: 2, 5: 1}
SOOLAM = {6: "East", 0: "East", 1: "North", 2: "North", 3: "South", 4: "West", 5: "East"}


def _fmt_time(dt: datetime) -> str:
    return dt.strftime("%H:%M")


def _fmt_clock(dt: datetime) -> str:
    return dt.strftime("%I:%M %p").lstrip("0")


def _parts(sunrise: datetime, sunset: datetime) -> list[tuple[datetime, datetime]]:
    span = (sunset - sunrise) / 8
    return [(sunrise + span * i, sunrise + span * (i + 1)) for i in range(8)]


def _in_range(now: datetime, start: datetime, end: datetime) -> bool:
    return start <= now < end


def _tithi_name(index: int) -> str:
    if index == 14:
        return "Pournami"
    if index == 29:
        return "Amavasai"
    paksha = "Shukla" if index < 15 else "Krishna"
    return f"{paksha} {TITHIS[index]}"


def _tamil_date(dt: datetime) -> tuple[int, str, str, int]:
    sidereal = astro.sidereal_sun(dt)
    month_i = int(sidereal // 30) % 12
    day = int(sidereal % 30) + 1
    ta, en = TAMIL_MONTHS[month_i]
    return month_i, ta, en, day


def _limbs(dt: datetime) -> dict:
    tithi_i = astro.tithi_index(dt)
    n_i = astro.nakshatra_index(dt)
    yoga_i = astro.yoga_index(dt)
    karana_i = min(astro.karana_index(dt), len(KARANAS) - 1)
    n_ta, n_en = NAKSHATRAS[n_i]
    chandra_i = (n_i + 7) % 27
    _, chandra_en = NAKSHATRAS[chandra_i]
    weekday = dt.weekday()
    vaaram_ta, vaaram_en = WEEKDAYS[weekday]

    return {
        "tithi": {
            "name": _tithi_name(tithi_i),
            "until": _fmt_clock(astro.tithi_end(dt)),
            "next": _tithi_name((tithi_i + 1) % 30),
        },
        "nakshatra": {
            "name_ta": n_ta,
            "name": n_en,
            "until": _fmt_clock(astro.nakshatra_end(dt)),
        },
        "yogam": YOGAS[yoga_i],
        "karanam": KARANAS[karana_i],
        "vaaram": {"ta": vaaram_ta, "en": vaaram_en},
        "chandrashtamam": chandra_en,
        "soolam": SOOLAM[weekday],
    }


def _period(pid: str, label_ta: str, label_en: str, start: datetime, end: datetime, now: datetime) -> dict:
    return {
        "id": pid,
        "label_ta": label_ta,
        "label_en": label_en,
        "start": _fmt_time(start),
        "end": _fmt_time(end),
        "start_display": _fmt_clock(start),
        "end_display": _fmt_clock(end),
        "active": _in_range(now, start, end),
    }


def compute_day(lat: float, lng: float, when: datetime, place: dict) -> dict:
    tz = when.tzinfo or ZoneInfo(place["tz"])
    local = when.astimezone(tz)
    day = local.date()
    sunrise, sunset = astro.sunrise_sunset(lat, lng, day, tz)
    parts = _parts(sunrise, sunset)
    wd = local.weekday()

    rahu_i, yama_i, kuli_i = RAHU[wd] - 1, YAMA[wd] - 1, KULIGAI[wd] - 1
    rahu_s, rahu_e = parts[rahu_i]
    yama_s, yama_e = parts[yama_i]
    kuli_s, kuli_e = parts[kuli_i]

    nalla_slots = [
        parts[i]
        for i in range(8)
        if i not in {rahu_i, yama_i, kuli_i}
    ]
    gowri = nalla_slots[len(nalla_slots) // 2] if nalla_slots else parts[2]

    periods = [
        _period("nalla", "நல்ல நேரம்", "Nalla Neram", nalla_slots[0][0], nalla_slots[0][1], local),
        _period("rahu", "ராகு காலம்", "Rahu Kalam", rahu_s, rahu_e, local),
        _period("yamagandam", "எமகண்டம்", "Yamagandam", yama_s, yama_e, local),
        _period("kuligai", "குளிகை", "Kuligai", kuli_s, kuli_e, local),
        _period("gowri", "கௌரி நல்ல நேரம்", "Gowri", gowri[0], gowri[1], local),
    ]
    if len(nalla_slots) > 1:
        periods[0]["secondary_start"] = _fmt_time(nalla_slots[1][0])
        periods[0]["secondary_end"] = _fmt_time(nalla_slots[1][1])
        periods[0]["secondary_display"] = f"{_fmt_clock(nalla_slots[1][0])} – {_fmt_clock(nalla_slots[1][1])}"

    month_i, month_ta, month_en, tamil_day = _tamil_date(local)
    limbs = _limbs(local)

    region = place["holiday_region"]
    today_holidays = holidays_for(region, day, day)
    holiday = today_holidays[0] if today_holidays else None
    nxt = next_festival(region, day)

    nalla = periods[0]
    nalla_primary = f"{nalla['start_display']} – {nalla['end_display']}"

    return {
        "place": {
            "id": place["id"],
            "name": place["name"],
            "label": place["label"],
            "tz": place["tz"],
            "lat": lat,
            "lng": lng,
            "region": place["region"],
            "country_code": place["country_code"],
            "holiday_region": region,
        },
        "now": local.isoformat(),
        "date": day.isoformat(),
        "gregorian_display": local.strftime("%d %B %Y"),
        "vaaram": limbs["vaaram"],
        "tamil": {
            "month_index": month_i,
            "month_ta": month_ta,
            "month_en": month_en,
            "day": tamil_day,
        },
        "sun": {
            "rise": _fmt_clock(sunrise),
            "set": _fmt_clock(sunset),
            "rise_hm": _fmt_time(sunrise),
            "set_hm": _fmt_time(sunset),
        },
        "tithi": limbs["tithi"],
        "nakshatra": limbs["nakshatra"],
        "yogam": limbs["yogam"],
        "karanam": limbs["karanam"],
        "soolam": limbs["soolam"],
        "chandrashtamam": limbs["chandrashtamam"],
        "periods": periods,
        "nalla_neram": {
            "primary": nalla_primary,
            "secondary": nalla.get("secondary_display"),
        },
        "holiday": holiday,
        "next_festival": nxt,
    }


def compute_calendar(lat: float, lng: float, year: int, month: int, place: dict) -> dict:
    tz = ZoneInfo(place["tz"])
    first = date(year, month, 1)
    if month == 12:
        last = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        last = date(year, month + 1, 1) - timedelta(days=1)

    days = []
    tamil_months: list[str] = []
    for day_n in range(1, last.day + 1):
        d = date(year, month, day_n)
        noon = datetime(year, month, day_n, 12, 0, tzinfo=tz)
        _, month_ta, _, tamil_day = _tamil_date(noon)
        if month_ta not in tamil_months:
            tamil_months.append(month_ta)
        dots: list[str] = []
        if tamil_day == 1:
            dots.append("festival")
        days.append(
            {
                "gregorian": day_n,
                "tamil": tamil_day,
                "weekday": d.weekday(),  # Mon=0
                "dots": dots,
            }
        )

    region = place["holiday_region"]
    events = []
    for item in holidays_for(region, first, last):
        d = date.fromisoformat(item["date"])
        title = item["title"]
        if item.get("title_ta"):
            title = f"{item['title_ta']} · {item['title']}"
        events.append(
            {
                "day": d.day,
                "weekday": d.strftime("%a").upper(),
                "title": title,
                "subtitle": f"{item['type'].replace('_', ' ').title()} · {place['region']}",
                "type": item["type"],
            }
        )
        for cell in days:
            if cell["gregorian"] == d.day:
                kind = "holiday" if item["type"] == "public_holiday" else "festival"
                if kind not in cell["dots"]:
                    cell["dots"].append(kind)

    for cell in days:
        if cell["tamil"] == 1:
            d = date(year, month, cell["gregorian"])
            noon = datetime(year, month, cell["gregorian"], 12, 0, tzinfo=tz)
            _, month_ta, month_en, _ = _tamil_date(noon)
            already = any(e["day"] == cell["gregorian"] and e["type"] == "tamil_month" for e in events)
            if not already:
                events.append(
                    {
                        "day": cell["gregorian"],
                        "weekday": d.strftime("%a").upper(),
                        "title": f"{month_ta} பிறப்பு · {month_en} begins",
                        "subtitle": "Tamil month start",
                        "type": "tamil_month",
                    }
                )

    events.sort(key=lambda e: (0 if e["type"] == "public_holiday" else 1, e["day"]))
    span = " – ".join(tamil_months) if tamil_months else ""

    return {
        "year": year,
        "month": month,
        "place": {"id": place["id"], "label": place["label"], "region": place["region"]},
        "tamil_span": span,
        "days": days,
        "events": events,
    }


def resolve_place(lat: float, lng: float) -> dict:
    return nearest_place(lat, lng) if lat is not None else default_place()
