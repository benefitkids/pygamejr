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
