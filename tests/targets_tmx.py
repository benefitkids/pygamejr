"""Read and validate target-map XML without importing pygame or PyTMX.

GIDs are authored TMX IDs. Flip bits remain in layer data and are masked only
when looking up tile metadata. All invalid input raises AssertionError, matching
the manifest validator that consumes this test utility.
"""
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET


GID_MASK = 0x0FFFFFFF
LAYER_NAMES = {'background', 'walls', 'objects', 'targets', 'boxes'}
COLORS = {'brown', 'red', 'blue', 'green', 'gray'}
SEMANTIC_TYPES = {'Spawn', 'Win', 'Box', 'Target'}


def _xml(path):
    try:
        return ET.parse(path).getroot()
    except (OSError, ValueError, TypeError, ET.ParseError) as error:
        raise AssertionError(f'Cannot read XML {path!r}: {error}') from error


def _integer(value, label):
    try:
        return int(value)
    except (TypeError, ValueError) as error:
        raise AssertionError(f'{label} must be an integer') from error


def _properties(element):
    result = {}
    for prop in element.findall('properties/property'):
        name = prop.get('name')
        assert name and name not in result, 'Duplicate or unnamed property'
        result[name] = prop.get('value', prop.text or '')
    return result


def read_tmx(path):
    """Return (map Element, authored-GID metadata, layer-name CSV values)."""
    root = _xml(path)
    assert root.tag == 'map', 'Expected TMX map'
    tiles = {}
    firstgids = set()
    for reference in root.findall('tileset'):
        firstgid = _integer(reference.get('firstgid'), 'firstgid')
        assert 0 < firstgid <= GID_MASK and firstgid not in firstgids, 'Invalid firstgid'
        firstgids.add(firstgid)
        source = reference.get('source')
        owner = _xml(Path(path).parent / source) if source else reference
        assert owner.tag == 'tileset', 'Expected TSX tileset'
        count = _integer(owner.get('tilecount'), 'tilecount')
        assert 0 < count <= 65536, 'Invalid tileset size'
        assert firstgid + count - 1 <= GID_MASK, 'Tileset GIDs exceed TMX range'
        for local in range(count):
            gid = firstgid + local
            assert gid not in tiles, 'Overlapping tileset GID ranges'
            tiles[gid] = {'type': '', 'color': None}
        ids = set()
        for tile in owner.findall('tile'):
            local = _integer(tile.get('id'), 'tile id')
            assert 0 <= local < count and local not in ids, 'Invalid or duplicate tile id'
            ids.add(local)
            props = _properties(tile)
            tiles[firstgid + local] = {
                'type': tile.get('type') or tile.get('class') or '',
                'color': props.get('color'),
            }
    assert tiles, 'Map needs a tileset'
    assert not any(root.findall(tag) for tag in ('group', 'objectgroup', 'imagelayer')), 'Only tile layers are supported'
    layers = {}
    for layer in root.findall('layer'):
        name = layer.get('name')
        assert name and name not in layers, 'Duplicate or unnamed layer'
        data = layer.findall('data')
        assert len(data) == 1, 'Layer needs exactly one data element'
        data = data[0]
        assert data.get('encoding') == 'csv' and not data.get('compression'), 'Expected uncompressed CSV'
        assert len(data) == 0, 'Chunked or nested layer data is unsupported'
        values = [_integer(v.strip(), 'GID') for v in (data.text or '').strip().split(',')]
        assert all(0 <= gid <= 0xFFFFFFFF for gid in values), 'GID outside TMX range'
        assert all(not gid or (gid & GID_MASK) in tiles for gid in values), 'Unknown tile GID'
        layers[name] = values
    return root, tiles, layers


def _position(value):
    assert isinstance(value, (list, tuple)) and len(value) == 2, 'Expected [x, y] position'
    assert all(type(n) is int and 0 <= n < 8 for n in value), 'Position outside map'
    return tuple(value)


def _colored(items):
    assert isinstance(items, list), 'Colored placements must be a list'
    result = {}
    for item in items:
        assert isinstance(item, dict), 'Expected colored placement object'
        position = _position(item.get('position'))
        color = item.get('color')
        assert isinstance(color, str) and color in COLORS, 'Unknown box/target color'
        assert position not in result, 'Duplicate colored placement'
        result[position] = color
    assert result, 'Expected at least one colored placement'
    return result


