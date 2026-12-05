# Conditions map 11: push or step

Run the example from the repository root:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map11.py
```

The hero starts at (1, 3), facing RIGHT. Deliver the brown box to the outlined
brown target at (4, 3). Unlike maps 1–10, the hero does not need to reach a coin:
this map completes when the box reaches its matching target.

| Layout | Initial box | First sensor result | Executed commands | Minimum commands | Minimum pushes |
| --- | --- | --- | --- | --- | --- |
| near | (2, 3) | True | push, push | 2 | 2 |
| far | (3, 3) | False | move_forward, push | 2 | 1 |

Both layouts use the same program. After either branch, one common push finishes
the delivery. The independent model and the real engine agree on every sensor,
action and colored state. The tests also execute the exact public demo, check
one successful callback per run, and verify reset restores the muted starting
box, hero position, RIGHT direction and unfinished flags.

The exact minima count ordinary commands separately from pushes. Conditional
code does not have to be shorter than a linear solution.

Export a teacher variant from a checkout:

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 11 --variant far --output artifacts/map11-far.tmx
```

Replace only `set_map(maps.conditions.map11)` in a copy of the demo with
`set_map("artifacts/map11-far.tmx")`. The solving body stays the same. Use
`--variant near` (or `main`) for the base layout. This CLI belongs to the
repository's `tests` package and is not part of the installed wheel API.

These are frames from the real renderer:

![Near layout before the first push](images/conditions11-near.png)
![Far layout before the first step](images/conditions11-far.png)
![Both layouts finish with a bright box on its matching target](images/conditions11-win.png)
