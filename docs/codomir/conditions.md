# Conditions: spot a box and choose an action

This lesson has two parts: maps 1–10 lead the hero to a coin; maps 11–20 introduce colored targets. The first part uses `maps.conditions.map1`–`map10`.
The goal of each of these first ten maps is to guide **the hero to the coin**. Boxes block the path, but you can push them.
The final box positions help check the program; arranging boxes is not a separate game objective.

You already know how to write a sequence of commands and use `for i in range(...)`.
On maps 1–3, first revisit what you have learned and introduce pushing a box.
On map 4, put repeated checks inside a familiar loop: the turn and passage repeat
in nested loops. Maps 5–6 use simple loops, while maps 7–10 follow more complex
routes where nested loops are allowed.

## Pushing a box

One `player.push()` moves the box one cell and moves the hero into the box’s
previous cell. In a straight passage, the box remains directly ahead of the hero.
If you immediately call `player.move_forward()`, the hero will collide with it.

> Try walking through the first map. The hero runs into the box.

```python
player.move_forward()
```

> Try pushing the box.

```python
player.push()
player.push()
```

> It worked!

### Independent exercise

Solve the second and third maps on your own.

The third map can be made shorter with loops. If a learner first solves it with
sequential commands, ask them to rewrite the solution using loops.

Ask the learners to find the large block that appears twice in the program.
Which commands make up that block?

```python
for i in range(2):
    player.turn_right()
    player.push()
    player.push()
    player.push()

wait_quit()
```

This reduces the program’s length by almost half.
There is another, smaller repetition we can remove:

```python
for i in range(2):
    player.turn_right()
    for j in range(3):
        player.push()

wait_quit()
```

## What the hero can see

### Introducing the problem

Now try the fourth map. Start by solving it without loops.

Let the learners write a sequential solution on their own, then discuss how to
shorten it. Repeating passages with loops, as in the first example, introduces
a problem: the hero travels six cells both vertically and horizontally, but
the boxes are at different positions. We do not know when to walk and when
to push.

We already know that Python has conditions. Could we use them here?
Return to the first map: its simple layout lets us introduce a condition
with a short example.

### Is there a box ahead?

The player has a method that checks whether there is a box directly ahead.

`player.is_box_ahead()` returns a `bool` value:

| Value | What is in the adjacent cell ahead of the hero right now |
| --- | --- |
| `True` | A box |
| `False` | No box |

The call only checks the cell: it does not move the hero or push a box.
“Ahead” depends on the direction the hero faces. After `player.turn_right()` or
`player.turn_left()`, the hero faces a new direction.

An `if` statement chooses an action based on the check. Exactly one branch runs:

```python
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```

A colon starts each branch, and four spaces of indentation mark its commands.
When the result is `True`, `push()` runs; when it is `False`, `move_forward()` runs.
This block works for the passages in these maps: with the correct number of steps,
the hero encounters either a free cell or a box with room to move.

**The hero detects a box with one method and pushes it with a separate method.**
There may be a wall, the edge of the map or another box behind it. A `False`
result does not guarantee a clear path either: there may be a wall ahead.
That is why you must study the route and count the steps.

### What changes after a push

One `player.push()` moves the box one cell and moves the hero into the box’s
previous cell. In a straight passage, the box remains directly ahead of the hero.
If you immediately call `player.move_forward()`, the hero will collide with it.
Check the sensor **again** before choosing the next action.

For example, map 2 can use three checks in sequence. We can then put those
checks inside a loop:

```python
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```

```python
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
```

On map 1, both checks return `True`. The first push puts the box on the coin,
but the game has not been won. After the second push, the hero enters that cell
and wins. Remove the box, and the same code chooses `else` twice. The condition
adapts the program to the world even though the program contains more lines.

On map 2, the first check returns `False` and the next two return `True`:
the first step brings the hero closer to the box, and after pushing, the box
is still ahead. On map 3, turn right before each three-cell passage: first down,
then left. The conditional version checks the next cell at each step:

