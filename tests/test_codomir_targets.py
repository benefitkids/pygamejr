"""Colored map loading, scene state and completion lifecycle."""
from copy import deepcopy
from pathlib import Path
import json
import xml.etree.ElementTree as ET

import pytest

from tests.test_codomir import _run
from tests.targets_validator import ROOT, load_manifest


AUTHORED_TARGETS = load_manifest('conditions') + load_manifest('sokoban')


@pytest.mark.parametrize(('number', 'action_count'),
                         [(1, 38), (2, 23), (3, 54), (4, 44), (5, 45),
                          (6, 59), (7, 81), (8, 50), (9, 61), (10, 65)],
                         ids=[f'sokoban_map{number}' for number in range(1, 11)])
def test_sokoban_exact_demo_logistics_and_reset(tmp_path, number, action_count):
    record = next((entry for entry in load_manifest('sokoban') if entry['number'] == number), None)
    assert record is not None, f'Sokoban map {number} requires an authored manifest entry'
    check(f'''
import runpy
import pygame
import pygamejr
import pygamejr.base as base
from types import SimpleNamespace
import codomir
import codomir.quest as quest
base.clock = SimpleNamespace(tick=lambda fps: 16)
codomir.wait_quit = lambda: None
events, commands, pushed, deliveries, removals, returns = [], [], set(), [], set(), set()
player.on_complete = events.append
goals = { {tuple(goal['position']): goal['color'] for goal in record['targets']}!r}
starting = { {tuple(box['position']): box['color'] for box in record['boxes']}!r}
temporary = { {'red'} if number == 3 else {'blue'} if number == 5 else set()!r}
sheet = pygame.image.load(
    {str(ROOT / 'src/codomir/resources/kenney_sokoban/Tilesheet/sokoban_tilesheet.png')!r}).convert_alpha()
colors = ['brown', 'red', 'blue', 'green', 'gray']
def pixels(image):
    return pygame.image.tobytes(image, 'RGBA')
def check_images(scene):
    for position, box in scene.box_sprites.items():
        matching = goals.get(position) == box.box_color
        local = (1 if matching else 14) + colors.index(box.box_color)
        expected = sheet.subsurface(((local % 13) * 64, (local // 13) * 64, 64, 64))
        assert pixels(box.image) == pixels(expected)
        assert box.rect.topleft == (position[0] * 64, position[1] * 64)
def guarded(name, original):
    def run():
        assert not player.is_finished, 'Command after Win'
        scene = quest.quest_scene
        before = dict(scene.box_colors)
        commands.append(name)
        original()
        assert not player.is_game_over
        after = dict(scene.box_colors)
        for color in colors:
            old = next((point for point, value in before.items() if value == color), None)
            new = next((point for point, value in after.items() if value == color), None)
            if old != new:
                pushed.add(color)
                if goals.get(old) == color and color in temporary:
                    removals.add(color)
                if goals.get(new) == color:
                    deliveries.append(color)
                    if color in removals:
                        returns.add(color)
        check_images(scene)
    return run
for name in ('push', 'move_forward', 'turn_left', 'turn_right'):
    setattr(player, name, guarded(name, getattr(player, name)))
for attempt in range(2):
    commands.clear()
    pushed.clear()
    deliveries.clear()
    removals.clear()
    returns.clear()
    runpy.run_path({str(ROOT / f'demo/codomir/sokoban/map{number}.py')!r})
    scene = quest.quest_scene
    assert player.is_win and not player.is_game_over
    assert events == [True] * (attempt + 1)
    assert len(commands) == {action_count}
    assert scene.box_colors == goals
    assert pushed == set(starting.values())
    assert removals == returns == temporary
    if {number} in (1, 10):
        assert len(deliveries) - 1 - deliveries[::-1].index('red') < len(deliveries) - 1 - deliveries[::-1].index('blue')
    check_images(scene)
    targets = tuple(scene.get_sprite_list('targets'))
    player.reset()
    assert scene.box_colors == starting
    assert (player._tile_x, player._tile_y) == {tuple(record['spawn'])!r}
    assert player._direction == quest.Direction.RIGHT
    assert not player.is_finished and not player.is_win and not player.is_game_over
    assert len(scene.get_sprite_list('boxes')) == len(goals)
    assert tuple(scene.get_sprite_list('targets')) == targets
    assert events == [True] * (attempt + 1)
    check_images(scene)
''')


