# Meaning Tables — Customization

Default usage (`solo-roll meaning-pair`, JSON return shape, interpretation guidance) lives in `SKILL.md`. This file documents which tables a meaning pair reads and how to add your own.

## Meaning table sets

A meaning pair rolls d100 two times in one meaning table set. It never mixes two sets.

| Argument | Tables rolled |
|---|---|
| `actions` (default) | `action1`, then `action2` |
| `descriptions` | `descriptor1`, then `descriptor2` |
| `elements/<name>` | `elements/<name>`, two times |

Any other name exits with code 1.

## Adding your own table

Mythic GME 2e has more themed meaning tables than the toolkit ships. Each one is a single d100 table. To add one:

1. Write `data/tables/elements/<name>.json` with the same JSON schema as `data/tables/elements/plottwist.json`.
2. Roll it as a meaning pair:

```bash
solo-roll meaning-pair elements/<name>
```
