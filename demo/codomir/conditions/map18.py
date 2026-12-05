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
