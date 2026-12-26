"""Exhaustive checks through six vertices, independent of asymptotic estimates."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, prod


def distributions(n):
    # Direct finite enumeration. Record all maximizing subsets so that the
    # forced-pair identity can be checked against consecutive layer means.
    edges = list(combinations(range(n), 2))
    pairs = [(1 << i) | (1 << j) for i, j in edges]
    bad = [sum(1 << j for j, uv in enumerate(pairs) if uv & z == uv)
           for z in range(1 << n)]
    forests, trees, total, forced = Counter(), Counter(), Counter(), Counter()
    exteriors = defaultdict(Counter)
    for g in range(1 << len(edges)):
        s = g.bit_count()
        free = [z for z in range(1 << n) if not bad[z] & g]
        a = max(z.bit_count() for z in free)
        necessary = (1 << n)-1
        for z in free:
            if z.bit_count() == a:
                necessary &= z
        total[s] += a
        forced[s] += comb(necessary.bit_count(), 2)

        # Peel off connected components by closing the current vertex set.
        rem, cyc, r, k, af = (1 << n)-1, 0, 0, 0, 0
        while rem:
            component = rem & -rem
            old = 0
            while old != component:
                old = component
                for j, uv in enumerate(pairs):
                    if g & (1 << j) and component & uv:
                        component |= uv
            sub = bad[component] & g
            if sub.bit_count() == component.bit_count()-1:
                k += 1
                r += component.bit_count()
                af += max(z.bit_count() for z in free if z & component == z)
            else:
                cyc |= sub
            rem ^= component
        exteriors[cyc, r, k][af] += 1
        if r == n:
            assert a == af and k == n-s
            forests[k, a] += 1
            if k == 1:
                trees[a] += 1
    Q = len(edges)
    for s in range(Q):
        assert (total[s]*(Q-s)-total[s+1]*(s+1)) == forced[s]
    assert sum(trees.values()) == (n**(n-2) if n > 1 else 1)
    return trees, forests, exteriors


def parts(n, atoms, index=0):
    if n == 0:
        yield []
        return
    for j in range(index, len(atoms)):
        h, a = atoms[j]
        if h > n:
            break
        for p in parts(n-h, atoms, j):
            yield [(h, a)]+p


def coefficient(n, counts):
    # Condition independent marked Poisson variables on vertices and
    # number of components. Suppress common exponential and tilt factors.
    out = Counter()
    for p in parts(n, sorted(counts)):
        factor = prod(F(counts[h, a], factorial(h))**m/factorial(m)
                      for (h, a), m in Counter(p).items())
        out[len(p), sum(a for h, a in p)] += factorial(n)*factor
    return out


def check():
    counts = {}
    distributions_by_size = [Counter({(0, 0): 1})]
    laws = 0
    for n in range(1, 7):
        trees, forests, exteriors = distributions(n)
        counts.update({(n, a): m for a, m in trees.items()})
        assert forests == coefficient(n, counts)
        distributions_by_size.append(forests)
        for (_, r, k), law in exteriors.items():
            expected = Counter({a: v for (t, a), v in distributions_by_size[r].items()
                                if t == k})
            assert law == expected
            laws += 1
    return laws, sum(sum(v.values()) for v in distributions_by_size[1:])


def bound():
    z = F(11, 50)
    v = F(1, 4)
    for j in [4, 5]:
        v += F(j**(j-2)*(j-3)**2, 2*factorial(j)) * z**(j-2)
    v += F(5, 2) * F(6**6, 2*factorial(6)) * z**4
    assert v < F(12, 25)
    # Elementary bounds used for the uniform size tail.
    assert sum(F(1, factorial(j)) for j in range(7))+F(8, 7*factorial(7)) < F(30, 11)
    for t, lower in [(F(12, 5), F(120, 11)), (F(9, 10), F(12, 5))]:
        assert sum(t**j/factorial(j) for j in range(10)) > lower
    return v


if __name__ == "__main__":
    print("conditional laws, forests", check())
    print("variance cap in two-vertex units", bound())