```python
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```

This is a fragment from the middle of map 3’s route. You cannot reuse a result
from before the turn instead of checking again: the adjacent cell is now different.

### Errors and trying again

The game ends in defeat if you:

- call `player.push()` when there is no box ahead;
- push a box into a wall, beyond the map or into another box;
- call `player.move_forward()` into a box, a wall or beyond the map.

### Why conditions are useful

On the first maps, the benefit of conditions is not obvious: the code has become
longer. Return to the fourth map and try adding conditions there.

```python
for i in range(2):
    player.turn_left()
    for i in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
```

This example shows why conditions help when we do not know in advance where
the boxes will be. The hero needs to check for them and choose an action
from what is currently ahead.

## How to work through the maps

First read the diagram, predict the sensor results and write your program.
After running it, compare your predictions with the hero’s actions. The teacher’s
solutions follow the exercise catalog; open them after trying on your own.

Each diagram below has exactly eight rows of eight cells. `#` is a wall, `.` is floor,
`>` is the hero’s start facing right, `B` is a box, `F` is the coin (the Win cell),
and `*` is a box covering the coin. A box on Win is allowed in a variant; only the hero reaching it wins.
Coordinates `(x, y)` start at zero in the top-left corner; `x` increases to the right
and `y` increases downward. A free cell beyond the end of a passage is a pocket
for its box. The hero stops earlier, at a corner or the coin. A pocket is ordinary
floor, not a special target.

To check whether your solution adapts, open a **copy** of the TMX file in Tiled
and change only the boxes in the `boxes` layer. Keep the floor, walls, start and
coin unchanged. Load the copy with `set_map("path/to/variant.tmx")` and leave
the solving part of your program unchanged. Each exercise lists its variants below.
Choose the action using the sensor, rather than the step number `i`: moving a
box changes the step on which the hero encounters it.

## Exercise catalog

### Map 1. First choice: push or step forward

```text
########
########
########
>BF.####
########
########
########
########
```

**Learning goal:** Choose an action based on whether a box is ahead.

**Task:** Solve the map with two `push()` calls. Then replace them with two sequential `if/else` blocks, without loops.

**Hint:** After pushing, the box remains ahead.

**Check using the conditional solution:** Remove the box, then place it on the coin at `(2, 3)` in a separate copy. Use the unchanged conditional solution.

### Map 2. Check again after pushing

```text
########
########
########
>.BF.###
########
########
########
########
```

**Learning goal:** Check again after stepping and pushing.

**Task:** Solve the map with `move_forward()`, `push()`, `push()`. Then replace them with three sequential `if/else` blocks, without loops.

**Hint:** First step into the empty cell; check again before each push.

**Check using the conditional solution:** Try no box, a box next to the start at `(1, 3)`, and a box on the coin at `(3, 3)`. Use the unchanged conditional solution.

### Map 3. A new direction after turning

```text
########
#####>##
#####B##
#####.##
#.F.B.##
#####.##
########
########
```

**Learning goal:** Check the adjacent cell again after changing direction.

**Task:** Repeat twice: turn right, then push three times. The route goes down and then left. The public demo uses nested `for` loops. Then replace the pushes with six sequential `if/else` blocks, keeping both right turns; this conditional version has no loops.

**Hint:** The hero starts facing right. After the first turn, “ahead” is down; after the second, it is left.

**Check using the conditional teacher solution:** remove the first box, the second box or both; then, in a separate copy, move the first box to the corner at `(5, 4)` and leave the second in place. Predict the branches before each run.

### Map 4. Turn left

```text
#######.
.F.B....
#######.
#######.
#######.
#######B
#######.
#######>
```

**Learning goal:** Repeat a turn and a six-step passage using nested loops, checking the next cell on every step.

**Task:** Repeat twice: turn left, then advance six cells. Starting at `(7, 7)` facing right, travel up to `(7, 1)`, then left to `(1, 1)`. Use a check inside the inner loop.