CONDITIONS_DEMO_CASES = [
    (11, 'near', 2, [True]), (11, 'far', 2, [False]),
    (12, 'near', 3, [True]), (12, 'far', 3, [False]),
    (13, 'near', 4, [True]), (13, 'far', 4, [False]),
    (14, 'near', 6, [True]), (14, 'lower', 8, [False]),
    (15, 'left', 8, [True]), (15, 'aligned', 8, [False]),
    (16, 'upper', 6, [True]), (16, 'left', 7, [False]),
    (17, '2_2', 12, [True, True]), (17, '2_3', 12, [True, False]),
    (17, '3_2', 12, [False, True]), (17, '3_3', 12, [False, False]),
    (18, 'matching', 8, [True]), (18, 'wrong_color', 17, [False]),
    (19, 'ordered', 12, [True]), (19, 'swapped', 18, [False]),
    (20, '3_2', 16, [True, True]), (20, '3_3', 16, [True, False]),
    (20, '4_2', 18, [False, True]), (20, '4_3', 18, [False, False]),
]


@pytest.mark.parametrize(('number', 'variant', 'action_count', 'decisions'), CONDITIONS_DEMO_CASES,
                         ids=[f'conditions_map{number}_{variant}'
                              for number, variant, _, _ in CONDITIONS_DEMO_CASES])
def test_conditions_exact_demo_and_reset(tmp_path, number, variant, action_count, decisions):
    from tests.targets_tmx import write_variant
    records = load_manifest('conditions')
    record = next((entry for entry in records if entry['number'] == number), None)
    assert record is not None, f'Map {number} requires an authored manifest entry'
    boxes = record['boxes'] if variant == record['base_variant'] else next(
        item['boxes'] for item in record['variants'] if item['name'] == variant)
    path = write_variant(record, ROOT / record['tmx'], tmp_path / f'{variant}.tmx', boxes=boxes)
    check(f'''
import runpy
import pygame
import pygamejr
import pygamejr.base as base
from types import SimpleNamespace
import codomir
import codomir.quest as quest
base.clock = SimpleNamespace(tick=lambda fps: 16)
real_set_map = codomir.set_map
def select(path):
    assert path == maps.conditions.map{number}
    real_set_map({str(path)!r})
codomir.set_map = select
codomir.wait_quit = lambda: None
events, branches, commands = [], [], []
player.on_complete = events.append
def observed(sensor):
    def read(*args):
        assert not player.is_finished, 'Sensor after Win'
        value = sensor(*args)
        branches.append(value)
        return value
    return read
for name in ('is_box_ahead', 'is_box_on_target_ahead'):
    setattr(player, name, observed(getattr(player, name)))
def guarded(name, original):
    def run():
        assert not player.is_finished, 'Command after Win'
        commands.append(name)
        original()
    return run
for name in ('push', 'move_forward', 'turn_left', 'turn_right'):
    setattr(player, name, guarded(name, getattr(player, name)))
sheet = pygame.image.load(
    {str(ROOT / 'src/codomir/resources/kenney_sokoban/Tilesheet/sokoban_tilesheet.png')!r}).convert_alpha()
def pixels(image):
    return pygame.image.tobytes(image, 'RGBA')
def tile(local_id):
    return pixels(sheet.subsurface(((local_id % 13) * 64, (local_id // 13) * 64, 64, 64)))
colors = ['brown', 'red', 'blue', 'green', 'gray']
for attempt in range(2):
    commands.clear()
    runpy.run_path({str(ROOT / f'demo/codomir/conditions/map{number}.py')!r})
    assert events == [True] * (attempt + 1)
    assert player.is_win and not player.is_game_over
    assert len(commands) == {action_count}
    assert branches == {decisions!r} * (attempt + 1)
    scene = quest.quest_scene
    assert scene.box_colors == { {tuple(goal['position']): goal['color'] for goal in record['targets']}!r}
    for position, box in scene.box_sprites.items():
        assert box.rect.topleft == (position[0] * 64, position[1] * 64)
        assert pixels(box.image) == tile(1 + colors.index(box.box_color))
    player.reset()
    assert not player.is_finished and not player.is_win and not player.is_game_over
    assert player._direction == quest.Direction.RIGHT
    assert (player._tile_x, player._tile_y) == {tuple(record['spawn'])!r}
    assert scene.box_colors == { {tuple(box['position']): box['color'] for box in boxes}!r}
    assert len(scene.get_sprite_list('boxes')) == len(scene.get_sprite_list('targets')) == {len(boxes)}
    for position, box in scene.box_sprites.items():
        matching = scene.targets.get(position) == box.box_color
        assert pixels(box.image) == tile((1 if matching else 14) + colors.index(box.box_color))
''')


