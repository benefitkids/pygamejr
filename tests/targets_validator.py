"""Checkout-only acceptance tools for colored puzzles; importing never starts SDL."""
import argparse
import ast
from collections import Counter, deque
from dataclasses import dataclass
from heapq import heappop, heappush
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
COLORS = frozenset(('brown', 'red', 'blue', 'green', 'gray'))
ACTIONS = ('move_forward', 'push', 'turn_left', 'turn_right')
STEPS = ((1, 0), (0, 1), (-1, 0), (0, -1))
MANIFESTS = {'conditions': ROOT / 'tests/fixtures/conditions_targets.json',
             'sokoban': ROOT / 'tests/fixtures/sokoban.json'}


@dataclass(frozen=True)
class State:
    position: tuple
    direction: int
    boxes: tuple  # Stable input order identifies individual boxes through a run.


@dataclass
class Run:
    state: State
    trace: list
    decisions: dict
    states: list
    pushed: set


def colored_cells(items):
    cells = []
    for item in items:
        assert set(item) == {'position', 'color'}, 'Box/Target fields'
        point = item['position']
        assert len(point) == 2 and all(type(v) is int and 0 <= v < 8 for v in point), 'Invalid position'
        assert isinstance(item['color'], str) and item['color'] in COLORS, 'Unknown color'
        cells.append((*point, item['color']))
    assert len({cell[:2] for cell in cells}) == len(cells), 'Duplicate position'
    return tuple(cells)


def floor(entry):
    return frozenset((x, y) for y, row in enumerate(entry['schema'])
                     for x, char in enumerate(row) if char != '#')


def validate_geometry(entry):
    schema = entry['schema']
    assert len(schema) == 8 and all(len(row) == 8 for row in schema), 'Schema must be 8x8'
    assert set(''.join(schema)) <= set('#.>'), 'Schema describes geometry only'
    spawn = tuple(entry['spawn'])
    assert [(x, y) for y, row in enumerate(schema) for x, char in enumerate(row)
            if char == '>'] == [spawn], 'Exactly one Spawn must match schema'
    boxes, targets = colored_cells(entry['boxes']), colored_cells(entry['targets'])
    assert targets, 'At least one target required'
    assert Counter(c for x, y, c in boxes) == Counter(c for x, y, c in targets), 'Color counts mismatch'
    assert all((x, y) in floor(entry) for x, y, c in boxes + targets), 'Box/Target overlaps wall'
    assert all((x, y) != spawn for x, y, c in boxes), 'Box overlaps Spawn'


def initial_state(entry):
    validate_geometry(entry)
    return State(tuple(entry['spawn']), 0, colored_cells(entry['boxes']))


def is_win(entry, state):
    return bool(entry['targets']) and set(state.boxes) == set(colored_cells(entry['targets']))


def sensor(entry, state, name, color=None):
    assert name in ('is_box_ahead', 'is_box_on_target_ahead')
    assert color is None or isinstance(color, str) and color in COLORS, 'Unknown sensor color'
    dx, dy = STEPS[state.direction]
    point = state.position[0] + dx, state.position[1] + dy
    box = next((cell for cell in state.boxes if cell[:2] == point), None)
    if name == 'is_box_ahead':
        return box is not None and (color is None or box[2] == color)
    return box is not None and box in colored_cells(entry['targets'])


def transition(entry, state, action, frozen_boxes=()):
    assert action in ACTIONS, 'Unknown action'
    if is_win(entry, state):
        return None
    if action.startswith('turn_'):
        return State(state.position, (state.direction + (1 if action == 'turn_right' else -1)) % 4, state.boxes)
    dx, dy = STEPS[state.direction]
    ahead = state.position[0] + dx, state.position[1] + dy
    occupied = {cell[:2]: i for i, cell in enumerate(state.boxes)}
    if ahead not in floor(entry):
        return None
    if action == 'move_forward':
        return None if ahead in occupied else State(ahead, state.direction, state.boxes)
    beyond = ahead[0] + dx, ahead[1] + dy
    index = occupied.get(ahead)
    if index is None or index in frozen_boxes or beyond not in floor(entry) or beyond in occupied:
        return None
    boxes = list(state.boxes)
    boxes[index] = (*beyond, boxes[index][2])
    return State(ahead, state.direction, tuple(boxes))


