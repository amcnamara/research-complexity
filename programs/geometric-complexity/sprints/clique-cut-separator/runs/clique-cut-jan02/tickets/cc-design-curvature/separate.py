"""Small exact checks for separate cut summaries and reversible digit trades."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def g(j):
    return (j - 1) * (j - 2) // 2


def literals(v):
    return [(0, 1), (1, 1)] + [(i, a) for i, a in enumerate(v, 2) if a]


def true(literal, x):
    if literal is None:
        return 1  # marker
    if literal == ():
        return 0  # filler
    i, sign = literal
    return x[i] if sign > 0 else 1 - x[i]


def characters(m):
    """Use exponents modulo three, avoiding complex rounding."""
    words = list(product(range(3), repeat=m))
    rows, lookup = [], {g(2 + j): j for j in range(m + 1)}
    assert len(lookup) == m + 1
    for v in product((-1, 0, 1), repeat=m):
        row = []
        for z in words:
            a = 0
            for digit in (1, 2):
                x = (1, 1) + tuple(int(u == digit) for u in z)
                hits = sum(true(t, x) for t in literals(v))
                a += digit * (lookup[g(hits)] - v.count(-1))
            assert (a - sum(k * u for k, u in zip(v, z))) % 3 == 0
            row.append(a % 3)
        rows.append(row)
    for first, second in combinations(rows, 2):
        freq = Counter((u - v) % 3 for u, v in zip(first, second))
        assert all(freq[i] == len(words) // 3 for i in range(3))
    return len(words)**2, comb(len(rows), 2)


def rectangle(m):
    """For every column family take every row avoiding single hits."""
    words = range(1 << m)
    best = 0
    for mask in range(1 << len(words)):
        columns = [x for x in words if mask & (1 << x)]
        rows = [a for a in words if all((a & x).bit_count() != 1 for x in columns)]
        best = max(best, sum(not (a & x) for a in rows for x in columns))
    assert best == 2**m
    return 1 << len(words)


def edges(vertices):
    u, v, f, t = vertices
    return [((u, v), 1), ((v, f), -1), ((f, t), 1), ((t, u), -1)]


def switch(v, b):
    """Two disjoint omission sets at adjacent levels on opposite sides.

    Test the offsets in the two fields. Full-width centers and the existence
    of enough cycles for each group are the asymptotic parts of the proof.
    """
    active = literals(v)
    terms = [(None, None, 1)] + [(None, u, -1) for u in active]
    terms.extend((u, w, 1) for u, w in combinations(active, 2))
    labels, src, padding = [], {}, {}
    graphs = [[], []]
    scale = 1 << (b + 1)

    def cycle(u, w):
        j = len(labels)
        labels.extend([u, w, (), ()])
        return edges(range(j, j + 4))

    for u, w, sign in terms:
        for edge, coefficient in cycle(u, w):
            src[edge] = [32 * scale + scale * sign * coefficient, 32 * scale]
            padding[edge] = 32 * scale
        for i in (0, 1):
            group = []
            for pattern in list(product((0, 1), repeat=4)) * 2:
                changes = {}
                for bit, (edge, coefficient) in zip(pattern, cycle(u, w)):
                    pad = 32 * scale + (bit << (b + i)) + ((1 << b) - 1)
                    src[edge] = [pad, pad]
                    padding[edge] = pad
                    changes[edge] = -sign * coefficient * (-1)**i
                group.append(changes)
            graphs[i].append(group)

    def profile(fields):
        rows, pairs = Counter(), {}
        for (u, w), (a, c) in fields.items():
            if a != c:
                pairs[u, w] = a - c
                rows[u] += a - c
                rows[w] += a - c
        assert not any(rows.values())
        for x in product(range(2), repeat=len(v)+2):
            selected = sum(d * true(labels[u], x) * true(labels[w], x)
                           for (u, w), d in pairs.items())
            yield selected

    assert list(profile(src)) == [
        scale*g(sum(true(u, x) for u in active))
        for x in product(range(2), repeat=len(v)+2)]
    omitted = [set(), set()]
    flips = 0
    for i in (0, 1):
        step = 1 << (b + i)
        q = scale // step
        dest = {e: pair[:] for e, pair in src.items()}
        reverse = []

        def can_move(fields, move, direction):
            return all((fields[e][i] ^ step) == fields[e][i] + direction*a*step
                       for e, a in move.items())

        for group in graphs[i]:
            good = [move for move in group if can_move(src, move, 1)]
            assert len(good) == 2
            assert sum(can_move(src, move, -1) for move in group) == 2
            for move in good[:q]:
                for e in move:
                    dest[e][i] ^= step
                    omitted[i].add((e, i, step))
                    flips += 1
                reverse.append(move)
            assert sum(can_move(dest, move, -1) for move in group) == 2+q
        assert not any(profile(dest))
        for e, vals in dest.items():
            for j, val in enumerate(vals):
                assert abs(val - padding[e]) <= 2*scale
                diff = val ^ src[e][j]
                assert not diff or (e, j, diff) in omitted[i]
        for move in reverse:
            assert can_move(dest, move, -1)
            for e in move:
                dest[e][i] ^= step
        assert dest == src
    assert omitted[0].isdisjoint(omitted[1])
    return flips


def multiplicities(q):
    """Aggregate all 16**64 padding patterns in one group by two counts."""
    n = 64
    def ways(f, r):
        # Four-bit forward, four-bit reverse, or any of 14 other patterns.
        return comb(n, f)*comb(n-f, r)*14**(n-f-r)
    source = sum(ways(f, r) for f in range(3, 6) for r in range(3, 6))
    received = Fraction()
    peak = Fraction()
    for f in range(n+1):
        for r in range(n-f+1):
            if 3 <= f+q <= 5 and 3 <= r-q <= 5:
                load = Fraction(comb(r, q), comb(f+q, q))
                received += ways(f, r)*load
                peak = max(peak, load)
    assert received == source
    assert peak == Fraction(comb(5+q, q), comb(3, q))
    return str(peak)


if __name__ == "__main__":
    print("character entries and orthogonal pairs", characters(4))
    print("column sets", rectangle(4))
    print("flips", sum(switch(v, b) for b in (0, 7, 65)
                        for v in product((-1, 0, 1), repeat=2)))
    print("maximum incoming mass per target", [multiplicities(q) for q in (1, 2, 3)])
