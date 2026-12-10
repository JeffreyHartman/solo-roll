"""Tests for `meaning.roll_meaning_pair`: does it roll the two tables of one
Mythic GME 2e meaning table set, in order?

Expected words come from the shipped tables in `data/tables/`.
"""
import pytest

from solo_roll import DEFAULT_DATA_DIR
from solo_roll.meaning import MeaningSetError, roll_meaning_pair
from solo_roll.rng import ScriptedDice
from solo_roll.tables import TableNotFoundError


def test_actions_set_rolls_action1_then_action2():
    payload = roll_meaning_pair("actions", DEFAULT_DATA_DIR, ScriptedDice([1, 2]))
    assert payload == {
        "set": "actions",
        "words": [
            {"table": "action1", "roll": 1, "result": "Abandon"},
            {"table": "action2", "roll": 2, "result": "Adversity"},
        ],
    }


def test_descriptions_set_rolls_descriptor1_then_descriptor2():
    payload = roll_meaning_pair("descriptions", DEFAULT_DATA_DIR, ScriptedDice([3, 4]))
    assert payload == {
        "set": "descriptions",
        "words": [
            {"table": "descriptor1", "roll": 3, "result": "Anxiously"},
            {"table": "descriptor2", "roll": 4, "result": "Average"},
        ],
    }


def test_element_table_is_rolled_two_times():
    payload = roll_meaning_pair("elements/plottwist", DEFAULT_DATA_DIR, ScriptedDice([1, 3]))
    assert payload == {
        "set": "elements/plottwist",
        "words": [
            {"table": "elements/plottwist", "roll": 1, "result": "Action"},
            {"table": "elements/plottwist", "roll": 3, "result": "Bad"},
        ],
    }


@pytest.mark.parametrize("name", [
    "action1", "mythic/event-focus", "elements/", "elements/../action1",
    "elements/sub/../../mythic/event-focus",
])
def test_name_outside_the_sets_and_element_tables_is_refused(name):
    with pytest.raises(MeaningSetError, match="actions, descriptions"):
        roll_meaning_pair(name, DEFAULT_DATA_DIR, ScriptedDice([]))


def test_missing_element_table_raises_table_not_found():
    with pytest.raises(TableNotFoundError):
        roll_meaning_pair("elements/nope", DEFAULT_DATA_DIR, ScriptedDice([]))
