"""Sensoren: actuele prijs, leveringstarief en termijnbedrag."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from . import OpenKoppelingenConfigEntry
from .const import DOMAIN
from .coordinator import OpenKoppelingenCoordinator


def _current_price(data: dict[str, Any]) -> float | None:
    now = dt_util.now()
    for point in data["prices"]["prices"]:
        if datetime.fromisoformat(point["start"]) <= now < datetime.fromisoformat(point["end"]):
            return point["price"]
    return None


def _delivery_tariff(data: dict[str, Any]) -> float | None:
    for comp in data["tariffs"]["components"]:
        if comp["component"] == "delivery" and comp["commodity"] == "electricity":
            return comp["amount"]
    return None


@dataclass(frozen=True, kw_only=True)
class OkSensorDescription(SensorEntityDescription):
    """Beschrijving plus een functie die de waarde uit de data haalt."""

    value_fn: Callable[[dict[str, Any]], float | None]


SENSORS: tuple[OkSensorDescription, ...] = (
    OkSensorDescription(
        key="price_now",
        translation_key="price_now",
        native_unit_of_measurement="EUR/kWh",
        suggested_display_precision=3,
        value_fn=_current_price,
    ),
    OkSensorDescription(
        key="delivery_tariff",
        translation_key="delivery_tariff",
        native_unit_of_measurement="EUR/kWh",
        suggested_display_precision=3,
        value_fn=_delivery_tariff,
    ),
    OkSensorDescription(
        key="monthly_instalment",
        translation_key="monthly_instalment",
        native_unit_of_measurement="EUR",
        suggested_display_precision=2,
        value_fn=lambda d: d["contract"]["monthly_instalment"]["amount"],
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OpenKoppelingenConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    coordinator = entry.runtime_data
    async_add_entities(OkSensor(coordinator, description) for description in SENSORS)


class OkSensor(CoordinatorEntity[OpenKoppelingenCoordinator], SensorEntity):
    """Eén sensor op basis van de coördinatordata."""

    _attr_has_entity_name = True
    entity_description: OkSensorDescription

    def __init__(self, coordinator: OpenKoppelingenCoordinator, description: OkSensorDescription) -> None:
        super().__init__(coordinator)
        self.entity_description = description
        entry = coordinator.config_entry
        self._attr_unique_id = f"{entry.unique_id}_{description.key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.unique_id or entry.entry_id)},
            name=entry.title,
            manufacturer="Voorbeeldleverancier (fictief)",
            entry_type=DeviceEntryType.SERVICE,
        )

    @property
    def native_value(self) -> float | None:
        return self.entity_description.value_fn(self.coordinator.data)
