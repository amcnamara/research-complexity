"""Exact checks for conditional-face averages. Run with Python 3."""
from fractions import Fraction as F
from itertools import combinations, product


def triangle(n, k):
    return (n-k)*(n-k-1)//2


def losses():
    entries = checked = 0
    for q in range(2, 9):
        n = 2**q
        exact = [sum(max(0, j-k) for j in range(n)) for k in range(n)]
        assert exact == [triangle(n, k) for k in range(n)]
        entries += n
        for u in range(1, q):
            for a, b in combinations(range(0, n, n >> u), 2):
                # Eight times the gap before normalization.
                gap = 4*(exact[a]+exact[b]-2*exact[(a+b)//2])
                assert gap == (b-a)**2 and gap >= (n >> u)**2
                checked += 1
    return entries, checked


def arrays():
    # Three-bit word code, two selectors, two free rows.
    n, p, f = 8, 2, 2
    words = [(i, j) for i in range(p) for j in range(n)]
    probes = list(product(range(0, n, 2), repeat=f*p))
    values = {}

    def score(ks):
        if ks not in values:
            z = 0
            for i, j in words:
                rows = [j - ks[r*p+i] for r in range(f)]
                # Free words give exactly the sum of their positive parts.
                gain = max(sum(a*b for a, b in zip(rows, bits))
                           for bits in product((0, 1), repeat=f))
                assert gain == sum(max(0, a) for a in rows)
                # Different added supports on different words, all convex.
                z += gain + max(0, (i-2)*rows[0], rows[1]*(j-3) + rows[0])
            values[ks] = F(z, p*n*n)
        return values[ks]

    pairs = 0
    for a, b in combinations(probes, 2):
        mid = tuple((i+j)//2 for i, j in zip(a, b))
        h = sum(i != j for i, j in zip(a, b))
        gap = (score(a)+score(b))/2 - score(mid)
        assert gap >= F(sum((i-j)**2 for i, j in zip(a, b)), 8*p*n*n)
        assert gap >= F(h, 8*p*16)
        pairs += 1
    return len(probes), pairs, len(values)


def moments():
    cases = 0
    for q in range(3, 9):
        words = list(product((0, 1), repeat=q))
        for triple in combinations(range(q), 3):
            odd = [x for x in words if sum(x[i] for i in triple) % 2]
            assert len(words) == 2*len(odd)
            for i in range(q):
                for j in range(i, q):
                    assert sum(x[i]*x[j] for x in words) == 2*sum(x[i]*x[j] for x in odd)
            for data, expected in [(words, F(1, 8)), (odd, F(1, 4))]:
                assert F(sum(max(0, sum(x[i] for i in triple)-2) for x in data),
                         len(data)) == expected
            cases += 1
    return cases


if __name__ == "__main__":
    print("threshold sums, paired losses", losses())
    print("probes, pairs, distinct prices", arrays())
    print("parity tests preserving singles and pairs", moments())
