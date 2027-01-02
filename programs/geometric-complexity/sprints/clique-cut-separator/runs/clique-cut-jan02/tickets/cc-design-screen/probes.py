"""Integer checks of the two kinds of conditional probes and of their domain limits."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def moments(words):
    h, z = Counter(), Counter()
    for a in words:
        h.update(a)
        z.update(combinations(sorted(a), 2))
    return len(words), h, z


def row(z, i, T):
    return sum(z[min(i, j), max(i, j)] for j in T if j != i)


def inside(z, T):
    return sum(z[e] for e in combinations(sorted(T), 2))


def cut(word, T):
    M, h, z = word
    return M-sum(h[i] for i in T)+inside(z, T)


def layered():
    # Average analytically by hit count for every layer, including endpoints.
    checks = 0
    for k, s in [(9, 3), (15, 5), (32, 4), (345, 115)]:
        for d in range(k+1):
            total, hit = 0, 0
            for j in range(s+1):
                ways = comb(s, j)*comb(k-s, d-j) if j <= d else 0
                total += ways*g(j)
                if j:
                    hit += ways*j*comb(j-1, 2)
            avg = 1-Q(s*d, k)+Q(comb(s, 2)*comb(d, 2), comb(k, 2))
            saved = Q(comb(s-1, 2)*comb(d, 3), comb(k, 3))
            assert total == avg*comb(k, d) and hit == saved*s*comb(k, d)
            checks += 1
    return checks


def fixture():
    # Four uniform groups. Some triples are deterministic and some pairs are zero.
    s, n = 4, 8
    groups = [set(range(i*n, (i+1)*n)) for i in range(s)]
    masks = [frozenset((a, n+b, 2*n+(a+b) % n, 3*n+(a+2*b) % n))
             for a, b in product(range(n), repeat=2)]
    return s, n, groups, masks


def aligned():
    s, n, groups, masks = fixture()
    M, h, z = moments(masks)
    labels = set.union(*groups)
    child = {i: moments([a-{i} for a in masks if i in a]) for i in labels}
    assert sum(c[0] for c in child.values()) == s*M
    assert all(row(z, i, {j}) == child[i][1][j] for i in labels for j in labels)
    assert all(sum(c[2][e] for c in child.values()) == (s-2)*z[e]
               for e in combinations(sorted(labels), 2))
    halves = pairs = strict = 0
    for i in labels:
        for group in groups:
            remaining = group-{i}
            for size in {len(remaining)//2, (len(remaining)+1)//2}:
                for T in combinations(sorted(remaining), size):
                    # First position misses only i. All remaining positions select T.
                    value = h[i]-row(z, i, T)+(s-2)*inside(z, T)
                    assert cut(child[i], T) == value
                    assert sum(g(len(a & set(T))) for a in masks if i in a) == value
                    assert 0 < (s-1)*sum(h[j] for j in T)-h[i] < M*s
                    strict += value > 0
                    halves += 1
    for G, H in combinations(groups, 2):
        for a, b in product(combinations(sorted(G), 3*n//4),
                            combinations(sorted(H), 3*n//4)):
            T = set(a+b)
            parent = cut((M, h, z), T)
            assert parent == sum(1 for mask in masks if T.isdisjoint(mask))
            assert s*parent == sum(cut(child[i], T) for i in labels-T)
            assert 2*sum(h[i] for i in T) == 3*M
            pairs += 1
    # Removing one entire reveal preserves lower bounds everywhere.
    # For a half test missing just that label the old charge is strictly positive.
    T = sorted(groups[1])[:4]
    assert cut(child[0], T) > 0
    assert sum(c[0] for i, c in child.items() if i) == s*M-h[0]
    return halves, strict, pairs


def rectangles():
    # A signed pair defect on two groups. Four partitions give sixteen tests.
    F = [[(i-2*j)**2-3*i-8*j for i in range(8)] for j in range(8)]
    total = sum(map(sum, F))
    count = 0
    for a, b in product(range(8), repeat=2):
        for omit, multiplicity in [(False, 1), (True, 9)]:
            parts = lambda shift: [[i for i in range(8) if (((i+shift) % 4 == t) != omit)]
                                   for t in range(4)]
            readings = [sum(F[i][j] for i in u for j in v)
                        for u, v in product(parts(a), parts(b))]
            assert sum(readings) == multiplicity*total
            count += len(readings)
    return count


def absolute_mass():
    # Even padding groups and a single central mass. Check the half coefficient
    # and full-union bound on all integer mask intersection sizes.
    checks = 0
    for n in (2, 4, 8, 12, 16):
        beta = Q(n-2, 4*(n-1))
        for a in range(6):
            for b in range(n+1):
                expected = (sum(comb(b, i)*comb(n-b, n//2-i)*g(a+i)
                                for i in range(n//2+1)) / Q(comb(n, n//2)))
                assert expected == g(a)+Q((a-1)*b, 2)+beta*comb(b, 2)
                assert 2*expected-g(a)+(1-2*beta)*comb(b, 2) == g(a+b)
                checks += 1
    return checks


if __name__ == '__main__':
    print('cardinality layers', layered())
    print('aligned halves, positive halves, synchronized rectangles', aligned())
    print('partition readings, half identities', rectangles(), absolute_mass())
