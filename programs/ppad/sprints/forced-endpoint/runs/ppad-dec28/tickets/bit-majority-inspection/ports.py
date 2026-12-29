"""Test the weighted restart and actual port observations in greedy.md."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
from types import ModuleType


def test_rounds():
    worst = dict()
    cases = 0
    for alphabet in (2, 3):
        patterns = list(product(range(alphabet), repeat=4))
        sizes = range(1, 17) if alphabet == 2 else (3,)
        for size in sizes:
            for rows in combinations(patterns, size):
                cases += 1
                counts = [Counter(col) for col in zip(*rows)]
                pred = [max(range(alphabet), key=lambda x: h[x]) for h in counts]
                live = list(rows)
                pending = list(range(4))
                for k in range(1, 5):
                    j = max(pending, key=lambda i: sum(r[i] != pred[i] for r in live))
                    pending.remove(j)
                    for value in range(alphabet):
                        if value == pred[j]:
                            continue
                        f = sum(r[j] == value for r in live)
                        assert size >= max(2, k)*f
                        assert (1 << k)*f*f <= size*size
                        worst[k] = max(worst.get(k, 0), f/size)
                    live = [r for r in live if r[j] == pred[j]]
    assert worst[4] == 1/4
    print(cases, "rounds, worst final fraction", worst[4])
    # Stale ordering would fail. After success on coordinate zero,
    # the next two disagreement sets are empty.
    errors = [set(range(4))]*3+[set(range(4, 7))]
    live = set(range(10))
    assert list(map(len, errors)) == [4, 4, 4, 3]
    survivors = live.intersection(errors[-1]).difference(*errors[:-1])
    assert 4*len(survivors) > len(live)
    live -= errors[0]
    assert max(range(1, 4), key=lambda i: len(live & errors[i])) == 3


def load_routes():
    name = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/routes.py"
    commit = "978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d"
    src = check_output(["git", "show", commit+":"+name])
    module = ModuleType("routes")
    module.__file__ = str(Path(name).resolve())
    exec(compile(src, name, "exec"), module.__dict__)
    return module


def boards(r):
    for bit, z in product((0, 1), r.currents.sites(2)):
        grid, ends = r.tiles.fresh(), {}
        boxes, terminals = r.array(bit, z, True, 2, 2)
        pos = r.place(grid, ends, boxes, terminals, 2, 71+7*bit+z[0]+3*z[1])
        inlet = pos[-15, 0]
        r.draw(grid, [(-1, 0), (-1, 1), (inlet[0], 1), inlet], 1)
        boundary = []
        r.tiles.inspect(grid, ends, lambda *p: boundary.append(p))
        assert boundary == [(-1, 1, 0, 1)]
        assert (2, 0) not in grid
        yield bit, grid


def test_layout():
    r = load_routes()
    tile = r.tiles.tile
    tile.tile_check()
    true = list(boards(r))

    @cache
    def labels(state):
        return tile.crossing(state) if all(state) else tile.ordinary(36, state)

    def state(i, p):
        return tuple(true[i][1].get(p, tile.BLANK))

    def measured(i, p, d):
        x = [(17, 0), (36, 17), (17, 36), (0, 17)][d]
        v = labels(state(i, p))[x]
        value = 0 if v == 2 else (1 if (v == 0) == (d < 2) else -1)
        assert value == state(i, p)[d]
        return value

    def actual(i, p):
        rim = tile.rim(0, 0, 36, 36)
        s = [labels(state(i, p))[v] for v in rim]
        return sum((x == 0 and y == 1)-(x == 1 and y == 0)
                   for x, y in zip(s, s[1:]+s[:1]))

    @cache
    def choose(live):
        # A unique tie convention in the east and north orientations.
        ports = defaultdict(Counter)
        for i in live:
            for (x, y), st in true[i][1].items():
                for d in (1, 2):
                    if st[d]:
                        ports[x, y, d][-st[d]] += 1
        degree = Counter({(-1, 1): 1})
        modal = defaultdict(lambda: [0]*4)
        modal[-1, 1][0] = 1
        for (x, y, d), h in ports.items():
            h[0] = len(live)-sum(h.values())
            w = max((0, 1, -1), key=lambda b: h[b])
            if w:
                z = x+int(d == 1), y+int(d == 2)
                modal[x, y][d] = -w
                modal[z][(d+2) % 4] = w
                degree[x, y] -= w
                degree[z] += w
        assert sum(degree.values()) == 1
        p = min(p for p, v in degree.items() if v)
        assert sum(modal[p]) == degree[p]
        return p, modal[p]

    comparisons = restarts = 0
    for i, (bit, _) in enumerate(true):
        live = list(range(len(true)))
        spent = 0
        while True:
            p, pred = choose(tuple(live))
            pending = list(range(4))
            old = len(live)
            for k in range(1, 5):
                d = max(pending, key=lambda d: sum(state(z, p)[d] != pred[d] for z in live))
                pending.remove(d)
                x = measured(i, p, d)
                comparisons += 1
                live = [z for z in live if state(z, p)[d] == x]
                assert i in live
                if x != pred[d]:
                    assert (1 << k)*len(live)**2 <= old**2
                    spent += k
                    restarts += 1
                    break
            else:
                c = actual(i, p)
                assert c == sum(pred) and c and ((p[0] >= 0) ^ (c < 0)) == bit
                assert (1 << spent)*len(live)**2 <= len(true)**2
                break
    print(len(true), "stretched arrays,", comparisons, "port queries,",
          restarts, "restarts and", 144*len(true), "final perimeter queries")
    # One observed endpoint of a port does not authenticate a general box.
    blank = tile.ordinary(36, tile.BLANK)
    blank[17, 0] = 0
    assert tile.inspect(blank) == ((), ())


if __name__ == "__main__":
    test_rounds()
    test_layout()
