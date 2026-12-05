# Sokoban maps 6–10

These five fixed puzzles complete the Sokoban series. Deliver every box to its
matching target while retaining access to the next pushing side. The reference
programs use sequences and constant loops, including nested loops.

Run a demo from the repository root:

```powershell
.venv/Scripts/python.exe demo/codomir/sokoban/map6.py
```

Replace `6` with a number through `10`. Public resources are available as
`maps.sokoban.map6` through `map10`.

| Map | Planning goal | Reference commands | Minimum ordinary commands | Minimum pushes |
| --- | --- | --- | --- | --- |
| 6 | Change pushing sides around the central island | 59 | 38 | 8 |
| 7 | Transfer three colors between linked rooms | 81 | 79 | 14 |
| 8 | Keep access along crossing delivery routes | 50 | 33 | 8 |
| 9 | Deliver four colors around the loading bay columns | 61 | Not computed | 8 |
| 10 | Complete red before the final blue delivery in the narrow unloading lane | 65 | Not computed | 10 |

Ordinary commands include turns, walks and pushes. Push minima are separate
exact metrics. The reference lengths for maps 9 and 10 are not claims of
optimality. Map 10 permits temporary blue target occupation before red's final
delivery; acceptance compares the last deliveries of red and blue.

The independent model validates legal actions, every box's participation and
the declared minima. Real-engine replay compares each command and colored state
against that model. Exact public demos also run twice, checking action counts,
one successful callback per run, no commands after victory, sprite brightness
against the original tilesheet, and reset of positions, colors, direction and
completion flags.

With dummy SDL drivers set, run acceptance from a checkout:

```powershell
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py -k sokoban_map
```

Verification on 2026-11-17: the ten focused map 6–10 acceptance tests passed;
the full headless suite passed all 481 tests in 818.51 seconds.
The built wheel also ran all five exact demos successfully and restored their
starting layouts with reset. Engine traces are retained locally under
`artifacts/cod189-193/`.

The following frames come from the real renderer.

## Map 6: central island

![Initial layout](images/sokoban6-start.png)
![Completed layout](images/sokoban6-win.png)

## Map 7: linked rooms

![Initial layout](images/sokoban7-start.png)
![Completed layout](images/sokoban7-win.png)

## Map 8: crossing routes

![Initial layout](images/sokoban8-start.png)
![Completed layout](images/sokoban8-win.png)

## Map 9: four colors

![Initial layout](images/sokoban9-start.png)
![Completed layout](images/sokoban9-win.png)

## Map 10: narrow unloading lane

![Initial layout](images/sokoban10-start.png)
![Red delivered before the final blue delivery](images/sokoban10-red-delivered.png)
![Completed layout](images/sokoban10-win.png)

Requirements and task status are tracked in
[Linear COD-189–193](https://linear.app/codomir/issue/COD-189).
