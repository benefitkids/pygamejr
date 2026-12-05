# Colored targets: final verification

Verified on 2026-11-18 on Windows, Python 3.14.6, pygame-ce 2.5.8, SDL dummy.
The two teaching contracts remain separate: conditions 11–20 require meaningful
world-state `if/else` and all 24 layouts; Sokoban 1–10 has ten fixed puzzles and
permits sequences and constant loops. Legacy conditions 1–10 retain their
geometry, reference programs and acceptance rules.

## Actual execution

All 34 layouts ran as exact public demos in fresh child processes. For teacher
variants only `set_map` selected the exported layout; the solving source was
unchanged. Every action and sensor result, including colored positions and
direction, matched the independent discrete model. Real animation updates and
drawing remained enabled. Only frame pacing, `wait_quit` and long end animations
were bypassed. Each replay checked victory, one successful callback, no commands
after victory, sprite position and exact muted/bright tile pixels. Reset restored
the initial state and produced a byte-identical start/reset PNG. The pytest
suite additionally replays each public solution twice.

The complete actual [traces](colored-targets-traces.json) retain initial, final
and reset states, action/sensor events and each box-delivery milestone. The
following counts come from those real replays, not just the planning model.
Executed commands count walks, turns and pushes; sensors and loop headers are
excluded. Source lines and minimum pushes are different metrics.

| Series | Map | Layout | Commands | Pushes | Sensor results |
| --- | --- | --- | --- | --- | --- |
| conditions | 11 | `near` | 2 | 2 | T |
| conditions | 11 | `far` | 2 | 1 | F |
| conditions | 12 | `near` | 3 | 2 | T |
| conditions | 12 | `far` | 3 | 1 | F |
| conditions | 13 | `near` | 4 | 2 | T |
| conditions | 13 | `far` | 4 | 1 | F |
| conditions | 14 | `near` | 6 | 1 | T |
| conditions | 14 | `lower` | 8 | 2 | F |
| conditions | 15 | `left` | 8 | 2 | T |
| conditions | 15 | `aligned` | 8 | 1 | F |
| conditions | 16 | `upper` | 6 | 1 | T |
| conditions | 16 | `left` | 7 | 1 | F |
| conditions | 17 | `2_2` | 12 | 4 | T/T |
| conditions | 17 | `2_3` | 12 | 3 | T/F |
| conditions | 17 | `3_2` | 12 | 3 | F/T |
| conditions | 17 | `3_3` | 12 | 2 | F/F |
| conditions | 18 | `matching` | 8 | 1 | T |
| conditions | 18 | `wrong_color` | 17 | 3 | F |
| conditions | 19 | `ordered` | 12 | 2 | T |
| conditions | 19 | `swapped` | 18 | 4 | F |
| conditions | 20 | `3_2` | 16 | 3 | T/T |
| conditions | 20 | `3_3` | 16 | 2 | T/F |
| conditions | 20 | `4_2` | 18 | 4 | F/T |
| conditions | 20 | `4_3` | 18 | 3 | F/F |
| sokoban | 1 | `main` | 38 | 7 | — |
| sokoban | 2 | `main` | 23 | 5 | — |
| sokoban | 3 | `main` | 54 | 11 | — |
| sokoban | 4 | `main` | 44 | 8 | — |
| sokoban | 5 | `main` | 45 | 7 | — |
| sokoban | 6 | `main` | 59 | 8 | — |
| sokoban | 7 | `main` | 81 | 14 | — |
| sokoban | 8 | `main` | 50 | 8 | — |
| sokoban | 9 | `main` | 61 | 8 | — |
| sokoban | 10 | `main` | 65 | 10 | — |

Maps 17 and 20 each exercised T/T, T/F, F/T and F/F. All other simple
maps exercised both branches. Sokoban has no branch-coverage requirement.
Exact minima remain checked by the existing search tests: ordinary commands
for conditions and Sokoban 1–8, pushes for every puzzle. No exact ordinary-command
minimum is asserted for Sokoban 9–10.

## Lifecycle, compatibility and rendering

The full pytest suite covers all five colors through muted → bright → muted →
bright, wrong colors on targets, targets revealed after the hero and box leave,
authored tile flips, no duplicate sprites, callbacks after sprite/state updates,
partial and solved custom starts, reset after win/loss, repeated runs and atomic
rejection of invalid `set_map`. A focused cross-series regression also switches
each new series to legacy conditions 1 and 10, linear, loop and nested_loops,
checking that old targets and sprites cannot leak into the active scene.
Public exports match the legacy/new manifest union. Existing TARGET_LENGTHS,
AST, geometry and legacy acceptance rules were not weakened.

All frames below are 512×512 images from this run of the real renderer.
Every replay also retains its start/win/reset and every push frame locally
under `artifacts/targets-final/checkout/`.


### Conditions 18: blue on the red target is muted and not a win

![Initial state](images/colored-targets/conditions18-wrong_color-start.png)

![Victory: all colors match](images/colored-targets/conditions18-wrong_color-win.png)

