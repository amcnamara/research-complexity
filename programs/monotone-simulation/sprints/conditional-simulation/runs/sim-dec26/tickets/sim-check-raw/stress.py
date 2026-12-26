"""Finite tests for a six-bit pool. Use Python 3.10+ with assertions enabled.

Use integer numerators throughout. Mask rate 1/2, fresh submask rate 1/2
and sprinkle rate 1/4. No small pool is presumed to meet an asymptotic bound.
"""

from collections import Counter
from itertools import combinations, permutations

EDGES = tuple(combinations(range(4), 2))
N = len(EDGES)
BITS = tuple(1 << i for i in range(N))
WORDS = range(1 << N)
DEN = len(WORDS) // 2  # masks containing a specified bit
TRIANGLES = tuple(tuple(BITS[EDGES.index(e)] for e in combinations(s, 2))
                  for s in combinations(range(4), 3))
counts = Counter()


def subsets(m):
    z = m
    while True:
        yield z
        if not z:
            return
        z = (z - 1) & m


def tests(case, x, mask):
    """Read remaining positions of the first viable block. Retain prior reads."""
    read = 0

    def test(blocks, cnf=False):
        nonlocal read
        # Search for a satisfied term or a violated clause, respectively.
        target = ~x if cnf else x
        for block in blocks:
            variables = sum(BITS[i] for i in block)
            if variables & ~target & (~mask | read):
                continue
            read |= variables & mask
            if not variables & ~target:
                return int(not cnf)
        return int(cnf)

    if case == "adaptive":
        a = test([(0, 1), (2, 3), (4, 5)])
        clauses = [(0, 2), (3, 5)] + ([(1, 4)] if a else [])
        b = test(clauses, cnf=True)
        # Copy the first guard. Prefixes with c != a never occur.
        c = a
        terms = ([(0, 3)] if not c else []) + ([(1, 5), (0, 2)] if not b else [])
        return (a, b, c, test(terms)), read
    if case == "redundant":
        return (test([(0, 1), (0,), (4, 5)]),), read
    return (test([(0,)]),), read


def continuation(case, t, x):
    a, b, c, d, e, f = (int(bool(x & bit)) for bit in BITS)
    if case == "adaptive":
        return (a and f) or (c and not t[1]) or (not t[3] and (b or e))
    if case == "redundant":
        return (b and d) or (not t[0] and e)
    return a if case == "rise" else int(not t[0])


def reads_and_sprinkles(case, t, y):
    def frozen(x, w):
        return int(continuation(case, t[x], w))

    def gap(x, z):
        return frozen(x, x | z) - frozen(x, x & ~z)

    path = {(x, m): tests(case, x, m)[1] for x in WORDS for m in WORDS}
    r = {(x, i): sum(bool(path[x, m] & i) for m in WORDS)
         for x in WORDS for i in BITS}
    d = {}  # expectation over an independent unmarked sprinkle, scaled by 4**N
    for x in WORDS:
        coupled = 0
        for m in WORDS:
            q = path[x, m]
            assert q & ~m == 0 and tests(case, x, m)[0] == t[x]
            for i in BITS:
                assert (q & i) == (path[x ^ i, m] & i)
                assert t[x] == t[x ^ i] or i & ~m or i & q
            hits = 0
            for z in subsets(m):
                hi, lo = x | z, x & ~z
                k = (z & q).bit_count()
                assert (t[hi] != t[x]) + (t[lo] != t[x]) <= k
                assert 0 <= gap(x, z) <= y[hi] - y[lo] + k
                hits += k
                coupled += gap(x, z) * 2 ** (N - m.bit_count())
                counts["coupled"] += 1
            assert 2 * hits == q.bit_count() * 2 ** m.bit_count()
        d[x] = sum(3 ** (N - z.bit_count()) * gap(x, z) for z in WORDS)
        assert coupled == d[x]
        for i in BITS:
            for z in WORDS:
                assert 0 <= gap(x, z & ~i) <= gap(x, z)
                counts["enlargements"] += 1

    for den in (8, 6, 4):  # product bias 1/den
        mass = [(den - 1) ** (N - x.bit_count()) for x in WORDS]
        grad = score = sq = total = reroll = actual = 0
        for x in WORDS:
            for m in WORDS:
                q = path[x, m]
                k = q.bit_count()
                s = den * (x & q).bit_count() - k
                score += mass[x] * y[x] * s
                sq += mass[x] * s * s
                total += mass[x] * k
            for i in BITS:
                w = mass[x] * r[x, i]
                grad += w * (y[x | i] - y[x & ~i])
                reroll += w * (d[x & ~i] + d[x | i])
                actual += w * d[x]
        assert (den - 1) * grad == den * score
        assert sq == (den - 1) * total
        assert reroll <= den * actual
        counts["product laws"] += 1
    return r


def faces(case, t, y, r):
    coefficients = {}
    for tri in TRIANGLES:
        live = sum(tri)
        for x in WORDS:
            face = [(x & ~live) | w for w in subsets(live)]

            def support(f):
                return [i for i in tri if any(f[z] != f[z ^ i] for z in face)]

            u, v = support(t), support(y)
            j = p = a = 0
            for i in tri:
                off = live ^ i
                varies = False
                for z in (x & ~i, x | i):
                    def value(w):
                        return int(continuation(case, t[z], w))
                    values = {value((z & ~off) | w) for w in subsets(off)}
                    assert len(values) - 1 == value(z | off) - value(z & ~off)
                    varies |= len(values) > 1
                    counts["anchored fillings"] += 1
                j += r[x, i] * varies
                p += r[x, i] * (y[x | i] - y[x & ~i])
            drop = len(u) > 1 or (len(u) == 1 and len(v) > 1)
            if drop:
                form = "several guard edges" if len(u) > 1 else "one guard edge, several output edges"
                assert len(u) > 1 or j >= DEN
            elif len(v) == 1:
                i, = v
                if y[x | i]:
                    a = r[x, i]
                    form = "rise"
                    counts["fractional rises"] += 0 < a < DEN
                else:
                    assert r[x, i] == DEN
                    a = -DEN
                    form = "fall"
                assert p == a
                # All permutations of triangle edges arise from vertex bijections.
                for weight in range(4):
                    drift = 0
                    for lab in permutations(tri):
                        z = (x & ~live) | sum(lab[:weight])
                        after = (DEN - a) * int(bool(z & i)) if a >= 0 else DEN
                        drift += DEN * y[z] - after
                    assert drift == 2 * weight * a
            elif v:
                assert not u and all(y[z] <= y[z | i] for z in face for i in tri)
                form = "fixed guard, several output edges"
            else:
                assert p == 0
                form = "constant"
            counts[form] += 1
            assert abs(p - a) <= (len(tri) * DEN if drop else 0) + j
            coefficients[tri, x] = a
    return coefficients


def main():
    coefficients = {}
    for case in ("adaptive", "redundant", "rise", "fall"):
        t = [tests(case, x, 0)[0] for x in WORDS]
        y = [int(continuation(case, t[x], x)) for x in WORDS]
        r = reads_and_sprinkles(case, t, y)
        coefficients[case] = faces(case, t, y, r)

    rise, fall = coefficients["rise"], coefficients["fall"]
    assert any(rise.values()) and all(rise[k] + fall[k] == 0 for k in rise)
    assert counts["fractional rises"] and counts["fixed guard, several output edges"]
    assert counts["one guard edge, several output edges"] and counts["several guard edges"]
    for key, count in sorted(counts.items()):
        print(key, count)


if __name__ == "__main__":
    main()
