"""Check the simplex and a linear left inverse using exact incidence arithmetic."""
from collections import Counter
from itertools import combinations
from math import comb


def incidence(r, q):
    y = Counter()
    for mask, wt in q.items():
        for ij in combinations(sorted(mask), 2):
            y[ij] += wt
    h = [sum(y[min(i, j), max(i, j)] for j in range(3*r) if j != i)
         for i in range(3*r)]
    assert all(v % (r-1) == 0 for v in h)
    return sum(y.values())//comb(r, 2), [v//(r-1) for v in h], y


def test(r):
    n = 3*r-4
    base = frozenset(range(r-2))
    pads = frozenset(range(n, n+4))
    pair = frozenset([n, n+1])

    def variants(A):
        return [A | frozenset(P) for P in combinations(sorted(pads), r-len(A))]

    def double(i, j):
        A = base ^ {i, j}
        return A | (pads if len(A) == r-4 else pair if len(A) == r-2 else set())

    bs = [double(i, j) for i, j in combinations(range(n), 2)]
    bs += [M for i in range(n) for M in variants(base ^ {i})]
    assert len(bs) == len(set(bs)) == comb(3*r, 2)-6
    assert all(len(M) == r for M in bs)
    examined = 0
    if r <= 6:
        members = set(bs)
        for A in combinations(range(3*r), r):
            M = frozenset(A)
            u, b = len((M-pads) ^ base), len(base-M)
            assert (u-1)*(u-2) >= 0
            keep = u in (1, 2)
            if keep:
                for i, j in combinations(sorted(pads), 2):
                    x, y = int(i in M), int(j in M)
                    score = x*y+b*(1-x-y)+b*(b-1)//2
                    assert score == (u == 2 and b == 1 and not x and not y)
                    if {i, j} != pads-pair and score:
                        keep = False
            assert (M in members) == keep
            examined += 1

    def recover(q):
        mass, h, y = incidence(r, q)
        residual = dict(q)
        out = {}
        for i, j in combinations(range(n), 2):
            val = y[i, j]
            if i in base and j in base:
                val += mass-h[i]-h[j]
            elif i in base:
                val = h[j]-val
            A = double(i, j)
            if val:
                out[A] = val
                residual[A] = residual.get(A, 0)-val
        # The actual subtraction uses only the observed pair table and
        # the doubles just decoded. Compare with a direct incidence check.
        m1, h1, y1 = incidence(r, out)
        m2, h2, y2 = incidence(r, residual)
        assert m2 == mass-m1 and all(a == b+c for a, b, c in zip(h, h1, h2))
        for i in range(n):
            for j in pads:
                z = y[i, j]-y1[i, j]
                assert z == y2[i, j]
                if i in base:
                    # Removal of i and absence of pad j.
                    w = m2-h2[i]-h2[j]+z
                    A = (base-{i}) | (pads-{j})
                else:
                    # Addition of i and presence of pad j.
                    w = z
                    A = base | {i, j}
                if w:
                    out[A] = w
        assert out == {M: w for M, w in q.items() if w}

    for M in bs:
        recover({M: 1})
    recover({M: (-1)**i*(i+1)**3 for i, M in enumerate(bs)})
    return len(bs), examined


if __name__ == "__main__":
    rows = [test(r) for r in range(3, 10)]
    print("basis sizes and masks screened", rows)
    print("totals", tuple(map(sum, zip(*rows))))