def shortest_solution(entry, max_states=200000, frozen_boxes=()):
    """Exact A*: unit-cost commands with an admissible push/walking bound."""
    start = initial_state(entry)
    ground = floor(entry)
    goals = colored_cells(entry['targets'])
    # Reverse pushes ignore other boxes but require room for the pushing hero.
    # Distances therefore understate actual pushes; missing cells are dead ends.
    distances = {}
    for gx, gy, _ in goals:
        target = (gx, gy)
        found, pending = {target: 0}, deque([target])
        while pending:
            x, y = pending.popleft()
            for dx, dy in STEPS:
                previous = x - dx, y - dy
                behind = x - 2 * dx, y - 2 * dy
                if previous in ground and behind in ground and previous not in found:
                    found[previous] = found[(x, y)] + 1
                    pending.append(previous)
        distances[target] = found
    bounds = {}
    infinity = float('inf')
    def lower_bound(state):
        if is_win(entry, state):
            return 0
        signature = tuple(sorted(state.boxes))
        if signature not in bounds:
            total = 0
            for color in {box[2] for box in state.boxes}:
                boxes = [box[:2] for box in state.boxes if box[2] == color]
                targets = [(x, y) for x, y, value in goals if value == color]
                total += min(sum(distances[target].get(box, infinity)
                                 for box, target in zip(boxes, assignment))
                             for assignment in itertools.permutations(targets))
            bounds[signature] = total
        # Before any push, walking to some movable box is unavoidable. This
        # counts only walking, disjoint from the push lower bound above.
        x, y = state.position
        walking = min((max(0, abs(x - bx) + abs(y - by) - 1)
                       for index, (bx, by, _) in enumerate(state.boxes)
                       if index not in frozen_boxes), default=0)
        return bounds[signature] + walking

    estimate = lower_bound(start)
    assert estimate != infinity, 'No solution (box cannot reach a matching target)'
    sequence = itertools.count()
    queue = [(estimate, next(sequence), 0, start)]
    parents, costs = {start: None}, {start: 0}
    while queue:
        _, _, cost, state = heappop(queue)
        if cost != costs[state]:
            continue
        if is_win(entry, state):
            actions = []
            while parents[state] is not None:
                state, action = parents[state]
                actions.append(action)
            return actions[::-1]
        for action in ACTIONS:
            next_state = transition(entry, state, action, frozen_boxes)
            next_cost = cost + 1
            if next_state is not None and next_cost < costs.get(next_state, infinity):
                estimate = lower_bound(next_state)
                if estimate == infinity:
                    continue
                assert next_state in costs or len(costs) < max_states, 'Search state limit exceeded (not an impossibility proof)'
                costs[next_state] = next_cost
                parents[next_state] = state, action
                heappush(queue, (next_cost + estimate, next(sequence), next_cost, next_state))
    raise AssertionError('No solution (exhaustive search)')


def reachable(entry, state):
    free = floor(entry) - {box[:2] for box in state.boxes}
    found, queue = {state.position}, deque([state.position])
    while queue:
        x, y = queue.popleft()
        for dx, dy in STEPS:
            point = x + dx, y + dy
            if point in free and point not in found:
                found.add(point)
                queue.append(point)
    return found


def minimum_pushes(entry, max_states=200000, frozen_boxes=()):
    """Exact push BFS, collapsing free walking/turning within a reachable region."""
    start = initial_state(entry)
    def key(state):
        boxes = state.boxes if frozen_boxes else tuple(sorted(state.boxes))
        return min(reachable(entry, state)), boxes
    queue, seen = deque([(start, 0)]), {key(start)}
    while queue:
        state, cost = queue.popleft()
        if is_win(entry, state):
            return cost
        region = reachable(entry, state)
        for index, (x, y, color) in enumerate(state.boxes):
            if index in frozen_boxes:
                continue
            for direction, (dx, dy) in enumerate(STEPS):
                behind = x - dx, y - dy
                if behind not in region:
                    continue
                next_state = transition(entry, State(behind, direction, state.boxes), 'push', frozen_boxes)
                if next_state is None:
                    continue
                signature = key(next_state)
                if signature not in seen:
                    assert len(seen) < max_states, 'Search state limit exceeded (not an impossibility proof)'
                    seen.add(signature)
                    queue.append((next_state, cost + 1))
    raise AssertionError('No solution (exhaustive push search)')


def call(node):
    assert (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name) and node.func.value.id == 'player'), 'Direct player call required'
    assert not node.keywords, 'No keyword arguments in teaching code'
    return node.func.attr


