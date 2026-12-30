"""All partial pins on one fixed K4 family in the triangular dictionary."""

from collections import Counter
from itertools import combinations, product

from fibers import choices, incidences, point


EDGES = incidences(4)
BITS = list(product((0, 1), repeat=4))
FLAGS = list(product((0, 1), repeat=6))
EMPTY = (0, 0, 0, 0)


def endpoints(x, edge, y):
    u, v, _, _ = edge
    return x[u], x[v], y, 1-y


def pins(x, states):
    return tuple(1-x[v] if t == 2 else x[u]
                 for t, (u, v, p, q) in zip(states, EDGES))


def bit(indices):
    return tuple(int(i in indices) for i in range(4))


def coordinate(x, y):
    result = set(point(4, x, choices(4, EDGES, 0, y), 3))
    for u, v in combinations(range(4), 2):
        if x[u] and x[v]:
            result.add(("pair", u, v))
    return result


def witnesses():
    table = {(x, y): coordinate(x, y) for x in BITS for y in FLAGS}
    # Bit masks for the literal section constraints and for the alternate
    # exposure with every pinned second product replaced by a bit pair.
    direct = [[0]*3 for _ in EDGES]
    via_pair = [[0]*3 for _ in EDGES]
    aggregate = [[0]*3 for _ in EDGES]
    for n, ((x, y), row) in enumerate(table.items()):
        for i, edge in enumerate(EDGES):
            u, v, p, q = edge
            a, b, f, g = endpoints(x, edge, y[i])
            z = int(("product", p, u) in row)
            w = int(("product", q, v) in row)
            c = int(("pair", min(u, v), max(u, v)) in row)
            assert (z, w, c) == (a*f, b*g, a*b)
            penalties = (a-z+b-w, a+f-2*z+c, b+g-2*w+c)
            base = 2*(a-z+b-w)
            shared = (base, base+f-a, base+g-b)
            for t, penalty in enumerate(penalties):
                assert min(penalty, shared[t]) >= 0
                if a <= f and b <= g and (t != 1 or f == a) and (t != 2 or g == b):
                    direct[i][t] |= 1 << n
                if not penalty:
                    via_pair[i][t] |= 1 << n
                if not shared[t]:
                    aggregate[i][t] |= 1 << n
    assert direct == via_pair == aggregate
    pos = {p: n for n, p in enumerate(table)}
    tested = Counter()
    for state in product((0, 1, 2), repeat=6):
        allowed = (1 << len(table))-1
        for i, t in enumerate(state):
            allowed &= direct[i][t]
        expected = sum(2**sum(1 for (u, v, _, _), t in zip(EDGES, state)
                               if t == 0 and x[u]+x[v] == 0)
                       for x in BITS if sum(x) <= 1)
        assert allowed.bit_count() == expected

        def verify(good, adverse, lost):
            assert all((allowed >> pos[p]) & 1 for p in good)
            assert not all((allowed >> pos[p]) & 1 for p in adverse)
            delta = Counter()
            for p in good:
                delta.update(table[p])
            for p in adverse:
                delta.subtract(table[p])
            assert {k for k in delta if delta[k]} == lost

        for i, ((u, v, p, q), t) in enumerate(zip(EDGES, state)):
            for c, (a, j) in enumerate(((u, p), (v, q)), start=1):
                if not t or c == t:
                    # Change only the chosen endpoint flag on this edge.
                    def row(x, flag):
                        y = list(pins(x, state))
                        y[i] = flag if c == 1 else 1-flag
                        return x, tuple(y)

                    one = bit({a})
                    verify([row(EMPTY, 0), row(one, 1)],
                           [row(EMPTY, 1), row(one, 0)], {("product", j, a)})
                    tested["first" if t else "free"] += 1
                else:
                    def section(x):
                        return x, pins(x, state)

                    verify([section(bit({u})), section(bit({v}))],
                           [section(EMPTY), section(bit({u, v}))],
                           {("product", j, a), ("pair", min(u, v), max(u, v))})
                    tested["second"] += 1
    print("routed configurations", len(table), "pin patterns", 3**len(EDGES),
          "minimal deletions", dict(tested))


def coefficients():
    tested = valid = 0
    for a, b, z, t in product(range(-3, 4), repeat=4):
        for pinned in (False, True):
            actual = True
            for x, y, f in product((0, 1), repeat=3):
                score = a*x*(1-f)+b*y*f+z*x*y+t*(f-x)
                allowed = x <= f and y <= 1-f and (not pinned or x == f)
                actual &= (score == 0 if allowed else score > 0)
            if pinned:
                expect = max(0, -b) < t < min(a, a+z) and b+z > 0
            else:
                expect = t == 0 and min(a, b, a+z, b+z) > 0
            assert actual == expect
            valid += actual
            tested += 1
    print("coefficient patterns", tested, "admissible", valid)


def aggregate_collision():
    # Two independent bits, each using its third port or the idle label 3.
    # Reverse which of the two is correlated with its own flag.
    def means(correlated):
        result = Counter()
        for x, y in product((0, 1), repeat=2):
            c = {r: 3 for r in range(4, 22)}
            flags = (x, 1-y) if correlated == 0 else (1-x, y)
            for i in range(2):
                if flags[i]:
                    c[6+3*i] = i
            result.update(point(4, (x, y, 0, 0), c, 3))
        return result

    a, b = means(0), means(1)
    diff = {k for k in a.keys() | b.keys() if a[k] != b[k]}
    assert diff == {("product", 6, 0), ("product", 9, 1)}
    assert sum(a[k] for k in diff) == sum(b[k] for k in diff) == 2
    print("aggregate collision", sorted(diff))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    witnesses()
    coefficients()
    aggregate_collision()
