from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from dateutil import parser as date_parser
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from .places import PLACES, default_place, get_place, nearest_place
from .panchangam import compute_calendar, compute_day

app = FastAPI(title="Tamil Panchangam API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _parse_when(raw: str | None, tz_name: str) -> datetime:
    tz = ZoneInfo(tz_name)
    if not raw:
        return datetime.now(tz)
    try:
        dt = date_parser.isoparse(raw)
    except (ValueError, OverflowError) as exc:
        raise HTTPException(status_code=400, detail="Invalid datetime") from exc
    if dt.tzinfo is None:
        return dt.replace(tzinfo=tz)
    return dt.astimezone(tz)


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/v1/places")
def list_places():
    return {"places": PLACES}


@app.get("/v1/places/nearest")
def places_nearest(
    lat: float = Query(..., ge=-90, le=90),
    lng: float = Query(..., ge=-180, le=180),
):
    place = nearest_place(lat, lng)
    return {"place": place}


@app.get("/v1/panchangam/now")
def panchangam_now(
    lat: float | None = Query(None, ge=-90, le=90),
    lng: float | None = Query(None, ge=-180, le=180),
    place_id: str | None = None,
    at: str | None = Query(None, alias="datetime"),
):
    place = get_place(place_id) if place_id else None
    if lat is None or lng is None:
        place = place or default_place()
        lat = place["lat"]
        lng = place["lng"]
    elif place is None:
        place = nearest_place(lat, lng)

    when = _parse_when(at, place["tz"])
    return compute_day(lat, lng, when, place)


@app.get("/v1/calendar")
def calendar(
    year: int = Query(..., ge=1900, le=2100),
    month: int = Query(..., ge=1, le=12),
    lat: float | None = Query(None, ge=-90, le=90),
    lng: float | None = Query(None, ge=-180, le=180),
    place_id: str | None = None,
):
    place = get_place(place_id) if place_id else None
    if lat is None or lng is None:
        place = place or default_place()
        lat = place["lat"]
        lng = place["lng"]
    elif place is None:
        place = nearest_place(lat, lng)
    return compute_calendar(lat, lng, year, month, place)
