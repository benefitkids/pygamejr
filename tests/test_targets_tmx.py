"""Contract tests for the engine-independent colored-target TMX adapter."""
from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

from tests import targets_tmx
from tests.test_codomir_targets import TARGET_MAP, TILESET, target_layout, put


COLORS = ('brown', 'red', 'blue', 'green', 'gray')


@pytest.fixture
def layout(tmp_path):
    boxes = {(2 + i, 3): color for i, color in enumerate(COLORS)}
    targets = {(i, 5): color for i, color in enumerate(COLORS)}
    path = target_layout(tmp_path, boxes, targets, walls=[(0, 0)])
    entry = {
        'schema': ['#.......', '........', '........', '.>......',
                   '........', '........', '........', '........'],
        'spawn': [1, 3],
        'boxes': [{'position': list(p), 'color': c} for p, c in boxes.items()],
        'targets': [{'position': list(p), 'color': c} for p, c in targets.items()],
    }
    return entry, path


def save(root, path):
    ET.ElementTree(root).write(path)


def test_reads_authored_gids_and_validates_geometry(layout):
    entry, path = layout
    root, tiles, layers = targets_tmx.read_tmx(path)
    assert tiles[115]['type'] == 'Box'
    assert tiles[115]['color'] == 'brown'
    assert tiles[141]['type'] == 'Target'
    assert layers['objects'][25] == 140
    assert len(layers['boxes']) == 64
    targets_tmx.validate_tmx(entry, path)


@pytest.mark.parametrize('mutation', [
    'width', 'tilewidth', 'infinite', 'objective', 'duplicate', 'objectgroup',
    'missing', 'offset', 'layer_size', 'csv_size', 'encoding', 'unknown_gid',
    'spawn_in_boxes', 'second_spawn', 'box_in_background', 'target_in_objects',
    'wall_under_box', 'wall_under_target', 'wall_under_spawn', 'missing_wall',
    'wrong_color', 'wrong_target_color', 'wrong_spawn', 'duplicate_data',
])
def test_rejects_malformed_or_semantically_different_maps(layout, mutation):
    entry, path = layout
    root = ET.parse(path).getroot()
    layer = root.find("layer[@name='boxes']")
    if mutation in ('width', 'tilewidth', 'infinite'):
        root.set(mutation, '9')
    elif mutation == 'objective':
        root.find("properties/property[@name='objective']").set('value', 'reach_win')
    elif mutation == 'duplicate':
        root.append(deepcopy(layer))
    elif mutation == 'objectgroup':
        ET.SubElement(root, 'objectgroup', name='extra')
    elif mutation == 'missing':
        root.remove(layer)
    elif mutation == 'offset':
        layer.set('offsetx', '64')
    elif mutation == 'layer_size':
        layer.set('width', '7')
    elif mutation == 'csv_size':
        layer.find('data').text = '0,0'
    elif mutation == 'encoding':
        layer.find('data').set('encoding', 'base64')
    elif mutation == 'unknown_gid':
        put(root, 'background', 0, 999999)
    elif mutation == 'spawn_in_boxes':
        put(root, 'boxes', 26, 140)
    elif mutation == 'second_spawn':
        put(root, 'objects', 0, 140)
    elif mutation == 'box_in_background':
        put(root, 'background', 0, 115)
    elif mutation == 'target_in_objects':
        put(root, 'objects', 0, 141)
    elif mutation.startswith('wall_under_'):
        index = {'wall_under_box': 26, 'wall_under_target': 40,
                 'wall_under_spawn': 25}[mutation]
        put(root, 'walls', index, 102)
    elif mutation == 'missing_wall':
        put(root, 'walls', 0, 0)
    elif mutation == 'wrong_color':
        put(root, 'boxes', 26, 116)
    elif mutation == 'wrong_target_color':
        put(root, 'targets', 40, 142)
    elif mutation == 'wrong_spawn':
        put(root, 'objects', 25, 0)
        put(root, 'objects', 24, 140)
    elif mutation == 'duplicate_data':
        layer.append(deepcopy(layer.find('data')))
    save(root, path)
    with pytest.raises(AssertionError):
        targets_tmx.validate_tmx(entry, path)


def test_flipped_tiles_use_semantic_metadata(layout):
    entry, path = layout
    root = ET.parse(path).getroot()
    put(root, 'boxes', 26, 115 | 0x80000000)
    put(root, 'objects', 25, 140 | 0x40000000)
    save(root, path)
    targets_tmx.validate_tmx(entry, path)


