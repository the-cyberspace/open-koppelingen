"""Kleine async-client voor de voorbeeld-energie-API (zie examples/openapi).

Bewust los van Home Assistant gehouden, zodat je hem apart kunt testen en later als
eigen Python-pakket op PyPI kunt zetten (zo doen core-integraties het ook).
"""

from __future__ import annotations

from typing import Any

import aiohttp


class ApiError(Exception):
    """Algemene fout bij het praten met de API."""


class AuthError(ApiError):
    """Sleutel ongeldig of ingetrokken."""


class EnergyApiClient:
    """Client voor /contract, /tariffs en /prices."""

    def __init__(self, session: aiohttp.ClientSession, base_url: str, token: str) -> None:
        self._session = session
        self._base_url = base_url.rstrip("/")
        self._token = token

    async def _get(self, path: str, params: dict[str, str] | None = None) -> dict[str, Any]:
        try:
            async with self._session.get(
                f"{self._base_url}{path}",
                params=params,
                headers={"Authorization": f"Bearer {self._token}", "Accept": "application/json"},
                timeout=aiohttp.ClientTimeout(total=15),
            ) as resp:
                if resp.status == 401:
                    raise AuthError("Sleutel geweigerd")
                if resp.status == 429:
                    raise ApiError(f"Te veel verzoeken, opnieuw over {resp.headers.get('Retry-After', '?')} s")
                if resp.status >= 400:
                    raise ApiError(f"HTTP {resp.status}: {await resp.text()}")
                return await resp.json(content_type=None)
        except aiohttp.ClientError as err:
            raise ApiError(f"Verbindingsfout: {err}") from err

    async def get_contract(self) -> dict[str, Any]:
        return await self._get("/contract")

    async def get_tariffs(self) -> dict[str, Any]:
        return await self._get("/tariffs")

    async def get_prices(self) -> dict[str, Any]:
        return await self._get("/prices")
