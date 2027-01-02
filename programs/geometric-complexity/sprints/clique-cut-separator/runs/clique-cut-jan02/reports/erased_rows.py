"""Finite controls for the two error tests. Standard library, no rounding."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def controlled():
    # One triple of two-bit symbols. The last bit fixes even parity.
    block = [i + 4*(i.bit_count() % 2) for i in range(4)]
    rows = list(product(range(4), repeat=3))
    probes = [(i, a) for i in range(3) for a in range(4)]
    pairs = 0
    for z in range(4):
        kept = [x for x in rows if x[0] ^ x[1] ^ x[2] == z]
        assert len(kept) == 16
        for (i, a), (j, b) in product(probes, repeat=2):
            def count(words):
                return sum(x[i] == a and x[j] == b for x in words)
            assert 4*count(kept) == count(rows)
            pairs += 1
    columns = entries = seen = 0
    for y in product(range(8), repeat=3):
        odd = [i for i, v in enumerate(y) if v.bit_count() % 2]
        if not odd:
            continue
        columns += 1
        z = y[0] % 4
        weights = {(i, a): (block[a] ^ y[i]).bit_count() - (i == odd[0])
                   for i, a in probes}
        assert min(weights.values()) >= 0
        for x in rows:
            dist = sum((block[a] ^ y[i]).bit_count() for i, a in enumerate(x))
            assert sum(weights[i, a] for i, a in enumerate(x)) == dist - 1
            seen += (x[0] ^ x[1] ^ x[2]) == z
            entries += 1
    print("moments, columns, retained, total", pairs, columns, seen, entries)


def erased():
    # Affine rows on even parity words, orthonormal under the uniform law.
    tests = 0
    for n in range(4, 9):
        rows = [(1,)+x for x in product((-1, 1), repeat=n)
                if x.count(-1) % 2 == 0]
        t, m = n+1, len(rows)
        for i, j in product(range(t), repeat=2):
            assert sum(x[i]*x[j] for x in rows) == m*(i == j)
        for u in product((-1, 1), repeat=t):
            e = Counter(abs(sum(a*b for a, b in zip(x, u))) for x in rows)
            for k in sorted({1, (m-1)//t}):
                assert k*t < m
                kept = sorted(e.elements())[:-k]
                assert t*sum(kept) >= (m-k*t)*max(e)
                assert sum(v*v for v in kept) >= (m-k*t)*t
                tests += 1
    for m in range(2, 65):
        # Unit rows on both sides, zero payment on the missing diagonal.
        for a in (F(1), F(1, 2**128)):
            err = [(2-a)*(i != 0)-2*(i != 0)+a for i in range(m)]
            assert sum(map(abs, err)) == a and sum(v*v for v in err) == a*a
            assert not any(err[1:])
    print("erasure checks, diagonal cases", tests, 2*63)


if __name__ == "__main__":
    controlled()
    erased()
