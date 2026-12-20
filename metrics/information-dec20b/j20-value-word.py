"""Finite checks for conditioning the entire empirical input-answer table."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import prod


def counts(rows, indices):
    out = Counter()
    for line, mult in rows.items():
        out[tuple(line[i] for i in indices)] += mult
    return out


def tv(a, b):
    return sum(abs(a.get(x, 0) - b.get(x, 0)) for x in a.keys() | b.keys()) / 2


def test(n, mode):
    # Uniform input and independent fair erasures. Observation 2 is blank.
    # Seed 1 bit. Compare a seed-dependent message and parity of the masks.
    samples = defaultdict(list)
    for bits in product((0, 1), repeat=2*n+1):
        x, masks, c = bits[:n], bits[n:2*n], bits[-1]
        y = tuple(2 if z else a for z, a in zip(masks, x))
        if mode == "parity":
            m = 0
            v = (sum(masks) % 2,)*n
        else:
            m = sum(x[c::2]) % 2
            v = tuple((c + m + y[i-1] + int(y[i] == 2)) % 2 for i in range(n))
        pairs = tuple(zip(x, v))
        samples[tuple(sorted(pairs))].append((x, y, c, m, v))

    N = 2**(2*n+1)
    assert sum(map(len, samples.values())) == N
    alphabet = tuple(product((0, 1), repeat=2))
    snapshot = []
    cells = 0
    for table, block in samples.items():
        rows = Counter((x[i], y[i], (c, m, i, x[:i], y[i+1:]), v[i])
                       for x, y, c, m, v in block for i in range(n))
        X, XU, UY, UYV, XY, XUY, Y = (
            counts(rows, idx) for idx in
            ((0,), (0, 2), (2, 1), (2, 1, 3), (0, 1), (0, 2, 1), (1,)))
        d = r = F(1)
        J = len(block)*n
        for (x, y, u, v), a in rows.items():
            assert y == x or y == 2
            ref = F(1, 4)*F(XU[x, u], X[x,])*F(UYV[u, y, v], UY[u, y])
            d *= (F(a, J)/ref)**a
            r *= F(XUY[x, u, y]*Y[y,], XY[x, y]*UY[u, y])**a
            cells += 1
        # Compare exponentiated information in integer multiplicities.
        limit = F(N, len(block))**J
        assert d**n <= limit
        assert r**n <= limit * (1 if mode == "parity" else 2)**J
        legal = Counter()
        for x in (0, 1):
            if not X[x,]:
                legal[x, 0] += F(1, 2)
                continue
            for z, u in XU:
                if z != x:
                    continue
                for y in (x, 2):
                    for v in (0, 1):
                        decoder = (F(UYV[u, y, v], UY[u, y]) if UY[u, y]
                                   else int(v == 0))
                        legal[x, v] += F(1, 4)*F(XU[x, u], X[x,])*decoder
        assert all(legal[x, 0]+legal[x, 1] == F(1, 2) for x in (0, 1))
        emp = {a: F(table.count(a), n) for a in alphabet}
        snapshot.append((F(len(block), N), emp, legal))

    for k in range(1, min(3, n)+1):
        actual = Counter()
        for block in samples.values():
            for x, _, _, _, v in block:
                for indices in permutations(range(n), k):
                    actual[tuple((x[i], v[i]) for i in indices)] += 1
        count = sum(actual.values())
        actual = {a: F(w, count) for a, w in actual.items()}

        def mixture(col):
            return {a: sum(t[0]*prod(t[col][pair] for pair in a) for t in snapshot)
                    for a in product(alphabet, repeat=k)}

        emp, legal = mixture(1), mixture(2)
        assert tv(actual, emp) <= 1 - F(prod(range(n-k+1, n+1)), n**k)
        assert tv(emp, legal) <= k*sum(p*tv(e, q) for p, e, q in snapshot)
        for states in product((0, 1), repeat=k):
            def conditioned(law):
                out = {v: 2**k*law.get(tuple(zip(states, v)), 0)
                       for v in product((0, 1), repeat=k)}
                assert sum(out.values()) == 1
                return out
            assert tv(conditioned(actual), conditioned(legal)) <= 2**k*tv(actual, legal)
    print(mode, n, "types", len(samples), "tilted cells", cells, "tests through k", k)


if __name__ == "__main__":
    for length in (3, 4):
        for scheme in ("parity", "message"):
            test(length, scheme)
