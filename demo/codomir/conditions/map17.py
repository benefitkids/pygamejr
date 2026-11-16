from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map17)

# Deliver the red and blue boxes to their matching outlined targets.
# Predict both checks: 2_2 gives True/True; 2_3 gives True/False;
# 3_2 gives False/True; 3_3 gives False/False.
# Hint: check each corridor independently, then share the final push.
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()
for i in range(2):
    player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
