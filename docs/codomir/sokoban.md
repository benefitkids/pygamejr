# Sokoban: plan ten colored deliveries

These ten puzzles teach planning with two to four boxes: pushing-side access, delivery order, detours and temporary parking. They are separate from the short [conditions exercises](conditions.md). Each has one fixed layout. Sequences and constant `for` loops, including nested loops, are valid; `if/else` and artificial variants are not required. Before coding, draw where the hero must stand for each push. Reaching the box is not enough: the hero needs the side opposite the intended destination.

The outlined tile containing a small box is a target, not a diamond or coin. Victory requires every box on a target of its own color and every target filled. The hero need not finish at a special square. A box is muted off its own target, including on another color, and bright on its own target. Brightness changes appearance, not color or mobility before the overall win. Moving away makes it muted again.

`player.push()` moves an adjacent box and the hero one cell. Pushing without a box, into a wall/boundary or another box loses without changing their logical positions. Walking into a wall/boundary or box also loses. `player.reset()` restores the selected starting layout, RIGHT direction, colors and completion state after partial progress, loss or victory. It starts a new run; a fully solved custom start immediately wins again. `on_complete` receives one result per run. These authored puzzles are not fully solved at the start.

Coordinates `(x,y)` run from 0 to 7; x points right, y down. Cells are 64 pixels; the window is 512×512. In the geometry, `#` is a wall, `.` floor and `>` Spawn, initially facing RIGHT. Boxes and targets are separate layers: tables specify every colored position, including targets hidden under boxes or the hero. Color names are API strings: `brown`, `red`, `blue`, `green`, `gray`.

## Exercise catalogue

### 1. Far target first

**Exercise:** Deliver both colors in the narrow upper lane.

**Hint:** Check whether the final near delivery blocks the far target.

```text
########
#....###
#.>....#
#....###
#....###
#....###
#....###
########
```

**Targets (all layouts):** red (6,2); blue (5,2).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (3,2); blue (3,4) |

[Runnable demo](../../demo/codomir/sokoban/map1.py).

### 2. Clear the doorway

**Exercise:** Move both colors between rooms without blocking the doorway.

**Hint:** Plan where to stand for the next push through the two-cell opening.

```text
########
#...#..#
#...#..#
#..>...#
#......#
#...#..#
#...#..#
########
```

**Targets (all layouts):** red (5,2); blue (6,4).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (4,3); blue (3,4) |

[Runnable demo](../../demo/codomir/sokoban/map2.py).

### 3. Borrow a completed target

**Exercise:** Pass blue through the corridor and restore red.

**Hint:** A bright box can still move while another target is unfinished.

```text
########
#..#...#
#..#...#
#.>....#
#..#...#
#..#...#
########
########
```

**Targets (all layouts):** red (3,3); blue (6,3).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (3,3); blue (2,4) |

[Runnable demo](../../demo/codomir/sokoban/map3.py).

### 4. Three colors in a tight room

**Exercise:** Deliver red, blue and green around the obstacles.

**Hint:** Plan the pushing side for each turn before occupying a target.

```text
########
#......#
#..#...#
#>.....#
#....#.#
#......#
########
########
```

**Targets (all layouts):** red (4,2); blue (4,5); green (2,2).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (2,3); blue (4,3); green (3,4) |

[Runnable demo](../../demo/codomir/sokoban/map4.py).

### 5. Temporary side parking

**Exercise:** Clear the red route, then restore blue and deliver green.

**Hint:** Check whether blue can leave its target sideways and return later.

```text
########
#.....##
#...#..#
#.>....#
#......#
#...#.##
#...#..#
########
```

**Targets (all layouts):** red (6,3); blue (5,3); green (2,2).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (3,3); blue (5,3); green (2,4) |

[Runnable demo](../../demo/codomir/sokoban/map5.py).

### 6. Round the central island

**Exercise:** Deliver three colors while changing pushing sides around the island.

**Hint:** Trace a walking route around the central walls.

```text
########
#......#
#...>..#
#..##..#
#..##..#
#......#
#......#
########
```

**Targets (all layouts):** red (2,1); blue (6,4); green (2,6).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (3,2); blue (5,3); green (2,4) |

