"""Pointwise checks of every site of both endpoint formulations."""
from itertools import product


def name(history):
    """Leading one, then the history in chronological order."""
    return int('1'+''.join(map(str, history)), 2)


def bits(site):
    return tuple(map(int, bin(site)[3:]))


def successor(ask, history, length, recheck=True):
    """ask(h) executes one output-bit tree on the current input."""
    if len(history) == length:
        return 1  # no predecessor at the line root
    replay = tuple(ask(history[:i]) for i in range(len(history))) if recheck else history
    return name(replay+(ask(history),))


def line(succ, pred):
    edges = {(v, w) for v, w in succ.items() if pred.get(w) == v}
    tails = {v for v, _ in edges}
    heads = {w for _, w in edges}
    labels = (tails ^ heads)-{1}
    if 1 not in tails or 1 in heads:
        labels.add(1)
    return edges, labels


def grid(m, succ, pred):
    """Null pointers encoded by zero. Bottom flags are checked separately."""
    cells = list(product(range(1, m+1), repeat=2))
    edges = set()
    for i, j in cells:
        y = succ.get((i, j), 0)
        if i < m and y and pred.get((i+1, y), 0) == j:
            edges.add(((i, j), (i+1, y)))
    bottom = {(m, j) for j in range(1, m+1) if succ.get((m, j), 0)}
    active = {v for v, _ in edges} | bottom
    heads = {w for _, w in edges}
    root = (1, 1)
    labels = {root} if root not in active else set()
    labels |= bottom | (heads - active) | (active - heads - {root})
    return edges, labels


def check(ask, length, extra=(), recheck=True):
    """extra lists validity bits of optional extra answer labels."""
    last = (1 << (length+1))-1
    size = last + 2*len(extra)
    succ, pred, down, up = {}, {}, {}, {}
    for v in range(1, last+1):
        h = bits(v)
        i = len(h)+1
        succ[v] = successor(ask, h, length, recheck)
        if v != 1:
            pred[v] = up[i, v] = v//2
        if i <= length:
            down[i, v] = succ[v]
    # Add a separate proper source and sink for each valid listed answer.
    for j, valid in enumerate(extra):
        u = last+2*j+1
        v = u+1
        succ[u], succ[v], pred[u], pred[v] = v if valid else 1, 1, v, u
        down[1, u], up[2, v] = v if valid else 0, u

    eline, aline = line(succ, pred)
    egrid, agrid = grid(size, down, up)
    h = ()
    path, layered = set(), set()
    for i in range(1, length+1):
        u = name(h)
        h += (ask(h),)
        v = name(h)
        path.add((u, v))
        layered.add(((i, u), (i+1, v)))
    true_line, true_grid = {name(h)}, {(length+1, name(h))}
    for j, valid in enumerate(extra):
        if valid:
            u = last+2*j+1
            v = u+1
            path.add((u, v))
            layered.add(((1, u), (2, v)))
            true_line.update([u, v])
            true_grid.update([(1, u), (2, v)])
    if recheck:
        assert (eline, aline) == (path, true_line)
        assert (egrid, agrid) == (layered, true_grid)
    else:
        assert aline - true_line and agrid - true_grid
    return aline, agrid


if __name__ == '__main__':
    for depth in range(1, 4):
        count = 0
        for table in product(range(2), repeat=(1 << depth)-1):
            def ask(history):
                return table[name(history)-1]
            for flags in product(range(2), repeat=2):
                check(ask, depth, flags)
                count += 1
        print('depth', depth, 'full line/grid pairs', count)
    bad_line, bad_grid = check(lambda _: 0, 2, recheck=False)
    assert bad_line == {3, 4, 6}
    assert bad_grid == {(2, 3), (3, 4), (3, 6)}
    print('without replay', sorted(bad_line), sorted(bad_grid))
