# Conditions maps 18–20

These maps complete the simple colored-target series after
[maps 12–17](conditions12-17-verification.md). Each map uses the same solving
program for all its layouts; only the initial boxes change.

Run an example from the repository root:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map18.py
```

Replace `18` with `19` or `20` for the other examples. Goals are color matched
box placements, rather than the hero reaching a coin.

| Map | Layout | Sensor results | Executed commands | Minimum commands | Minimum pushes |
| --- | --- | --- | --- | --- | --- |
| 18 | matching | True | 8 | 8 | 1 |
| 18 | wrong_color | False | 17 | 17 | 3 |
| 19 | ordered | True | 12 | 12 | 2 |
| 19 | swapped | False | 18 | 18 | 4 |
| 20 | 3_2 | True, True | 16 | 16 | 3 |
| 20 | 3_3 | True, False | 16 | 14 | 2 |
| 20 | 4_2 | False, True | 18 | 18 | 4 |
| 20 | 4_3 | False, False | 18 | 16 | 3 |

Ordinary commands count walking, turns and pushes. Minimum pushes are a separate
metric. In map 20, the shared conditional program is deliberately longer than
the shortest layout-specific sequence for two layouts; using one readable
program for all four layouts is the teaching goal.

## Map 18: is this the box's own target?

`player.is_box_on_target_ahead()` distinguishes a correctly placed red box from
a blue box standing on the red target. In the base layout, red is already bright
and must stay in place while blue is delivered. In the other layout, both boxes
need the alternate delivery route. A box on another color's target stays muted.

![Matching layout: red already on its own target](images/conditions18-matching.png)
![Wrong-color layout: blue does not complete the red target](images/conditions18-wrong_color.png)
![Map 18 completed](images/conditions18-win.png)

## Map 19: choose the route by color

`player.is_box_ahead('green')` selects the route appropriate to the nearby box's
color. Both layouts use the same green goal at (3, 2) and gray goal at (4, 3).
One common final push follows either branch.

![Ordered colors](images/conditions19-ordered.png)
![Swapped colors with unchanged goals](images/conditions19-swapped.png)
![Map 19 completed](images/conditions19-win.png)

## Map 20: two opposite niches

The first condition chooses the approach below red; the second independently
checks blue after reaching the upper corridor. The four layouts exercise every
combination of the two conditions. Delivering red does not finish the puzzle:
blue must also reach its matching target.

![Base 3_2 layout](images/conditions20-3_2.png)
![Both boxes moved in the 4_3 layout](images/conditions20-4_3.png)
![Red delivered while blue remains unfinished](images/conditions20-first-delivery.png)
![Both niches completed](images/conditions20-win.png)

## Verification and teacher variants

Tests execute the exact public demos on all eight layouts, checking sensor
results, action counts, one completion callback and no commands after victory.
The independent model agrees with every real command, sensor result and colored
state. Reset restores each starting layout, including the already bright red
box in map 18's matching layout, then the same demo can be replayed.

Export a variant from a repository checkout:

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 18 --variant wrong_color --output artifacts/map18-wrong.tmx
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 19 --variant swapped --output artifacts/map19-swapped.tmx
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 20 --variant 4_3 --output artifacts/map20-4_3.tmx
```

Change only `set_map(PATH)` in a copy of the corresponding demo, keeping its
solving body. `main` aliases the base layout. The export CLI belongs to the
checkout's `tests` package; the public maps and their resources ship in the wheel.
