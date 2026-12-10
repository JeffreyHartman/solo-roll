from pathlib import Path
from typing import Any

from .rng import DiceSource
from .tables import roll_table

# Mythic GME 2e: each of these sets is two d100 tables, and an event meaning
# rolls the first table, then the second.
MEANING_SETS: dict[str, tuple[str, str]] = {
    "actions": ("action1", "action2"),
    "descriptions": ("descriptor1", "descriptor2"),
}
ELEMENTS_PREFIX = "elements/"


class MeaningSetError(Exception):
    """Raised when a name is neither a meaning table set nor an element table."""


def meaning_set_tables(set_name: str) -> tuple[str, str]:
    """Return the two tables that a meaning pair rolls for `set_name`.

    A set from `MEANING_SETS` gives its two tables. An `elements/<name>`
    table is one table, rolled two times.
    """
    if set_name in MEANING_SETS:
        return MEANING_SETS[set_name]
    if set_name.startswith(ELEMENTS_PREFIX) and set_name != ELEMENTS_PREFIX:
        return (set_name, set_name)
    choices = ", ".join(MEANING_SETS)
    raise MeaningSetError(
        f"unknown meaning table set {set_name!r}: use {choices}, or an elements/<name> table"
    )


def roll_meaning_pair(set_name: str, data_dir: Path, dice: DiceSource) -> dict[str, Any]:
    """Roll the two words of a Mythic GME 2e meaning pair from one table set."""
    words = []
    for table in meaning_set_tables(set_name):
        rolled = roll_table(table, data_dir, dice)
        words.append({"table": table, "roll": rolled["roll"], "result": rolled["result"]})
    return {"set": set_name, "words": words}