def test_target_manifests_and_public_exports_match_exactly():
    import ast
    for series in ('conditions', 'sokoban'):
        module = ROOT / f'src/codomir/maps/{series}.py'
        tree = ast.parse(module.read_text(encoding='utf-8')) if module.exists() else ast.Module(body=[], type_ignores=[])
        public = {int(target.id[3:]) for node in tree.body if isinstance(node, ast.Assign)
                  for target in node.targets if isinstance(target, ast.Name)
                  and target.id.startswith('map') and target.id[3:].isdigit()}
        numbers = {entry['number'] for entry in load_manifest(series)}
        if series == 'conditions':
            legacy = json.loads((ROOT / 'tests/fixtures/codomir_conditions.json').read_text(encoding='utf-8'))['maps']
            numbers |= {entry['number'] for entry in legacy}
        assert public == numbers, f'{series}: every export needs the correct manifest contract'


@pytest.mark.parametrize('entry', AUTHORED_TARGETS,
                         ids=lambda entry: f"{entry['series']}_map{entry['number']}")
def test_target_map_acceptance(entry, tmp_path):
    from tests.targets_validator import validate_entry, validate_source, run_engine
    from tests.targets_tmx import validate_tmx
    source = (ROOT / entry['demo']).read_text(encoding='utf-8')
    validate_entry(entry)  # The manifest reference must work independently of the demo.
    validate_source(source, entry['series'], entry['number'], require_demo=True)
    validate_tmx(entry, ROOT / entry['tmx'])
    run_engine(entry, source, ROOT / entry['tmx'], tmp_path)


TARGET_MAP = Path(__file__).parent / 'fixtures/codomir_targets.tmx'
TILESET = TARGET_MAP.parents[2] / 'src/codomir/resources/sokoban/tiles.tsx'


def test_switching_legacy_and_colored_series_clears_previous_targets():
    check('''
import codomir.quest as quest
import pygamejr

events = []
player.on_complete = events.append
for legacy in (maps.conditions.map1, maps.loop.map1, maps.nested_loops.map1,
               maps.linear.map1, maps.conditions.map10):
    for colored in (maps.conditions.map18, maps.sokoban.map3, maps.sokoban.map10):
        set_map(colored)
        scene = quest.quest_scene
        assert scene.objective == 'boxes_on_targets' and scene.targets
        assert not player.is_finished
        old_boxes = tuple(scene.box_sprites.values())
        expected = dict(scene.box_colors)
        player.turn_right()
        player.reset()
        assert scene.box_colors == expected
        assert player._direction == quest.Direction.RIGHT
        set_map(legacy)
        assert quest.quest_scene is not scene
        assert pygamejr.get_current_scene() is quest.quest_scene
        assert quest.quest_scene.objective != 'boxes_on_targets'
        assert not quest.quest_scene.targets
        assert not player.is_finished and not player.is_box_on_target_ahead()
        assert all(box not in quest.quest_scene.get_sprite_list('boxes') for box in old_boxes)
        pygamejr.next_frame()
assert events == []
''')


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


