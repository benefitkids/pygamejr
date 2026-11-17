from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map1)

# Task: deliver both boxes to targets of the matching color.
# Hint: keep the near blue target open until the red box reaches the far end.
# Deliver the far target first
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
