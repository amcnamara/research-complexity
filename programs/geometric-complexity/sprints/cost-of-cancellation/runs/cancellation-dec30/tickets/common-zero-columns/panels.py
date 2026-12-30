"""Small exact checks for overlap.md, control.md and comparison.md. Python 3."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product


def rank(rows):
    pivots = {}
    for original in rows:
        row = list(map(Fraction, original))
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = [x / row[j] for x in row]
                break
            row = [x - row[j] * y for x, y in zip(row, pivots[j])]
    return len(pivots)


def cycles(a, b):
    edges = dict(zip(a, b))
    count = 0
    while edges:
        i = next(iter(edges))
        count += 1
        while i in edges:
            i = edges.pop(i)
    return count


def crossed_ranks():
    # Generic variations in the item minus tagged anchor directions.
    m, f = 4, 3
    checks = separated = 0
    for a, b in product(permutations(range(m)), repeat=2):
        cols = list(product(range(f), range(m)))
        rows = []
        for bit, item in cols:
            def reading(free, length):
                return (31 + 3 * length - 5 * free
                        + (free == bit) * ((a[item] < length) - (b[item] < length)))
            row = [reading(z, l + 1) - reading(z, l)
                   - reading(-1, l + 1) + reading(-1, l) for z, l in cols]
            assert row == [int(bit == z) * ((l == a[item]) - (l == b[item]))
                           for z, l in cols]
            rows.append(row)
        r = rank(rows)
        assert r == (m - cycles(a, b)) * f
        checks += 1
        separated += r > m * f // 2
    print("ordered templates, separated", checks, separated)


def outer_traces():
    m = 3
    patterns = list(product((0, 1), repeat=m))
    traces = {}
    for tags in product(range(1, m + 1), repeat=m):
        L = [sum(max(0, 2 * s + 1 - 2 * j) for j in tags) for s in range(m + 1)]
        winners = set()
        for a, b in product(patterns, repeat=2):
            loss = sum(a[j] * (L[j + 1] - L[j]) for j in range(m))
            loss += (2 * m * m + 1) * sum((1 - a[j]) * a[k]
                                          for k in range(m) for j in range(k))
            gain = sum(x * (2 * sum(a) + 1 - 2 * j) for x, j in zip(b, tags))
            assert loss >= gain
            if loss == gain:
                winners.add((a, b))
        assert len(winners) == m + 1
        assert all(b == tuple(a[j - 1] for j in tags) for a, b in winners)
        traces[tags] = frozenset(winners)
    # In the quarter-copy control the selector reading disambiguates categories.
    pairs = {tuple(traces[t] for t in ts) for ts in product(traces, repeat=2)}
    assert len(pairs) == m ** (2 * m)
    print("one-chain words, two-selector traces", len(traces) * 4**m, len(pairs))


def pair_sum(values):
    return sum(i * z for i, z in enumerate(sorted(values, reverse=True)))


def cross(a, b):
    return pair_sum(a + b) - pair_sum(a) - pair_sum(b)


def tails(values, size):
    return [sum(x >= i for x in values) for i in range(1, size + 1)]


def count_hull():
    u, v, scale = 3, 2, 4
    count = mixtures = steps = 0
    for k in combinations_with_replacement(range(u + 1), scale):
        for l in combinations_with_replacement(range(v + 1), scale):
            a, b = tails(k, u), tails(l, v)
            assert sum(i * z for i, z in enumerate(a)) == sum(z * (z - 1) // 2 for z in k)
            lo = v * sum(a) - cross(a, [scale - x for x in reversed(b)])
            hi = cross(a, b)
            vals = [sum(x * y for x, y in zip(k, perm)) for perm in set(permutations(l))]
            assert min(vals) == lo and max(vals) == hi
            count += 1
            mixtures += len(vals)
            # One relaxed reverse step in arbitrary surrounding positions.
            before = a + b
            for x in range(scale + 1):
                for y in range(x + 1):
                    for z in range(y, x + 1):
                        assert pair_sum(before + [x, y]) <= pair_sum(before + [z, x + y - z])
                        steps += 1
    print("tail pairs, couplings, relaxed reverse steps", count, mixtures, steps)


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def attach(points):
    # Two selector masses and a signed residual reading. Each selector
    # controls a segment with its own output and a common sum reading.
    return {p + (p[0] * a, p[1] * b, p[0] * a + p[1] * b)
            for p in points for a, b in product((0, 1), repeat=2)}


def winners(points, price):
    score = {p: dot(p, price) for p in points}
    best = max(score.values())
    return best, {p for p, v in score.items() if v == best}


def substitution():
    base = {(1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1), (0, 0, 0)}
    neg = {(1, 2, 1), (2, 1, -1)}
    pos = {plus(x, y) for x in base for y in neg}
    left, right = attach(pos), {plus(x, y) for x in attach(base) for y in attach(neg)}
    assert left <= right and len(left) < len(right)
    # Every extra point decomposes over the same selector and residual readings.
    for z in right:
        p = z[:3]
        assert p in pos and z[-1] == z[3] + z[4]
        assert all(0 <= z[j+3] <= p[j] for j in range(2))
    ties = tests = 0
    for w in product(range(-1, 2), repeat=6):
        h, lh = winners(left, w)
        k, rh = winners(right, w)
        assert h == k and lh == rh & left
        a, aw = winners(attach(base), w)
        b, bw = winners(attach(neg), w)
        assert h == a + b and rh == {plus(x, y) for x in aw for y in bw}
        ties += len(aw) > 1 and len(bw) > 1
        tests += 1
    print("attached generators, sum generators, prices, joint ties",
          len(left), len(right), tests, ties)


if __name__ == "__main__":
    crossed_ranks()
    outer_traces()
    count_hull()
    substitution()
