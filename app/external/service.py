import json
from pathlib import Path
from typing import Any, Dict

import httpx

FALLBACK_PATH = Path(__file__).resolve().parent.parent / "static" / "fallback_outfit.json"
WEATHER_URL = "https://wttr.in/{city}?format=j1"


def _load_fallback(city: str) -> Dict[str, Any]:
    data = json.loads(FALLBACK_PATH.read_text(encoding="utf-8"))
    data.setdefault("city", city)
    data.setdefault("source", "fallback")
    return data


def _build_recommendation(temperature_c: float, description: str) -> str:
    if temperature_c <= 0:
        return "Warmer Mantel, Schal und Muetze"
    if temperature_c <= 10:
        return "Uebergangsjacke und warme Schuhe"
    if temperature_c <= 20:
        return "Langarmshirt oder leichter Pullover"
    if temperature_c <= 26:
        return "T-Shirt und Jeans"
    return "Leichte Kleidung und viel Wasser"


async def fetch_outfit(city: str) -> Dict[str, Any]:
    url = WEATHER_URL.format(city=city)
    async with httpx.AsyncClient(timeout=5.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        payload = response.json()
    try:
        current = payload["current_condition"][0]
        temp_c = float(current["temp_C"])
        description = current["weatherDesc"][0]["value"]
    except (KeyError, IndexError, ValueError, TypeError):
        return _load_fallback(city)

    return {
        "city": city,
        "temperature_c": temp_c,
        "conditions": description,
        "recommendation": _build_recommendation(temp_c, description),
        "source": "wttr.in",
    }


async def get_outfit_with_fallback(city: str) -> Dict[str, Any]:
    try:
        return await fetch_outfit(city)
    except httpx.HTTPError:
        return _load_fallback(city)