**Hint:** Count the hero’s advances: a push also moves the hero one cell.

**Check using the same code:** place the first box at `(7, 6)`, then at `(7, 2)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first inner loop on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 5. Three passages

```text
>..B....
######.#
######B#
######.#
######.#
.FB....#
######.#
########
```

**Learning goal:** Split the route into three passages and check the sensor inside each loop.

**Task:** Follow passages of 6, 5 and 5 cells with right turns. Use simple loops, checking the cell on every iteration.

**Hint:** At a corner, one passage ends and the next begins.

**Check using the same code:** place the first box at `(1, 0)`, then at `(5, 0)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first simple loop on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 6. U-shaped warehouse

```text
>.B.....
######.#
######.#
######.#
######B#
######.#
.F.B...#
######.#
```

**Learning goal:** Choose the repetition count separately for each straight passage.

**Task:** Follow passages of 6, 6 and 5 cells with right turns. Use simple loops without nesting.

**Hint:** The last passage is shorter than the first two.

**Check using the same code:** place the first box at `(1, 0)`, then at `(5, 0)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first simple loop on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 7. Warehouse with left turns

```text
######.#
.F..B..#
######.#
######.#
######B#
######.#
######.#
>...B...
```

**Learning goal:** Use a nested loop to repeat passages of the same length together with their turns.

**Task:** Follow passages of 6, 6 and 5 cells with left turns. Combine the two equal passages using an outer loop.

**Hint:** The turn at the end repeats together with the long passage.

**Check using the same code:** place the first box at `(1, 7)`, then at `(5, 7)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first invocation of the inner loop (outer iteration `i = 0`) on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `False` | `player.move_forward()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 8. Into the spiral

```text
>..B....
######.#
#.####B#
#F####.#
#.####.#
#B####.#
..B....#
######.#
```

**Learning goal:** Combine repeated passages with shorter sections of a spiral.

**Task:** Follow the spiral: 6, 6, 5 and 3 cells, turning right. You can combine the repeated pair of passages using an outer loop.

**Hint:** The inner passage has its own length; do not enter the pocket beyond the coin.

**Check using the same code:** place the first box at `(1, 0)`, then at `(5, 0)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first invocation of the inner loop (outer iteration `i = 0`) on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 9. The last pocket

```text
>.B.....
######.#
#.####.#
#.BF.#.#
#B####B#
#.####.#
...B...#
######.#
```

**Learning goal:** Guide the hero to the inner coin while keeping the same action-selection rule.

**Task:** Follow the spiral: 6, 6, 5, 3 and 2 cells, turning right. Stop when the hero reaches the coin.

**Hint:** A box on the coin does not mean you have won yet.

**Check using the same code:** place the first box at `(1, 0)`, then at `(5, 0)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first invocation of the inner loop (outer iteration `i = 0`) on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

### Map 10. Mirrored spiral

```text
######.#
...B...#
#B####.#
#.####.#
#.BF.#.#
#.####B#
######.#
>...B...
```

**Learning goal:** Apply the familiar algorithm to a mirrored route with left turns.

**Task:** Follow the mirrored spiral: 6, 6, 5, 3 and 2 cells, turning left. Keep the sensor check inside the loops.

**Hint:** Mirroring changes the turns, but the sensor check still means the same thing.

**Check using the same code:** place the first box at `(1, 7)`, then at `(5, 7)` in a separate copy. Leave the other boxes in place. Predict the branches before each run.

**Review after predicting:** the actual trace of the first invocation of the inner loop (outer iteration `i = 0`) on the main layout. Iterations are numbered from 1; the `range` counter starts at 0.

| Iteration | `is_box_ahead()` | Chosen action |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `False` | `player.move_forward()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

Both branches occur within the same loop: the hero first walks through free cells, then pushes. The sensor is checked again on every iteration.

## For teachers: solutions and line counts

