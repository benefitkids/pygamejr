from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map13)

# Turn left twice and deliver the blue box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: two left turns face the corridor; both branches leave one final push.
for i in range(2):
    player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
