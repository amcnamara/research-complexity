"""Exact controls for the 22 UTC review. No dependencies beyond Python 3."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod


def directed():
    cases = 0
    for r, length in [(2, 3), (3, 2), (4, 1)]:
        words = list(product(range(r), repeat=length))
        for mask in range(1, 1 << len(words)):
            selected = [w for i, w in enumerate(words) if mask >> i & 1]
            count = sum(all((y-x) % r <= 1 for x, y in zip(a, b))
                        for a in selected for b in selected)
            assert count * (r-1)**length >= len(selected)**2
            cases += 1
    return cases


def channels():
    cases = 0
    # Flip a whole three-bit letter by an independent chance of uniform erasure.
    # An actual erasure has a separate output. The second sensor replaces uniformly.
    for mode, rate in product(['erase', 'replace'], [F(0), F(1, 4), F(1, 2), F(1)]):
        a, b = 1 - rate, rate
        if mode == 'erase':
            pairs = [(a/8, -a/8)] + [(a/8, a/8)]*7 + [(b, b*F(3, 4))]
        else:
            pairs = [(F(1, 8), (sgn*a+b*F(3, 4))/8) for sgn in [-1]+[1]*7]
        rho = sum(abs(v) for u, v in pairs)
        assert (rho == 1) == (rate == 0)
        for n in range(1, 5):
            c = F(3, 4)**n
            dist = F(0)
            # Collect equal single-letter output pairs with their multiplicities.
            vals = [(u, v, pairs.count((u, v))) for u, v in set(pairs)]
            for path in product(vals, repeat=n):
                p, v, mult = [prod(t) for t in zip(*path)]
                q = (p+v)/(1+c)
                assert q >= 0
                dist += mult*abs(p-q)/2
            assert dist <= (rho**n+c)/(2*(1+c))
            if rate == 0:
                assert dist == (1-c)/2
            if rate == 1:
                assert dist == 0
            cases += 1
    return cases


def rectangle():
    cases = 0
    for n in range(4, 37):
        for a, b in product(range(n+1), repeat=2):
            for odds in [F(1, 16), F(1), F(16)]:
                w = [comb(a, j)*comb(n-a, b-j)*odds**j
                     for j in range(max(0, a+b-n), min(a, b)+1)
                     if 8*min(j, a-j, b-j, n-a-b+j) >= n]
                if w:
                    assert abs(sum(w[::2])-sum(w[1::2])) <= max(w)
                    assert all(y*y >= x*z for x, y, z in zip(w, w[1:], w[2:]))
                    cases += 1
    return cases


def kernel():
    # Sensor merges any chosen pair. Use odds 2,4,16 for the independent bits.
    p = [F(2**i, 255) for i in range(8)]
    def contrast(q):
        return prod(v**((-1)**i.bit_count()) for i, v in enumerate(q))
    assert contrast(p) == 1
    for i, j in combinations(range(8), 2):
        q = p[:]
        q[i] += F(1, 1024)
        q[j] -= F(1, 1024)
        assert min(q) > 0 and q[i]+q[j] == p[i]+p[j] and contrast(q) != 1
    return 28


if __name__ == '__main__':
    print('directed subsets, channel powers, rectangle slices, merged pairs')
    print(directed(), channels(), rectangle(), kernel())
