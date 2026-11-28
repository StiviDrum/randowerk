"""Generate custom_components/randowerk/translations/{en,de}.json.

Run from the repository root after changing texts:
python scripts/build_translations.py
Only {placeholders} that the code passes may appear in curly braces.
"""

import json
import pathlib


def build(t: dict[str, tuple[str, str]]) -> dict[str, dict]:
    """Split {key: (en, de)} into the two languages."""
    return {
        "en": {k: v[0] for k, v in t.items()},
        "de": {k: v[1] for k, v in t.items()},
    }


T = {
    "user_desc": (
        "Randowerk keeps word lists and returns a random entry, for example as a variable in Läutwerk texts. Tick the box to start with two example lists (beleidigung and fluch); you can change them later under Configure.",
        "Randowerk verwaltet Wortlisten und liefert einen zufälligen Eintrag, zum Beispiel als Variable in Läutwerk-Texten. Mit dem Haken startest du mit zwei Beispiel-Listen (beleidigung und fluch); du kannst sie später unter Konfigurieren ändern.",
    ),
    "examples": ("Create example lists", "Beispiel-Listen anlegen"),
    "single": ("Randowerk is already set up.", "Randowerk ist bereits eingerichtet."),
    "menu_title": ("Word lists", "Wortlisten"),
    "menu_desc": (
        "Manage your lists. Each list becomes a variable for Läutwerk texts.",
        "Verwalte deine Listen. Jede Liste wird zu einer Variable für Läutwerk-Texte.",
    ),
    "add": ("Add list", "Liste hinzufügen"),
    "edit": ("Edit list", "Liste bearbeiten"),
    "delete": ("Delete list", "Liste löschen"),
    "add_title": ("Add list", "Liste hinzufügen"),
    "add_desc": (
        "The variable name is written in curly braces in Läutwerk texts, for example {example}. Allowed: lowercase letters a-z, digits and underscore, starting with a letter.",
        "Der Variablenname wird in Läutwerk-Texten in geschweifte Klammern gesetzt, zum Beispiel {example}. Erlaubt: Kleinbuchstaben a-z, Ziffern und Unterstrich, beginnend mit einem Buchstaben.",
    ),
    "edit_title": ("Choose list", "Liste wählen"),
    "edit_form_title": ("Edit list", "Liste bearbeiten"),
    "edit_form_desc": (
        "In Läutwerk texts, insert this list as {name} in curly braces (for example {example} for a list of that name).",
        "In Läutwerk-Texten setzt du diese Liste als {name} in geschweiften Klammern ein (zum Beispiel {example} bei einer Liste dieses Namens).",
    ),
    "delete_title": ("Choose list", "Liste wählen"),
    "confirm_title": ("Delete list?", "Liste löschen?"),
    "confirm_desc": (
        "Delete the list {name}? Läutwerk texts that still use it will show the placeholder unchanged.",
        "Liste {name} löschen? Läutwerk-Texte, die sie noch verwenden, zeigen dann den Platzhalter unverändert an.",
    ),
    "confirm": ("Yes, delete it", "Ja, löschen"),
    "f_name": ("Variable name", "Variablenname"),
    "f_desc": ("Description", "Beschreibung"),
    "f_words": ("Words (one per line)", "Wörter (eines pro Zeile)"),
    "f_words_d": (
        "At least two entries; empty lines are ignored.",
        "Mindestens zwei Einträge; leere Zeilen werden ignoriert.",
    ),
    "f_norep": (
        "Do not repeat the same word twice in a row",
        "Nicht zweimal hintereinander dasselbe",
    ),
    "e_invalid": (
        "Use lowercase letters a-z, digits and underscore, starting with a letter.",
        "Nur Kleinbuchstaben a-z, Ziffern und Unterstrich, beginnend mit einem Buchstaben.",
    ),
    "e_reserved": (
        "This name is already used by a Läutwerk variable (titel, rest, beschreibung, ort, kalender, wann, datum, uhrzeit, person, seit, zustaendig, nr, stufe). Choose another one.",
        "Dieser Name wird schon von einer Läutwerk-Variable verwendet (titel, rest, beschreibung, ort, kalender, wann, datum, uhrzeit, person, seit, zustaendig, nr, stufe). Wähle einen anderen.",
    ),
    "e_exists": (
        "A list with this name already exists.",
        "Eine Liste mit diesem Namen gibt es schon.",
    ),
    "e_few": (
        "Enter at least two different words.",
        "Gib mindestens zwei verschiedene Wörter ein.",
    ),
    "x_not_loaded": ("Randowerk is not set up.", "Randowerk ist nicht eingerichtet."),
    "x_unknown": (
        "Unknown list {list}. Available lists: {lists}.",
        "Unbekannte Liste {list}. Vorhandene Listen: {lists}.",
    ),
    "x_count": (
        "The list {list} has fewer entries than requested.",
        "Die Liste {list} hat weniger Einträge als angefordert.",
    ),
    "s_name": ("Pick a random entry", "Zufälligen Eintrag ziehen"),
    "s_desc": (
        "Returns a random entry of one of the Randowerk word lists as response data: value (one word) and values (list of distinct words). Call it with return_response or response_variable. Unknown list names raise an error that names the available lists.",
        "Liefert einen zufälligen Eintrag einer Randowerk-Wortliste als Antwortdaten: value (ein Wort) und values (Liste verschiedener Wörter). Mit return_response bzw. response_variable aufrufen. Bei unbekannten Listennamen kommt ein Fehler, der die vorhandenen Listen nennt.",
    ),
    "s_list": ("List", "Liste"),
    "s_list_d": (
        "Name of the list (the variable name, for example beleidigung).",
        "Name der Liste (der Variablenname, zum Beispiel beleidigung).",
    ),
    "s_count": ("Count", "Anzahl"),
    "s_count_d": (
        "How many distinct entries to return, 1 to 10 (default 1).",
        "Wie viele verschiedene Einträge geliefert werden, 1 bis 10 (Standard 1).",
    ),
}


