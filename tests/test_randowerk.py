"""Config flow, options flow, provider and pick action."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.exceptions import ServiceValidationError
import pytest
from pytest_homeassistant.common import MockConfigEntry, async_capture_events

from custom_components.randowerk.const import (
    DOMAIN,
    EVENT_PROVIDERS_CHANGED,
    PROVIDERS_KEY,
)
from custom_components.randowerk.diagnostics import (
    async_get_config_entry_diagnostics,
)

LISTS = {
    "farbe": {
        "description": "Colours",
        "words": ["rot", "blau", "gruen"],
        "no_repeat": True,
    },
    "ja": {"description": "", "words": ["a", "b"], "no_repeat": False},
}


async def _setup(hass: HomeAssistant, lists=LISTS) -> MockConfigEntry:
    entry = MockConfigEntry(domain=DOMAIN, options={"lists": dict(lists)})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


@pytest.mark.parametrize(("examples", "expected"), [(True, 2), (False, 0)])
async def test_config_flow(hass: HomeAssistant, examples: bool, expected: int):
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": "user"}
    )
    assert result["type"] is FlowResultType.FORM
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {"examples": examples}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert len(result["options"]["lists"]) == expected
    if examples:
        assert len(result["options"]["lists"]["beleidigung"]["words"]) == 10
        assert len(result["options"]["lists"]["fluch"]["words"]) == 6


async def test_single_instance(hass: HomeAssistant):
    await _setup(hass)
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": "user"}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"


async def _menu(hass, entry, choice):
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.MENU
    return await hass.config_entries.options.async_configure(
        result["flow_id"], {"next_step_id": choice}
    )


async def test_options_add(hass: HomeAssistant):
    entry = await _setup(hass)
    events = async_capture_events(hass, EVENT_PROVIDERS_CHANGED)
    result = await _menu(hass, entry, "add_list")
    fid = result["flow_id"]
    base = {"description": "d", "words": "x\n\n y \nx", "no_repeat": True}
    for name, words, err in [
        ("Bad Name", "a\nb", "invalid_name"),
        ("1abc", "a\nb", "invalid_name"),
        ("titel", "a\nb", "reserved_name"),
        ("farbe", "a\nb", "name_exists"),
        ("neu", "only one\n\n", "too_few_words"),
    ]:
        result = await hass.config_entries.options.async_configure(
            fid, {**base, "name": name, "words": words}
        )
        assert result["type"] is FlowResultType.FORM
        assert err in result["errors"].values()
    result = await hass.config_entries.options.async_configure(
        fid, {**base, "name": "neu"}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert entry.options["lists"]["neu"]["words"] == ["x", "y"]
    assert events
    assert "neu" in hass.data[PROVIDERS_KEY][DOMAIN].lists


async def test_options_edit(hass: HomeAssistant):
    entry = await _setup(hass)
    result = await _menu(hass, entry, "edit_list")
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"name": "farbe"}
    )
    assert result["step_id"] == "edit_form"
    data = {"description": "x", "words": "eins", "no_repeat": False}
    result = await hass.config_entries.options.async_configure(result["flow_id"], data)
    assert result["errors"] == {"words": "too_few_words"}
    data["words"] = "eins\nzwei\ndrei"
    result = await hass.config_entries.options.async_configure(result["flow_id"], data)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert entry.options["lists"]["farbe"]["words"] == ["eins", "zwei", "drei"]
    assert entry.options["lists"]["farbe"]["no_repeat"] is False


@pytest.mark.parametrize(("confirm", "left"), [(False, 2), (True, 1)])
async def test_options_delete(hass: HomeAssistant, confirm: bool, left: int):
    entry = await _setup(hass)
    result = await _menu(hass, entry, "delete_list")
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"name": "ja"}
    )
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"confirm": confirm}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert len(entry.options["lists"]) == left


async def test_menu_without_lists(hass: HomeAssistant):
    entry = await _setup(hass, {})
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["menu_options"] == ["add_list"]


async def test_provider_lifecycle(hass: HomeAssistant):
    events = async_capture_events(hass, EVENT_PROVIDERS_CHANGED)
    entry = await _setup(hass)
    provider = hass.data[PROVIDERS_KEY][DOMAIN]
    assert provider.title == "Randowerk"
    assert len(events) == 1
    variables = {v["name"]: v for v in provider.variables()}
    assert variables["farbe"] == {
        "name": "farbe",
        "description": "Colours",
        "example": "rot",
    }
    assert variables["ja"]["description"] == "ja"
    values = await provider.async_values({"farbe", "unbekannt"}, {})
    assert set(values) == {"farbe"}
    assert values["farbe"] in LISTS["farbe"]["words"]

    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
    assert DOMAIN not in hass.data[PROVIDERS_KEY]
    assert len(events) == 2
    assert entry.state is ConfigEntryState.NOT_LOADED


async def test_no_repeat(hass: HomeAssistant):
    await _setup(hass)
    provider = hass.data[PROVIDERS_KEY][DOMAIN]
    last = None
    for _ in range(60):
        value = (await provider.async_values({"farbe"}, {}))["farbe"]
        assert value != last
        last = value
    # Without no_repeat the same word may come twice; both words must occur.
    seen = {(await provider.async_values({"ja"}, {}))["ja"] for _ in range(60)}
    assert seen == {"a", "b"}


async def test_pick_service(hass: HomeAssistant):
    await _setup(hass)
    resp = await hass.services.async_call(
        DOMAIN, "pick", {"list": "farbe"}, blocking=True, return_response=True
    )
    assert resp["value"] in LISTS["farbe"]["words"]
    assert resp["values"] == [resp["value"]]
    resp = await hass.services.async_call(
        DOMAIN,
        "pick",
        {"list": "Farbe", "count": 3},
        blocking=True,
        return_response=True,
    )
    assert sorted(resp["values"]) == sorted(LISTS["farbe"]["words"])
    assert resp["value"] == resp["values"][0]


async def test_pick_errors(hass: HomeAssistant):
    await _setup(hass)
    with pytest.raises(ServiceValidationError, match="Unknown list nope"):
        await hass.services.async_call(
            DOMAIN, "pick", {"list": "nope"}, blocking=True, return_response=True
        )
    with pytest.raises(ServiceValidationError, match="fewer entries"):
        await hass.services.async_call(
            DOMAIN,
            "pick",
            {"list": "ja", "count": 5},
            blocking=True,
            return_response=True,
        )


async def test_pick_not_loaded(hass: HomeAssistant):
    entry = await _setup(hass)
    await hass.config_entries.async_unload(entry.entry_id)
    with pytest.raises(ServiceValidationError, match="not set up"):
        await hass.services.async_call(
            DOMAIN, "pick", {"list": "ja"}, blocking=True, return_response=True
        )


async def test_diagnostics(hass: HomeAssistant):
    entry = await _setup(hass)
    assert await async_get_config_entry_diagnostics(hass, entry) == {
        "lists": {"farbe": 3, "ja": 2}
    }
