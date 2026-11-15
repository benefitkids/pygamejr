# Colored target map format

The loader supports a separate TMX schema for colored boxes and targets.
Matching-target brightness, colored sensors and public puzzle series are
separate additions tracked in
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
`bright_tile` property identifying the local bright image for future rendering.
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