def tree(lang: int) -> dict:
    """Build the translation tree for one language (0 = en, 1 = de)."""
    g = lambda k: T[k][lang]  # noqa: E731
    pick_form = lambda title: {  # noqa: E731
        "title": g(title),
        "data": {"name": g("f_name")},
    }
    list_data = {
        "name": g("f_name"),
        "description": g("f_desc"),
        "words": g("f_words"),
        "no_repeat": g("f_norep"),
    }
    return {
        "config": {
            "step": {
                "user": {
                    "title": "Randowerk",
                    "description": g("user_desc"),
                    "data": {"examples": g("examples")},
                }
            },
            "abort": {"single_instance_allowed": g("single")},
        },
        "options": {
            "step": {
                "init": {
                    "title": g("menu_title"),
                    "description": g("menu_desc"),
                    "menu_options": {
                        "add_list": g("add"),
                        "edit_list": g("edit"),
                        "delete_list": g("delete"),
                    },
                },
                "add_list": {
                    "title": g("add_title"),
                    "description": g("add_desc"),
                    "data": list_data,
                    "data_description": {"words": g("f_words_d")},
                },
                "edit_list": pick_form("edit_title"),
                "edit_form": {
                    "title": g("edit_form_title"),
                    "description": g("edit_form_desc"),
                    "data": {k: v for k, v in list_data.items() if k != "name"},
                    "data_description": {"words": g("f_words_d")},
                },
                "delete_list": pick_form("delete_title"),
                "delete_confirm": {
                    "title": g("confirm_title"),
                    "description": g("confirm_desc"),
                    "data": {"confirm": g("confirm")},
                },
            },
            "error": {
                "invalid_name": g("e_invalid"),
                "reserved_name": g("e_reserved"),
                "name_exists": g("e_exists"),
                "too_few_words": g("e_few"),
            },
        },
        "exceptions": {
            "not_loaded": {"message": g("x_not_loaded")},
            "unknown_list": {"message": g("x_unknown")},
            "count_too_high": {"message": g("x_count")},
        },
        "services": {
            "pick": {
                "name": g("s_name"),
                "description": g("s_desc"),
                "fields": {
                    "list": {"name": g("s_list"), "description": g("s_list_d")},
                    "count": {"name": g("s_count"), "description": g("s_count_d")},
                },
            }
        },
    }


for i, lang in enumerate(("en", "de")):
    pathlib.Path(f"custom_components/randowerk/translations/{lang}.json").write_text(
        json.dumps(tree(i), indent=2, ensure_ascii=False) + "\n"
    )