The complete programs below solve the main layout. The conditional programs
match the solving part of `demo/codomir/conditions/mapN.py` and also solve the
listed variants without code changes. Linear solutions are tied to the main
layout: moving a box may make their command sequence incorrect.

Count nonempty teaching lines: a command, a `for` header, an `if` header and
an `else` line each count as one line. Imports, comments, `set_map(...)` and
`wait_quit()` are excluded. Each call is written on its own line.
This measures the written program’s length, not the number of movements executed.

The shortest linear program uses only commands, without conditions or loops;
its length is checked by finding the shortest path through the state model.
The `for` control without `if` also solves the main layout. We do not claim
that it is the shortest possible program using loops.

| Map | Shortest linear | Conditional | `for` control without `if` |
| --- | --- | --- | --- |
| 1 | 2 | 8 | — |
| 2 | 3 | 12 | — |
| 3 | 8 | 26 | 4 |
| 4 | 14 | 7 | 9 |
| 5 | 18 | 17 | 13 |
| 6 | 19 | 17 | 13 |
| 7 | 19 | 12 | 13 |
| 8 | 23 | 18 | 16 |
| 9 | 26 | 24 | 20 |
| 10 | 26 | 24 | 19 |

On maps 1–3, conditions are intentionally longer than linear solutions:
the focus is choosing an action and adapting to different layouts. On maps
4–10, conditional solutions are shorter than **linear** solutions. This does
not mean they are shorter than every program without `if`: on map 5, for
example, the `for` control takes 13 lines compared with 17 conditional lines.
Conditions choose an action from the box’s actual position; a loop repeats
that check.

### Solutions for map 1

**Conditional: 8 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map1)

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Shortest linear (public demo): 2 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map1)

player.push()
player.push()

wait_quit()
```

**Common mistakes:** Walk into the box instead of pushing; stop when the box covers the coin.

### Solutions for map 2

**Conditional: 12 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map2)

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Shortest linear (public demo): 3 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map2)

player.move_forward()
player.push()
player.push()

wait_quit()
```

**Common mistakes:** Push immediately from the start where there is no box; walk into the box after pushing.

### Solutions for map 3

**Conditional: 26 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

player.turn_right()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

player.turn_right()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Shortest linear: 8 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

player.turn_right()
player.push()
player.push()
player.push()
player.turn_right()
player.push()
player.push()
player.push()

wait_quit()
```

**Public demo: 4 lines with nested loops.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

for i in range(2):
    player.turn_right()
    for i in range(3):
        player.push()

wait_quit()
```

**Common mistakes:** Forget the turn or assume that the sensor still checks to the right after turning; skip the second pair of checks.

### Solutions for map 4

**Conditional: 7 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

for i in range(2):
    player.turn_left()
    for i in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()

wait_quit()
```

**Shortest linear: 14 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 9 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

player.turn_left()
player.move_forward()
for i in range(5):
    player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()

wait_quit()
```

**Common mistakes:** Check only before starting the loop; reuse the result from the first iteration.

### Solutions for map 5

**Conditional: 17 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 18 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 13 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.push()

wait_quit()
```

**Common mistakes:** Give all three loops the same length; forget the second turn.

### Solutions for map 6

**Conditional: 17 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 19 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 13 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()

wait_quit()
```

**Common mistakes:** Reuse the first passages’ length on the last passage and go beyond the coin.

### Solutions for map 7

**Conditional: 12 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_left()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 19 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 13 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_left()
player.move_forward()
for i in range(4):
    player.push()

wait_quit()
```

**Common mistakes:** Put the turn after the outer loop, so it runs only once.

### Solutions for map 8

**Conditional: 18 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_right()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 23 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 16 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.push()
player.turn_right()
for i in range(3):
    player.push()

wait_quit()
```

**Common mistakes:** Use six repetitions for the short inner passages; miss the turn after five steps.

### Solutions for map 9

**Conditional: 24 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_right()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(2):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 26 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 20 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
player.move_forward()
for i in range(2):
    player.push()
