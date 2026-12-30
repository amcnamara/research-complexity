"""Exact tests for the shared physical fold chain. No inputs or packages needed."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial


def fold(p, x, y):
    """Return the scalar and the comparison signs in descending physical ID."""
    trace = []
    total = 0
    for j in range(p, 0, -1):
        d = 2**j - 1
        v = x + d * y
        trace.append((v > 0) - (v < 0))
        h = max(0, v)
        total += d * h
        x -= 2 * h  # y and the old x both bypass the maximum
    return total, tuple(trace)


def test_scalar():
    tests = walls = 0
    for p in range(1, 8):
        size = 2**p
        for x, y in product(range(-5, 2*size + 5), range(-3, 4)):
            value, trace = fold(p, x, y)
            assert value == max(i*x + i*i*y for i in range(size))
            assert len(trace) == p
            tests += 1
        marked = set()
        for i in range(size-1):
            x = 2*i+1
            v, trace = fold(p, x, -1)
            left, a = fold(p, x-Q(1, 4), -1)
            right, b = fold(p, x+Q(1, 4), -1)
            assert trace.count(0) == 1
            assert [k for k in range(p) if a[k] != b[k]] == [trace.index(0)]
            assert 4*(v-left) == i and 4*(right-v) == i+1
            marked.add(p-trace.index(0))
            walls += 1
        assert marked == set(range(1, p+1))
    return tests, walls


def pair(i, j):
    return (i, j) if i < j else (j, i)


def prefixes(m, edges):
    labels = range(2*m)
    for subset in combinations(labels, m):
        others = sorted(set(labels)-set(subset))
        for orders in product(permutations(others), repeat=m):
            w = {e: (-2*(m*m+1) if e[0] in subset else 2) for e in edges}
            for i, row in zip(subset, orders):
                for rank, j in enumerate(row, 1):
                    w[pair(i, j)] = 1-2*rank
            e1, e2, e3 = [pair(subset[0], j) for j in orders[0][:3]]
            yield w, (e1, e2, e3)


def conflicts(edges):
    # Three selectors including label zero. The payload conflicts form a path.
    for a, b in combinations(range(1, 6), 2):
        payload = set(range(6))-{0, a, b}
        for middle in sorted(payload):
            bad = set(combinations((0, a, b), 2))
            bad.update(pair(middle, z) for z in payload if z != middle)
            w = {e: -int(e in bad) for e in edges}
            yield w, (pair(0, middle), pair(a, middle))


def test_bank():
    m, q, p = 3, 5, 4
    edges = list(combinations(range(2*m), 2))
    ell = (m+1).bit_length()
    c = comb(m, 2)
    total = 2*c - 2*(m*m+1)*c - m**3
    ca = c*(m+1)*(2*m+3) + m*sum(2*i*i-i for i in range(1, m+1))
    cb = 4*c + m

    def bank(w, s):
        # Double both coordinates and both signals. Only the conflict
        # perturbations can leave a denominator from the conflict count.
        t, rem = divmod(total*s - sum(w.values()), q)
        if rem:
            t += Q(rem, q)
        a, b = -ca*s-(len(edges)-q)*t, -2*cb*s-m*t
        signs = []
        for (i, _), z in w.items():
            val, trace = fold(ell, 2*z+(4*m+1)*s-2*t, -2*(s+t))
            u, v = 2*(z+2*s-t), 2*z-6*s+t
            signs.extend((*trace, (u > 0)-(u < 0), (v > 0)-(v < 0)))
            a += val + max(0, v)
            b += max(0, u) + (max(0, v) if i == 0 else 0)
        assert 0 not in signs
        return (a, b), tuple(signs)

    records = set()
    counts = []
    scale = 2**(p+7)
    for s, cases in [(1, prefixes(m, edges)), (0, conflicts(edges))]:
        count = 0
        for w, wires in cases:
            ab, code = bank(w, s)
            assert ab == (0, 0) and fold(p, *ab)[1] == (0,)*p
            assert code not in records
            records.add(code)
            # Check a whole-graph vertex probe and an isolated wall per base.
            for x in (2*(count % 2**p), 2**(1+count % p)-1):
                y = 1
                values = (y, x-2*y, y-x) if s else (y, x-y)
                perturbed = {e: scale*z for e, z in w.items()}
                for e, delta in zip(wires, values, strict=True):
                    perturbed[e] += delta
                ab, signs = bank(perturbed, s*scale)
                assert signs == code and ab == (2*x, 2*y)
                v, trace = fold(p, ab[0], -ab[1])
                assert v == 2*max(i*x-i*i*y for i in range(2**p))
                if x % 2:
                    assert trace.count(0) == 1 and trace[p-1-count % p] == 0
                else:
                    assert 0 not in trace
            count += 1
        counts.append(count)
    assert counts == [comb(2*m, m)*factorial(m)**m, 30]
    return counts, p, len(records)*2


if __name__ == "__main__":
    checks, kinks = test_scalar()
    counts, physical, probes = test_bank()
    print(f"{checks} fold values, {kinks} isolated scalar kinks")
    print(f"{counts[0]} prefix and {counts[1]} conflict prices, {probes} probes")
    print(f"same {physical} tied physical maxima after every restriction")
