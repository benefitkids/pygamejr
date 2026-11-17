from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map6)

# Task: fill all three targets with boxes of matching colors.
# Hint: Walk around the island to change pushing sides; keep routes open until each delivery.
# Round the central island
player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(4):
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(2):
    for i in range(3):
        player.move_forward()
    player.turn_left()
player.move_forward()
player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()

wait_quit()
