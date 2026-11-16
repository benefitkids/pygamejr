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
