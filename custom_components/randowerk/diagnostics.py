"""Diagnostics: list names and word counts only."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import CONF_LISTS, CONF_WORDS


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return list names with their number of words."""
    lists = entry.options.get(CONF_LISTS, {})
    return {"lists": {name: len(data[CONF_WORDS]) for name, data in lists.items()}}
