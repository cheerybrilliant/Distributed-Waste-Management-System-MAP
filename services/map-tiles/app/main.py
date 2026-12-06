from fastapi import FastAPI, Response

app = FastAPI(
    title="DWMS Map Tiles Service",
    description="Serves Mapbox Vector Tiles (MVT) for Feature 28",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "service": "map-tiles",
        "feature": 28,
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tiles/{z}/{x}/{y}.mvt")
def get_mvt_tile(z: int, x: int, y: int):
    # Temporary placeholder – will return empty tile for now
    return Response(
        content=b"",
        media_type="application/vnd.mapbox-vector-tile",
        status_code=204
    )