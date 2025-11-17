from mcp.server.fastmcp import FastMCP
import httpx
from typing import Dict, Any, List

mcp = FastMCP("routing_server")

BASE_URL = "http://router.project-osrm.org"


async def _route_impl(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> Dict[str, Any]:
    coords = f"{origin_lon},{origin_lat};{dest_lon},{dest_lat}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_URL}/route/v1/driving/{coords}",
            params={"overview": "full", "geometries": "geojson"},
        )
    data = resp.json()
    if data.get("code") != "Ok":
        return {"error": data.get("message", "Route not found")}
    route = data["routes"][0]
    return {
        "distance_km": route["distance"] / 1000.0,
        "duration_min": route["duration"] / 60.0,
        "geometry": route["geometry"], 
    }


async def _travel_time_impl(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> Dict[str, Any]:
    route = await _route_impl(origin_lat, origin_lon, dest_lat, dest_lon)
    if "error" in route:
        return route
    return {"duration_min": route["duration_min"]}


async def _distance_matrix_impl(
    lats: List[float],
    lons: List[float],
) -> Dict[str, Any]:
    """
    lats[i], lons[i] represent the same point.
    """
    if len(lats) != len(lons):
        return {"error": "lats and lons must have same length"}

    coords = ";".join(f"{lon},{lat}" for lat, lon in zip(lats, lons))

    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_URL}/table/v1/driving/{coords}",
            params={"annotations": "duration,distance"},
        )
    data = resp.json()
    if data.get("code") != "Ok":
        return {"error": "Matrix request failed"}

    return {
        "durations": data.get("durations"),  
        "distances": data.get("distances"),  
    }


@mcp.tool()
async def get_route(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> Dict[str, Any]:
    """
    Compute a driving route between origin and destination coordinates.

    Returns distance (km), duration (min), and GeoJSON geometry.
    """
    return await _route_impl(origin_lat, origin_lon, dest_lat, dest_lon)


@mcp.tool()
async def get_travel_time(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> Dict[str, Any]:
    """
    Return only the estimated driving time (in minutes) between two points.
    """
    return await _travel_time_impl(origin_lat, origin_lon, dest_lat, dest_lon)


@mcp.tool()
async def get_distance_matrix(
    lats: List[float],
    lons: List[float],
) -> Dict[str, Any]:
    """
    Compute a distance & duration matrix between multiple points.
    lats[i], lons[i] are the coordinates of point i.
    """
    return await _distance_matrix_impl(lats, lons)


if __name__ == "__main__":
    mcp.run()
