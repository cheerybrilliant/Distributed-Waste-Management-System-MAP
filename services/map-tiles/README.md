# Map Tiles Service

Dedicated service that serves **Mapbox Vector Tiles (MVT)** for the Distributed Waste Management System (DWMS).

**Feature:** 28 (IMP)  
**Objective:** 2 – Colour-coded map of waste volume and road condition  
**Container:** `map-tiles`

## Overview

This service exposes a primary endpoint that returns binary Mapbox Vector Tiles. Map clients request tiles by standard `z/x/y` coordinates and receive vector data that can be styled according to the DWMS palette (waste amount + road condition).

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Service information |
| `GET` | `/health` | Health check |
| `GET` | `/tiles/{z}/{x}/{y}.mvt` | Returns a Mapbox Vector Tile |

OpenAPI specification: [docs/openapi.yaml](docs/openapi.yaml)

## Quick start (local)

```bash
cd services/map-tiles
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

Then open:

[127.0.0.1/docs](http://127.0.0.1:8000/docs)
[127.0.0.1/tiles/10/500/500.mvt](http://127.0.0.1:8000/tiles/10/500/500.mvt)

docker bash:
docker build -t dwms-map-tiles .
docker run -p 8000:8000 dwms-map-tiles

Current status:
Basic FastAPI skeleton and MVT generation working
Placeholder geometry (real data from Feature 24 / PostGIS to be integrated later)
OpenAPI specification included
Dockerfile provided

Related documentation:
Technical reference: docs/map/reference/mvt-tiles.md
OpenAPI (published): docs/api/map-tiles.yaml