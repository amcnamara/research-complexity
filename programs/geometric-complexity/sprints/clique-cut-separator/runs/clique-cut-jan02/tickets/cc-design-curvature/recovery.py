"""Rare cells and payments. Exact tests of calibration, count recovery and swaps."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random

from paid import cost, decode, encoding


def example(m, p):
    s = m*p
    cells = [frozenset(range(i*p, (i+1)*p)) for i in range(m)]
    markers = frozenset(range(s, 2*s))
    fill = frozenset(range(2*s, 3*s))
    pairs, cross = Counter(), Counter()
    W = 2*s**5 + m
    base = Q(0)
    patterns = [(C, 1) for C in cells]
    patterns.extend(((i,), s**4) for i in markers)
    patterns.extend(((i, s+(i+1) % s), s**4) for i in markers)
    for A, a in patterns:
        for e in combinations(sorted(A), 2):
            pairs[e] += a
        j = s-len(A)
        for i in A:
            cross[i] += Q(a*j, s)
        base += Q(a*j*(j-1), s*(s-1))
    for i in range(2*s):
        for f in fill:
            pairs[i, f] = cross[i]
    for e in combinations(sorted(fill), 2):
        pairs[e] = base
    rho = Q(1, s**16)
    uniform = Q(s-1, 3*(3*s-1))
    z = {e: (1-rho)*Q(pairs[e], W)+rho*uniform for e in combinations(range(3*s), 2)}
    assert min(z.values()) > 0
    data = decode(s, encoding(z, 2**97+7))
    assert not data[3] & set(range(s))
    scale = Q(W, 1-rho)
    eps = scale*rho*s**2

    def noise(t):
        return scale*rho*(1-Q(s+t, 3)+comb(s+t, 2)*uniform)

    def check(X):
        t = len(X)
        expected = noise(t)
        assert 0 < expected <= eps
        for C in cells:
            j = len(X & C)
            expected += (j-1)*(j-2)//2
        assert scale*cost(data, markers | X)/data[0] == expected
        mean = sum(data[1][i] for i in (markers | X))/data[0]
        assert Q(7, 5) < mean < Q(8, 5)
        return expected

    return cells, check, noise, eps


def calibrate(m, p):
    cells, check, noise, eps = example(m, p)
    s = m*p
    anchors = frozenset(min(A) for A in cells)
    all_options = frozenset(range(s))
    ties = {anchors}
    for C in cells:
        a = min(C)
        for v in C-{a}:
            ties.update([anchors-{a} | {v}, anchors | {v}])
        b = a+1
        for w in all_options-C:
            other = w//p*p
            rest = anchors-{a, other} | {b, other+int(w == other)}
            ties.update([rest, rest | {a}, rest | {w}, rest | {a, w}])
    assert all(0 <= check(U) <= eps for U in ties)
    assert all(check(anchors-{a}) >= 1 for a in anchors)
    E = sum(noise(len(U)) for U in ties)/m
    unit = 1+noise(m-1)/m
    assert 4*(2*s+1)*len(ties)*eps < Q(1, 2)
    assert 4*(2*s+1)*E < unit
    # The i-th quadratic is the cell cost plus a share of dense
    # perturbation. Its insertion difference must determine the count.
    free = sorted(all_options-anchors)
    trials = 0
    for t in range(len(free)+1):
        diff = (noise(t+1)-noise(t))/m
        for subset in combinations(free, t):
            U = set(subset)
            for C in cells:
                n = len(U & C)
                gain = n-1+diff
                assert abs(gain-unit*(n-1)) <= (2*s+1)*E
                assert round(1+gain/unit) == n
                trials += 1
    return len(ties), trials


def leaf_bound(m, p, probes):
    assert 2*probes < p-1
    count = 0
    for words in product(range(p), repeat=m):
        if sum(words) < m*(p-1-2*probes):
            continue
        a = prod(comb(u, u//2) for u in words)
        assert a**2*prod(u+1 for u in words) <= 4**sum(words)
        assert prod(u+1 for u in words)**(p-1) >= p**sum(words)
        count += 1
    return count


def swaps(m, p, t, q):
    assert p > t and m > q*(t+1)
    cells, check, noise, eps = example(m, p)
    rng = Random(6244)
    tests = 0
    for _ in range(20):
        labels = [rng.randrange(q) for _ in range(m*p)]
        sources = [{v//p for v in range(m*p) if labels[v] == c} for c in range(q)]
        rich = {v for v in range(m*p) if len(sources[labels[v]]) >= t+2}
        i = next(i for i, C in enumerate(cells) if len(rich & C) > t)
        used = {i}
        switches = []
        for v in sorted(cells[i] & rich)[:t+1]:
            donor = min(sources[labels[v]]-used)
            w = min(u for u in cells[donor] if labels[u] == labels[v])
            switches.append({v, w})
            used.add(donor)
        X = set()
        for j, C in enumerate(cells):
            if j == i:
                continue
            X.update(C & set.union(*switches))
            X.add(min(C-X))
        assert check(X) >= 1
        for S in switches:
            assert 0 <= check(X ^ S) <= eps
            assert Counter(labels[v] for v in X ^ S) == Counter(labels[v] for v in X)
        for probes in combinations(range(m*p), t):
            assert any(not S.intersection(probes) for S in switches)
            tests += 1
    return tests


if __name__ == '__main__':
    print('calibration ties and insertions', calibrate(3, 4), calibrate(3, 6))
    print('remaining bit profiles', [leaf_bound(4, p, t) for p, t in [(5, 1), (8, 2), (11, 4)]])
    print('disjoint swap checks', swaps(7, 4, 2, 2))