def _entry_geometry(entry, boxes=None):
    assert isinstance(entry, dict), 'Expected manifest entry'
    schema = entry.get('schema')
    assert isinstance(schema, list) and len(schema) == 8, 'Schema must have eight rows'
    assert all(isinstance(row, str) and len(row) == 8 and set(row) <= {'#', '.', '>'}
               for row in schema), 'Invalid schema row'
    spawn = _position(entry.get('spawn'))
    spawns = {(x, y) for y, row in enumerate(schema) for x, c in enumerate(row) if c == '>'}
    assert spawns == {spawn}, 'Schema spawn differs from entry'
    walls = {(x, y) for y, row in enumerate(schema) for x, c in enumerate(row) if c == '#'}
    original_boxes = _colored(entry.get('boxes'))
    placed = original_boxes if boxes is None else _colored(boxes)
    targets = _colored(entry.get('targets'))
    assert Counter(placed.values()) == Counter(original_boxes.values()) == Counter(targets.values()), 'Box/target color counts differ'
    assert not (set(placed) & (walls | {spawn})), 'Box overlaps wall or Spawn'
    assert not (set(targets) & walls), 'Target overlaps wall'
    return walls, spawn, placed, targets


def validate_tmx(entry, path):
    """Check authored TMX geometry and colored placements against an entry."""
    walls, spawn, boxes, targets = _entry_geometry(entry)
    root, tiles, layers = read_tmx(path)
    for attr, expected in (('width', 8), ('height', 8), ('tilewidth', 64), ('tileheight', 64)):
        assert _integer(root.get(attr), attr) == expected, f'Invalid map {attr}'
    assert root.get('infinite', '0') == '0', 'Infinite maps unsupported'
    assert root.get('orientation') == 'orthogonal', 'Expected orthogonal map'
    assert _properties(root).get('objective') == 'boxes_on_targets', 'Wrong map objective'
    assert set(layers) == LAYER_NAMES and len(root.findall('layer')) == 5, 'Expected exactly five named tile layers'
    for layer in root.findall('layer'):
        assert layer.get('width') == '8' and layer.get('height') == '8', 'Invalid layer size'
        for attribute in ('x', 'y', 'offsetx', 'offsety'):
            try:
                value = float(layer.get(attribute, '0'))
            except ValueError as error:
                raise AssertionError('Invalid layer offset') from error
            assert value == 0, 'Layer offset must be zero'
        assert len(layers[layer.get('name')]) == 64, 'Layer needs exactly 64 cells'
    found = {name: {} for name in LAYER_NAMES}
    for name, values in layers.items():
        for index, gid in enumerate(values):
            if not gid:
                continue
            metadata = tiles[gid & GID_MASK]
            tile_type = metadata['type']
            position = (index % 8, index // 8)
            assert tile_type != 'Win', 'Target maps cannot contain Win'
            if name in ('boxes', 'targets', 'objects'):
                expected = {'boxes': 'Box', 'targets': 'Target', 'objects': 'Spawn'}[name]
                assert tile_type == expected, f'{tile_type} in wrong layer {name}'
            else:
                assert tile_type not in SEMANTIC_TYPES, f'Semantic tile in {name}'
            found[name][position] = metadata['color']
    assert set(found['walls']) == walls, 'TMX walls differ from schema'
    assert set(found['objects']) == {spawn}, 'TMX Spawn differs from entry'
    assert found['boxes'] == boxes, 'TMX boxes differ from entry'
    assert found['targets'] == targets, 'TMX targets differ from entry'


def write_variant(entry, template, path, boxes=None):
    """Copy a validated template, replacing only boxes and TSX source paths.

    ``entry`` describes the original template; ``boxes`` optionally supplies new
    colored placements with the same color counts. The original is never edited.
    """
    validate_tmx(entry, template)
    _, _, placements, _ = _entry_geometry(entry, boxes)
    root, tiles, layers = read_tmx(template)
    # Prefer each color's original owning tileset, even with multiple TSX files.
    gids = {tiles[gid & GID_MASK]['color']: gid & GID_MASK
            for gid in layers['boxes'] if gid}
    values = [0] * 64
    for (x, y), color in placements.items():
        assert color in gids, 'Template has no Box tile for this color'
        values[y * 8 + x] = gids[color]
    root.find("layer[@name='boxes']/data").text = ','.join(map(str, values))
    for tileset in root.findall('tileset'):
        source = tileset.get('source')
        if source:
            tileset.set('source', str((Path(template).parent / source).resolve()))
    destination = Path(path)
    assert destination.resolve() != Path(template).resolve(), 'Variant must not overwrite template'
    try:
        ET.ElementTree(root).write(destination, encoding='utf-8', xml_declaration=True)
    except (OSError, TypeError, ValueError) as error:
        raise AssertionError(f'Cannot write variant: {error}') from error
    return destination
