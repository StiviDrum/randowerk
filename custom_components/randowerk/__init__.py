"""Randowerk: word lists that return a random entry (e.g. for Läutwerk texts)."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import config_validation as cv
import voluptuous as vol

from .const import DOMAIN, EVENT_PROVIDERS_CHANGED, PROVIDERS_KEY
from .picker import Picker

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

type RandowerkConfigEntry = ConfigEntry[Picker]

PICK_SCHEMA = vol.Schema(
    {
        vol.Required("list"): cv.string,
        vol.Optional("count", default=1): vol.All(vol.Coerce(int), vol.Range(1, 10)),
    }
)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Register the pick action."""

    async def _pick(call: ServiceCall) -> dict[str, object]:
        entries = hass.config_entries.async_loaded_entries(DOMAIN)
        if not entries:
            raise ServiceValidationError(
                translation_domain=DOMAIN, translation_key="not_loaded"
            )
        picker: Picker = entries[0].runtime_data
        name = call.data["list"].strip().lower()
        if name not in picker.lists:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="unknown_list",
                translation_placeholders={
                    "list": name,
                    "lists": ", ".join(sorted(picker.lists)) or "-",
                },
            )
        count = call.data["count"]
        if count > len(picker.lists[name]["words"]):
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="count_too_high",
                translation_placeholders={"list": name},
            )
        values = picker.pick(name, count)
        return {"value": values[0], "values": values}

    hass.services.async_register(
        DOMAIN,
        "pick",
        _pick,
        schema=PICK_SCHEMA,
        supports_response=SupportsResponse.ONLY,
    )
    return True


def _notify_providers_changed(hass: HomeAssistant) -> None:
    hass.bus.async_fire(EVENT_PROVIDERS_CHANGED)


async def async_setup_entry(hass: HomeAssistant, entry: RandowerkConfigEntry) -> bool:
    """Set up Randowerk and announce it to Läutwerk."""
    picker = Picker(dict(entry.options))
    entry.runtime_data = picker
    hass.data.setdefault(PROVIDERS_KEY, {})[DOMAIN] = picker
    entry.async_on_unload(entry.add_update_listener(_async_options_updated))
    _notify_providers_changed(hass)
    return True


async def _async_options_updated(
    hass: HomeAssistant, entry: RandowerkConfigEntry
) -> None:
    """Use the edited lists and tell Läutwerk."""
    entry.runtime_data.options = dict(entry.options)
    _notify_providers_changed(hass)


async def async_unload_entry(hass: HomeAssistant, entry: RandowerkConfigEntry) -> bool:
    """Remove the provider again."""
    hass.data.get(PROVIDERS_KEY, {}).pop(DOMAIN, None)
    _notify_providers_changed(hass)
    return True
