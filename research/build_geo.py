"""Build motion/src/geo/india.json: Indian state borders, main rivers and India's outline for the map scenes.

Why (test render 2026-12-18): a state-level map (Telangana) showed one pin on an empty dark frame: the map only had
110 m country outlines and a 10-degree grid, so zoomed in there was nothing to see. Source: Natural Earth 1:10m
(public domain). India's outline uses Natural Earth's India point-of-view file (the boundary as India draws it).
Runs in GitHub Actions (.github/workflows/geodata.yml), not on the owner's laptop.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests
from shapely.geometry import MultiPolygon, Polygon, box, mapping, shape
from shapely.geometry.polygon import orient

NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
BBOX = box(60.0, 4.0, 100.0, 38.0)          # South Asia: India + neighbours' edges, Sri Lanka, Bay of Bengal
OUT = Path(__file__).resolve().parents[1] / "motion" / "src" / "geo" / "india.json"


def get(name: str) -> dict:
    for attempt in range(4):
        try:
            r = requests.get(NE + name, timeout=300)
            r.raise_for_status()
            return r.json()
        except Exception as exc:  # noqa: BLE001
            print(f"{name}: {exc} (try {attempt + 1})", file=sys.stderr)
    raise SystemExit(f"could not download {name}")


def cw(geom):
    """d3-geo needs CLOCKWISE outer rings (RFC 7946 GeoJSON is the other way); a counter-clockwise state would be
    read as 'the whole globe except this state' and fill the frame."""
    if isinstance(geom, Polygon):
        return orient(geom, sign=-1.0)
    if isinstance(geom, MultiPolygon):
        return MultiPolygon([orient(p, sign=-1.0) for p in geom.geoms])
    return geom


def rnd(geom, nd: int = 3):
    """Round coordinates (3 decimals ~ 110 m) to keep the file small; polygons clockwise for d3."""
    geom = cw(geom)
    def walk(c):
        return [walk(x) for x in c] if isinstance(c[0], (list, tuple)) else [round(c[0], nd), round(c[1], nd)]
    g = mapping(geom)
    return {"type": g["type"], "coordinates": walk(g["coordinates"])}


def main() -> None:
    feats = []
    states = get("ne_10m_admin_1_states_provinces.geojson")
    for f in states["features"]:
        p = f["properties"]
        if p.get("adm0_a3") != "IND" or not f.get("geometry"):
            continue
        g = shape(f["geometry"]).simplify(0.01, preserve_topology=True)
        feats.append({"type": "Feature", "properties": {"kind": "state", "name": p.get("name")}, "geometry": rnd(g)})
    print("states", len(feats))
    rivers = get("ne_10m_rivers_lake_centerlines.geojson")
    n = 0
    for f in rivers["features"]:
        p = f["properties"]
        if not f.get("geometry") or (p.get("scalerank") or 99) > 8:
            continue
        g = shape(f["geometry"])
        if not g.intersects(BBOX):
            continue
        g = g.intersection(BBOX).simplify(0.01, preserve_topology=False)
        if g.is_empty or g.length < 0.5:
            continue
        feats.append({"type": "Feature", "properties": {"kind": "river", "name": p.get("name") or ""},
                      "geometry": rnd(g)})
        n += 1
    print("rivers", n)
    pov = get("ne_10m_admin_0_countries_ind.geojson")
    for f in pov["features"]:
        if f["properties"].get("ADM0_A3") == "IND" or f["properties"].get("adm0_a3") == "IND":
            g = shape(f["geometry"]).simplify(0.01, preserve_topology=True)
            feats.append({"type": "Feature", "properties": {"kind": "country", "name": "India"}, "geometry": rnd(g)})
            print("india outline ok")
            break
    else:
        raise SystemExit("India outline not found in the POV file")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"type": "FeatureCollection", "features": feats}, separators=(",", ":")),
                   encoding="utf-8")
    print(OUT, OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
