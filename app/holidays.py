from __future__ import annotations

from datetime import date

# Static civil holidays. Tamil month-starts are generated from the engine.
HOLIDAYS: list[dict] = [
    {"date": "2025-01-01", "title": "New Year's Day", "type": "public_holiday", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2025-01-14", "title": "Thai Pongal", "title_ta": "தைப்பொங்கல்", "type": "festival", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2025-08-31", "title": "National Day", "type": "public_holiday", "regions": ["MY-SEL"]},
    {"date": "2025-12-25", "title": "Christmas", "type": "public_holiday", "regions": ["MY-SEL", "SG"]},
    {"date": "2026-01-01", "title": "New Year's Day", "type": "public_holiday", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2026-01-14", "title": "Thai Pongal", "title_ta": "தைப்பொங்கல்", "type": "festival", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2026-01-15", "title": "Thiruvalluvar Day", "type": "festival", "regions": ["IN-TN"]},
    {"date": "2026-08-09", "title": "National Day", "type": "public_holiday", "regions": ["SG"]},
    {"date": "2026-08-31", "title": "National Day", "type": "public_holiday", "regions": ["MY-SEL"]},
    {"date": "2026-09-16", "title": "Malaysia Day", "type": "public_holiday", "regions": ["MY-SEL"]},
    {"date": "2026-12-25", "title": "Christmas", "type": "public_holiday", "regions": ["MY-SEL", "SG"]},
    {"date": "2027-01-01", "title": "New Year's Day", "type": "public_holiday", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2027-01-14", "title": "Thai Pongal", "title_ta": "தைப்பொங்கல்", "type": "festival", "regions": ["MY-SEL", "SG", "IN-TN"]},
    {"date": "2027-12-25", "title": "Christmas", "type": "public_holiday", "regions": ["MY-SEL", "SG"]},
]


def holidays_for(region: str, start: date, end: date) -> list[dict]:
    out = []
    for item in HOLIDAYS:
        d = date.fromisoformat(item["date"])
        if start <= d <= end and region in item["regions"]:
            out.append({**item, "date": d.isoformat()})
    return out


def next_festival(region: str, after: date) -> dict | None:
    upcoming = []
    for item in HOLIDAYS:
        d = date.fromisoformat(item["date"])
        if d >= after and item["type"] == "festival" and region in item["regions"]:
            upcoming.append({**item, "date": d.isoformat()})
    if not upcoming:
        return None
    upcoming.sort(key=lambda x: x["date"])
    return upcoming[0]
