from __future__ import annotations

from math import asin, cos, radians, sin, sqrt

PLACES: list[dict] = [
    {
        "id": "kl",
        "name": "Kuala Lumpur",
        "label": "Kuala Lumpur, MY",
        "country_code": "MY",
        "region": "Selangor",
        "lat": 3.1390,
        "lng": 101.6869,
        "tz": "Asia/Kuala_Lumpur",
        "holiday_region": "MY-SEL",
    },
    {
        "id": "pj",
        "name": "Petaling Jaya",
        "label": "Petaling Jaya, MY",
        "country_code": "MY",
        "region": "Selangor",
        "lat": 3.1073,
        "lng": 101.6067,
        "tz": "Asia/Kuala_Lumpur",
        "holiday_region": "MY-SEL",
    },
    {
        "id": "sg",
        "name": "Singapore",
        "label": "Singapore, SG",
        "country_code": "SG",
        "region": "Singapore",
        "lat": 1.3521,
        "lng": 103.8198,
        "tz": "Asia/Singapore",
        "holiday_region": "SG",
    },
    {
        "id": "chn",
        "name": "Chennai",
        "label": "Chennai, IN",
        "country_code": "IN",
        "region": "Tamil Nadu",
        "lat": 13.0827,
        "lng": 80.2707,
        "tz": "Asia/Kolkata",
        "holiday_region": "IN-TN",
    },
]


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = 6371.0
    dlat = radians(lat2 - lat1)
    dlng = radians(lng2 - lng1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlng / 2) ** 2
    return 2 * r * asin(sqrt(a))


def nearest_place(lat: float, lng: float) -> dict:
    return min(PLACES, key=lambda p: haversine_km(lat, lng, p["lat"], p["lng"]))


def get_place(place_id: str) -> dict | None:
    return next((p for p in PLACES if p["id"] == place_id), None)


def default_place() -> dict:
    return PLACES[0]
