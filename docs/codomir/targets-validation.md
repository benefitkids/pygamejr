# Validating colored puzzles from a checkout

`tests.targets_validator` is a repository tool, not installed library API.
The `tests/` package is not included in the wheel. Its model uses no pygame,
PyTMX or engine movement code. Real-engine replays run separately with SDL dummy,
preserving actual Python execution, commands, animation updates and drawing;
only frame delays and long completion animations are disabled.

## Manifests

`tests/fixtures/conditions_targets.json` contains authored conditions maps 11–20.
`tests/fixtures/sokoban.json` contains authored logic maps in the 1–10 series
(currently maps 1–5). Each document
has a `maps` array. An empty array is valid while a series has no authored maps;
add complete records with their TMX and demo, rather than future map placeholders.
Legacy conditions maps 1–10 retain their separate manifest and acceptance rules.
Public exports must exactly match the union of the appropriate manifests.

Each record has these fields:

| Field | Meaning |
| --- | --- |
| `series`, `number` | `conditions` with 11–20, or `sokoban` with 1–10 |
| `schema` | Eight strings of eight cells: `#` wall, `.` floor, exactly one `>` Spawn |
| `spawn` | `[x, y]`, zero based, matching `>`; initial direction is RIGHT |
| `boxes`, `targets` | Arrays of `{"position": [x, y], "color": "red"}` objects |
| `solution` | Array of Python lines forming the solving body |
| `tmx`, `demo` | Repository-relative paths to the authored map and public script |
| `variants` | Conditions only: additional records with a unique `name` and `boxes` |
| `base_variant` | Optional name of the base layout, such as `near`; defaults to `main` |
| `min_commands` | Optional exact minimum counting walks, turns and pushes |
| `min_pushes` | Optional exact minimum counting pushes alone |

Colors are `brown`, `red`, `blue`, `green`, `gray`. Goals are separate from the
geometry and may lie under Spawn or boxes of any color. Box/Target color counts
must match; neither may overlap walls, and boxes may not overlap Spawn.

`base_variant` names the base layout; `main` is always its CLI alias.
A variant replaces only boxes: targets, geometry,
Spawn and the solving program remain fixed. Variant records may include their
own `min_commands` and `min_pushes`; base minima describe only the base layout.
No comparison between conditional and linear source length is required.

## Two teaching contracts

Conditions solutions require explicit, meaningful `if/else` tests using
`player.is_box_ahead()`, `player.is_box_ahead('red')` or
`player.is_box_on_target_ahead()`. Each branch contains direct player commands,
possibly several. Simple constant `for ... in range(...)` loops may contain
conditions. Nested loops, nested conditions, while, assignments, functions,
command tables and counter-based conditions are rejected.

Every condition must take both branches across the declared layouts. Identical
branches and different command sequences that produce the same effect are
rejected. Maps 17 and 20 additionally require four distinct layouts exercising
all four combinations of two independent decisions.

Sokoban uses one fixed starting layout. A sequence or constant loops is enough;
conditions and artificial variants are not required. Every box must be pushed.
Optional logistics fields identify boxes by their zero-based order in `boxes`:

| Field | Check |
| --- | --- |
| `temporary_moves` | Each listed box starts on a matching goal, leaves it and returns by victory |
| `delivery_order` | Pairs `[a, b]`: the final delivery of box `a` precedes box `b` |
| `must_move` | Exact search with each listed box frozen must exhaust without a solution |

Use `must_move` when claiming that a temporary movement is necessary, rather than
merely present in the reference program. A search limit is reported as a limit,
never as proof that the map is unsolvable. Ordinary-command search uses exact
A* with a lower bound from reverse-push distances and walking before the next
push. Small-world tests compare its result with exhaustive unit-cost BFS.
For larger puzzles, an exact
`min_pushes` is acceptable without an expensive `min_commands` claim.

The interpreter compares complete colored states and records every action and
sensor result. Real replays must produce the same trace and one successful
callback. Invalid moves, wrong final goals and instructions after victory fail.
Reset is checked after each real replay. Public scripts must select the exact
`maps.conditions.mapN` or `maps.sokoban.mapN` export and end with `wait_quit()`.

## Exporting a teacher variant

From the repository root, export map 11's `near` or `far` layout:

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 11 --variant far --output artifacts/map11-far.tmx
```

The tool validates the record and original TMX, changes only the initial boxes,
and rewrites external tileset references to absolute paths so the exported map
loads from its new directory. The teacher changes only `set_map(PATH)` in a copy
of the demo. `--variant main` exports the base layout. An unknown map or variant
produces an error. `--manifest PATH` selects a separate manifest for bootstrap
checks; it does not create a public map export.

`tests/fixtures/targets_validator.tmx` is a synthetic bootstrap map. Tests exercise
both contracts, including a temporary delivery and four independent variants,
before public maps are authored. This does not replace future real acceptance
of each public map and all its declared variants.

With SDL dummy drivers set, run:

```powershell
.venv/Scripts/python.exe -m pytest tests/test_targets_validator.py tests/test_targets_tmx.py tests/test_codomir_targets.py
```
