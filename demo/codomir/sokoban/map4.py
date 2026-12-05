from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map4)

# Task: deliver each of the three boxes to the target of its color.
# Hint: keep room to stand behind each box before the next push.
for i in range(2):
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
for i in range(2):
    player.push()
    player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
