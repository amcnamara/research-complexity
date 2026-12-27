"""Finite attacks on Closure.lean and the synchronized sweep construction."""
from itertools import product


def words(n):
    return tuple(''.join(x) for x in product('01', repeat=n))


def even(n):
    return tuple(x for x in words(n) if x.count('1') % 2 == 0)


def abstract_grid():
    # e(x) is the first two bits. The assembled input uses the last
    # visited cell per row (first sweep goes left). Initial tape uses row 0.
    y = even(3)
    valid = {(x, x[:2]) for x in y}
    totals = [0] * 4
    attacks = [0] * 4
    for ref, *d in product(y, repeat=7):
        h = all(d[2*i] == d[2*i+1] or d[2*i][i] == d[2*i+1][i] == ref[i]
                for i in range(3))
        v = all(d[k] == d[k+2] or d[k][k % 2] == d[k+2][k % 2] == ref[k % 2]
                for k in range(4))
        observed = ''.join(d[2*i + i % 2][i] for i in range(3))
        stored = d[0][0] + d[1][1]
        for mode in range(4):
            if (mode & 1 and not h) or (mode & 2 and not v):
                continue
            totals[mode] += 1
            attacks[mode] += (observed, stored) not in valid
            if mode == 3:
                assert all((x[k//2], x[k % 2]) == (observed[k//2], stored[k % 2])
                           for k, x in enumerate(d))
    assert attacks[1] and attacks[2] and not attacks[3]
    print('grid, neither / horizontal / vertical / both', totals, attacks)


def path(x, e):
    """Each step records the pre- and post-port and the work read/write.
    All choices below specify one path. The local machine may guess moves
    and advances with a constant number of states.
    """
    width = len(e)
    size = max(1, width.bit_length() - 1)
    cell, cursor, phase = 0, 0, 'start'
    tape = ['0'] * (width + 2)
    trace = []

    def port():
        return (phase, cell, cursor, (x + '#')[cursor])

    def step(move=0, advance=False, write=None, new=None):
        nonlocal cell, cursor, phase
        old_port, read = port(), tape[cell]
        tape[cell] = read if write is None else write
        after = tape[cell]
        cell += move
        cursor += int(advance)
        phase = phase if new is None else new
        trace.append((old_port, port(), read, after))

    step(1, new='init')
    for j, b in enumerate(e):
        step(1, write=b, new='sweep' if j + 1 == width else 'init')
    for i, begin in enumerate(range(0, len(x), size)):
        chunk = x[begin:begin+size]
        wait = int(chunk, 2) if width > 1 else 0
        assert 0 <= wait < width
        direction = 1 if i % 2 else -1
        assert cell == (0 if direction == 1 else width + 1)
        for _ in range(wait):
            step()
        step(direction)
        for j in range(width):
            step(direction, advance=(j >= width - len(chunk)))
        for _ in range(width - wait):
            step()
        assert len(trace) == width + 1 + (i+1)*(2*width+1)
        assert cursor == begin + len(chunk)
    assert port()[-1] == '#' and ''.join(tape[1:-1]) == e
    step(new='accept')
    return tuple(trace)


def splices(paths, ref):
    """Enumerate distinct prefixes, merging equal future boundary data.
    Histories with equal trace and most recent donors on all links have
    identical continuations. Counts include every donor labeling.
    """
    length, = {len(p) for p in paths.values()}
    width = max(step[0][1] for step in next(iter(paths.values()))) - 1
    states = {(None, (None,)*width, ()): 1}
    for t in range(length):
        after = {}
        for (prev, marks, trace), count in states.items():
            for d, steps in paths.items():
                step = steps[t]
                start, end, read, write = step
                if prev is not None and prev != d:
                    if trace[-1][1] != start:
                        continue
                    if ref is not None and paths[ref][t][0] != start:
                        continue
                j = start[1] - 1
                updated = marks
                if 0 <= j < width:
                    last = marks[j]
                    if last is not None and last != d:
                        if paths[last][j+1][3] != read:
                            continue
                        if ref is not None and paths[ref][j+1][3] != read:
                            continue
                    updated = marks[:j] + (d,) + marks[j+1:]
                key = d, updated, trace + (step,)
                after[key] = after.get(key, 0) + count
        states = after
    images = {trace for _, _, trace in states}
    return images, sum(states.values())


def physical(y, width, test_pairs=False):
    assert len({x[:width] for x in y}) == len(y)
    paths = {x: path(x, x[:width]) for x in y}
    observed = set(paths.values())
    count = 0
    for ref in y:
        images, ways = splices(paths, ref)
        assert images == observed
        count += ways
    print('steps / words / width / anchored labelings', len(paths[y[0]]), len(y), width, count)
    if test_pairs:
        images, _ = splices(paths, None)
        target = path('0001', '000')
        assert target in images - observed
        print('pairwise-only images', len(images), 'including 0001 with stored 000')


if __name__ == '__main__':
    abstract_grid()
    physical(even(3), 2)
    physical(even(4), 3, True)
    physical(('00001', '01110', '10010', '11111'), 4)
    physical(('0001101', '0110010', '1001001', '1111111'), 6)
