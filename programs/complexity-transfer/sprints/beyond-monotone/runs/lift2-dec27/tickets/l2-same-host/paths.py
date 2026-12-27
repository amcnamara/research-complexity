"""Price binary gates and compare all outputs with direct incidence tests."""
from functools import cache
from itertools import permutations, product


def strings(k):
    return product((0, 1), repeat=k)


@cache
def plane(i, width):
    """The i-th bit of each input index, packed in one integer."""
    period = 1 << i
    out = ((1 << period) - 1) << period
    span = 2 * period
    while span < width:
        out |= out << span
        span *= 2
    assert span == width
    return out


class Gates:
    def __init__(self):
        self.count = 0

    def combine(self, words, op):
        it = iter(words)
        out = next(it)
        for x in it:
            out = op(out, x)
            self.count += 1
        return out

    def either(self, words):
        return self.combine(words, int.__or__)

    def both(self, words):
        return self.combine(words, int.__and__)


def slots(i, n):
    return (0, 1) if 0 < i < n else (None,)


def bank(n, perm):
    # Local key is (path position, entrance address, rung bit, exit address).
    # Index all edges by first path, second path, then rungs in first path order.
    m = 3 * n - 2
    wires = []
    for side in range(2):
        shift = side * (n - 1)
        for i in range(n):
            rung = 2 * (n - 1) + (i if side == 0 else perm[i])
            edges = [shift + i - 1 if i > 0 else None,
                     rung, shift + i if i < n - 1 else None]
            for local in product(slots(i, n), (0, 1), slots(i + 1, n)):
                wires.append((side, (i, *local),
                              [(e, j) for e, j in zip(edges, local) if e is not None]))
    assert len(wires) == 16 * n - 16
    raw = [{}, {}]
    if n == 2:
        width = 1 << len(wires)
        for j, (side, key, _) in enumerate(wires):
            raw[side][key] = plane(j, width)
    else:
        # Directly build all Alice rows followed by all Bob tables.
        # Odd charge at the first vertex. The column set is charge independent.
        rows, cols = 1 << m, 1 << (2 * m)
        width = rows + cols
        for side, key, edges in wires:
            r = (1 << rows) - 1
            c = ((1 << cols) - 1) if (side, key[0]) != (0, 0) else 0
            for e, j in edges:
                r &= plane(e, rows) if j else ~plane(e, rows)
                c ^= plane(2 * e + j, cols)
            raw[side][key] = r | (c << rows)
    g = Gates()
    ports = [{}, {}]
    for side in (0, 1):
        for key, word in raw[side].items():
            if n == 2:
                # A missing point in the affine plane is spanned by the other three.
                others = [value for a, value in raw[side].items()
                          if a[0] == key[0] and a != key]
                word = g.either([word, g.both(others)])
            ports[side][key] = word
    target = 0
    for x in strings(m):
        selected = (1 << width) - 1
        for side, key, edges in wires:
            if all(x[e] == j for e, j in edges):
                selected &= ports[side][key]
        target |= selected
    if n > 2:
        assert target == (1 << rows) - 1
    return ports, g.count, target, width


def interval(n, a, b, p, g):
    table = {(l, (), l): None for l in slots(a, n)}
    for i in range(a, b):
        new = {}
        for l, x, _ in table:
            for bit, r in product((0, 1), slots(i + 1, n)):
                key = l, x + (bit,), r
                if key in new:
                    continue
                if i == a:
                    new[key] = p[i, l, bit, r]
                else:
                    new[key] = g.either(g.both([table[l, x, h], p[i, h, bit, r]])
                                        for h in (0, 1))
        table = new
    return table


def merge(n, ends, tables, g):
    previous = tables[0]
    for j, table in enumerate(tables[1:], 1):
        a, b = ends[j:j + 2]
        previous = {(None, x, r): g.either(
            g.both([previous[None, x[:a], h], table[h, x[a:], r]]) for h in (0, 1))
            for x in strings(b) for r in slots(b, n)}
    return previous


def ladder(n, ends, tables, right, g):
    previous = None
    for a, b, L, R in zip(ends, ends[1:], tables, right):
        out = {}
        for u, v in product(slots(b, n), repeat=2):
            entries = []
            for l, h in product(slots(a, n), repeat=2):
                local = g.either(g.both([L[l, x, u], R[h, x, v]]) for x in strings(b - a))
                entries.append(local if a == 0 else g.both([previous[l, h], local]))
            out[u, v] = g.either(entries)
        previous = out
    return previous[None, None]


def replay(n):
    tests = cells = 0
    for perm in permutations(range(n)):
        ports, overhead, target, width = bank(n, perm)
        for cut in strings(n - 1):
            g = Gates()
            ends = [0] + [j + 1 for j, x in enumerate(cut) if x] + [n]
            L = [interval(n, a, b, ports[0], g) for a, b in zip(ends, ends[1:])]
            signals = sum(map(len, L))
            lower = sum(1 << (b - a) for a, b in zip(ends, ends[1:]))
            assert lower <= signals <= 4 * lower
            sending = g.count
            left = merge(n, ends, L, g)
            right = interval(n, 0, n, ports[1], g)
            answer = g.either(g.both([left[None, x, None],
                                      right[None, tuple(x[i] for i in perm), None]])
                              for x in strings(n))
            assert answer == target
            cells += width
            tests += 1
            if perm == tuple(range(n)):
                pair = Gates()
                R = [interval(n, a, b, ports[1], pair) for a, b in zip(ends, ends[1:])]
                assert ladder(n, ends, L, R, pair) == target
                cells += width
                tests += 1
                print("intervals", ends, "signals", signals, "full gates",
                      g.count + overhead, "aligned gates", sending + pair.count + overhead)
    print("order", 2 * n, "tests", tests, "output bits", cells)


if __name__ == "__main__":
    for k in (2, 3, 4):
        replay(k)
