"""De async API-client van de voorbeeldintegratie, tegen de mock-server."""

import asyncio
import importlib.util
from pathlib import Path

import aiohttp
import pytest

API = (Path(__file__).resolve().parent.parent / "examples" / "home-assistant" / "custom_components"
       / "open_koppelingen_voorbeeld" / "api.py")
spec = importlib.util.spec_from_file_location("ok_api", API)
ok_api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ok_api)


def run(coro):
    return asyncio.run(coro)


def test_client_reads_all_endpoints(mock):
    async def go():
        async with aiohttp.ClientSession() as session:
            client = ok_api.EnergyApiClient(session, f"{mock}/energy/v1/", "demo-token")
            return await client.get_contract(), await client.get_tariffs(), await client.get_prices()

    contract, tariffs, prices = run(go())
    assert contract["contract_id"] == "C-000123"
    assert tariffs["components"]
    assert len(prices["prices"]) in (92, 96, 100)


def test_client_auth_error(mock):
    async def go():
        async with aiohttp.ClientSession() as session:
            await ok_api.EnergyApiClient(session, f"{mock}/energy/v1", "fout").get_contract()

    with pytest.raises(ok_api.AuthError):
        run(go())


def test_client_connection_error():
    async def go():
        async with aiohttp.ClientSession() as session:
            await ok_api.EnergyApiClient(session, "http://127.0.0.1:9/energy/v1", "x").get_contract()

    with pytest.raises(ok_api.ApiError):
        run(go())
