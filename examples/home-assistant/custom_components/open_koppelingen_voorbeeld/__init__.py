"""Voorbeeldintegratie van open-koppelingen: een officiële, gedocumenteerde API in HA."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import EnergyApiClient
from .const import CONF_BASE_URL, CONF_TOKEN
from .coordinator import OpenKoppelingenCoordinator

PLATFORMS = [Platform.SENSOR]

type OpenKoppelingenConfigEntry = ConfigEntry[OpenKoppelingenCoordinator]


async def async_setup_entry(hass: HomeAssistant, entry: OpenKoppelingenConfigEntry) -> bool:
    """Integratie starten vanuit een config entry."""
    client = EnergyApiClient(
        async_get_clientsession(hass), entry.data[CONF_BASE_URL], entry.data[CONF_TOKEN]
    )
    coordinator = OpenKoppelingenCoordinator(hass, entry, client)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: OpenKoppelingenConfigEntry) -> bool:
    """Integratie stoppen."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
