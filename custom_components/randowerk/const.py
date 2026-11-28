"""Constants for Randowerk."""

from __future__ import annotations

import re

DOMAIN = "randowerk"
NAME = "Randowerk"

CONF_LISTS = "lists"
CONF_EXAMPLES = "examples"
CONF_NAME = "name"
CONF_DESCRIPTION = "description"
CONF_WORDS = "words"
CONF_NO_REPEAT = "no_repeat"

PROVIDERS_KEY = "laeutwerk_variable_providers"
EVENT_PROVIDERS_CHANGED = "laeutwerk_variable_providers_changed"

# Text variables Läutwerk defines itself; a list must not shadow them.
RESERVED_NAMES = frozenset(
    {
        "titel",
        "rest",
        "beschreibung",
        "ort",
        "kalender",
        "wann",
        "datum",
        "uhrzeit",
        "person",
        "seit",
        "zustaendig",
        "nr",
        "stufe",
    }
)
NAME_RE = re.compile(r"^[a-z][a-z0-9_]*$")

EXAMPLE_LISTS: dict[str, dict] = {
    "beleidigung": {
        CONF_DESCRIPTION: "Mild insults",
        "description_de": "Harmlose Beleidigungen",
        CONF_WORDS: [
            "Pfeife",
            "Schnarchnase",
            "Trantüte",
            "Knalltüte",
            "Hornochse",
            "Dösbaddel",
            "Flachzange",
            "Schlafmütze",
            "Nasenbär",
            "Pappnase",
        ],
        CONF_NO_REPEAT: True,
    },
    "fluch": {
        CONF_DESCRIPTION: "Mild curses",
        "description_de": "Harmlose Flüche",
        CONF_WORDS: [
            "Herrgott nochmal",
            "Kruzifix",
            "Himmel, Arsch und Zwirn",
            "Verflixt und zugenäht",
            "Potz Blitz",
            "Sapperlot",
        ],
        CONF_NO_REPEAT: True,
    },
}