def target_layout(tmp_path, boxes, targets, walls=()):
    """Build a small authored layout on the same real tileset as the fixture."""
    root = ET.parse(TARGET_MAP).getroot()
    root.find('tileset').set('source', str(TILESET.resolve()))
    for name in ('walls', 'objects', 'boxes', 'targets'):
        root.find(f"layer[@name='{name}']/data").text = ','.join(['0'] * 64)
    put(root, 'objects', 25, 140)  # Spawn (1, 3), RIGHT.
    box_gids = {'brown': 115, 'red': 116, 'blue': 117, 'green': 118, 'gray': 119}
    target_gids = {'brown': 141, 'red': 142, 'blue': 143, 'green': 144, 'gray': 145}
    for (x, y), color in boxes.items():
        put(root, 'boxes', y * 8 + x, box_gids[color])
    for (x, y), color in targets.items():
        put(root, 'targets', y * 8 + x, target_gids[color])
    for x, y in walls:
        put(root, 'walls', y * 8 + x, 102)
    path = tmp_path / 'layout.tmx'
    ET.ElementTree(root).write(path)
    return path


def check_layout(path, source):
    check(f'''
from types import SimpleNamespace
import codomir.quest as quest
import pygamejr
import pygamejr.base as base
base.clock = SimpleNamespace(tick=lambda fps: 16)
LAYOUT = {str(path)!r}
''' + source)


@pytest.mark.parametrize(('color', 'muted_id', 'bright_id'), [
    ('brown', 14, 1), ('red', 15, 2), ('blue', 16, 3),
    ('green', 17, 4), ('gray', 18, 5),
])
def test_box_pixels_follow_matching_target_and_reset(tmp_path, color, muted_id, bright_id):
    other = 'red' if color == 'brown' else 'brown'
    path = target_layout(tmp_path, {(2, 3): color, (6, 5): other},
                         {(2, 3): color, (3, 3): other})
    sheet = TILESET.parent / '../kenney_sokoban/Tilesheet/sokoban_tilesheet.png'
    check_layout(path, f'''
import pygame
sheet = pygame.image.load({str(sheet.resolve())!r}).convert_alpha()
def pixels(image):
    return pygame.image.tobytes(image, 'RGBA')
def tile(local_id):
    return sheet.subsurface(((local_id % 13) * 64, (local_id // 13) * 64, 64, 64))
bright, muted = tile({bright_id}), tile({muted_id})
assert pixels(bright) != pixels(muted)
set_map(LAYOUT)
scene = quest.quest_scene
targets = tuple(scene.get_sprite_list('targets'))
box = scene.box_sprites[(2, 3)]
assert pixels(box.image) == pixels(bright), 'Matching box must be bright on load'
assert not quest.tilemap.tmxdata.layernames['walls'].data[0][0]
assert all(not gid for _, _, gid in quest.tilemap.tmxdata.layernames['walls'])
assert not player.is_finished
player.push()  # Bright box stays movable; wrong-color goal must remain dim.
assert scene.box_sprites[(3, 3)] is box
assert scene.box_colors[(3, 3)] == {color!r}
assert pixels(box.image) == pixels(muted)
assert box.rect.topleft == (192, 192) and box.rect.size == (64, 64)
assert pixels(box._original_image) == pixels(muted)
assert box.mask.count() == pygame.mask.from_surface(muted).count()
player.set_position_by_tile(4, 3)
player.turn_left()
player.turn_left()
player.push()
assert scene.box_sprites[(2, 3)] is box
assert pixels(box.image) == pixels(bright)
assert box.rect.topleft == (128, 192) and box.rect.size == (64, 64)
assert pixels(box._original_image) == pixels(bright)
assert not player.is_finished
player.reset()
assert pixels(scene.box_sprites[(2, 3)].image) == pixels(bright)
assert len(scene.get_sprite_list('boxes')) == 2
assert tuple(scene.get_sprite_list('targets')) == targets
old_scene = scene
old_boxes = tuple(scene.box_sprites.values())
set_map(LAYOUT)
scene = quest.quest_scene
assert pixels(scene.box_sprites[(2, 3)].image) == pixels(bright)
assert len(scene.get_sprite_list('boxes')) == 2
assert len(scene.get_sprite_list('targets')) == 2
assert all(not sprite.groups() for sprite in old_boxes)
set_map(maps.conditions.map1)
legacy = quest.quest_scene.box_sprites[(1, 3)]
assert pixels(legacy.image) == pixels(tile(14))
player.push()
assert pixels(legacy.image) == pixels(tile(14))
player.push()
assert player.is_win
''')


