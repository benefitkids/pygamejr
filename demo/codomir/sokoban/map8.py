from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map8)

# Task: deliver all three boxes along their crossing routes.
# Hint: keep access to each pushing side while planning the delivery order.
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()

wait_quit()
