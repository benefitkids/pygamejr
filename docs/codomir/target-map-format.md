# Colored target map format

The loader supports a separate TMX schema for colored boxes and targets.
Public puzzle series are tracked in
[the Linear project](https://linear.app/codomir/project/pygamejr-08f0929fa267/overview).
Existing maps without an `objective` property retain their hero-to-coin rules.

Set the map property `objective` to `boxes_on_targets`. Use an orthogonal
8×8 map with 64×64 tiles and exactly five tile layers:
`background`, `walls`, `objects`, `targets`, `boxes`.
All layers must match the map dimensions and have zero offsets.
Rendering places targets below boxes, regardless of layer order in the TMX.

Reference `src/codomir/resources/sokoban/tiles.tsx` relative to the map file.
It shares the existing Kenney Sokoban image without changing the legacy tileset.
The following numbers are local tile IDs; a TMX GID also includes the tileset's
`firstgid`. PyTMX may remap GIDs internally, so read tile properties rather
than comparing GIDs to these numbers.

| Color | Box | Bright image | Target |
| --- | --- | --- | --- |
| brown | 14 | 1 | 40 |
| red | 15 | 2 | 41 |
| blue | 16 | 3 | 42 |
| green | 17 | 4 | 43 |
| gray | 18 | 5 | 44 |

Box tiles have `type="Box"`, a string `color` property and an integer
`bright_tile` property identifying the local bright image. This must be an
integer within the owning tileset's tile count. Both textures are prepared
before map activation, even when the bright tile is unused by static layers.
Target tiles have `type="Target"` and `color`. Spawn tiles use `type="Spawn"`.

The `objects` layer contains exactly one Spawn and no other occupied tiles.
There is no Win tile in this mode. Box and Target tiles belong only in their
respective layers. At least one target is required, and box and target counts
must match for each color. A target may be under Spawn or a box of any color.
Boxes cannot overlap Spawn or walls; targets and Spawn cannot overlap walls.

`QuestScene.targets` is a read-only mapping from `(x, y)` to color.
`initial_box_positions` and `initial_box_colors` describe the starting boxes;
`box_positions`, `box_colors` and `box_sprites` describe their current state.
A moved box keeps its sprite identity and color. Reset restores the initial
boxes without recreating or modifying the target layer.

The puzzle completes when every box occupies a target of the same color and
every target is filled. Standing on a target or filling it with another color
does not complete it. Boxes on matching targets remain movable until the whole
puzzle is solved; pushing one away makes that target incomplete again.

Boxes are bright on a matching target and muted everywhere else, including on
another color's target. Moving a box updates and draws its texture after the move
settles, before returning or running win animation and callbacks. Both textures
preserve the box tile's authored flips. Reset and map replacement apply the same rule
to starting boxes. Brightness changes only the texture; a bright box remains a
movable Box. Targets remain in their static layer beneath boxes and the hero,
so leaving a target reveals it again. Legacy maps keep their original textures.

The frames below show five matching colors, red moved off its target, and red
returned. An extra brown box keeps the puzzle unfinished during these moves.

![Five bright boxes on matching targets](images/targets-bright.png)
![Red becomes muted and its target is revealed](images/targets-muted.png)
![Red becomes bright again after returning](images/targets-returned.png)

## Box sensors

`player.is_box_ahead(color=None)` checks only the cell immediately ahead of the
hero. Omitting `color` (or passing `None`) detects any box, preserving the old
API. Passing `'brown'`, `'red'`, `'blue'`, `'green'` or `'gray'` detects only that
color. Any other argument raises `ValueError`, even when the cell is empty.
Legacy boxes without color metadata count as brown.

`player.is_box_on_target_ahead()` returns `True` only when the adjacent box is
on a target of the same color. An empty target, a box on another color's target,
an empty cell, a wall or the map boundary returns `False`. Legacy maps without
targets always return `False`.

Both sensors are relative to the hero's direction and remain available after
completion. They read current positions after pushes, resets and map switches;
they do not move anything, change images, render frames or call callbacks.
Neither sensor promises that a box can be pushed: a wall or another box behind
it can still block the push.

## Completion and reset

After the final push, positions and sprites settle before the win animation and
`player.on_complete(True)`. The callback fires once per run. Further movement
commands do nothing after a win or loss. Invalid pushes and walks retain the
existing loss rules and call `on_complete(False)` once.

Reset restores the starting boxes, colors, images, player position and RIGHT
direction and starts a new run. A custom map whose boxes already match all
targets completes after its scene is installed and drawn, before `set_map()`
returns. Resetting that map completes another run, so it calls the callback
again. Set the callback before `set_map()` to observe a solved starting layout.

`set_map()` prepares and validates a replacement before activating it, including
the character images. A failed load preserves the active map, player state,
sprites and completion callback.

The test fixture `tests/fixtures/codomir_targets.tmx` includes all five colors,
a target under Spawn, a correctly placed box and a box on another color's target.
It deliberately uses `firstgid="101"` to exercise GID independence.