def sensor_call(node):
    name = call(node)
    assert name in ('is_box_ahead', 'is_box_on_target_ahead'), 'Condition must inspect the world'
    assert len(node.args) <= (1 if name == 'is_box_ahead' else 0), 'Sensor arguments'
    color = None
    if node.args:
        arg = node.args[0]
        assert isinstance(arg, ast.Constant), 'Constant color required'
        color = arg.value
        assert color is None or isinstance(color, str) and color in COLORS, 'Unknown sensor color'
    return name, color


def iterations(node):
    assert (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id == 'range' and not node.keywords and 1 <= len(node.args) <= 3), 'Constant range required'
    assert all(isinstance(arg, ast.Constant) and type(arg.value) is int for arg in node.args), 'Constant integer range required'
    try:
        values = range(*(arg.value for arg in node.args))
        assert 0 < len(values) <= 100, 'Range must have 1..100 iterations'
    except ValueError as error:
        raise AssertionError('Invalid range') from error
    return values


def validate_source(source, series, number=None, require_demo=False):
    assert series in MANIFESTS, 'Unknown series'
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        raise AssertionError('Invalid Python') from error
    body = list(tree.body)
    if require_demo or body and isinstance(body[0], ast.ImportFrom):
        assert body and isinstance(body[0], ast.ImportFrom), 'Demo must import codomir'
        imports = body.pop(0)
        assert imports.module == 'codomir' and imports.level == 0
        assert {alias.name for alias in imports.names} == {'player', 'set_map', 'maps', 'wait_quit'}
        assert all(alias.asname is None for alias in imports.names)
        assert body and isinstance(body[0], ast.Expr), 'Missing set_map'
        setup = body.pop(0).value
        assert isinstance(setup, ast.Call) and isinstance(setup.func, ast.Name) and setup.func.id == 'set_map'
        assert len(setup.args) == 1 and not setup.keywords
        assert ast.dump(setup.args[0]) == ast.dump(ast.parse(f'maps.{series}.map{number}', mode='eval').body), 'Wrong public map'
        assert body and isinstance(body[-1], ast.Expr), 'Missing wait_quit'
        finish = body.pop().value
        assert isinstance(finish, ast.Call) and isinstance(finish.func, ast.Name) and finish.func.id == 'wait_quit'
        assert not finish.args and not finish.keywords
    lines, conditions = set(), []
    def visit(statements, loop_depth=0, in_branch=False):
        for node in statements:
            assert node.lineno not in lines, 'One instruction per line'
            lines.add(node.lineno)
            if isinstance(node, ast.Expr):
                assert call(node.value) in ACTIONS and not node.value.args, 'Only direct commands allowed'
                assert node.end_lineno == node.lineno, 'One instruction per line'
            elif isinstance(node, ast.For):
                assert not in_branch and loop_depth < (1 if series == 'conditions' else 3), 'No nested loops in simple conditions'
                assert isinstance(node.target, ast.Name) and node.target.id not in ('player', 'range', 'maps', 'set_map', 'wait_quit')
                iterations(node.iter)
                assert not node.orelse and node.body[0].lineno > node.lineno
                visit(node.body, loop_depth + 1)
            elif isinstance(node, ast.If):
                assert not in_branch and node.orelse, 'No nested if; explicit else required'
                sensor_call(node.test)
                assert node.body[0].lineno > node.lineno
                assert node.orelse[0].lineno > node.body[-1].end_lineno + 1, 'Explicit else line required'
                assert ast.dump(ast.Module(body=node.body, type_ignores=[])) != ast.dump(ast.Module(body=node.orelse, type_ignores=[])), 'Identical branches are not meaningful'
                conditions.append(node)
                visit(node.body, loop_depth, True)
                visit(node.orelse, loop_depth, True)
            else:
                raise AssertionError(f'Forbidden statement: {type(node).__name__}')
    assert body, 'Empty solution'
    visit(body)
    if series == 'conditions':
        assert conditions, 'Conditions solution requires if/else'
    return ast.Module(body=body, type_ignores=[])


def state_data(state):
    return {'position': list(state.position), 'direction': state.direction,
            'boxes': [list(cell) for cell in state.boxes]}


