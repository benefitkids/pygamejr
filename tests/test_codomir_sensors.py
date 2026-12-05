"""Pure, direction-relative box sensors on colored and legacy maps."""
import pytest

from tests.test_codomir_targets import check, check_layout, target_layout


@pytest.mark.parametrize(('direction', 'dx', 'dy'), [
    ('RIGHT', 1, 0), ('BOTTOM', 0, 1), ('LEFT', -1, 0), ('TOP', 0, -1),
])
def test_sensors_read_all_colors_without_side_effects(direction, dx, dy):
    check(f'''
import pygame
import pygamejr
import codomir.quest as quest
set_map(TARGET_MAP)
scene = quest.quest_scene
events = []
player.on_complete = events.append
player._direction = quest.Direction.{direction}
def forbidden(*args, **kwargs):
    raise AssertionError('Sensor attempted rendering or animation')
pygamejr.next_frame = forbidden
pygamejr.every_frame = forbidden
pygame.display.flip = forbidden
player._animate_move = forbidden
player._animate_win = forbidden
player._animate_game_over = forbidden
def snapshot():
    return (
        player._tile_x, player._tile_y, player._direction, player.rect.copy(),
        pygame.image.tobytes(player.image, 'RGBA'),
        player.is_finished, player.is_win, player.is_game_over, player.on_complete,
        dict(scene.box_colors), dict(scene.targets),
        [(sprite, sprite.rect.copy(), pygame.image.tobytes(sprite.image, 'RGBA'), sprite.groups())
         for group in scene._name_mapping.values() for sprite in group],
        pygame.image.tobytes(pygamejr.screen, 'RGBA'),
    )
colors = ['brown', 'red', 'blue', 'green', 'gray']
for x, color in zip(range(2, 7), colors):
    player.set_position_by_tile(x - {dx}, 3 - {dy})
    before = snapshot()
    for _ in range(3):
        assert player.is_box_ahead() is True
        assert player.is_box_ahead(None) is True
        for requested in colors:
            assert player.is_box_ahead(requested) is (requested == color)
        assert player.is_box_on_target_ahead() is (color == 'red')
    assert snapshot() == before and events == []
# Empty target, empty floor, and a box two cells away are not adjacent boxes.
for x, y in [(2, 5), (0, 0), (0, 3)]:
    player.set_position_by_tile(x - {dx}, y - {dy})
    before = snapshot()
    assert player.is_box_ahead() is False
    assert player.is_box_ahead('red') is False
    assert player.is_box_on_target_ahead() is False
    assert snapshot() == before and events == []
# An adjacent cell outside the map always returns False.
player.set_position_by_tile(7 if {dx} > 0 else 0, 7 if {dy} > 0 else 0)
assert player.is_box_ahead() is False
assert player.is_box_on_target_ahead() is False
''')


@pytest.mark.parametrize('color', ['purple', '', 'RED', 1, False, [], {}])
def test_invalid_color_raises_value_error_even_on_empty_cell(color):
    check(f'''
player.set_position_by_tile(0, 0)
try:
    player.is_box_ahead({color!r})
except ValueError:
    pass
else:
    raise AssertionError('Unknown color accepted')
''')


def test_sensors_follow_push_reset_switch_and_completion(tmp_path):
    path = target_layout(tmp_path, {(2, 3): 'red'}, {(3, 3): 'red'})
    check_layout(path, '''
events = []
player.on_complete = events.append
set_map(LAYOUT)
assert player.is_box_ahead('red') and not player.is_box_on_target_ahead()
player.push()
assert player.is_win and events == [True]
assert player.is_box_ahead('red') and player.is_box_on_target_ahead()
assert not player.is_box_ahead('brown')
player.reset()
assert not player.is_finished
assert player.is_box_ahead('red') and not player.is_box_on_target_ahead()
player.move_forward()  # Lose by walking into the box.
assert player.is_game_over and events == [True, False]
assert player.is_box_ahead('red') and not player.is_box_on_target_ahead()
set_map(maps.conditions.map1)
assert player.is_box_ahead() and player.is_box_ahead('brown')
assert not player.is_box_ahead('red')
assert not player.is_box_on_target_ahead()
player.push()
player.push()
assert player.is_win and events == [True, False, True]
assert player.is_box_ahead('brown') and not player.is_box_on_target_ahead()
set_map(maps.linear.map1)
assert not player.is_box_ahead() and not player.is_box_ahead('brown')
assert not player.is_box_on_target_ahead()
set_map(LAYOUT)
assert player.is_box_ahead('red') and not player.is_box_on_target_ahead()
assert events == [True, False, True]
''')


def test_box_sensor_does_not_promise_a_successful_push(tmp_path):
    path = target_layout(tmp_path, {(2, 3): 'red', (6, 5): 'blue'},
                         {(2, 3): 'red', (6, 6): 'blue'}, walls=[(3, 3), (1, 2)])
    check_layout(path, '''
set_map(LAYOUT)
assert player.is_box_ahead('red') and player.is_box_on_target_ahead()
player.push()  # The box is matching but blocked by a wall.
assert player.is_game_over
assert player.is_box_ahead('red') and player.is_box_on_target_ahead()
player.reset()
player.turn_left()  # A wall itself is not a box.
assert not player.is_box_ahead() and not player.is_box_ahead('red')
assert not player.is_box_on_target_ahead()
''')