def test_multiple_tilesets_and_variant_preserve_every_other_layer(layout, tmp_path):
    entry, path = layout
    root = ET.parse(path).getroot()
    # Move all semantic tiles into a second owning tileset, with a new firstgid.
    root.find('tileset').set('firstgid', '1')
    ET.SubElement(root, 'tileset', firstgid='501', source=str(TILESET.resolve()))
    for layer in root.findall('layer'):
        data = layer.find('data')
        data.text = ','.join(str(int(v) + 400 if int(v) else 0)
                             for v in data.text.split(','))
    save(root, path)
    targets_tmx.validate_tmx(entry, path)
    replacements = deepcopy(entry['boxes'])
    replacements[0]['position'] = [2, 4]
    destination = tmp_path / 'elsewhere' / 'variant.tmx'
    destination.parent.mkdir()
    result = targets_tmx.write_variant(entry, path, destination, boxes=replacements)
    assert result == destination
    changed = deepcopy(entry)
    changed['boxes'] = replacements
    targets_tmx.validate_tmx(changed, result)
    before = targets_tmx.read_tmx(path)[2]
    after_root, _, after = targets_tmx.read_tmx(result)
    assert after['boxes'][34] == 515
    assert after['boxes'][26] == 0
    assert {k: v for k, v in before.items() if k != 'boxes'} == {
        k: v for k, v in after.items() if k != 'boxes'}
    assert all(Path(t.get('source')).is_absolute() for t in after_root.findall('tileset'))


@pytest.mark.parametrize('mutation', ['wall', 'spawn', 'duplicate', 'color', 'missing', 'outside'])
def test_variant_rejects_invalid_box_placements(layout, tmp_path, mutation):
    entry, path = layout
    boxes = deepcopy(entry['boxes'])
    if mutation == 'wall':
        boxes[0]['position'] = [0, 0]
    elif mutation == 'spawn':
        boxes[0]['position'] = [1, 3]
    elif mutation == 'duplicate':
        boxes[0]['position'] = boxes[1]['position']
    elif mutation == 'color':
        boxes[0]['color'] = 'purple'
    elif mutation == 'missing':
        boxes.pop()
    elif mutation == 'outside':
        boxes[0]['position'] = [8, 0]
    with pytest.raises(AssertionError):
        targets_tmx.write_variant(entry, path, tmp_path / 'bad.tmx', boxes=boxes)


def test_variant_validates_original_template_before_replacement(layout, tmp_path):
    entry, path = layout
    root = ET.parse(path).getroot()
    put(root, 'boxes', 26, 116)
    save(root, path)
    with pytest.raises(AssertionError):
        targets_tmx.write_variant(entry, path, tmp_path / 'bad.tmx')

@pytest.mark.parametrize('bad', [None, [], {}, {'schema': []}])
def test_rejects_invalid_manifest_arguments(layout, bad):
    _, path = layout
    with pytest.raises(AssertionError):
        targets_tmx.validate_tmx(bad, path)


@pytest.mark.parametrize('mutation', ['schema_spawn', 'schema_symbol', 'spawn_float',
                                      'box_count', 'target_count', 'box_color'])
def test_rejects_invalid_entry_geometry(layout, mutation):
    entry, path = layout
    if mutation == 'schema_spawn':
        entry['schema'][3] = '........'
    elif mutation == 'schema_symbol':
        entry['schema'][0] = 'x.......'
    elif mutation == 'spawn_float':
        entry['spawn'] = [1.0, 3]
    elif mutation == 'box_count':
        entry['boxes'].pop()
    elif mutation == 'target_count':
        entry['targets'].pop()
    elif mutation == 'box_color':
        entry['boxes'][0]['color'] = ['brown']
    with pytest.raises(AssertionError):
        targets_tmx.validate_tmx(entry, path)


def test_rejects_win_even_in_background(layout, tmp_path):
    entry, path = layout
    tsx_root = ET.parse(TILESET).getroot()
    ET.SubElement(tsx_root, 'tile', id='99', type='Win')
    tsx = tmp_path / 'win.tsx'
    save(tsx_root, tsx)
    root = ET.parse(path).getroot()
    root.find('tileset').set('source', str(tsx))
    put(root, 'background', 0, 200)
    save(root, path)
    with pytest.raises(AssertionError):
        targets_tmx.validate_tmx(entry, path)


@pytest.mark.parametrize('content', ['<map>', '<tileset/>'])
def test_rejects_invalid_xml(tmp_path, content):
    path = tmp_path / 'broken.tmx'
    path.write_text(content)
    with pytest.raises(AssertionError):
        targets_tmx.read_tmx(path)


def test_module_import_does_not_initialize_engine():
    import subprocess
    import sys
    result = subprocess.run(
        [sys.executable, '-c',
         "import sys; import tests.targets_tmx; "
         "assert not {'pygame', 'pygamejr', 'codomir', 'pytmx'} & sys.modules.keys()"],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
