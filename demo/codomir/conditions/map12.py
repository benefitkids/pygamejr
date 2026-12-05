from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map12)

# Turn down and deliver the red box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: check the new direction before choosing a push or a step.
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
