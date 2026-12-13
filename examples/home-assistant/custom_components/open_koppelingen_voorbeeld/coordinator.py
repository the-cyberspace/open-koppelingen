"""Coördinator: haalt alle data in één ronde op, sensoren lezen daaruit."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import ApiError, AuthError, EnergyApiClient
from .const import DOMAIN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)


class OpenKoppelingenCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Eén coördinator per config entry."""

    config_entry: ConfigEntry

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry, client: EnergyApiClient) -> None:
        super().__init__(
            hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=UPDATE_INTERVAL
        )
        self.client = client

    async def _async_update_data(self) -> dict[str, Any]:
        try:
            return {
                "contract": await self.client.get_contract(),
                "tariffs": await self.client.get_tariffs(),
                "prices": await self.client.get_prices(),
            }
        except AuthError as err:
            # Laat Home Assistant de gebruiker om een nieuwe sleutel vragen
            raise ConfigEntryAuthFailed(str(err)) from err
        except ApiError as err:
            raise UpdateFailed(str(err)) from err
