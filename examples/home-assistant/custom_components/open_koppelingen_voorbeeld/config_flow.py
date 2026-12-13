"""Config flow: de gebruiker vult adres en persoonlijke sleutel in via de UI."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import ApiError, AuthError, EnergyApiClient
from .const import CONF_BASE_URL, CONF_TOKEN, DEFAULT_BASE_URL, DOMAIN

SCHEMA = vol.Schema(
    {
        vol.Required(CONF_BASE_URL, default=DEFAULT_BASE_URL): str,
        vol.Required(CONF_TOKEN): str,
    }
)


class OpenKoppelingenConfigFlow(ConfigFlow, domain=DOMAIN):
    """Eenvoudige flow: gegevens invullen, verbinding testen, klaar."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            client = EnergyApiClient(
                async_get_clientsession(self.hass), user_input[CONF_BASE_URL], user_input[CONF_TOKEN]
            )
            try:
                contract = await client.get_contract()
            except AuthError:
                errors["base"] = "invalid_auth"
            except ApiError:
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(contract["contract_id"])
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title=contract["product_name"], data=user_input)
        return self.async_show_form(step_id="user", data_schema=SCHEMA, errors=errors)
