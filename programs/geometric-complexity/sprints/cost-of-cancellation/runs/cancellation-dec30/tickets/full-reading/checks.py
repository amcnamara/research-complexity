"""Finite checks for strict.md and matching.md. Python 3, standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


def matching_words(edges):
    """All partial matchings on a tiny labeled graph, in its given edge order."""
    for x in product(range(2), repeat=len(edges)):
        used = [v for take, e in zip(x, edges) if take for v in e]
        if len(set(used)) == len(used):
            yield x


def dot(x, w):
    return sum(a * b for a, b in zip(x, w))


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for i in range(len(row)):
            entry = row[i]
            if not entry:
                continue
            if i not in pivots:
                pivots[i] = [v / entry for v in row]
                break
            row = [v - entry * b for v, b in zip(row, pivots[i])]
    return len(pivots)


def cycle_facets():
    total = 0
    for n in range(4, 11):
        edges = [(i, (i + 1) % n) for i in range(n)]
        pts = list(matching_words(edges))
        assert rank(pts) == n
        normals = set()
        for i in range(n):
            for inds in ((i,), (i, (i + 1) % n)):
                normal = tuple(int(j in inds) * (-1 if len(inds) == 1 else 1)
                               for j in range(n))
                rhs = len(inds) - 1
                assert normal not in normals and tuple(-v for v in normal) not in normals
                normals.add(normal)
                assert max(dot(x, normal) for x in pts) == rhs
                tight = [x for x in pts if dot(x, normal) == rhs]
                assert rank([tuple(a - b for a, b in zip(x, tight[0]))
                             for x in tight]) == n - 1
        total += len(normals)
    return total


SQUARE = [(0, 1), (1, 2), (2, 3), (3, 0)]
WORDS = tuple(matching_words(SQUARE))


def square(w):
    a, b, c, d = w
    return max(max(0, a) + max(0, c), max(0, b) + max(0, d))


def square_ties():
    histogram = Counter()
    for w in product(range(-2, 3), repeat=4):
        value = square(w)
        assert max(dot(x, w) for x in WORDS) == value
        actual = {x for x in WORDS if dot(x, w) == value}
        expected = set()
        for pair in ((0, 2), (1, 3)):
            if sum(max(0, w[i]) for i in pair) == value:
                expected.update(product(*[(0,) if i not in pair or z < 0 else
                                          (1,) if z > 0 else (0, 1)
                                          for i, z in enumerate(w)]))
        assert actual == expected
        histogram[len(actual)] += 1
    return dict(sorted(histogram.items()))


def small_graphs():
    vertices = range(5)
    complete = tuple(combinations(vertices, 2))
    cycles = {frozenset(tuple(sorted(e)) for e in zip(p, p[1:] + p[:1]))
              for k in (4, 5) for p in permutations(vertices, k)}
    control, tested = 0, 0
    for mask in product(range(2), repeat=len(complete)):
        edges = [e for e, bit in zip(complete, mask) if bit]
        left = edges.copy()
        order = []
        while left:
            for e in left:
                conflict = [f for f in left if f != e and set(e).intersection(f)]
                if all(set(f).intersection(g) for f, g in combinations(conflict, 2)):
                    order.append((e, conflict))
                    left.remove(e)
                    break
            else:
                break
        long_cycle = any(c.issubset(edges) for c in cycles)
        assert bool(left) == long_cycle
        if left:
            continue
        control += 1
        words = list(matching_words(edges))
        # Check the value on all sign patterns, including zero-weight ties.
        for price in product((-1, 0, 1), repeat=len(edges)):
            w = dict(zip(edges, price))
            result = 0
            for e, conflict in order:
                charge = max(w[e], 0)
                result += charge
                for f in conflict:
                    w[f] -= charge
            assert result == max(dot(price, x) for x in words)
            tested += 1
    return 2 ** len(complete), control, tested


def trace(x, y):
    """Two square values. A mixed sorting gate changes the later tie locations."""
    tests = []

    def pos(a):
        tests.append(a)
        return max(0, a)

    # A common segment is added and subtracted. Its value also reaches
    # both copies through a signed bypass.
    add = pos(x[0] + y[1])
    first, second = [], []
    for a, b in zip(x, y):
        high = b + pos(a - b)
        low = a + b - high
        # Recover both positive parts using one additional split.
        hi, lo = pos(high), pos(low)
        first.append(pos(a + add - add))
        second.append(hi + lo - first[-1])

    def combine(z):
        b = z[1] + z[3]
        return b + pos(z[0] + z[2] - b)

    return combine(first) + add + combine(second) - add, tests


def mixed_checks():
    zero = (0,) * 4
    full, tested = 0, 0
    # Use integer multiples to avoid roundoff. The first block dominates,
    # and two different scales check the same derivative at every gate.
    prices = list(product((-1, 0, 1), repeat=4))
    for x in prices:
        base, before = trace(x, zero)
        first = {i for i, a in enumerate(before) if a}
        assert base == square(x)
        for y in prices:
            values, rows = [], []
            for scale in (16, 32):
                value, after = trace(tuple(scale * a for a in x), y)
                values.append(value - scale * base)
                rows.append([b - scale * a for a, b in zip(before, after)])
                second = {i for i, (a, r) in enumerate(zip(before, rows[-1])) if not a and r}
                assert not first.intersection(second)
                assert first.union(second) == {i for i, z in enumerate(after) if z}
                assert all(before[i] * after[i] > 0 for i in first)
            assert rows[0] == rows[1]
            assert values == [square(y)] * 2
            full += int(len(first) >= 5 and len(second) >= 5)
            tested += 1
    assert full
    # The second and third comparisons exchange strict/tied roles.
    assert trace((1, 0, 0, 0), zero)[1][2:4] == [1, 0]
    assert trace((-1, 0, 0, 0), zero)[1][2:4] == [0, -1]
    return tested, full


def surplus_example():
    """Five physical tests, all visible, with at most four strict together."""
    visible = set()
    counts = set()
    for x, y in product(range(-3, 4), repeat=2):
        r, s = max(x, 0), max(y, 0)
        a = r - s
        u = max(0, a)
        v, z = max(0, u), max(0, u - a)
        assert r + s + v + z - 2*u + a == r + s
        strict = {i for i, t in enumerate((x, y, a, u, u - a)) if t}
        assert not {3, 4}.issubset(strict)
        visible.update(strict)
        counts.add(len(strict))
    assert len(visible) == 5 and max(counts) == 4
    return len(visible), max(counts)


if __name__ == "__main__":
    print("Cycle facets of lengths 4 through 10:", cycle_facets())
    print("Square histogram by number of winners:", square_ties())
    print("Graphs, no long cycle, signed probes:", small_graphs())
    print("Mixed block pairs, pairs showing at least 5+5:", mixed_checks())
    print("Surplus example, visible and maximum strict:", surplus_example())
