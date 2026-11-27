# Tamil Panchangam API

Place + time engine for the Flutter app. No social features.

## Run

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Endpoints

- `GET /health`
- `GET /v1/places`
- `GET /v1/places/nearest?lat=&lng=`
- `GET /v1/panchangam/now?lat=&lng=&datetime=2026-11-25T11:36:00+08:00`
- `GET /v1/calendar?year=2026&month=12&place_id=kl`

On first launch the app sends GPS coordinates and the device datetime. The engine snaps to the nearest city for the dropdown and calculates sunrise, Rahu Kalam, tithi, and Tamil date for those coordinates.
