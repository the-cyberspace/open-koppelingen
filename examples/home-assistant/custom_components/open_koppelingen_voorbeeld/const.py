"""Constanten voor de voorbeeldintegratie."""

from datetime import timedelta

DOMAIN = "open_koppelingen_voorbeeld"
CONF_BASE_URL = "base_url"
CONF_TOKEN = "token"
DEFAULT_BASE_URL = "http://127.0.0.1:8080/energy/v1"
UPDATE_INTERVAL = timedelta(minutes=15)
