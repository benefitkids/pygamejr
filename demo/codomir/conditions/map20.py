from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map20)

# Deliver the red box to the upper niche and the blue box to the lower niche.
# Predict the checks: 3_2 -> True/True, 3_3 -> True/False,
# 4_2 -> False/True, and 4_3 -> False/False.
# Hint: approach the red box from below and the blue box from above.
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
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_right()
player.move_forward()
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
