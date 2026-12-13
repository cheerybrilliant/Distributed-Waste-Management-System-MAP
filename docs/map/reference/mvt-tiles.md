# MVT Tile Endpoint

**Feature ID:** 28  
**Role:** IMP  
**Objective:** 2 – Colour-coded map of waste volume and road condition  
**Service:** `map-tiles`  
**Depends on:** Feature 24 (Viewport)

## Purpose

The Map Tiles service provides Mapbox Vector Tiles (MVT) so that map clients can render waste locations and road conditions efficiently. Instead of sending full GeoJSON for the whole viewport, the client requests only the tiles it needs using standard `z/x/y` coordinates.

## Endpoint

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/tiles/{z}/{x}/{y}.mvt` | Returns a binary Mapbox Vector Tile |
| `GET` | `/health` | Health check |
| `GET` | `/` | Service information |

**OpenAPI specification:** [map-tiles.yaml](../../api/map-tiles.yaml)

### Path parameters

| Name | Type | Description |
|------|------|-------------|
| `z` | integer | Zoom level (0–22) |
| `x` | integer | Tile column |
| `y` | integer | Tile row |

### Response

- **200** – Binary MVT tile (`application/vnd.mapbox-vector-tile`)
- **204** – Empty tile (no features in this tile)
- **400** – Invalid tile coordinates

## Current implementation status

- FastAPI service skeleton is in place
- Basic MVT generation using `mapbox-vector-tile` works
- Placeholder geometry is returned (real data from Feature 24 / PostGIS will be connected later)
- Dockerfile and requirements are provided

## How to run locally

```bash
cd services/map-tiles
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

testing the endpoints:
http://127.0.0.1:8000/tiles/10/500/500.mvt
http://127.0.0.1:8000/docs

docker run:
docker build -t dwms-map-tiles -f services/map-tiles/Dockerfile services/map-tiles
docker run -p 8000:8000 dwms-map-tiles

| Variable | Default | Description |
| --- | --- | --- |
| (none yet) | – | Future: database URL, cache TTL, etc. |


Known LIMITATIONS:
Currently returns placeholder point data
No real connection to the viewport service or PostGIS yet
No caching layer beyond simple HTTP headers
Unit tests still to be added

Related documents:
OpenAPI: docs/api/map-tiles.yaml
Service code: services/map-tiles/
ADR (to be written): docs/architecture/adr/0003-mvt-tiles.md