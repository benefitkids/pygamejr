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
