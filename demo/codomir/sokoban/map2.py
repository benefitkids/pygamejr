from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map2)

# Task: deliver both boxes to targets of the matching color.
# Hint: preserve a route through the doorway so you can push from the needed side.
# Clear the two-cell doorway
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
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
