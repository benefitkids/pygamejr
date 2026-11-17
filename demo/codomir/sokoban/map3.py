from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map3)

# Task: move blue through the passage and fill both matching targets.
# Hint: borrow the completed red target, then return red after blue passes.
# Borrow a completed target
player.push()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(3):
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
for i in range(4):
    player.push()
player.turn_right()
player.turn_right()
for i in range(3):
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
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
