from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import swisseph as swe
from astral import Observer
from astral.sun import sun as astral_sun

# sepl_18.se1 + semo_18.se1 from https://github.com/aloistr/swisseph/tree/master/ephe
_EPHE_DIR = Path(__file__).resolve().parent.parent / "ephe"
_FLAGS: int | None = None


def _init_swe() -> int:
    global _FLAGS
    if _FLAGS is not None:
        return _FLAGS
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    if _EPHE_DIR.exists():
        swe.set_ephe_path(str(_EPHE_DIR))
    try:
        swe.calc_ut(swe.julday(2026, 11, 25, 12.0), swe.SUN, swe.FLG_SWIEPH)
        _FLAGS = swe.FLG_SWIEPH | swe.FLG_SPEED
    except Exception:
        _FLAGS = swe.FLG_MOSEPH | swe.FLG_SPEED
    return _FLAGS


def _jd_ut(dt: datetime) -> float:
    utc = dt.astimezone(timezone.utc)
    hour = utc.hour + utc.minute / 60.0 + utc.second / 3600.0 + utc.microsecond / 3.6e9
    return swe.julday(utc.year, utc.month, utc.day, hour)


def _lon(body: int, dt: datetime, sidereal: bool) -> float:
    flags = _init_swe()
    if sidereal:
        flags |= swe.FLG_SIDEREAL
    xx, _ = swe.calc_ut(_jd_ut(dt), body, flags)
    return xx[0] % 360.0


def sun_longitude(dt: datetime, sidereal: bool = False) -> float:
    return _lon(swe.SUN, dt, sidereal)


def moon_longitude(dt: datetime, sidereal: bool = False) -> float:
    return _lon(swe.MOON, dt, sidereal)


def elongation(dt: datetime) -> float:
    return (moon_longitude(dt) - sun_longitude(dt)) % 360.0


def sidereal_sun(dt: datetime) -> float:
    return sun_longitude(dt, sidereal=True)


def sidereal_moon(dt: datetime) -> float:
    return moon_longitude(dt, sidereal=True)


def tithi_index(dt: datetime) -> int:
    return int(elongation(dt) / 12.0) % 30


def nakshatra_index(dt: datetime) -> int:
    return int(sidereal_moon(dt) / (360.0 / 27.0)) % 27


def yoga_index(dt: datetime) -> int:
    return int(((sidereal_sun(dt) + sidereal_moon(dt)) % 360.0) / (360.0 / 27.0)) % 27


def karana_index(dt: datetime) -> int:
    return min(int(elongation(dt) / 6.0), 59)


def _crossing(start: datetime, current: int, indexer, hours: float = 40.0) -> datetime:
    lo = start
    hi = start + timedelta(hours=hours)
    if indexer(hi) == current:
        return hi
    for _ in range(42):
        mid = lo + (hi - lo) / 2
        if indexer(mid) == current:
            lo = mid
        else:
            hi = mid
    return hi


def tithi_end(dt: datetime) -> datetime:
    return _crossing(dt, tithi_index(dt), tithi_index)


def nakshatra_end(dt: datetime) -> datetime:
    return _crossing(dt, nakshatra_index(dt), nakshatra_index)


def sunrise_sunset(lat: float, lng: float, day: date, tzinfo) -> tuple[datetime, datetime]:
    observer = Observer(latitude=lat, longitude=lng)
    result = astral_sun(observer, date=day, tzinfo=tzinfo)
    return result["sunrise"], result["sunset"]
