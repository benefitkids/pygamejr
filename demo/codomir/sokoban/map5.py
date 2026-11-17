from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map5)

# Task: deliver all three colors, including restoring blue to its target.
# Hint: park the blue box off its target to clear the red box's route.
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.push()
player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
