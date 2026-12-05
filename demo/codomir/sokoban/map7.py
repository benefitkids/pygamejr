from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map7)

# Task: fill all three targets with boxes of matching colors.
# Hint: Transfer red to the upper room and blue to the lower room while leaving space around green.
# Linked rooms, diagonal transfer
player.turn_right()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_left()
for i in range(2):
    player.push()
    player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_left()
player.push()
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
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()

wait_quit()