player.turn_right()
for i in range(2):
    player.push()

wait_quit()
```

**Common mistakes:** Stop when the box reaches the coin, or take an extra step after winning.

### Solutions for map 10

**Conditional: 24 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_left()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_left()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_left()
for i in range(2):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Shortest linear: 26 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.push()
player.push()
player.push()
player.turn_left()
player.push()
player.push()

wait_quit()
```

**`for` control without `if`: 19 lines.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
player.move_forward()
for i in range(5):
    player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
for i in range(3):
    player.push()
player.turn_left()
for i in range(2):
    player.push()

wait_quit()
```

**Common mistakes:** Copy map 9’s right turns; change the action-selection rule instead of the route’s turns.

## Running and checking

From the repository root, with dependencies installed, run a demo, for example in PowerShell:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map1.py
.venv/Scripts/python.exe demo/codomir/conditions/map4.py
```

Replace the number with any value from 1 to 10. The window stays open in
`wait_quit()`; close it before the next run. To watch the game, use a normal video driver.

Automated checks without a display (set the variables before importing the packages):

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
New-Item -ItemType Directory -Force artifacts/conditions | Out-Null
.venv/Scripts/python.exe -m pytest tests/test_codomir_conditions.py tests/test_codomir_validator.py -p no:cacheprovider --basetemp=artifacts/conditions/lesson-check
```

`--basetemp` is a separate temporary directory for pytest; do not point it at files you need to keep.
After checking, remove the dummy-driver settings in the same PowerShell session to run visible demos:

```powershell
Remove-Item Env:SDL_VIDEODRIVER
Remove-Item Env:SDL_AUDIODRIVER
```

On Linux with an existing `.venv`:

```bash
source .venv/bin/activate
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -m pytest tests/test_codomir_conditions.py tests/test_codomir_validator.py
```

Diagrams, variants and line counts are stored in
[`tests/fixtures/codomir_conditions.json`](../../tests/fixtures/codomir_conditions.json).
The counting rules are explained in the [manifest documentation](../../tests/fixtures/codomir_conditions.md).
Runnable examples are in [`demo/codomir/conditions/`](../../demo/codomir/conditions/).
See the [verification report](conditions-verification.md) for the series checks and results.

## Colored targets: maps 11–20

The second part adds ten simple `if/else` exercises. Maps 1–10 above still lead the hero to a coin; maps 11–20 arrange colored boxes on targets. They use one or two boxes and paths of 2–18 executed commands. One unchanged solving body handles every declared layout. Conditions choose by the current world, not a loop counter. Simple constant `for` loops can shorten repetition; nested loops and conditions are outside these exercises. A useful `if` need not shorten the source. Longer planning puzzles have a separate [Sokoban lesson](sokoban.md).

The outlined tile containing a small box is a target, not a diamond or coin. Victory requires every box on a target of its own color and every target filled. The hero need not finish at a special square. A box is muted off its own target, including on another color, and bright on its own target. Brightness changes appearance, not color or mobility before the overall win. Moving away makes it muted again.

`player.push()` moves an adjacent box and the hero one cell. Pushing without a box, into a wall/boundary or another box loses without changing their logical positions. Walking into a wall/boundary or box also loses. `player.reset()` restores the selected starting layout, RIGHT direction, colors and completion state after partial progress, loss or victory. It starts a new run; a fully solved custom start immediately wins again. `on_complete` receives one result per run. These authored puzzles are not fully solved at the start.

### Read the world again

`player.is_box_ahead()` checks any adjacent box; `player.is_box_ahead("red")` checks its color. `player.is_box_on_target_ahead()` is True only for an adjacent box on its own colored target. Empty targets, empty floor and a wrong-colored box return False. Both sensors are pure: no movement, turn, push or state change. Ahead is relative to the current direction. Check again after turning or pushing; the old answer describes the old state. Legacy uncolored boxes count as brown; matching-target checks return False on maps without targets. Unsupported color strings raise `ValueError`.

A branch may contain several direct commands, such as walking around a box before pushing. Predict both routes on paper, then choose with a sensor. On maps 17 and 20 the two decisions are independent: test T/T, T/F, F/T and F/F, not just the two matching pairs.

Coordinates `(x,y)` run from 0 to 7; x points right, y down. Cells are 64 pixels; the window is 512×512. In the geometry, `#` is a wall, `.` floor and `>` Spawn, initially facing RIGHT. Boxes and targets are separate layers: tables specify every colored position, including targets hidden under boxes or the hero. Color names are API strings: `brown`, `red`, `blue`, `green`, `gray`.