def simulate(entry, tree):
    state = initial_state(entry)
    trace, decisions, states, pushed = [], {}, [state], set()
    def walk(body):
        nonlocal state
        for node in body:
            assert not is_win(entry, state), 'Command after Win'
            if isinstance(node, ast.For):
                for _ in iterations(node.iter):
                    walk(node.body)
            elif isinstance(node, ast.If):
                name, color = sensor_call(node.test)
                value = sensor(entry, state, name, color)
                trace.append({'kind': 'sensor', 'line': node.lineno, 'name': name, 'color': color,
                              'value': value, 'state': state_data(state)})
                decisions.setdefault(node.lineno, []).append(value)
                before = state
                walk(node.body if value else node.orelse)
                alternative = before
                for command in (node.orelse if value else node.body):
                    alternative = transition(entry, alternative, call(command.value))
                    if alternative is None:
                        break
                assert alternative != state, 'Condition must make a meaningful choice'
            else:
                action = call(node.value)
                next_state = transition(entry, state, action)
                assert next_state is not None, f'Invalid movement: {action}'
                pushed.update(i for i, pair in enumerate(zip(state.boxes, next_state.boxes)) if pair[0] != pair[1])
                state = next_state
                states.append(state)
                trace.append({'kind': 'action', 'line': node.lineno, 'name': action, 'state': state_data(state)})
                assert len(trace) <= 2000, 'Program too long'
    walk(tree.body)
    assert is_win(entry, state), 'Solution does not fill matching targets'
    return Run(state, trace, decisions, states, pushed)


def layouts(entry):
    base_name = entry.get('base_variant', 'main')
    assert isinstance(base_name, str) and base_name, 'Invalid base variant name'
    yield base_name, entry
    names = {base_name, 'main'}
    for variant in entry.get('variants', []):
        assert set(variant) <= {'name', 'boxes', 'min_commands', 'min_pushes'}, 'Variants may change only boxes'
        assert variant['name'] not in names, 'Duplicate variant name'
        names.add(variant['name'])
        yield variant['name'], dict(entry, boxes=variant['boxes'])


def validate_entry(entry, source=None):
    series, number = entry['series'], entry['number']
    assert type(number) is int and number in (range(11, 21) if series == 'conditions' else range(1, 11)), 'Invalid series number'
    if series == 'sokoban':
        assert not entry.get('variants'), 'Sokoban has one fixed layout'
    source = '\n'.join(entry['solution']) if source is None else source
    tree = validate_source(source, series, number)
    runs = [simulate(variant, tree) for _, variant in layouts(entry)]
    if series == 'conditions':
        lines = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.If)]
        for line in lines:
            assert {value for run in runs for value in run.decisions.get(line, [])} == {False, True}, 'Both branches must execute'
        if number in (17, 20):
            assert len({tuple(sorted(initial_state(variant).boxes)) for _, variant in layouts(entry)}) == 4, 'Four independent layouts required'
            assert any({(run.decisions[a][0], run.decisions[b][0]) for run in runs} == set(itertools.product((False, True), repeat=2))
                       for a, b in itertools.combinations(lines, 2)), 'Four independent branch combinations required'
    else:
        run = runs[0]
        assert run.pushed == set(range(len(entry['boxes']))), 'Every box must participate'
        goals = set(colored_cells(entry['targets']))
        for index in entry.get('temporary_moves', []):
            assert run.states[0].boxes[index] in goals and any(state.boxes[index] not in goals for state in run.states), 'Missing temporary removal from target'
        for before, after in entry.get('delivery_order', []):
            def delivery(index):
                return max(i for i in range(1, len(run.states))
                           if run.states[i].boxes[index] in goals and run.states[i - 1].boxes[index] not in goals)
            assert delivery(before) < delivery(after), 'Wrong final delivery order'
        for index in entry.get('must_move', []):
            try:
                minimum_pushes(entry, frozen_boxes=(index,))
            except AssertionError as error:
                assert 'No solution' in str(error), str(error)
            else:
                raise AssertionError('Box movement is not necessary')
    for (_, variant), spec in zip(layouts(entry), [entry] + entry.get('variants', [])):
        if 'min_commands' in spec:
            assert len(shortest_solution(variant)) == spec['min_commands'], 'Wrong minimum ordinary commands'
        if 'min_pushes' in spec:
            assert minimum_pushes(variant) == spec['min_pushes'], 'Wrong minimum pushes'
    return runs


def load_manifest(series, path=None):
    entries = json.loads(Path(path or MANIFESTS[series]).read_text(encoding='utf-8'))['maps']
    numbers = [entry['number'] for entry in entries]
    assert len(numbers) == len(set(numbers)), 'Duplicate manifest map number'
    assert all(entry['series'] == series for entry in entries), 'Wrong manifest series'
    return entries


