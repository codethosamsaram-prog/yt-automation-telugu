"""Real coordinates for map scenes (CLAUDE.md: "Coordinates must be real"), via OpenStreetMap's Nominatim
(keyless; found via github.com/public-apis/public-apis).

    python -m ytauto.geo "Kedarnath Temple" "Longewala" "Tata Motors Sanand plant"     # searches India only
    python -m ytauto.geo --world "Alcatraz Island"                                     # anywhere
prints  [lon, lat]  + the full place name per place. READ the name: "Kedarnath Temple" without the India filter
matched a temple in Bhaktapur, Nepal, and with it a small temple in Gujarat. Always add district + state
("Kedarnath Temple, Rudraprayag, Uttarakhand") and check the state in the printed name; the top 3 matches print.

Nominatim's usage policy: at most 1 request per second, an identifying User-Agent, no bulk geocoding.
Results are cached in data/geo.json so a place is looked up once, ever.
"""

from __future__ import annotations

import json
import sys
import time

import requests

from . import settings

CACHE = settings.ROOT / "data" / "geo.json"


def lookup(place: str, world: bool = False) -> dict | None:
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    ck = f"{place}|{'world' if world else 'in'}"
    if ck in cache:
        return cache[ck]
    time.sleep(1.1)  # Nominatim: max 1 request/second
    r = requests.get("https://nominatim.openstreetmap.org/search", timeout=30,
                     headers={"User-Agent": settings.USER_AGENT, "Accept-Language": "en"},
                     params={"q": place, "format": "jsonv2", "limit": 3, **({} if world else {"countrycodes": "in"})})
    r.raise_for_status()
    hits = r.json()
    alts = [{"lonlat": [round(float(h["lon"]), 4), round(float(h["lat"]), 4)], "name": h.get("display_name", "")[:120]}
            for h in hits]
    hit = {**alts[0], "alternatives": alts[1:]} if alts else None
    cache[ck] = hit
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    return hit


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    bad, args = 0, sys.argv[1:]
    world = "--world" in args
    for place in [a for a in args if a != "--world"]:
        hit = lookup(place, world)
        if hit:
            print(f"{place}: {json.dumps(hit['lonlat'])}   ({hit['name']})")
            for alt in hit.get("alternatives", []):
                print(f"    or {json.dumps(alt['lonlat'])}   ({alt['name']})")
        else:
            bad += 1
            print(f"{place}: NOT FOUND - try a more specific name (add the town/state)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
