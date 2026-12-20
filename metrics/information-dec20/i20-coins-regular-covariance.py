"""Exact controls for conditional counts, sampling, and the paid proposal."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, prod


def audits():
    tests = 0
    for n in range(2, 34, 2):
        for k in range(n+1):
            # Bernoulli(1/2) sample of k ones and n-k zeros.
            d = k-n//2
            law = Counter()
            for a in range(k+1):
                for b in range(n-k+1):
                    law[a-b] += comb(k, a)*comb(n-k, b)
            assert sum(law.values()) == 2**n
            assert sum(w*p for w, p in law.items()) == d*2**n
            assert 4*sum((d-w)**2*p for w, p in law.items()) == n*2**n
            for threshold in range(n+1):
                moment = sum((d-(w if abs(w)>threshold else 0))**2*p
                             for w, p in law.items())
                assert moment <= (n//2 + 2*threshold**2)*2**n
                tests += 1
    return tests


def pool():
    # n=8, rare all-one and all-zero words each with mass 1/128.
    # The rest are balanced. Use threshold four. The reserve has 2m sites.
    block = Counter({0: 126*256})
    for sign in (-1, 1):
        for j in range(9):
            block[sign*j if j > 4 else 0] += comb(8, j)
    assert sum(block.values()) == 2**15
    current = {0: 1}
    tail = []
    for m in range(1, 65):
        new = Counter()
        for w, a in current.items():
            for z, b in block.items():
                new[w+z] += a*b
        current = new
        assert sum(current.values()) == 2**(15*m)
        assert sum(w*p for w, p in current.items()) == 0
        if m in (1, 8, 16, 32, 64):
            failure = sum(p for w, p in current.items() if not 0 <= m-w <= 2*m)
            tail.append(F(failure, 2**(15*m)))
    assert all(a > b for a, b in zip(tail, tail[1:]))
    assert tail[-1] < F(1, 10**12)
    return len(tail)


def proposal():
    # One fixed type. Four core prototypes and a sorted two-letter reserve.
    # Y is X passed through binary noise with probability 1/4.
    prototype = ((0, 0), (0, 0), (1, 0), (1, 1))
    rows = set(permutations(prototype))
    x = (0, 0, 0, 1, 1, 1)
    count = len(rows)*factorial(6)//comb(6, 3)
    posterior = {(0, 0): F(7, 8), (0, 1): F(1, 8),
                 (1, 0): F(5, 8), (1, 1): F(3, 8)}
    seen = set()
    checks = 0
    for order in permutations(range(6)):
        a = tuple(x[i] for i in order)
        if a[4:] != (0, 1):
            continue
        for u in product(range(2), repeat=4):
            if tuple(zip(a[:4], u)) not in rows:
                continue
            seen.add((order, u))
            for y in product(range(2), repeat=4):
                q = prod(posterior[c] for c in zip(y, u))
                p = F(1, count)
                assert p/(q/factorial(6)) == F(comb(6, 3), len(rows))/q
                checks += 1
    assert len(seen) == count
    return count, checks


if __name__ == "__main__":
    print("Conditional sample bounds:", audits())
    print("Pooled overflow tests:", pool())
    print("Compatible choices and posterior ratios:", proposal())
