from mcp.server.fastmcp import FastMCP
import httpx
from typing import Dict, Any, List


mcp = FastMCP("geocoding_server")

BASE_URL = "https://nominatim.openstreetmap.org"
HEADERS = {"User-Agent": "mcp-map-agent-student-project"}


async def _forward_geocode_impl(address: str) -> Dict[str, Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_URL}/search",
            params={"q": address, "format": "json", "limit": 1},
            headers=HEADERS,
        )
    data = resp.json()
    if not data:
        return {"error": "Address not found"}
    item = data[0]
    return {
        "input_address": address,
        "latitude": float(item["lat"]),
        "longitude": float(item["lon"]),
        "display_name": item.get("display_name"),
    }


async def _reverse_geocode_impl(lat: float, lon: float) -> Dict[str, Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_URL}/reverse",
            params={"lat": lat, "lon": lon, "format": "json"},
            headers=HEADERS,
        )
    data = resp.json()
    if "error" in data:
        return {"error": data["error"]}
    return {
        "latitude": lat,
        "longitude": lon,
        "address": data.get("display_name"),
    }


async def _search_places_impl(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_URL}/search",
            params={"q": query, "format": "json", "limit": limit},
            headers=HEADERS,
        )
    data = resp.json()
    results: List[Dict[str, Any]] = []
    for item in data:
        results.append(
            {
                "name": item.get("display_name"),
                "latitude": float(item["lat"]),
                "longitude": float(item["lon"]),
                "type": item.get("type"),
            }
        )
    return results


@mcp.tool()
async def forward_geocode(address: str) -> Dict[str, Any]:
    """
    Convert a human-readable address into coordinates (lat, lon)
    using OpenStreetMap Nominatim.
    """
    return await _forward_geocode_impl(address)


@mcp.tool()
async def reverse_geocode(lat: float, lon: float) -> Dict[str, Any]:
    """
    Convert coordinates into a human-readable address using Nominatim.
    """
    return await _reverse_geocode_impl(lat, lon)


@mcp.tool()
async def search_places(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """
    Search for points of interest (POIs) matching the query.
    Example: "pharmacy in Beirut".
    """
    return await _search_places_impl(query, limit)


if __name__ == "__main__":
    mcp.run()
