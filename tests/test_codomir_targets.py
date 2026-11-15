"""Colored map loading and scene state; victory is covered separately."""
from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

from tests.test_codomir import _run


TARGET_MAP = Path(__file__).parent / 'fixtures/codomir_targets.tmx'
TILESET = TARGET_MAP.parents[2] / 'src/codomir/resources/sokoban/tiles.tsx'


def check(source):
    result = _run(f'TARGET_MAP = {str(TARGET_MAP.resolve())!r}\n' + source)
    assert result.returncode == 0, result.stdout + result.stderr


def test_colored_state_survives_movement_and_reset():
    check('''
import copy
import codomir.quest as quest
import pygamejr
set_map(TARGET_MAP)
scene = quest.quest_scene
assert scene.objective == 'boxes_on_targets'
assert dict(scene.targets) == {(1, 3): 'brown', (3, 3): 'red', (5, 3): 'blue',
                               (2, 5): 'green', (3, 5): 'gray'}
assert dict(scene.box_colors) == {(2, 3): 'brown', (3, 3): 'red', (4, 3): 'blue',
                                 (5, 3): 'green', (6, 3): 'gray'}
try:
    scene.targets[(1, 3)] = 'red'
except TypeError:
    pass
else:
    raise AssertionError('Targets must be immutable')
targets = scene.targets
target_sprites = tuple(scene.get_sprite_list('targets'))
template = copy.deepcopy(quest.tilemap.tmxdata.layernames['targets'].data)
sprite = scene.box_sprites[(2, 3)]
player.set_position_by_tile(2, 2)
player.turn_right()
pygamejr.every_frame = lambda count: iter([0] * count)
player.push()
assert scene.box_sprites[(2, 4)] is sprite
assert scene.box_colors[(2, 4)] == 'brown'
assert (2, 3) not in scene.box_colors
assert not player.is_finished
player.reset()
assert scene.box_colors[(2, 3)] == 'brown'
assert (2, 4) not in scene.box_colors
assert scene.targets is targets
assert tuple(scene.get_sprite_list('targets')) == target_sprites
assert quest.tilemap.tmxdata.layernames['targets'].data == template
assert (player._tile_x, player._tile_y) == (1, 3)
player.set_position_by_tile(0, 1)
player.turn_left()
player.move_forward()
assert (player._tile_x, player._tile_y) == (0, 0)
assert not player.is_win, 'No fallback Win at (0, 0)'
set_map(maps.linear.map1)
assert not quest.quest_scene.targets
player.move_forward()
player.move_forward()
assert player.is_win
''')


def put(root, name, index, gid):
    data = root.find(f"layer[@name='{name}']/data")
    values = [int(v) for v in data.text.split(',')]
    values[index] = gid
    data.text = ','.join(map(str, values))


@pytest.mark.parametrize('mutation', [
    'missing', 'duplicate', 'object_layer', 'size', 'offset', 'map_size',
    'tile_size', 'no_spawn', 'two_spawns', 'spawn_wall', 'box_spawn',
    'box_wall', 'target_wall', 'no_targets', 'color_counts', 'win',
    'box_in_background', 'target_in_objects', 'wrong_box', 'wrong_target',
    'objective', 'bad_character', 'unknown_color', 'missing_color',
])
def test_invalid_maps_preserve_active_state(tmp_path, mutation):
    root = ET.parse(TARGET_MAP).getroot()
    root.find('tileset').set('source', str(TILESET.resolve()))
    boxes = root.find("layer[@name='boxes']")
    if mutation == 'missing': root.remove(root.find("layer[@name='targets']"))
    elif mutation == 'duplicate': root.append(deepcopy(boxes))
    elif mutation == 'object_layer': boxes.tag = 'objectgroup'
    elif mutation == 'size': boxes.set('width', '7')
    elif mutation == 'offset': root.find("layer[@name='targets']").set('offsetx', '1')
    elif mutation == 'map_size': root.set('width', '7')
    elif mutation == 'tile_size': root.set('tilewidth', '32')
    elif mutation == 'no_spawn': put(root, 'objects', 25, 0)
    elif mutation == 'two_spawns': put(root, 'objects', 24, 140)
    elif mutation == 'spawn_wall': put(root, 'walls', 25, 102)
    elif mutation == 'box_spawn': put(root, 'objects', 25, 0); put(root, 'objects', 26, 140)
    elif mutation == 'box_wall': put(root, 'walls', 26, 102)
    elif mutation == 'target_wall': put(root, 'walls', 42, 102)
    elif mutation == 'no_targets':
        root.find("layer[@name='targets']/data").text = ','.join(['0'] * 64)
    elif mutation == 'color_counts': put(root, 'boxes', 26, 116)
    elif mutation == 'win': put(root, 'objects', 24, 175)
    elif mutation == 'box_in_background': put(root, 'background', 0, 115)
    elif mutation == 'target_in_objects': put(root, 'objects', 0, 141)
    elif mutation == 'wrong_box': put(root, 'boxes', 26, 189)
    elif mutation == 'wrong_target': put(root, 'targets', 25, 189)
    elif mutation == 'objective': root.find("properties/property[@name='objective']").set('value', 'typo')
    elif mutation == 'bad_character': root.find("properties/property[@name='character_right']").set('value', 'oops')
    elif mutation in ('unknown_color', 'missing_color'):
        ts = ET.parse(TILESET)
        prop = ts.find("tile[@id='14']/properties/property[@name='color']")
        prop.set('value', 'purple' if mutation == 'unknown_color' else '')
        ts.find('image').set('source', str((TILESET.parent / '../kenney_sokoban/Tilesheet/sokoban_tilesheet.png').resolve()))
        path = tmp_path / 'invalid.tsx'
        ts.write(path)
        root.find('tileset').set('source', str(path))
    path = tmp_path / 'invalid.tmx'
    ET.ElementTree(root).write(path)
    check(f'''
import codomir.quest as quest
import pygamejr
set_map(TARGET_MAP)
player.turn_left()
events = []
player.on_complete = events.append
scene, tilemap = quest.quest_scene, quest.tilemap
sprites = tuple(scene.get_sprite_list('boxes'))
groups = player.groups()
state = (player.rect.copy(), player._direction, player.image, player.is_finished)
try:
    set_map({str(path)!r})
except ValueError:
    pass
else:
    raise AssertionError('Invalid map accepted: {mutation}')
assert quest.quest_scene is scene and quest.tilemap is tilemap
assert pygamejr.get_current_scene() is scene
assert tuple(scene.get_sprite_list('boxes')) == sprites
assert player.groups() == groups
assert (player.rect, player._direction, player.image, player.is_finished) == state
assert player.on_complete is events.append or player.on_complete == events.append
assert events == []
''')