![Reset: identical to initial state](images/colored-targets/conditions18-wrong_color-reset.png)

### Sokoban 1: red final delivery at command 21 precedes blue at 38

![Initial state](images/colored-targets/sokoban1-main-start.png)

![After command 21](images/colored-targets/sokoban1-main-push-21.png)

![Victory: all colors match](images/colored-targets/sokoban1-main-win.png)

![Reset: identical to initial state](images/colored-targets/sokoban1-main-reset.png)

### Sokoban 3: red leaves its matching target at command 1 and returns at 54

![Initial state](images/colored-targets/sokoban3-main-start.png)

![After command 1](images/colored-targets/sokoban3-main-push-01.png)

![After command 48](images/colored-targets/sokoban3-main-push-48.png)

![Victory: all colors match](images/colored-targets/sokoban3-main-win.png)

![Reset: identical to initial state](images/colored-targets/sokoban3-main-reset.png)

### Sokoban 5: blue is parked at command 16 and restored at 45

![Initial state](images/colored-targets/sokoban5-main-start.png)

![After command 16](images/colored-targets/sokoban5-main-push-16.png)

![Victory: all colors match](images/colored-targets/sokoban5-main-win.png)

![Reset: identical to initial state](images/colored-targets/sokoban5-main-reset.png)

### Sokoban 7: transfers between rooms

![Initial state](images/colored-targets/sokoban7-main-start.png)

![Victory: all colors match](images/colored-targets/sokoban7-main-win.png)

![Reset: identical to initial state](images/colored-targets/sokoban7-main-reset.png)

### Sokoban 10: red final delivery at command 54 precedes blue at 65

![Initial state](images/colored-targets/sokoban10-main-start.png)

![After command 54](images/colored-targets/sokoban10-main-push-54.png)

![Victory: all colors match](images/colored-targets/sokoban10-main-win.png)

![Reset: identical to initial state](images/colored-targets/sokoban10-main-reset.png)

## Wheel installation

Built `pygamejr-0.0.29-py3-none-any.whl`, then installed it with pip `--target`
into a new directory. All 20 exact public demos passed victory, trace/pixel and
reset checks in fresh `-I -S` processes, launched outside the checkout root.
Each child explicitly asserted that both `codomir` and `pygamejr`, and each
public TMX resource, resolved inside that installation, with no `src` path.
Existing pygame/PyTMX dependency packages were supplied from the environment;
`-S` bypassed all editable `.pth` hooks. This was an installed-wheel check,
not extraction of the archive and not an editable import. Teacher variant CLI
remains checkout-only and is not presented as wheel API.

Wheel SHA-256: `422033338a4cef47940162ce4a58c7465791ee0c963e4f0a1aa38e701c59abdf`.

## Reproduce

From the checkout root in PowerShell:

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PYTHONIOENCODING = 'utf-8'
.venv/Scripts/python.exe -m pytest -p no:cacheprovider --basetemp=artifacts/targets-final-pytest --tb=short
.venv/Scripts/python.exe -m tests.verify_targets --output artifacts/targets-final/checkout
.venv/Scripts/python.exe -m build --wheel --no-isolation --outdir artifacts/targets-final/dist
.venv/Scripts/python.exe -m pip install --no-index --no-deps --target artifacts/targets-final/installed artifacts/targets-final/dist/pygamejr-0.0.29-py3-none-any.whl
.venv/Scripts/python.exe -m tests.verify_targets --output artifacts/targets-final/wheel --site artifacts/targets-final/installed --base-only
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 20 --variant 4_3 --output artifacts/targets-final/map20-4_3.tmx
```

Use a fresh installation directory when repeating pip `--target`; preserve any
artifacts you need before reusing a pytest basetemp. The runner also accepts a
different `--output` directory. Logs and summaries for this run are local in
`artifacts/targets-final/`; the portable states and selected frames are linked
above. The first full run passed **481 tests in 339.30 seconds**. After adding
the cross-series regression, the final full run passed **482 tests in 398.63
seconds**. The focused regression also passed independently (1 selected test).

## Lessons

The [English conditions lesson](conditions.md), [Russian conditions lesson](conditions_ru.md),
[English Sokoban lesson](sokoban.md) and [Russian Sokoban lesson](sokoban_ru.md)
have matching schemas, examples, variants, tables and teaching sequence.
Every new complete program is copied from its public runnable demo; tables and
trace counts match the manifests and the real replays above. The first ten
conditions exercises are preserved. README links point to the appropriate language.

The automated bilingual audit compared heading levels, every fenced block,
schemas, colored coordinates, all new table data and local links: conditions
has 92 headings and 75 fenced blocks per language; Sokoban has 57 headings and
22 fenced blocks. Legacy lesson programs and diagrams are unchanged. A separate
read-only review independently checked the materials and evidence and found no
substantial issues; its opening-paragraph wording suggestion was incorporated.

Development planning and task status live in
[Linear](https://linear.app/codomir/issue/COD-168).