## Exercise catalogue

### 11. Push or step

**Exercise:** Choose between pushing and walking, then make the shared final push.

**Hint:** Check the adjacent cell before the first action.

```text
########
########
########
#>...###
########
########
########
########
```

**Targets (all layouts):** brown (4,3).

| Layout | Initial boxes |
| --- | --- |
| `near` | brown (2,3) |
| `far` | brown (3,3) |

[Runnable demo](../../demo/codomir/conditions/map11.py).

### 12. Check after turning

**Exercise:** Turn down and deliver red with one program for both positions.

**Hint:** Read the sensor after turning.

```text
########
########
##>#####
##.#####
##.#####
##.#####
########
########
```

**Targets (all layouts):** red (2,5).

| Layout | Initial boxes |
| --- | --- |
| `near` | red (2,3) |
| `far` | red (2,4) |

[Runnable demo](../../demo/codomir/conditions/map12.py).

### 13. Delivery to the left

**Exercise:** Turn around and choose the first action on the leftward route.

**Hint:** Two left turns change direction, not position.

```text
########
########
########
#...>###
########
########
########
########
```

**Targets (all layouts):** blue (1,3).

| Layout | Initial boxes |
| --- | --- |
| `near` | blue (3,3) |
| `far` | blue (2,3) |

[Runnable demo](../../demo/codomir/conditions/map13.py).

### 14. Depth of the side approach

**Exercise:** Choose how far down to walk before approaching green from below.

**Hint:** One branch needs an extra downward step and an extra upward push.

```text
########
########
###.####
##>.####
##..####
##..####
########
########
```

**Targets (all layouts):** green (3,2).

| Layout | Initial boxes |
| --- | --- |
| `near` | green (3,3) |
| `lower` | green (3,4) |

[Runnable demo](../../demo/codomir/conditions/map14.py).

### 15. Align and turn

**Exercise:** Align gray in the right column, then deliver it upward.

**Hint:** The first walk is shared; inspect the cell after it.

```text
########
########
####.###
#>...###
###..###
########
########
########
```

**Targets (all layouts):** gray (4,2).

| Layout | Initial boxes |
| --- | --- |
| `left` | gray (3,3) |
| `aligned` | gray (4,3) |

[Runnable demo](../../demo/codomir/conditions/map15.py).

### 16. Choose a route

**Exercise:** Select a route to the pushing side of the brown box.

**Hint:** The layouts need approaches from different sides.

```text
########
##..####
#.>.####
#...####
########
########
########
########
```

**Targets (all layouts):** brown (3,3).

| Layout | Initial boxes |
| --- | --- |
| `upper` | brown (3,2) |
| `left` | brown (2,3) |

[Runnable demo](../../demo/codomir/conditions/map16.py).

### 17. Two independent checks

**Exercise:** Deliver red and blue in separate passages with two independent decisions.

**Hint:** The second box position is independent of the first.

```text
########
########
#>...###
#.######
#....###
########
########
########
```

**Targets (all layouts):** red (4,2); blue (4,4).

| Layout | Initial boxes |
| --- | --- |
| `2_2` | red (2,2); blue (2,4) |
| `2_3` | red (2,2); blue (3,4) |
| `3_2` | red (3,2); blue (2,4) |
| `3_3` | red (3,2); blue (3,4) |