[Runnable demo](../../demo/codomir/sokoban/map6.py).

### 7. Linked rooms, diagonal transfer

**Exercise:** Transfer red to the upper room, blue to the lower room, and place green.

**Hint:** Leave room to get behind a box at the connection.

```text
########
#...####
#....###
#....>##
##.....#
####...#
####...#
########
```

**Targets (all layouts):** red (2,1); blue (6,5); green (4,6).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (5,4); blue (4,3); green (5,5) |

[Runnable demo](../../demo/codomir/sokoban/map7.py).

### 8. Crossed delivery routes

**Exercise:** Complete three deliveries whose routes cross.

**Hint:** A free destination does not guarantee access to the pushing side.

```text
########
##....##
##....##
#......#
#..>...#
##....##
##....##
########
```

**Targets (all layouts):** red (2,2); blue (5,3); green (3,5).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (4,2); blue (3,3); green (2,2) |

[Runnable demo](../../demo/codomir/sokoban/map8.py).

### 9. Four-color loading bay

**Exercise:** Arrange four colors around the loading bay columns.

**Hint:** Keep access behind the remaining boxes.

```text
########
##....##
#......#
#..#...#
#...#>.#
#......#
##....##
########
```

**Targets (all layouts):** brown (2,2); red (5,2); blue (2,5); gray (5,5).

| Layout | Initial boxes |
| --- | --- |
| `main` | brown (2,5); red (4,2); blue (4,5); gray (5,3) |

[Runnable demo](../../demo/codomir/sokoban/map9.py).

### 10. Warehouse finale

**Exercise:** Complete four deliveries while keeping access along the unloading lane.

**Hint:** Compare final red and blue deliveries, not the first target occupation.

```text
########
#.....##
#......#
#.....##
#....>##
#.....##
#.....##
########
```

**Targets (all layouts):** red (6,2); blue (5,2); brown (2,5); gray (4,5).

| Layout | Initial boxes |
| --- | --- |
| `main` | red (5,3); blue (2,2); brown (3,3); gray (3,4) |

[Runnable demo](../../demo/codomir/sokoban/map10.py).

## What the numbers mean

Executed commands count walks, turns and pushes with loops expanded. Source-line count describes the written program. A minimum-push proof ignores walking and turning costs; it does not prove minimum ordinary commands. References teach plans and need not attain either minimum. Ordinary-command search for maps 9 and 10 was time-limited; no exact minimum is claimed there.

| Map | Reference commands | Exact minimum commands | Exact minimum pushes |
| --- | --- | --- | --- |
| 1 | 38 | 22 | 7 |
| 2 | 23 | 13 | 5 |
| 3 | 54 | 50 | 11 |
| 4 | 44 | 28 | 8 |
| 5 | 45 | 37 | 7 |
| 6 | 59 | 38 | 8 |
| 7 | 81 | 79 | 14 |
| 8 | 50 | 33 | 8 |
| 9 | 61 | Not established | 8 |
| 10 | 65 | Not established | 10 |

## Read a plan from actual pushes

Milestone command numbers count turns as well as walks and pushes. Complete programs follow in the teacher section. The [verification report](colored-targets-verification.md) retains real states and frames. These are observed reference strategies; only maps 3 and 5 also prove the initially matched box must move, by exhaustive search with that box frozen.

### 1

Red ends at (6,2) before blue ends at (5,2). Blue visits the lane earlier, but its final near delivery is later. This preserves access to the far target: distinguish temporary occupation from final delivery.

| Command | Box | Movement |
| --- | --- | --- |
| 5 | blue | (3,4) → (4,4) |
| 11 | blue | (4,4) → (4,3) |
| 19 | red | (3,2) → (4,2) |
| 20 | red | (4,2) → (5,2) |
| 21 | red | (5,2) → (6,2) |
| 32 | blue | (4,3) → (4,2) |
| 38 | blue | (4,2) → (5,2) |

![Observed maneuver](images/sokoban1-first-delivery.png)

### 3

Red starts on (3,3), the one-cell connection. Move it aside, pass blue to (6,3), then approach red from the right to restore (3,3). Leaving red frozen makes this puzzle unsolvable.