def test_uncovered_target_is_rendered_after_box_and_hero_leave(tmp_path):
    path = target_layout(tmp_path, {(2, 3): 'red', (6, 5): 'blue'},
                         {(2, 3): 'red', (6, 6): 'blue'})
    check_layout(path, '''
import pygame
set_map(LAYOUT)
scene = quest.quest_scene
targets = tuple(scene.get_sprite_list('targets'))
target = next(sprite for sprite in targets if sprite.rect.topleft == (128, 192))
def pixels(image):
    return pygame.image.tobytes(image, 'RGBA')
background = next(sprite for sprite in scene.get_sprite_list('background')
                  if sprite.rect.topleft == (128, 192))
expected = background.image.copy()
expected.blit(target.image, (0, 0))
before = pixels(pygamejr.screen.subsurface((128, 192, 64, 64)))
player.push()  # The hero now covers the target, and the box has moved off it.
assert scene.box_positions == {(3, 3), (6, 5)}
player.turn_left()
player.move_forward()
pygamejr.next_frame()
assert pixels(pygamejr.screen.subsurface((128, 192, 64, 64))) == pixels(expected)
assert before != pixels(expected)
assert tuple(scene.get_sprite_list('targets')) == targets
assert set(scene.get_sprite_list('boxes')) == set(scene.box_sprites.values())
assert len(scene.get_sprite_list('boxes')) == 2
''')


@pytest.mark.parametrize(('flag', 'horizontal', 'vertical'), [
    (0x80000000, True, False), (0x40000000, False, True),
])
def test_bright_texture_preserves_authored_box_flip(tmp_path, flag, horizontal, vertical):
    path = target_layout(tmp_path, {(2, 3): 'red', (6, 5): 'blue'},
                         {(2, 3): 'red', (6, 6): 'blue'})
    root = ET.parse(path)
    put(root.getroot(), 'boxes', 26, 116 | flag)
    root.write(path)
    sheet = TILESET.parent / '../kenney_sokoban/Tilesheet/sokoban_tilesheet.png'
    check_layout(path, f'''
import pygame
sheet = pygame.image.load({str(sheet.resolve())!r}).convert_alpha()
def pixels(image):
    return pygame.image.tobytes(image, 'RGBA')
def expected(local_id):
    tile = sheet.subsurface(((local_id % 13) * 64, (local_id // 13) * 64, 64, 64))
    return pygame.transform.flip(tile, {horizontal}, {vertical})
set_map(LAYOUT)
box = quest.quest_scene.box_sprites[(2, 3)]
assert pixels(box.image) == pixels(expected(2))
player.push()
assert pixels(box.image) == pixels(expected(15))
player.reset()
assert pixels(quest.quest_scene.box_sprites[(2, 3)].image) == pixels(expected(2))
''')


@pytest.mark.parametrize('starts_matched', [False, True])
def test_push_displays_new_box_texture_before_returning(tmp_path, starts_matched):
    goal = (2, 3) if starts_matched else (3, 3)
    path = target_layout(tmp_path, {(2, 3): 'red', (6, 5): 'blue'},
                         {goal: 'red', (6, 6): 'blue'})
    sheet = TILESET.parent / '../kenney_sokoban/Tilesheet/sokoban_tilesheet.png'
    check_layout(path, f'''
import pygame
sheet = pygame.image.load({str(sheet.resolve())!r}).convert_alpha()
set_map(LAYOUT)
player.push()
assert not player.is_finished
local_id = {15 if starts_matched else 2}
box_image = sheet.subsurface(((local_id % 13) * 64, (local_id // 13) * 64, 64, 64))
scene = quest.quest_scene
background = next(sprite for sprite in scene.get_sprite_list('background')
                  if sprite.rect.topleft == (192, 192))
expected = background.image.copy()
for target in scene.get_sprite_list('targets'):
    if target.rect.topleft == (192, 192):
        expected.blit(target.image, (0, 0))
expected.blit(box_image, (0, 0))
assert pygame.image.tobytes(pygamejr.screen.subsurface((192, 192, 64, 64)), 'RGBA') == pygame.image.tobytes(expected, 'RGBA')
''')


