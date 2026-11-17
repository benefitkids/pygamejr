"""Bootstrap acceptance and adversarial cases for both target-map series."""
import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

from tests.test_codomir_targets import target_layout


SOURCE = ('if player.is_box_ahead():\n    player.push()\nelse:\n'
          '    player.move_forward()\nplayer.push()\n')


def entry():
    return {
        'series': 'conditions', 'number': 11,
        'schema': ['########'] * 3 + ['#>...###'] + ['########'] * 4,
        'spawn': [1, 3],
        'boxes': [{'position': [2, 3], 'color': 'brown'}],
        'targets': [{'position': [4, 3], 'color': 'brown'}],
        'variants': [{'name': 'far', 'boxes': [{'position': [3, 3], 'color': 'brown'}]}],
        'solution': SOURCE.splitlines(), 'min_commands': 2, 'min_pushes': 2,
    }


def synthetic_map(tmp_path, record):
    walls = [(x, y) for y, row in enumerate(record['schema'])
             for x, char in enumerate(row) if char == '#']
    return target_layout(tmp_path,
                         {tuple(box['position']): box['color'] for box in record['boxes']},
                         {tuple(goal['position']): goal['color'] for goal in record['targets']}, walls)


def test_conditions_model_search_and_variant_contract():
    from tests.targets_validator import validate_entry, shortest_solution, minimum_pushes
    record = entry()
    runs = validate_entry(record, SOURCE)
    assert len(runs) == 2
    assert [row['name'] for row in runs[0].trace if row['kind'] == 'action'] == ['push', 'push']
    assert [row['name'] for row in runs[1].trace if row['kind'] == 'action'] == ['move_forward', 'push']
    assert shortest_solution(record) == ['push', 'push']
    assert minimum_pushes(record) == 2
    far = dict(record, boxes=record['variants'][0]['boxes'])
    assert shortest_solution(far) == ['move_forward', 'push']
    assert minimum_pushes(far) == 1  # Pushes are not ordinary commands.


@pytest.mark.parametrize('source', [
    'player.push()\nplayer.push()',
    'if i == 0:\n    player.push()\nelse:\n    player.move_forward()',
    'if player.is_box_ahead():\n    player.push()\nelse:\n    player.push()',
    'while player.is_box_ahead():\n    player.push()',
    'x = player.is_box_ahead()',
    'def solve():\n    player.push()',
    'for i in range(2):\n    for j in range(2):\n        player.push()',
    'if player.is_box_ahead():\n    if player.is_box_ahead():\n        player.push()',
    'if player.is_box_ahead("purple"):\n    player.push()\nelse:\n    player.move_forward()',
    'player.push(); player.push()',
])
def test_conditions_reject_non_teaching_programs(source):
    from tests.targets_validator import validate_source
    with pytest.raises(AssertionError):
        validate_source(source, 'conditions')


@pytest.mark.parametrize('change', ['color', 'counts', 'wall', 'spawn', 'target', 'duplicate', 'geometry'])
def test_invalid_worlds_are_rejected(change):
    from tests.targets_validator import validate_entry
    record = entry()
    if change == 'color': record['boxes'][0]['color'] = 'purple'
    elif change == 'counts': record['targets'][0]['color'] = 'red'
    elif change == 'wall': record['boxes'][0]['position'] = [0, 0]
    elif change == 'spawn': record['boxes'][0]['position'] = [1, 3]
    elif change == 'target': record['targets'][0]['position'] = [0, 0]
    elif change == 'duplicate': record['boxes'].append(copy.deepcopy(record['boxes'][0]))
    elif change == 'geometry': record['variants'][0]['schema'] = record['schema']
    with pytest.raises(AssertionError):
        validate_entry(record, SOURCE)


def test_conditions_require_branch_coverage_and_real_choice():
    from tests.targets_validator import validate_entry
    record = entry()
    record['variants'] = []
    with pytest.raises(AssertionError, match='branch'):
        validate_entry(record, SOURCE)


def test_sokoban_accepts_sequence_without_artificial_branches_or_variants():
    from tests.targets_validator import validate_entry
    record = dict(entry(), series='sokoban', number=1, variants=[])
    runs = validate_entry(record, 'for i in range(2):\n    player.push()')
    assert len(runs) == 1


@pytest.mark.parametrize('series', ['conditions', 'sokoban'])
def test_wrong_goal_unreachable_goal_and_commands_after_win(series):
    from tests.targets_validator import validate_entry, shortest_solution
    record = dict(entry(), series=series, number=11 if series == 'conditions' else 1)
    if series == 'sokoban':
        record['variants'] = []
    source = SOURCE if series == 'conditions' else 'player.push()\nplayer.push()'
    with pytest.raises(AssertionError, match='after Win'):
        validate_entry(record, source + '\nplayer.turn_left()')
    wrong = copy.deepcopy(record)
    wrong['targets'][0]['position'] = [3, 3]
    with pytest.raises(AssertionError):
        validate_entry(wrong, source)
    blocked = copy.deepcopy(record)
    blocked['targets'][0]['position'] = [1, 3]
    with pytest.raises(AssertionError, match='No solution'):
        shortest_solution(blocked)


