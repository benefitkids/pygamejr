"""Replay exact public demos and retain colored states and rendered evidence.

Run from a checkout with ``python -m tests.verify_targets --output artifacts/targets``.
``--site`` selects a pip --target installation; children bypass editable .pth files.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import sysconfig


ROOT = Path(__file__).resolve().parents[1]


def replay(payload):
    import runpy
    from types import SimpleNamespace
    import codomir
    import codomir.quest as quest
    import pygame
    import pygamejr
    import pygamejr.base as base

    entry = payload['entry']
    output = Path(payload['output'])
    output.mkdir(parents=True, exist_ok=True)
    if payload.get('site'):
        site = Path(payload['site']).resolve()
        for module in (codomir, pygamejr):
            assert Path(module.__file__).resolve().is_relative_to(site), module.__file__
        assert not any(Path(path).resolve() == ROOT / 'src' for path in sys.path)
    assert pygamejr.screen.get_size() == (512, 512)
    base.clock = SimpleNamespace(tick=lambda fps: 16)
    player = codomir.player
    player._animate_win = lambda: None
    player._animate_game_over = lambda dx, dy: None
    codomir.wait_quit = lambda: None
    events, trace, milestones = [], [], []
    identities = {}
    goals = {tuple(item['position']): item['color'] for item in entry['targets']}
    sheet_path = Path(quest.__file__).parent / 'resources/kenney_sokoban/Tilesheet/sokoban_tilesheet.png'
    sheet = pygame.image.load(str(sheet_path)).convert_alpha()
    colors = ['brown', 'red', 'blue', 'green', 'gray']

    def state():
        scene = quest.quest_scene
        boxes = [None] * len(identities)
        assert len(scene.box_sprites) == len(scene.get_sprite_list('boxes')) == len(identities)
        for point, box in scene.box_sprites.items():
            boxes[identities[box]] = [*point, box.box_color]
            assert box.rect.topleft == (point[0] * 64, point[1] * 64)
            tile = (1 if goals.get(point) == box.box_color else 14) + colors.index(box.box_color)
            expected = sheet.subsurface(((tile % 13) * 64, (tile // 13) * 64, 64, 64))
            assert pygame.image.tobytes(box.image, 'RGBA') == pygame.image.tobytes(expected, 'RGBA')
        return {'position': [player._tile_x, player._tile_y],
                'direction': ('RIGHT', 'BOTTOM', 'LEFT', 'TOP').index(player._direction.name),
                'boxes': boxes}

    def frame(name):
        pygamejr.next_frame()
        pygame.image.save(pygamejr.screen, str(output / f'{name}.png'))

    real_set_map = codomir.set_map

    def select(public):
        assert public == getattr(getattr(codomir.maps, entry['series']), f"map{entry['number']}")
        if payload.get('site'):
            assert Path(public).resolve().is_relative_to(Path(payload['site']).resolve())
        real_set_map(payload.get('variant_path') or public)
        for i, item in enumerate(entry['boxes']):
            identities[quest.quest_scene.box_sprites[tuple(item['position'])]] = i
        assert state() == payload['initial']
        frame('start')

    codomir.set_map = select
    player.on_complete = events.append

    def action(name, original):
        def run():
            assert not player.is_finished, 'Command after victory'
            line = sys._getframe(1).f_lineno
            before = state()
            original()
            assert not player.is_game_over
            current = state()
            trace.append({'kind': 'action', 'line': line, 'name': name, 'state': current})
            if name == 'push':
                changes = []
                for old, new in zip(before['boxes'], current['boxes']):
                    if old != new:
                        changes.append({'color': new[2], 'from': old[:2], 'to': new[:2],
                                        'was_matching': goals.get(tuple(old[:2])) == old[2],
                                        'is_matching': goals.get(tuple(new[:2])) == new[2]})
                index = sum(event['kind'] == 'action' for event in trace)
                milestones.append({'command': index, 'changes': changes})
                frame(f'push-{index:02}')
        return run

    def sensor(name, original):
        def read(*args):
            before = state()
            value = original(*args)
            assert state() == before
            trace.append({'kind': 'sensor', 'line': sys._getframe(1).f_lineno,
                          'name': name, 'color': args[0] if args else None,
                          'value': value, 'state': before})
            return value
        return read

    for name in ('move_forward', 'push', 'turn_left', 'turn_right'):
        setattr(player, name, action(name, getattr(player, name)))
    for name in ('is_box_ahead', 'is_box_on_target_ahead'):
        setattr(player, name, sensor(name, getattr(player, name)))
    runpy.run_path(str(ROOT / entry['demo']))
    assert trace == payload['expected'], 'Real trace differs from independent model'
    assert player.is_win and events == [True]
    assert quest.quest_scene.box_colors == goals
    frame('win')
    player.reset()
    identities.clear()
    for i, item in enumerate(entry['boxes']):
        identities[quest.quest_scene.box_sprites[tuple(item['position'])]] = i
    assert state() == payload['initial'] and not player.is_finished and events == [True]
    frame('reset')
    assert (output / 'start.png').read_bytes() == (output / 'reset.png').read_bytes()
    result = {'series': entry['series'], 'number': entry['number'], 'variant': payload['variant'],
              'actions': sum(event['kind'] == 'action' for event in trace),
              'pushes': sum(event.get('name') == 'push' for event in trace),
              'decisions': [event['value'] for event in trace if event['kind'] == 'sensor'],
              'callbacks': events, 'initial': payload['initial'], 'final': trace[-1]['state'],
              'reset': state(), 'milestones': milestones, 'trace': trace,
              'codomir': codomir.__file__, 'pygamejr': pygamejr.__file__}
    (output / 'trace.json').write_text(json.dumps(result, indent=2), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--site', type=Path)
    parser.add_argument('--base-only', action='store_true')
    args = parser.parse_args()
    from tests.targets_validator import load_manifest, layouts, simulate, validate_source, initial_state, state_data
    from tests.targets_tmx import write_variant, validate_tmx
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    results = []
    for series in ('conditions', 'sokoban'):
        for entry in load_manifest(series):
            source = (ROOT / entry['demo']).read_text(encoding='utf-8')
            tree = validate_source(source, series, entry['number'], require_demo=True)
            validate_tmx(entry, ROOT / entry['tmx'])
            for index, (name, variant) in enumerate(layouts(entry)):
                if args.base_only and index:
                    continue
                folder = output / f"{series}{entry['number']}-{name}"
                folder.mkdir(parents=True, exist_ok=True)
                payload = {'entry': variant, 'output': str(folder), 'variant': name,
                           'initial': state_data(initial_state(variant)),
                           'expected': simulate(variant, tree).trace}
                if index:
                    payload['variant_path'] = str(write_variant(entry, ROOT / entry['tmx'], folder / 'map.tmx', boxes=variant['boxes']))
                paths = [str(ROOT)]
                if args.site:
                    payload['site'] = str(args.site.resolve())
                    # -S prevents processing the editable-install .pth files in dependency site-packages.
                    paths = [str(args.site.resolve()), sysconfig.get_path('purelib')]
                payload_path = folder / 'input.json'
                payload_path.write_text(json.dumps(payload), encoding='utf-8')
                # Load this standalone file without importing the checkout's tests in wheel children.
                program = (f'import sys, runpy, json; sys.path[:0] = {paths!r}; '
                           f'm = runpy.run_path({str(Path(__file__).resolve())!r}, run_name="replay_module"); '
                           f'm["replay"](json.load(open({str(payload_path)!r}, encoding="utf-8")))')
                env = dict(os.environ, SDL_VIDEODRIVER='dummy', SDL_AUDIODRIVER='dummy', PYTHONDONTWRITEBYTECODE='1')
                command = [sys.executable, '-I'] + (['-S'] if args.site else []) + ['-c', program]
                child = subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True, timeout=120)
                (folder / 'process.log').write_text(child.stdout + child.stderr, encoding='utf-8')
                assert child.returncode == 0, f'{folder.name}: {child.stdout}{child.stderr}'
                result = json.loads((folder / 'trace.json').read_text(encoding='utf-8'))
                results.append({key: result[key] for key in ('series', 'number', 'variant', 'actions', 'pushes', 'decisions')})
                print(f"{folder.name}: {result['actions']} commands, {result['pushes']} pushes, win/reset OK", flush=True)
    (output / 'summary.json').write_text(json.dumps(results, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