[Runnable demo](../../demo/codomir/conditions/map17.py).

### 18. On its own target

**Exercise:** Keep correctly placed red, or rearrange the two swapped colors.

**Hint:** A box on a target is not necessarily on its own target.

```text
########
########
###...##
##>...##
##....##
##...###
########
########
```

**Targets (all layouts):** red (3,3); blue (4,3).

| Layout | Initial boxes |
| --- | --- |
| `matching` | red (3,3); blue (4,4) |
| `wrong_color` | blue (3,3); red (4,4) |

[Runnable demo](../../demo/codomir/conditions/map18.py).

### 19. A route by color

**Exercise:** Choose a route by the color ahead and fill both targets.

**Hint:** There is a box ahead in both layouts; ask specifically about green.

```text
########
########
###...##
##>...##
##....##
##...###
########
########
```

**Targets (all layouts):** green (3,2); gray (4,3).

| Layout | Initial boxes |
| --- | --- |
| `ordered` | green (3,3); gray (4,4) |
| `swapped` | gray (3,3); green (4,4) |

[Runnable demo](../../demo/codomir/conditions/map19.py).

### 20. Two opposite niches

**Exercise:** Deliver red upward and blue downward, checking each approach separately.

**Hint:** After the first delivery, travel to the upper side of blue.

```text
########
####..##
###...##
##>...##
##..#.##
##..####
########
########
```

**Targets (all layouts):** red (3,2); blue (5,4).

| Layout | Initial boxes |
| --- | --- |
| `3_2` | red (3,3); blue (5,2) |
| `3_3` | red (3,3); blue (5,3) |
| `4_2` | red (3,4); blue (5,2) |
| `4_3` | red (3,4); blue (5,3) |

[Runnable demo](../../demo/codomir/conditions/map20.py).

### Teacher layouts from a checkout