def test_search_limits_do_not_claim_an_impossibility_proof():
    from tests.targets_validator import shortest_solution
    with pytest.raises(AssertionError, match='limit'):
        shortest_solution(entry(), max_states=1)


def test_exact_command_search_handles_three_color_parking_map():
    from tests.targets_validator import load_manifest, shortest_solution
    record = next(item for item in load_manifest('sokoban') if item['number'] == 5)
    assert len(shortest_solution(record)) == 37


@pytest.mark.parametrize('case', ['same_color', 'reordered', 'frozen', 'dead_corner'])
def test_command_search_matches_exhaustive_bfs_on_small_worlds(case):
    from collections import deque
    from tests.targets_validator import initial_state, transition, is_win, shortest_solution, ACTIONS
    record = {
        'schema': ['########', '#....###', '#>...###', '#....###', '#....###',
                   '########', '########', '########'],
        'spawn': [1, 2],
        'boxes': [{'position': [2, 2], 'color': 'brown'}, {'position': [3, 3], 'color': 'brown'}],
        'targets': [{'position': [3, 1], 'color': 'brown'}, {'position': [4, 2], 'color': 'brown'}],
    }
    frozen = ()
    if case == 'reordered':
        record['boxes'].reverse()
        record['targets'].reverse()
    elif case == 'frozen':
        record['targets'][0]['position'] = [3, 3]
        frozen = (1,)
    elif case == 'dead_corner':
        record['boxes'][0]['position'] = [1, 1]
    start = initial_state(record)
    queue, seen, minimum = deque([(start, 0)]), {start}, None
    while queue:
        state, cost = queue.popleft()
        if is_win(record, state):
            minimum = cost
            break
        for action in ACTIONS:
            next_state = transition(record, state, action, frozen)
            if next_state is not None and next_state not in seen:
                seen.add(next_state)
                queue.append((next_state, cost + 1))
    if minimum is None:
        with pytest.raises(AssertionError, match='No solution'):
            shortest_solution(record, frozen_boxes=frozen)
    else:
        actions = shortest_solution(record, frozen_boxes=frozen)
        assert len(actions) == minimum
        state = start
        for action in actions:
            state = transition(record, state, action, frozen)
            assert state is not None
        assert is_win(record, state)


def test_variant_minima_are_checked_with_their_own_metric():
    from tests.targets_validator import validate_entry
    record = entry()
    record['variants'][0]['min_pushes'] = 2  # The far layout needs only one push.
    with pytest.raises(AssertionError, match='minimum pushes'):
        validate_entry(record)
    record['variants'][0]['min_pushes'] = 1
    record['variants'][0]['min_commands'] = 2
    validate_entry(record)


def test_engine_traces_match_model_on_synthetic_variants(tmp_path):
    from tests.targets_validator import ROOT, run_engine
    record = entry()
    path = ROOT / 'tests/fixtures/targets_validator.tmx'
    traces = run_engine(record, SOURCE, path, tmp_path)
    assert len(traces) == 2
    assert traces[0][0]['value'] is True
    assert traces[1][0]['value'] is False


