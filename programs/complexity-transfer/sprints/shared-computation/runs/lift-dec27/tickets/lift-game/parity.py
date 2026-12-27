"""Exact parity-port, reverse-promise and span-certificate checks. No dependencies."""

from functools import reduce
from itertools import product
from operator import xor


def cell(e, u, m):
    return 1 << (1 + e * m + u)


def test_cycle(m, charge):
    """Triangle. Edge i has endpoints i and i+1. Bit 0 is the target."""
    assert sum(charge) % 2 == 1
    stars = [((v - 1) % 3, v) for v in range(3)]
    tuples = list(product(range(m), repeat=2))
    ports = [(v, t) for v in range(3) for t in tuples]
    wrong = [[s for s in product((0, 1), repeat=2) if sum(s) % 2 != c] for c in charge]
    vectors = {(v, t): charge[v] + sum(cell(e, u, m) for e, u in zip(stars[v], t))
               for v, t in ports}

    # G is NOT(OR(first pair) AND OR(second pair)). It depends on four bits.
    j, k = tuples[:2]
    def ordinary(z):
        return not (any(z[0, j, s] for s in wrong[0]) and
                    any(z[0, k, s] for s in wrong[0]))

    rows = {}
    for a in product(range(m), repeat=3):
        vertex = {(v, tuple(a[e] for e in stars[v])) for v in range(3)}
        clause = {(v, t, s): (v, t) in vertex for v, t in ports for s in wrong[v]}
        assert ordinary(clause)
        assert {(v, t) for v, t in ports if all(clause[v, t, s] for s in wrong[v])} == vertex
        assert reduce(xor, (vectors[p] for p in vertex)) == 1
        rows[a] = clause

    count = 0
    for b in product(product((0, 1), repeat=m), repeat=3):
        functional = 1 + sum(cell(e, u, m) for e in range(3) for u in range(m) if b[e][u])
        observed = {(v, t): tuple(b[e][u] for e, u in zip(stars[v], t)) for v, t in ports}
        clause = {(v, t, s): observed[v, t] != s for v, t in ports for s in wrong[v]}
        assert not ordinary(clause)
        for v, t in ports:
            bit = all(clause[v, t, s] for s in wrong[v])
            assert bit == (sum(observed[v, t]) % 2 == charge[v])
            assert bit == ((vectors[v, t] & functional).bit_count() % 2 == 0)
        missing = [p for p, on in clause.items() if not on]
        for a, x in rows.items():
            selected = [b[e][a[e]] for e in range(3)]
            patterns = [tuple(selected[e] for e in star) for star in stars]
            expected = {(v, patterns[v]) for v in range(3) if sum(patterns[v]) % 2 != charge[v]}
            assert expected == {(v, s) for v, t, s in missing if x[v, t, s]}
            count += 1
    return count


def test_reverse(m, d):
    """All tuples, falsifiers, rows and columns on d variables, using axis 0."""
    count = 0
    tuples = list(product(range(m), repeat=d))
    for t in tuples:
        w = (t[0] + 1) % m
        for s in product((0, 1), repeat=d):
            for b in product(product((0, 1), repeat=m), repeat=d):
                for a in tuples:
                    side = a[0] == t[0]
                    new_a = ((w if side else a[0]), *a[1:])
                    first = tuple(1 - s[0] if j == t[0] else b[0][t[0] if side else j]
                                  for j in range(m))
                    new_b = (first, *b[1:])
                    assert new_a != t
                    assert tuple(table[k] for k, table in zip(t, new_b)) != s
                    assert all(b[e][a[e]] == new_b[e][new_a[e]] for e in range(d))
                    count += 1
    return count


def into(m, allowed):
    """One permutation per original address block, mapping that block inside allowed."""
    result = []
    for lo in range(0, m, len(allowed)):
        # The first block maps to the allowed addresses in their supplied order.
        order = list(allowed) + [u for u in range(m) if u not in allowed]
        permutation = tuple(order[(u - lo) % m] for u in range(m))
        result.extend([permutation] * min(len(allowed), m - lo))
    assert all(result[u][u] in allowed for u in range(m))
    return result


def test_transcripts(m, d, charge):
    """Use only the port image to choose a bit. Test all four forced transcripts."""
    tuples = list(product(range(m), repeat=d))
    wrong = [s for s in product((0, 1), repeat=d) if sum(s) % 2 != charge]
    split = m // 2
    groups = [tuple(range(split)), tuple(range(split, m))]
    ports = [(groups[1-e][0],) + (0,) * (d-1) for e in (0, 1)]
    patterns = [next(s for s in wrong if s[0] == bit) for bit in (0, 1)]
    count = 0

    def bob(b, e):
        # A zero in a clause port records the entire wrong pattern.
        zero = [(t, s) for t in tuples if t[0] == ports[e][0] for s in wrong
                if all(table[u] == v for table, u, v in zip(b, t, s))]
        bit = zero[0][1][0] if zero else 0
        assert (ports[e], patterns[1-bit]) not in zero
        return bit

    def permute(table, perm):
        return [table[perm.index(u)] for u in range(m)]

    second = into(m, tuple(range(1, m)))
    for e in (0, 1):
        first = into(m, groups[e])
        assert len(set(first)) * len(set(second)) <= (4 if m % 2 == 0 else 6)
        for b in product(product((0, 1), repeat=m), repeat=d):
            bob(b, e)
            for a in tuples:
                pi, pj = first[a[0]], second[a[1]]
                x = (pi[a[0]], pj[a[1]], *a[2:])
                assert x[0] in groups[e] and x != ports[e]
                c = permute(b[1], pj)
                c[0] = 1 - c[1]
                for bit in (0, 1):
                    h = permute(b[0], pi)
                    h[ports[e][0]] = bit
                    y = (h, c, *b[2:])
                    assert all(b[i][a[i]] == y[i][x[i]] for i in range(d))
                    assert bob(y, e) == bit
                    count += 1
    return count


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    print("odd triangle pairs", sum(test_cycle(m, c) for m in (2, 3)
                                      for c in product((0, 1), repeat=3) if sum(c) % 2))
    print("reverse tuples, falsifiers and pairs", sum(test_reverse(m, d)
          for m, d in ((2, 1), (2, 2), (2, 3), (3, 2))))
    print("forced transcript cases", sum(test_transcripts(m, d, c) for c in (0, 1)
                                         for m, d in ((2, 2), (2, 3), (3, 2), (4, 2))))
