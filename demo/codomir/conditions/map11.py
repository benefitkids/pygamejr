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
