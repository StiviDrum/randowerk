<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/readme-logo-dark.png">
    <img src="docs/brand/readme-logo-light.png" alt="Randowerk" width="420">
  </picture>
</p>

# Randowerk

Randowerk is a Home Assistant integration that keeps **word lists** and returns a **random entry**. It is made for [Läutwerk](https://github.com/StiviDrum/laeutwerk) push and announcement texts (for example `{beleidigung}`), but works in any automation too.

## Installation (HACS)

1. HACS → three-dot menu → *Custom repositories*.
2. Repository `https://github.com/StiviDrum/randowerk`, category *Integration*.
3. Install *Randowerk* and restart Home Assistant.

## Setup

1. *Settings → Devices & services → Add integration → Randowerk*.
2. Keep *Create example lists* ticked to start with two lists (`beleidigung`, `fluch`), or untick it for an empty start.
3. Only one instance is possible.

## Managing lists

Open *Randowerk → Configure*. The menu offers:

- **Add list**: variable name (lowercase a-z, 0-9, `_`, starting with a letter; names Läutwerk uses itself such as `titel`, `wann`, `person` are rejected), description, words (one per line, empty lines ignored, at least two) and *do not repeat the same word twice in a row* (on by default).
- **Edit list**: change description, words and the no-repeat option.
- **Delete list**: with a confirmation step.

## Using it with Läutwerk

Needs Läutwerk 0.12.0 or newer. Every list becomes a text variable named like the list. Write it in curly braces in a push title, message or announcement text, for example:

```
Stell endlich die {tonne} raus, du {beleidigung}!
```

When you type `{` in the Läutwerk editor, your lists show up in the suggestions. The same word is used in the push and the announcement of one reminder; every repeat gets a new word.

## Using it in automations

```yaml
action: randowerk.pick
data:
  list: beleidigung
  count: 1        # 1 to 10 distinct entries, optional
response_variable: pick
# pick.value  -> one word
# pick.values -> list of words
```

An unknown list name raises an error that names the available lists.

## FAQ / troubleshooting

- **`{beleidigung}` stays in the text:** the list does not exist (check the name and spelling), Randowerk is not loaded (check *Settings → Devices & services*), or Läutwerk is older than 0.12.0.
- **The same word appears twice in a row:** the list has the no-repeat option off, or it holds only one distinct word.
- **Diagnostics** list only the names and sizes of your lists.

## Deutsch

Randowerk ist eine Home-Assistant-Integration, die **Wortlisten** verwaltet und einen **zufälligen Eintrag** liefert. Gedacht für Push- und Ansagetexte in [Läutwerk](https://github.com/StiviDrum/laeutwerk) (zum Beispiel `{beleidigung}`), nutzbar aber auch in jeder Automation.

### Installation (HACS)

1. HACS → Menü (drei Punkte) → *Benutzerdefinierte Repositories*.
2. Repository `https://github.com/StiviDrum/randowerk`, Kategorie *Integration*.
3. *Randowerk* installieren und Home Assistant neu starten.

### Einrichtung

1. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Randowerk*.
2. *Beispiel-Listen anlegen* angehakt lassen für zwei Listen (`beleidigung`, `fluch`) oder abwählen für einen leeren Start.
3. Es ist nur eine Instanz möglich.

### Listen verwalten

*Randowerk → Konfigurieren* öffnen. Das Menü bietet:

- **Liste hinzufügen**: Variablenname (Kleinbuchstaben a-z, 0-9, `_`, beginnend mit einem Buchstaben; Namen, die Läutwerk selbst nutzt, etwa `titel`, `wann`, `person`, werden abgelehnt), Beschreibung, Wörter (eines pro Zeile, leere Zeilen werden ignoriert, mindestens zwei) und *nicht zweimal hintereinander dasselbe* (standardmäßig an).
- **Liste bearbeiten**: Beschreibung, Wörter und die Option ändern.
- **Liste löschen**: mit Rückfrage.

### Mit Läutwerk nutzen

Benötigt Läutwerk 0.12.0 oder neuer. Jede Liste wird zu einer Textvariable mit dem Namen der Liste. In geschweiften Klammern in Push-Titel, Nachricht oder Ansagetext einsetzen, zum Beispiel:

```
Stell endlich die {tonne} raus, du {beleidigung}!
```

Tippst du im Läutwerk-Editor `{`, erscheinen deine Listen in den Vorschlägen. Push und Ansage derselben Erinnerung verwenden dasselbe Wort; jede Wiederholung bekommt ein neues.

### In Automationen nutzen

```yaml
action: randowerk.pick
data:
  list: beleidigung
  count: 1        # 1 bis 10 verschiedene Einträge, optional
response_variable: pick
# pick.value  -> ein Wort
# pick.values -> Liste der Wörter
```

Bei unbekanntem Listennamen kommt ein Fehler, der die vorhandenen Listen nennt.

### FAQ / Fehlersuche

- **`{beleidigung}` bleibt im Text stehen:** die Liste gibt es nicht (Name und Schreibweise prüfen), Randowerk ist nicht geladen (unter *Geräte & Dienste* prüfen) oder Läutwerk ist älter als 0.12.0.
- **Dasselbe Wort zweimal hintereinander:** die Liste hat die Option aus oder nur ein einziges verschiedenes Wort.
- **Diagnose** enthält nur Namen und Größe deiner Listen.

## License

MIT
