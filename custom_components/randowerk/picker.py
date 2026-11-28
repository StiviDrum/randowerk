"""Random picking from the configured lists, with a no-repeat memory."""

from __future__ import annotations

import random
from typing import Any

from .const import CONF_DESCRIPTION, CONF_LISTS, CONF_NO_REPEAT, CONF_WORDS


class Picker:
    """Reads the lists from the config entry options; remembers the last pick."""

    def __init__(self, options: dict[str, Any]) -> None:
        """Start with the entry options."""
        self.options = options
        self._last: dict[str, str] = {}

    @property
    def lists(self) -> dict[str, dict[str, Any]]:
        """All lists by variable name."""
        return self.options.get(CONF_LISTS, {})

    def pick(self, name: str, count: int = 1) -> list[str]:
        """Return `count` distinct random words of list `name` (KeyError if unknown)."""
        data = self.lists[name]
        words: list[str] = data[CONF_WORDS]
        count = min(count, len(words))
        pool = words
        last = self._last.get(name)
        if data.get(CONF_NO_REPEAT, True) and last in words and len(words) > count:
            pool = [w for w in words if w != last]
        picked = random.sample(pool, count)
        self._last[name] = picked[-1]
        return picked

    # Läutwerk variable provider contract -----------------------------------

    title = "Randowerk"

    def variables(self) -> list[dict[str, str]]:
        """Variables offered to Läutwerk's editor."""
        return [
            {
                "name": name,
                "description": data.get(CONF_DESCRIPTION) or name,
                "example": data[CONF_WORDS][0],
            }
            for name, data in self.lists.items()
        ]

    async def async_values(self, names: set[str], context: dict) -> dict[str, str]:
        """Random entry for each known name; unknown names are left out."""
        return {name: self.pick(name)[0] for name in names if name in self.lists}
