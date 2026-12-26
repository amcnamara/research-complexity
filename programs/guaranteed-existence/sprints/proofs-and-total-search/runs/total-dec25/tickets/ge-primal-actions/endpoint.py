"""A hole-symmetric degree-2n proof using only the free-hole excess."""
from collections import Counter
from itertools import permutations
from math import factorial
from single import clean, mask, subsets


def proof(n):
    h = frozenset(range(n))
    out = Counter()
    for l in range(n+1):
        for word in permutations(range(n), l):
            p = frozenset(enumerate(word))
            free = h.difference(word)
            negatives = frozenset((l, j) for j in free)
            for j in word:
                out[p | {(l, j)}, negatives] += 1
                negatives |= {(l, j)}
            out[p, negatives] += 1
            for t in subsets(free):
                if len(t) >= 2:
                    out[p | frozenset((l, j) for j in t), frozenset()] += (-1)**(len(t)+1)
    return clean(out)


def cost(n):
    return sum(factorial(n)//factorial(f)*(n-f+2**f-f)
               for f in range(n+1))


def test(n):
    f = proof(n)
    h = frozenset(range(n))
    assert len(f) == cost(n) <= (3*n+8)*factorial(n)
    assert all(abs(c) == 1 for c in f.values())
    assert max(len(p)+len(z) for p, z in f) == 2*n
    a = [0]*(1 << (n*(n+1))) if n <= 4 else None
    for (p, z), c in f.items():
        assert not p & z
        assert (any(all((i, j) in z for j in h) for i in range(n+1))
                or len(set(i for i, _ in p)) < len(p)
                or len(set(j for _, j in p)) < len(p))
        for k in range(n-1):
            def swap(s):
                return frozenset((i, 2*k+1-j if k <= j <= k+1 else j)
                                 for i, j in s)
            assert f[swap(p), swap(z)] == c
        if a is not None:
            x, y = mask(n, p), mask(n, z)
            u = y
            while u:
                a[x | u] += c*(-1)**u.bit_count()
                u = (u-1) & y
            a[x] += c
    if a is not None:
        assert a[0] == 1 and a.count(0) == len(a)-1
    print(n, 'cost', len(f), 'degree', 2*n, 'identity checked', a is not None)


if __name__ == "__main__":
    for n in range(1, 7):
        test(n)
    for n in range(1, 101):
        assert cost(n) <= (3*n+8)*factorial(n)