Export any name from the catalogue (`main` also aliases the base layout):

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 11 --variant far --output artifacts/map11-far.tmx
```

In a copy of the demo replace only the `set_map(...)` line, then run the same solving body:

```python
set_map("artifacts/map11-far.tmx")
```

Run from the repository root. Geometry, targets, Spawn and solving commands stay identical; only starting boxes change. The CLI is a checkout teaching tool, not wheel API. Unknown names are errors.

### Questions and homework

Why does an empty target give False? Why can a sensor change after a turn? On map 18, distinguish bright red from blue on a red target. For homework, predict both decisions for all four layouts of map 20, run the unchanged program, then compare traces. Explain a failed push and demonstrate reset after that loss.

## Teacher solutions and traces

Keep this section closed while learners solve the catalogue. Each program is the complete public demo. `wait_quit()` keeps the window open. T/F are sensor results in execution order; W = walk, P = push, L/R = left/right turn. Only W/P/L/R count as executed commands. Source lines and loop headers are a different metric; loops execute a line many times. Sensors do not move anything. Traces are compared with the actual engine; see the [verification report](colored-targets-verification.md).

### 11

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map11)

# Deliver the brown box to its outlined target.
# Predict the first check: True for the near box, False for the far box.
# Hint: both branches leave one final push to the same target.
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `near` | T | 2 | 2 | `P P` |
| `far` | F | 2 | 1 | `W P` |

### 12

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map12)

# Turn down and deliver the red box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: check the new direction before choosing a push or a step.
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `near` | T | 3 | 2 | `R P P` |
| `far` | F | 3 | 1 | `R W P` |

### 13

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map13)

# Turn left twice and deliver the blue box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: two left turns face the corridor; both branches leave one final push.
for i in range(2):
    player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `near` | T | 4 | 2 | `L L P P` |
| `far` | F | 4 | 1 | `L L W P` |

### 14

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map14)

# Deliver the green box to the target in the upper side niche.
# Predict the check: True for the near box, False for the lower box.
# Hint: choose how far down to walk before approaching the box from below.
if player.is_box_ahead():
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
else:
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `near` | T | 6 | 1 | `R W L W L P` |
| `lower` | F | 8 | 2 | `R W W L W L P P` |

### 15

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map15)

# Deliver the gray box to the target above the right end of the corridor.
# Predict the check after the first step: True for left, False for aligned.
# Hint: align the box before walking around it to push upward.
player.move_forward()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.turn_right()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `left` | T | 8 | 2 | `W P R W L W L P` |
| `aligned` | F | 8 | 1 | `W W R W L W L P` |

### 16

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map16)

# Deliver the brown box to its outlined target.
# Predict the check: True for upper, False for left.
# Hint: take the upper route for True and the left route for False.
if player.is_box_ahead():
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.turn_right()
    player.push()
else:
    player.turn_left()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `upper` | T | 6 | 1 | `L W R W R P` |
| `left` | F | 7 | 1 | `L L W L W L P` |

### 17

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map17)

# Deliver the red and blue boxes to their matching outlined targets.
# Predict both checks: 2_2 gives True/True; 2_3 gives True/False;
# 3_2 gives False/True; 3_3 gives False/False.
# Hint: check each corridor independently, then share the final push.
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()
for i in range(2):
    player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `2_2` | T, T | 12 | 4 | `P P L L W W L W W L P P` |
| `2_3` | T, F | 12 | 3 | `P P L L W W L W W L W P` |
| `3_2` | F, T | 12 | 3 | `W P L L W W L W W L P P` |
| `3_3` | F, F | 12 | 2 | `W P L L W W L W W L W P` |

### 18

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map18)

# Deliver the red and blue boxes to their matching outlined targets.
# Predict the check: matching gives True; wrong_color gives False.
# Hint: leave a correctly placed box alone and choose the route by its target.
if player.is_box_on_target_ahead():
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.push()
else:
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.turn_right()
    player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `matching` | T | 8 | 1 | `R W W L W W L P` |
| `wrong_color` | F | 17 | 3 | `P L W R W W R W W R P L W R W R P` |

### 19

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map19)

# Deliver the green and gray boxes to their matching outlined targets.
# Predict the check: ordered gives True; swapped gives False.
# Hint: use the nearest box's color to choose the route, then share the final push.
if player.is_box_ahead('green'):
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
else:
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.push()
    player.turn_left()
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
| `ordered` | T | 12 | 2 | `R W W L W W L P L W R P` |
| `swapped` | F | 18 | 4 | `P L W R W W R W W R P L W R W R P P` |

### 20

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map20)

# Deliver the red box to the upper niche and the blue box to the lower niche.
# Predict the checks: 3_2 -> True/True, 3_3 -> True/False,
# 4_2 -> False/True, and 4_3 -> False/False.
# Hint: approach the red box from below and the blue box from above.
if player.is_box_ahead():
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
else:
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_right()
player.move_forward()
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Layout | Decisions | Commands | Pushes | Action trace |
| --- | --- | --- | --- | --- |
| `3_2` | T, T | 16 | 3 | `R W L W L P R W L W W R W R P P` |
| `3_3` | T, F | 16 | 2 | `R W L W L P R W L W W R W R W P` |
| `4_2` | F, T | 18 | 4 | `R W W L W L P P R W L W W R W R P P` |
| `4_3` | F, F | 18 | 3 | `R W W L W L P P R W L W W R W R W P` |

## Running and checking the new maps

From the repository root with dependencies installed:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map11.py
```

Close the window before the next demo. To replay, call `player.reset()` and execute the solving commands again. Headless checks from a checkout:

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py tests/test_targets_validator.py tests/test_targets_tmx.py -p no:cacheprovider --basetemp=artifacts/targets-lesson-check
```

Use a dedicated disposable `--basetemp` directory. Remove the SDL variables with `Remove-Item Env:SDL_VIDEODRIVER` and `Remove-Item Env:SDL_AUDIODRIVER` to see the window again. Tests require the checkout, not just the installed package.