@pytest.mark.parametrize('color', ['brown', 'red', 'blue', 'green', 'gray'])
def test_last_push_completes_after_sprites_and_positions_agree(tmp_path, color):
    path = target_layout(tmp_path, {(2, 3): color}, {(3, 3): color})
    check_layout(path, f'''
events = []
def complete(won):
    scene = quest.quest_scene
    assert pygamejr.get_current_scene() is scene
    assert player in scene.get_sprite_list('default')
    assert player.is_finished and player.is_win and not player.is_game_over
    assert scene.box_colors == {{(3, 3): {color!r}}}
    assert scene.box_sprites[(3, 3)].rect.topleft == (192, 192)
    assert (player._tile_x, player._tile_y) == (2, 3)
    assert player.rect.topleft == (128, 192)
    events.append(won)
    player.push()
    player.move_forward()
player.on_complete = complete
set_map(LAYOUT)
assert events == [] and not player.is_finished
box = quest.quest_scene.box_sprites[(2, 3)]
player.push()
assert quest.quest_scene.box_sprites[(3, 3)] is box
assert events == [True]
player.push()
player.move_forward()
assert events == [True]
player.reset()
assert not player.is_finished and not player.is_win and not player.is_game_over
assert player._direction == quest.Direction.RIGHT
assert quest.quest_scene.box_colors == {{(2, 3): {color!r}}}
assert (player._tile_x, player._tile_y) == (1, 3)
player.push()
assert events == [True, True]
''')


def test_matching_box_can_leave_target_until_every_goal_matches(tmp_path):
    path = target_layout(tmp_path, {(2, 3): 'red', (4, 5): 'brown'},
                         {(2, 3): 'red', (5, 5): 'brown'})
    check_layout(path, '''
events = []
player.on_complete = events.append
set_map(LAYOUT)
assert not player.is_finished  # One of two targets is already filled.
scene = quest.quest_scene
red = scene.box_sprites[(2, 3)]
player.push()  # Remove red from its matching target.
assert scene.box_sprites[(3, 3)] is red
assert not player.is_finished and events == []
player.set_position_by_tile(3, 5)
player.push()  # Brown now matches, but red no longer does.
assert scene.box_colors == {(3, 3): 'red', (5, 5): 'brown'}
assert not player.is_finished and events == []
player.set_position_by_tile(4, 3)
player.turn_left()
player.turn_left()
player.push()  # Return red to finish the puzzle.
assert scene.box_colors == {(2, 3): 'red', (5, 5): 'brown'}
assert scene.box_sprites[(2, 3)] is red
assert player.is_win and events == [True]
player.reset()
assert not player.is_finished
assert scene.box_colors == {(2, 3): 'red', (4, 5): 'brown'}
assert player._direction == quest.Direction.RIGHT
assert events == [True]
''')


def test_wrong_colors_and_hero_on_target_do_not_complete(tmp_path):
    path = target_layout(tmp_path, {(2, 3): 'red', (4, 3): 'brown'},
                         {(2, 3): 'brown', (4, 3): 'red'})
    check_layout(path, '''
events = []
player.on_complete = events.append
set_map(LAYOUT)
assert not player.is_finished  # All targets occupied, both colors wrong.
player.push()  # Hero visits brown target; red moves off it.
assert (player._tile_x, player._tile_y) == (2, 3)
assert not player.is_finished
player.set_position_by_tile(0, 1)
player.turn_left()
player.move_forward()  # No absent-Win fallback at (0, 0).
assert (player._tile_x, player._tile_y) == (0, 0)
assert not player.is_finished and events == []
''')


