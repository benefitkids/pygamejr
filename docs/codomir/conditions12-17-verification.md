# Conditions maps 12–17

These examples extend the colored-target series after [map 11](conditions11-verification.md).
The goal is to place every box on a target of the same color. A matching box
becomes bright and remains movable until the whole puzzle is complete.

Run any example from the repository root, for example:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map12.py
```

Replace `12` with a map number through `17`. Each example contains the complete
learner program, with an English task, hint and branch prediction. All variants
of one map share its geometry, goals and solving body; only initial boxes change.

| Map | Learning goal | Variant | Expected sensor results | Executed commands | Minimum commands | Minimum pushes |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | Check the new direction after turning down | near / far | True / False | 3 / 3 | 3 / 3 | 2 / 1 |
| 13 | Turn around and deliver left | near / far | True / False | 4 / 4 | 4 / 4 | 2 / 1 |
| 14 | Choose the depth of a side approach | near / lower | True / False | 6 / 8 | 6 / 8 | 1 / 2 |
| 15 | Align the box, then deliver into a perpendicular niche | left / aligned | True / False | 8 / 8 | 8 / 8 | 2 / 1 |
| 16 | Choose an approach from above or from the left | upper / left | True / False | 6 / 7 | 6 / 7 | 1 / 1 |
| 17 | Make two independent decisions | 2_2 | True, True | 12 | 12 | 4 |
| 17 | Same program, second box moved | 2_3 | True, False | 12 | 12 | 3 |
| 17 | Same program, first box moved | 3_2 | False, True | 12 | 12 | 3 |
| 17 | Same program, both boxes moved | 3_3 | False, False | 12 | 12 | 2 |

Ordinary commands include turns and walking. Minimum pushes are a separate
metric. The independent searches verify the stated minima for every layout;
conditional code does not need to be shorter than a linear solution.

The tests execute the exact public demos on all fourteen layouts, verify branch
results and action counts, compare model and engine traces, check a single
successful callback, and check reset and replay. Reset restores muted starting
boxes, colors, player position, RIGHT direction and unfinished flags without
duplicating targets or boxes.

Export a teacher variant from the checkout:

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 14 --variant lower --output artifacts/map14-lower.tmx
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 17 --variant 3_2 --output artifacts/map17-3_2.tmx
```

In a copy of the corresponding demo, replace only `set_map(maps.conditions.mapN)`
with `set_map("artifacts/mapN-VARIANT.tmx")`. Keep the solving body unchanged.
`main` is an alias for each map's base variant. This export tool is part of the
checkout's `tests` package and is not installed with the wheel.

The following frames come from the real renderer, before and after delivery.

## Map 12

![Map 12, initial state](images/conditions12-start.png)
![Map 12, completed](images/conditions12-win.png)

## Map 13

![Map 13, initial state](images/conditions13-start.png)
![Map 13, completed](images/conditions13-win.png)

## Map 14

![Map 14, initial state](images/conditions14-start.png)
![Map 14, completed](images/conditions14-win.png)

## Map 15

![Map 15, initial state](images/conditions15-start.png)
![Map 15, completed](images/conditions15-win.png)

## Map 16

![Map 16, initial state](images/conditions16-start.png)
![Map 16, completed](images/conditions16-win.png)

## Map 17

![Map 17, initial state](images/conditions17-start.png)
![Map 17, first delivery while the puzzle remains active](images/conditions17-first-delivery.png)
![Map 17, both targets completed](images/conditions17-win.png)
