"""Exact finite checks of character extension and local rank accounting.

The exhaustive part uses every pair of nested linear spaces of length five.
Weight, translation and linear dependence are computed in the binary cube.
"""

from collections import Counter
from itertools import combinations
from random import Random


def span(gens):
    s = {0}
    for v in gens:
        s.update([u ^ v for u in s])
    return frozenset(s)


def spaces(n):
    level = {frozenset([0])}
    while level:
        yield from level
        level = {span((*w, v)) for w in level for v in range(1, 1 << n) if v not in w}


def union(w, t):
    mask = 0
    for u in w:
        if u.bit_count() <= t:
            mask |= u
    return mask


def annihilator(w, n):
    return [v for v in range(1 << n) if all(dot(v, k) == 0 for k in w)]


def dot(x, y):
    return (x & y).bit_count() & 1


def check_short_equations():
    n = 5
    all_w = list(spaces(n))
    assert len(all_w) == 374
    counts = Counter()
    for w in all_w:
        a = len(w).bit_length() - 1
        cspace = annihilator(w, n)
        assert len(cspace) == 1 << (n-a)
        for d in (1, 2):
            labels = [s for s in range(1 << n) if s.bit_count() <= d]
            bad = 0
            for x, y in combinations(labels, 2):
                same = all(dot(x, u) == dot(y, u) for u in cspace)
                assert same == ((x ^ y) in w)
                if same:
                    bad |= x ^ y
            assert bad == union(w, 2*d)
            for z in all_w:
                if not w <= z:
                    continue
                c = len(z).bit_length()-1-a
                if c > 2:
                    continue
                j = union(w, 2*d*(c+1))
                assert j.bit_count() <= 2*d*(c+1)*a
                assert (union(z, 2*d) & ~j).bit_count() <= 2*d*c
                counts[c] += 1
            for i in range(n):
                z = span((*w, 1 << i))
                j = union(w, 2*d+1)
                assert union(z, 2*d) & ~(j | (1 << i)) == 0
                counts['raw'] += 1
    print('nested equation tests by added codimension and raw tests', dict(counts))
    w, z = span([15]), span([15, 3])
    poly = lambda x: sum((1-2*(i % 2))*((x >> i) & 1) for i in range(4))
    assert union(w, 2) == 0 and union(z, 2) == 15
    assert all(poly(x) == 0 for x in annihilator(z, 4))
    assert all(poly(1 << i) for i in range(4))


def check_batches():
    rng = Random(213)
    tests = 0
    for m in range(2, 60):
        diag = [{(i, (i+j) % m) for i in range(m)} for j in range(m)]
        assert len(set.union(*diag)) == m*m
        for d in range(1, 5):
            for a in (0, 1, m, m*m//(8*d), m*m//2):
                bad = (2*d+1)*a
                k = max(1, (2*bad+m-1)//m)
                for start in range(0, m-k+1, k):
                    batch = diag[start:start+k]
                    dead = set(rng.sample(sorted(set.union(*batch)), bad))
                    matching = max((x-dead for x in batch), key=len)
                    assert 2*len(matching) >= m
                    assert all(len(set(coords)) == len(matching) for coords in zip(*matching))
                    tests += 1
    print('cyclic batches', tests)


if __name__ == '__main__':
    check_short_equations()
    check_batches()