@pytest.mark.parametrize('multiple', [False, True])
def test_solved_start_completes_once_after_scene_ready_and_again_on_reset(tmp_path, multiple):
    boxes = {(2, 3): 'red', (5, 5): 'blue'} if multiple else {(2, 3): 'red'}
    path = target_layout(tmp_path, boxes, boxes)
    check_layout(path, f'''
events = []
def complete(won):
    scene = quest.quest_scene
    assert pygamejr.get_current_scene() is scene
    assert player in scene.get_sprite_list('default')
    assert scene.box_colors == {boxes!r}
    assert player.is_finished and player.is_win and not player.is_game_over
    assert (player._tile_x, player._tile_y) == (1, 3)
    assert player._direction == quest.Direction.RIGHT
    assert player.image is player.images[0]
    for (x, y), sprite in scene.box_sprites.items():
        assert sprite.rect.topleft == (x * 64, y * 64)
    events.append(won)
    player.push()
    player.move_forward()
player.on_complete = complete
set_map(LAYOUT)
assert events == [True]
player.push()
player.move_forward()
assert events == [True]
player.turn_right()
player.reset()
assert events == [True, True]
set_map(maps.linear.map1)
assert not player.is_finished
player.on_complete = events.append
player.move_forward()
player.move_forward()
assert player.is_win and events == [True, True, True]
set_map(LAYOUT)
assert player.is_win and events == [True, True, True, True]
''')


@pytest.mark.parametrize('obstacle', ['empty', 'wall', 'box', 'boundary', 'walk_box', 'walk_wall'])
def test_target_loss_is_atomic_and_reset_starts_another_run(tmp_path, obstacle):
    boxes = {(2, 3): 'red'}
    targets = {(3, 3): 'red'}
    walls = [(3, 3)] if obstacle == 'wall' else []
    if walls:
        targets = {(4, 3): 'red'}
    if obstacle == 'box':
        boxes[(3, 3)] = 'blue'
        targets[(4, 5)] = 'blue'
    if obstacle == 'walk_wall':
        walls = [(1, 2)]
    path = target_layout(tmp_path, boxes, targets, walls)
    commands = {
        'empty': 'player.turn_left(); player.push()',
        'wall': 'player.push()', 'box': 'player.push()',
        'boundary': 'player.turn_left(); player.turn_left(); player.push()',
        'walk_box': 'player.move_forward()',
        'walk_wall': 'player.turn_left(); player.move_forward()',
    }
    # For a boundary push, place the player behind a box in column zero.
    if obstacle == 'boundary':
        path = target_layout(tmp_path, {(0, 3): 'red'}, {(3, 3): 'red'})
    check_layout(path, f'''
events = []
player.on_complete = events.append
set_map(LAYOUT)
scene = quest.quest_scene
before = dict(scene.box_colors)
sprites = dict(scene.box_sprites)
{commands[obstacle]}
assert player.is_finished and player.is_game_over and not player.is_win
assert (player._tile_x, player._tile_y) == (1, 3)
assert player.rect.topleft == (64, 192)
assert scene.box_colors == before and scene.box_sprites == sprites
for (x, y), sprite in sprites.items():
    assert sprite.rect.topleft == (x * 64, y * 64)
assert events == [False]
player.push()
player.move_forward()
assert events == [False]
player.reset()
assert not player.is_finished and not player.is_win and not player.is_game_over
assert player._direction == quest.Direction.RIGHT
assert player.image is player.images[0]
assert (player._tile_x, player._tile_y) == (1, 3)
assert scene.box_colors == before and events == [False]
set_map(maps.linear.map1)
player.move_forward()
player.move_forward()
assert player.is_win and events == [False, True]
set_map(LAYOUT)
assert not player.is_finished and scene is not quest.quest_scene
''')


@pytest.mark.parametrize('mutation', [
    'missing', 'duplicate', 'object_layer', 'size', 'offset', 'map_size',
    'tile_size', 'no_spawn', 'two_spawns', 'spawn_wall', 'box_spawn',
    'box_wall', 'target_wall', 'no_targets', 'color_counts', 'win',
    'box_in_background', 'target_in_objects', 'wrong_box', 'wrong_target',
    'objective', 'bad_character', 'unknown_color', 'missing_color',
    'missing_bright', 'invalid_bright',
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
    elif mutation in ('unknown_color', 'missing_color', 'missing_bright', 'invalid_bright'):
        ts = ET.parse(TILESET)
        props = ts.find("tile[@id='14']/properties")
        if mutation == 'missing_bright':
            props.remove(props.find("property[@name='bright_tile']"))
        elif mutation == 'invalid_bright':
            props.find("property[@name='bright_tile']").set('value', '104')
        else:
            props.find("property[@name='color']").set('value', 'purple' if mutation == 'unknown_color' else '')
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