| Command | Box | Movement |
| --- | --- | --- |
| 1 | red | (3,3) → (4,3) |
| 2 | red | (4,3) → (5,3) |
| 8 | red | (5,3) → (5,4) |
| 20 | blue | (2,4) → (2,3) |
| 26 | blue | (2,3) → (3,3) |
| 27 | blue | (3,3) → (4,3) |
| 28 | blue | (4,3) → (5,3) |
| 29 | blue | (5,3) → (6,3) |
| 42 | red | (5,4) → (4,4) |
| 48 | red | (4,4) → (4,3) |
| 54 | red | (4,3) → (3,3) |

![Observed maneuver](images/sokoban3-removed.png)

### 5

Blue starts correctly at (5,3), but occupies the red route to (6,3). Park blue sideways, deliver red, then get to the opposite side to return blue. Green has its own route to (2,2). Leaving blue frozen makes this puzzle unsolvable.

| Command | Box | Movement |
| --- | --- | --- |
| 16 | blue | (5,3) → (5,2) |
| 28 | green | (2,4) → (2,3) |
| 29 | green | (2,3) → (2,2) |
| 31 | red | (3,3) → (4,3) |
| 32 | red | (4,3) → (5,3) |
| 33 | red | (5,3) → (6,3) |
| 45 | blue | (5,2) → (5,3) |

![Observed maneuver](images/sokoban5-removed.png)

### 7

Red travels from the lower room to (2,1), blue from the upper connection to (6,5), and green finishes at (4,6). Intermediate positions and repeated detours restore access to the pushing side. This describes the reference plan, not a proof that every detour is mandatory.

| Command | Box | Movement |
| --- | --- | --- |
| 3 | blue | (4,3) → (3,3) |
| 9 | blue | (3,3) → (3,4) |
| 23 | red | (5,4) → (4,4) |
| 25 | green | (5,5) → (5,6) |
| 31 | green | (5,6) → (4,6) |
| 37 | red | (4,4) → (4,3) |
| 43 | red | (4,3) → (3,3) |
| 53 | blue | (3,4) → (4,4) |
| 54 | blue | (4,4) → (5,4) |
| 60 | blue | (5,4) → (5,5) |
| 66 | blue | (5,5) → (6,5) |
| 74 | red | (3,3) → (2,3) |
| 80 | red | (2,3) → (2,2) |
| 81 | red | (2,2) → (2,1) |

![Observed maneuver](images/sokoban7-win.png)

### 10

The final red delivery at (6,2) precedes final blue at (5,2). Other colors and temporary blue occupation must retain access for that ordering. Compare the last arrival on a target, not just the first. No shortest ordinary-command claim is made.

| Command | Box | Movement |
| --- | --- | --- |
| 13 | blue | (2,2) → (3,2) |
| 23 | brown | (3,3) → (2,3) |
| 35 | brown | (2,3) → (2,4) |
| 36 | brown | (2,4) → (2,5) |
| 38 | gray | (3,4) → (4,4) |
| 44 | gray | (4,4) → (4,5) |
| 48 | red | (5,3) → (5,2) |
| 54 | red | (5,2) → (6,2) |
| 64 | blue | (3,2) → (4,2) |
| 65 | blue | (4,2) → (5,2) |

![Observed maneuver](images/sokoban10-red-delivered.png)

## Questions and homework

Why can the hero reach a box but still be unable to push it toward a target? On map 3, explain why bright red must leave its target. On map 5, mark where the hero stands to return blue. For homework, draw a plan for map 7 before running it and label each change of pushing side. On map 10 compare final red and blue target arrivals. Try simplifying a reference, count source lines and commands separately, and check the result without claiming a minimum.

## Teacher solutions and traces

Keep this section closed while learners solve the catalogue. Each program is the complete public demo. `wait_quit()` keeps the window open. T/F are sensor results in execution order; W = walk, P = push, L/R = left/right turn. Only W/P/L/R count as executed commands. Source lines and loop headers are a different metric; loops execute a line many times. Sensors do not move anything. Traces are compared with the actual engine; see the [verification report](colored-targets-verification.md).

### 1

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map1)

# Task: deliver both boxes to targets of the matching color.
# Hint: keep the near blue target open until the red box reaches the far end.
# Deliver the far target first
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 38 | 7 | `R W W L P R W L W L P L W W R W W R P P P R R W W L W W L W L P L W R W R P` |

