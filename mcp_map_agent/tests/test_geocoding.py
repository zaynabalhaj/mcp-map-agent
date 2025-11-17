import asyncio
import sys
import os
import asyncio


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)


from servers.geocoding_server.server import (
    _forward_geocode_impl,
    _reverse_geocode_impl,
    _search_places_impl,
)


def test_forward_geocode_beirut():
    async def _run():
        res = await _forward_geocode_impl("Beirut, Lebanon")
        assert "latitude" in res and "longitude" in res

    asyncio.run(_run())


def test_reverse_geocode_beirut_coord():
    async def _run():
        # estimate coordinates of Beirut
        res = await _reverse_geocode_impl(33.8938, 35.5018)
        assert "address" in res

    asyncio.run(_run())


def test_search_places_pharmacy():
    async def _run():
        res = await _search_places_impl("pharmacy in Beirut", limit=3)
        assert isinstance(res, list)
        assert len(res) <= 3

    asyncio.run(_run())