def engine_scenario(entry, source, map_path, trace_path):
    """Child-process runner: real Python, commands and rendering; only time is removed."""
    import pygamejr
    import codomir.quest as quest
    from codomir import player, set_map
    from types import SimpleNamespace
    import pygamejr.base as base
    base.clock = SimpleNamespace(tick=lambda fps: 16)
    player._animate_win = lambda: None
    player._animate_game_over = lambda dx, dy: None
    events, trace = [], []
    player.on_complete = events.append
    if 'tmx' in entry and 'demo' in entry:
        import codomir
        public = getattr(getattr(codomir.maps, entry['series']), f"map{entry['number']}")
        assert Path(public).resolve() == (ROOT / entry['tmx']).resolve(), 'Wrong public TMX path'
    set_map(map_path)
    scene = quest.quest_scene
    identities = {scene.box_sprites[tuple(box['position'])]: i for i, box in enumerate(entry['boxes'])}
    def current():
        boxes = [None] * len(identities)
        for (x, y), sprite in scene.box_sprites.items():
            boxes[identities[sprite]] = [x, y, sprite.box_color]
            assert sprite.rect.topleft == (x * 64, y * 64)
        return {'position': [player._tile_x, player._tile_y],
                'direction': ('RIGHT', 'BOTTOM', 'LEFT', 'TOP').index(player._direction.name), 'boxes': boxes}
    def checked_action(name, original):
        def run():
            assert not player.is_finished, 'Command after Win'
            line = sys._getframe(1).f_lineno
            original()
            assert not player.is_game_over, f'Engine rejected {name}'
            trace.append({'kind': 'action', 'line': line, 'name': name, 'state': current()})
        return run
    def checked_sensor(name, original):
        def run(*args):
            assert not player.is_finished, 'Sensor after Win'
            value = original(*args)
            trace.append({'kind': 'sensor', 'line': sys._getframe(1).f_lineno, 'name': name,
                          'color': args[0] if args else None, 'value': value, 'state': current()})
            return value
        return run
    for name in ACTIONS:
        setattr(player, name, checked_action(name, getattr(player, name)))
    for name in ('is_box_ahead', 'is_box_on_target_ahead'):
        setattr(player, name, checked_sensor(name, getattr(player, name)))
    tree = validate_source(source, entry['series'], entry['number'])
    exec(compile(tree, '<targets-demo>', 'exec'), {'player': player})
    assert player.is_win and not player.is_game_over and events == [True]
    assert {tuple(cell) for cell in current()['boxes']} == set(colored_cells(entry['targets']))
    Path(trace_path).write_text(json.dumps(trace), encoding='utf-8')
    player.reset()
    assert not player.is_finished and player._direction.name == 'RIGHT'
    assert dict(scene.box_colors) == {tuple(box['position']): box['color'] for box in entry['boxes']}
    assert events == [True]


def run_engine(entry, source, map_path, tmp_path):
    from tests.targets_tmx import write_variant
    expected = validate_entry(entry, source)
    traces = []
    for index, (name, variant) in enumerate(layouts(entry)):
        path = write_variant(entry, map_path, Path(tmp_path) / f'targets-{index}.tmx', boxes=variant['boxes'])
        trace_path = Path(tmp_path) / f'targets-trace-{index}.json'
        program = ("import os; os.environ['SDL_VIDEODRIVER']='dummy'; os.environ['SDL_AUDIODRIVER']='dummy'\n"
                   'from tests.targets_validator import engine_scenario\n'
                   f'engine_scenario({variant!r}, {source!r}, {str(path)!r}, {str(trace_path)!r})')
        result = subprocess.run([sys.executable, '-c', program], cwd=ROOT, env=os.environ.copy(),
                                capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, result.stdout + result.stderr
        trace = json.loads(trace_path.read_text(encoding='utf-8'))
        assert trace == expected[index].trace, f'Engine/model trace mismatch: {name}'
        traces.append(trace)
    return traces


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--series', choices=tuple(MANIFESTS), required=True)
    parser.add_argument('--map', type=int, required=True)
    parser.add_argument('--variant', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--manifest', type=Path)
    args = parser.parse_args()
    try:
        entries = load_manifest(args.series, args.manifest)
        entry = next((entry for entry in entries if entry['number'] == args.map), None)
        assert entry is not None, 'Map not yet authored in this manifest'
        validate_entry(entry)
        selected = entry if args.variant == 'main' else next(
            (variant for name, variant in layouts(entry) if name == args.variant), None)
        assert selected is not None, 'Unknown variant'
        from tests.targets_tmx import write_variant
        args.output.parent.mkdir(parents=True, exist_ok=True)
        write_variant(entry, ROOT / entry['tmx'], args.output, boxes=selected['boxes'])
    except (AssertionError, ValueError, KeyError, OSError) as error:
        parser.error(str(error))
    print(args.output)


if __name__ == '__main__':
    main()
