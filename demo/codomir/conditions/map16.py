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
