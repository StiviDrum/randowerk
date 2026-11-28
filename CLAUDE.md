# CLAUDE.md – Randowerk

Sibling of Läutwerk (`~/laeutwerk`). Home Assistant integration (domain `randowerk`) that holds word lists and returns a random entry, mainly as `{variables}` in Läutwerk texts; also action `randowerk.pick` (response data).

## Läutwerk contract (fixed, no import of laeutwerk)
- Setup: `hass.data.setdefault("laeutwerk_variable_providers", {})["randowerk"] = provider`, fire `laeutwerk_variable_providers_changed`. Unload: remove + fire. Options change: fire.
- Provider: `title`, `variables()` -> `[{name, description, example}]`, `async async_values(names, context)` -> `{name: str}`.

## Rules
- With Steven: German. Code, comments, docs, commits: English (README: English first, then German).
- Conventional commits; the orchestrator commits, agents only `git add`.
- Lists live in config entry options (`lists`); no-repeat memory is in memory only.
- Translations are generated: edit `scripts/build_translations.py`, run it. hassfest: no `<...>` and no brace groups except passed placeholders.

## Commands
`scripts/setup` (.venv, Python >= 3.14), `scripts/lint` (fixes), `scripts/check` (read-only), `scripts/test`, `python scripts/build_translations.py`.
