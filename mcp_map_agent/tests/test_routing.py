import sys
import os
import asyncio


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

import asyncio
from servers.routing_server.server import (
    _route_impl,
    _travel_time_impl,
    _distance_matrix_impl,
)


def test_route_simple():
    async def _run():
        # Example: Beirut to Tripoli 
        res = await _route_impl(
            33.8938, 35.5018,   # Beirut
            34.4367, 35.8497,   # Tripoli
        )
        assert "distance_km" in res and "duration_min" in res

    asyncio.run(_run())


def test_travel_time_simple():
    async def _run():
        res = await _travel_time_impl(
            33.8938, 35.5018,
            34.4367, 35.8497,
        )
        assert "duration_min" in res

    asyncio.run(_run())


def test_distance_matrix_three_points():
    async def _run():
        lats = [33.8938, 34.4367, 33.8547]
        lons = [35.5018, 35.8497, 35.8623]
        res = await _distance_matrix_impl(lats, lons)
        assert "durations" in res and "distances" in res

    asyncio.run(_run())