### 2

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map2)

# Task: deliver both boxes to targets of the matching color.
# Hint: preserve a route through the doorway so you can push from the needed side.
# Clear the two-cell doorway
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 23 | 5 | `R R W L W L P P P R R W W R W R P R W L W L P` |

### 3

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map3)

# Task: move blue through the passage and fill both matching targets.
# Hint: borrow the completed red target, then return red after blue passes.
# Borrow a completed target
player.push()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
for i in range(4):
    player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 54 | 11 | `P P L W R W R P R W W W W L W W L W L P L W R W R P P P P R R W L W W L W W L W L P L W R W R P R W L W L P` |

### 4

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map4)

# Task: deliver each of the three boxes to the target of its color.
# Hint: keep room to stand behind each box before the next push.
for i in range(2):
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
for i in range(2):
    player.push()
    player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 44 | 8 | `L W R W L W R W W R W P P R P L W R W W R W W R P R R W L W W L W L P P R P R W L W L P` |

### 5

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map5)

# Task: deliver all three colors, including restoring blue to its target.
# Hint: park the blue box off its target to clear the red box's route.
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.push()
player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 45 | 7 | `R R W L W W L W W L W R W W L P R R W R W W L W R W R P P R P P P R R W W R W W R W W R P` |

### 6

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map6)

# Task: fill all three targets with boxes of matching colors.
# Hint: Walk around the island to change pushing sides; keep routes open until each delivery.
# Round the central island
player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(4):
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(2):
    for i in range(3):
        player.move_forward()
    player.turn_left()
player.move_forward()
player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 59 | 8 | `W R P P L W R W W R W W R W R P R W L W L P L W W W W W R W W R W R P P L W W W L W W W L W P R W L W W L W W L W L P` |

### 7

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map7)

# Task: fill all three targets with boxes of matching colors.
# Hint: Transfer red to the upper room and blue to the lower room while leaving space around green.
# Linked rooms, diagonal transfer
player.turn_right()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_left()
for i in range(2):
    player.push()
    player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_left()
player.push()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 81 | 14 | `R R P R W L W L P L W R W W W L W W L W W L P L P L W R W R P R W L W R P R W L W L P R W L W W L W W L P P L W R W R P R W L W L P R R W R W W L P L W R W R P P` |

### 8

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map8)

# Task: deliver all three boxes along their crossing routes.
# Hint: keep access to each pushing side while planning the delivery order.
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 50 | 8 | `R R W R W R P P R R W R W W L W L P L W R W W R W W R W R P L W R W R P P R R W W W R W W R W R P P` |

### 9

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map9)

# Task: Arrange all four colors around the columns.
# Hint: Keep paths open so you can stand behind each remaining box.
player.turn_right()
player.move_forward()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 61 | 8 | `R W R P L W R W W R P P R R W W L W W L W L P R W L W R P R R W L W R W L W W W L W W W L W L P P R R W W W L W W L W L P` |

### 10

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map10)

# Task: Deliver four colors, finishing red before the final blue delivery.
# Hint: Blue may visit its target early; move it aside to finish red first.
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_right()
    for i in range(3):
        player.move_forward()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.push()
for i in range(2):
    player.push()
    player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `main` | — | 65 | 10 | `R W R W W W W R W W W R P L W R W W R W W R P R R W L W W L W W L W P P L P L W R W R P L W L P L W R W R P R W R W W W R W R P P` |

## Running and checking the new maps

From the repository root with dependencies installed:

```powershell
.venv/Scripts/python.exe demo/codomir/sokoban/map1.py
```

Close the window before the next demo. To replay, call `player.reset()` and execute the solving commands again. Headless checks from a checkout:

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py tests/test_targets_validator.py tests/test_targets_tmx.py -p no:cacheprovider --basetemp=artifacts/targets-lesson-check
```

Use a dedicated disposable `--basetemp` directory. Remove the SDL variables with `Remove-Item Env:SDL_VIDEODRIVER` and `Remove-Item Env:SDL_AUDIODRIVER` to see the window again. Tests require the checkout, not just the installed package.
