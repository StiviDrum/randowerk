"""Config flow (single instance) and the list manager (options flow).

The lists live in the config entry options: they are small, edited only
through this flow, and the entry's update listener gives us the "lists
changed" hook for free (a Store would need its own change signalling).
"""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
)
from homeassistant.core import callback
from homeassistant.helpers import selector
import voluptuous as vol

from .const import (
    CONF_DESCRIPTION,
    CONF_EXAMPLES,
    CONF_LISTS,
    CONF_NAME,
    CONF_NO_REPEAT,
    CONF_WORDS,
    DOMAIN,
    EXAMPLE_LISTS,
    NAME,
    NAME_RE,
    RESERVED_NAMES,
)

PLACEHOLDERS = {"example": "{beleidigung}"}


def _words_from_text(text: str) -> list[str]:
    """One entry per line; empty lines and duplicates are dropped."""
    words: list[str] = []
    for line in text.splitlines():
        word = line.strip()
        if word and word not in words:
            words.append(word)
    return words


def _list_schema(
    name: str | None = None,
    description: str = "",
    words: list[str] | None = None,
    no_repeat: bool = True,
) -> vol.Schema:
    fields: dict[Any, Any] = {}
    if name is None:
        fields[vol.Required(CONF_NAME)] = selector.TextSelector()
    fields[vol.Optional(CONF_DESCRIPTION, default=description)] = (
        selector.TextSelector()
    )
    fields[vol.Required(CONF_WORDS, default="\n".join(words or []))] = (
        selector.TextSelector(selector.TextSelectorConfig(multiline=True))
    )
    fields[vol.Required(CONF_NO_REPEAT, default=no_repeat)] = selector.BooleanSelector()
    return vol.Schema(fields)


def _validate(
    user_input: dict[str, Any], name: str, existing: dict[str, Any], is_new: bool
) -> dict[str, str]:
    errors: dict[str, str] = {}
    if is_new:
        if not NAME_RE.match(name):
            errors[CONF_NAME] = "invalid_name"
        elif name in RESERVED_NAMES:
            errors[CONF_NAME] = "reserved_name"
        elif name in existing:
            errors[CONF_NAME] = "name_exists"
    if len(_words_from_text(user_input[CONF_WORDS])) < 2:
        errors[CONF_WORDS] = "too_few_words"
    return errors


class RandowerkConfigFlow(ConfigFlow, domain=DOMAIN):
    """One step: create the entry, optionally with the example lists."""

    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Return the list manager."""
        return RandowerkOptionsFlow()

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask whether to create the example lists."""
        if user_input is not None:
            lists = (
                {
                    name: {
                        **{k: v for k, v in data.items() if k != "description_de"},
                        CONF_DESCRIPTION: data["description_de"]
                        if (self.hass.config.language or "").startswith("de")
                        else data[CONF_DESCRIPTION],
                        CONF_WORDS: list(data[CONF_WORDS]),
                    }
                    for name, data in EXAMPLE_LISTS.items()
                }
                if user_input[CONF_EXAMPLES]
                else {}
            )
            return self.async_create_entry(
                title=NAME, data={}, options={CONF_LISTS: lists}
            )
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {vol.Required(CONF_EXAMPLES, default=True): selector.BooleanSelector()}
            ),
        )


class RandowerkOptionsFlow(OptionsFlow):
    """Add, edit and delete word lists."""

    def __init__(self) -> None:
        """Remember the list being edited or deleted."""
        self._selected: str = ""

    @property
    def _lists(self) -> dict[str, Any]:
        return dict(self.config_entry.options.get(CONF_LISTS, {}))

    def _save(self, lists: dict[str, Any]) -> ConfigFlowResult:
        return self.async_create_entry(data={CONF_LISTS: lists})

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show the menu."""
        options = ["add_list"]
        if self._lists:
            options += ["edit_list", "delete_list"]
        return self.async_show_menu(step_id="init", menu_options=options)

    async def async_step_add_list(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Create a new list."""
        errors: dict[str, str] = {}
        if user_input is not None:
            name = user_input[CONF_NAME].strip().lower()
            errors = _validate(user_input, name, self._lists, True)
            if not errors:
                lists = self._lists
                lists[name] = {
                    CONF_DESCRIPTION: user_input[CONF_DESCRIPTION].strip(),
                    CONF_WORDS: _words_from_text(user_input[CONF_WORDS]),
                    CONF_NO_REPEAT: user_input[CONF_NO_REPEAT],
                }
                return self._save(lists)
        return self.async_show_form(
            step_id="add_list",
            data_schema=self.add_suggested_values_to_schema(_list_schema(), user_input),
            errors=errors,
            description_placeholders=PLACEHOLDERS,
        )

    def _pick_form(self, step_id: str) -> ConfigFlowResult:
        names = sorted(self._lists)
        return self.async_show_form(
            step_id=step_id,
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_NAME): selector.SelectSelector(
                        selector.SelectSelectorConfig(
                            options=names, mode=selector.SelectSelectorMode.DROPDOWN
                        )
                    )
                }
            ),
        )

    async def async_step_edit_list(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Choose the list to edit."""
        if user_input is not None:
            self._selected = user_input[CONF_NAME]
            return await self.async_step_edit_form()
        return self._pick_form("edit_list")

    async def async_step_edit_form(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Edit description, words and the no-repeat option."""
        lists = self._lists
        current = lists[self._selected]
        errors: dict[str, str] = {}
        if user_input is not None:
            errors = _validate(user_input, self._selected, lists, False)
            if not errors:
                lists[self._selected] = {
                    CONF_DESCRIPTION: user_input[CONF_DESCRIPTION].strip(),
                    CONF_WORDS: _words_from_text(user_input[CONF_WORDS]),
                    CONF_NO_REPEAT: user_input[CONF_NO_REPEAT],
                }
                return self._save(lists)
        return self.async_show_form(
            step_id="edit_form",
            data_schema=_list_schema(
                self._selected,
                current.get(CONF_DESCRIPTION, ""),
                current[CONF_WORDS],
                current.get(CONF_NO_REPEAT, True),
            ),
            errors=errors,
            description_placeholders={"name": self._selected, **PLACEHOLDERS},
        )

    async def async_step_delete_list(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Choose the list to delete."""
        if user_input is not None:
            self._selected = user_input[CONF_NAME]
            return await self.async_step_delete_confirm()
        return self._pick_form("delete_list")

    async def async_step_delete_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask for confirmation, then delete."""
        if user_input is not None:
            lists = self._lists
            if user_input["confirm"]:
                lists.pop(self._selected, None)
            return self._save(lists)
        return self.async_show_form(
            step_id="delete_confirm",
            data_schema=vol.Schema(
                {vol.Required("confirm", default=False): selector.BooleanSelector()}
            ),
            description_placeholders={"name": self._selected},
        )
