# Sokoban maps 1–5

These puzzles begin the separate Sokoban series. Each has one fixed starting
layout and a complete reference program. Sequences and constant loops are valid
solutions; conditions and artificial variants are not required.

Run a demo from the repository root:

```powershell
.venv/Scripts/python.exe demo/codomir/sokoban/map1.py
```

Replace `1` with a number through `5`. Public maps are available as
`maps.sokoban.map1` through `map5`. These names are independent of the simple
conditions maps. Every puzzle completes only when all boxes match all target
colors. Bright boxes remain movable until the whole puzzle is complete.

| Map | Planning goal | Reference commands | Minimum ordinary commands | Minimum pushes |
| --- | --- | --- | --- | --- |
| 1 | Deliver the far red target before the final blue delivery | 38 | 22 | 7 |
| 2 | Clear the two-cell doorway and retain access to the room | 23 | 13 | 5 |
| 3 | Remove red from its goal, pass blue through, then restore red | 54 | 50 | 11 |
| 4 | Plan three color deliveries in a tight room | 44 | 28 | 8 |
| 5 | Temporarily park blue, deliver red and restore blue's goal | 45 | 37 | 7 |

Ordinary commands count turns, walks and pushes. Push minima are separate exact
metrics, not claims about the shortest complete program. The reference programs
teach the stated plans and are not required to be globally shortest.

The independent model verifies legal movement and every box's participation.
Map 1 checks the order of final deliveries. Maps 3 and 5 check temporary removal
and return; exact search with the relevant box frozen must exhaust without a
solution, proving that its movement is necessary. A search limit is never used
as an impossibility proof.

Real-engine replays compare every command and colored state with the model.
Additional tests run each exact public demo twice, verify its command count,
one successful callback per run and no commands after victory, compare sprite
pixels to the tilesheet, and check reset. Reset restores position, colors,
RIGHT direction, completion flags and initial brightness, including the boxes
that start on their own goals in maps 3 and 5.

The following frames are from the real renderer.

## Map 1: far delivery first

![Initial layout](images/sokoban1-start.png)
![Far red target delivered while the puzzle remains active](images/sokoban1-first-delivery.png)
![Completed layout](images/sokoban1-win.png)

## Map 2: the doorway

![Initial layout](images/sokoban2-start.png)
![Completed layout](images/sokoban2-win.png)

## Map 3: borrow a completed target

![Red starts bright on its target](images/sokoban3-start.png)
![Red is moved off its target and becomes muted](images/sokoban3-removed.png)
![Both deliveries complete and red is restored](images/sokoban3-win.png)

## Map 4: three colors

![Initial layout](images/sokoban4-start.png)
![Completed layout](images/sokoban4-win.png)

## Map 5: temporary parking

![Blue starts bright on its target](images/sokoban5-start.png)
![Blue is temporarily parked off its target](images/sokoban5-removed.png)
![Completed layout with blue restored](images/sokoban5-win.png)

With dummy SDL drivers set, run the focused acceptance from a checkout:

```powershell
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py -k sokoban_map
```

The manifests contain only authored maps. Later Sokoban puzzles and the complete
English/Russian lesson are separate additions; this report covers maps 1–5.