@pytest.mark.parametrize('variant_name', ['main', 'near', 'far'])
def test_cli_exports_only_boxes_with_external_tileset_paths(tmp_path, variant_name):
    from tests.targets_validator import ROOT
    record = entry()
    record['base_variant'] = 'near'
    record['tmx'] = str(synthetic_map(tmp_path, record))
    manifest = tmp_path / 'manifest.json'
    manifest.write_text(json.dumps({'maps': [record]}), encoding='utf-8')
    output = tmp_path / 'teacher' / 'far.tmx'
    result = subprocess.run([sys.executable, '-m', 'tests.targets_validator',
                             '--series', 'conditions', '--map', '11', '--variant', variant_name,
                             '--output', str(output), '--manifest', str(manifest)],
                            cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    from tests.targets_tmx import validate_tmx
    expected = record['variants'][0]['boxes'] if variant_name == 'far' else record['boxes']
    validate_tmx(dict(record, boxes=expected), output)


def test_model_import_does_not_initialize_pygame():
    result = subprocess.run([sys.executable, '-c',
                             "import sys; import tests.targets_validator; assert 'pygame' not in sys.modules"],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_conditions_reject_different_branches_with_the_same_effect():
    from tests.targets_validator import validate_entry
    source = ('if player.is_box_ahead():\n    player.turn_left()\n    player.turn_right()\n'
              'else:\n    player.turn_right()\n    player.turn_left()\n' + SOURCE)
    with pytest.raises(AssertionError, match='meaningful'):
        validate_entry(entry(), source)


def logistics_entry():
    return {
        'series': 'sokoban', 'number': 3,
        'schema': ['########', '#......#', '#......#', '#>.....#',
                   '#......#', '#......#', '#......#', '########'],
        'spawn': [1, 3],
        'boxes': [{'position': [2, 3], 'color': 'red'}, {'position': [4, 5], 'color': 'brown'}],
        'targets': [{'position': [2, 3], 'color': 'red'}, {'position': [5, 5], 'color': 'brown'}],
        'temporary_moves': [0], 'delivery_order': [[1, 0]],
        'solution': ['player.push()', 'player.turn_right()',
                     'for i in range(2):', '    player.move_forward()', 'player.turn_left()',
                     'player.move_forward()', 'player.push()', 'player.turn_left()',
                     'for i in range(2):', '    player.move_forward()', 'player.turn_left()', 'player.push()'],
    }


def test_sokoban_checks_temporary_moves_delivery_order_and_participation():
    from tests.targets_validator import validate_entry
    record = logistics_entry()
    assert validate_entry(record)[0].pushed == {0, 1}
    record['delivery_order'] = [[0, 1]]
    with pytest.raises(AssertionError, match='delivery order'):
        validate_entry(record)
    record = logistics_entry()
    record['temporary_moves'] = [1]
    with pytest.raises(AssertionError, match='temporary'):
        validate_entry(record)
    record = logistics_entry()
    source = ('player.turn_right()\nfor i in range(2):\n    player.move_forward()\n'
              'player.turn_left()\nfor i in range(2):\n    player.move_forward()\nplayer.push()')
    with pytest.raises(AssertionError, match='Every box'):
        validate_entry(record, source)


def test_required_movement_uses_exhaustive_search_not_just_a_reference_trace():
    from tests.targets_validator import validate_entry
    record = dict(entry(), series='sokoban', number=1, variants=[], must_move=[0])
    validate_entry(record, 'player.push()\nplayer.push()')
    record = logistics_entry()
    record['must_move'] = [0]
    with pytest.raises(AssertionError, match='not necessary'):
        validate_entry(record)


def test_sokoban_replays_colored_temporary_move_on_real_engine(tmp_path):
    from tests.targets_validator import run_engine
    record = logistics_entry()
    run_engine(record, '\n'.join(record['solution']), synthetic_map(tmp_path, record), tmp_path)


def test_conditions_17_requires_four_independent_combinations(tmp_path):
    from tests.targets_validator import validate_entry, run_engine
    def boxes(first, second):
        return [{'position': [first, 3], 'color': 'brown'},
                {'position': [second, 5], 'color': 'red'}]
    record = {
        'series': 'conditions', 'number': 17,
        'schema': ['########'] * 3 + ['#>...###', '#.######', '#....###'] + ['########'] * 2,
        'spawn': [1, 3], 'boxes': boxes(2, 2),
        'targets': [{'position': [4, 3], 'color': 'brown'}, {'position': [4, 5], 'color': 'red'}],
        'variants': [{'name': f'{first}-{second}', 'boxes': boxes(first, second)}
                     for first, second in [(2, 3), (3, 2), (3, 3)]],
    }
    source = (SOURCE + 'for i in range(2):\n    player.turn_right()\n'
              'for i in range(2):\n    player.move_forward()\nplayer.turn_left()\n'
              'for i in range(2):\n    player.move_forward()\nplayer.turn_left()\n' + SOURCE)
    assert len(validate_entry(record, source)) == 4
    assert len(run_engine(record, source, synthetic_map(tmp_path, record), tmp_path)) == 4
    record['variants'] = record['variants'][-1:]  # Correlated choices are insufficient.
    with pytest.raises(AssertionError, match='Four independent'):
        validate_entry(record, source)


def test_authored_acceptance_checks_reference_even_when_demo_is_valid(tmp_path):
    from tests.test_codomir_targets import test_target_map_acceptance as accept
    record = entry()
    record['solution'] = SOURCE.splitlines()[:-1]  # Stops before reaching the target.
    demo = tmp_path / 'demo.py'
    demo.write_text('from codomir import player, set_map, maps, wait_quit\n'
                    'set_map(maps.conditions.map11)\n' + SOURCE + 'wait_quit()\n', encoding='utf-8')
    record['demo'] = str(demo)
    record['tmx'] = str(synthetic_map(tmp_path, record))
    with pytest.raises(AssertionError, match='does not fill'):
        accept(record, tmp_path)
