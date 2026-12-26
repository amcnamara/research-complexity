"""Test weighted comparisons under different markings and the first failed probes."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial, prod

from hierarchy import build, eligible
from fresh import scan
from queries import subsets


@cache
def coeff(k, a):
    if not a:
        return Q(1)
    x = next(eligible(a, k), None)
    if x is None:
        return Q(0)
    j = next(i for i in range(len(a)) if i not in x)
    left = list(a)
    s = left.pop(j)
    right = left.copy()
    if j:
        left[j-1] += s
    total = coeff(k, tuple(left))
    if j < len(right):
        right[j] += s
        total -= coeff(k, tuple(right))
    return total/s


def weighted(k, a):
    # v is coordinate zero, u is one. Require v to beat u only in the
    # second sum, with no assumption about the relative order coefficients.
    total = pair = Q(0)
    for pi in permutations(range(len(a))):
        value = coeff(k, tuple(a[i] for i in pi))
        total += value
        if pi.index(0) < pi.index(1):
            pair += value
    return total, pair


def escape():
    m, k, h, B = 63, 5, 32, 5
    count = 0
    for g in range(1, m-3*B+1):
        old = weighted(k, (B, g, B))
        new = weighted(k, (B, g, B, B))
        assert old == tuple(B*x for x in new)
        if g == h:
            assert new == (Q(1, h*B**3),)*2
            assert (g+B)*new[1] != B*new[0]
            print("failure of (23) at h", tuple(map(str, new)))
        count += 1
    print("old and ordered deficits vanish", count)


def projected(k, edges, A):
    # Work in comparison signs. Each outside sign flips at its center.
    total = Q(0)
    for pi in permutations(sorted(A)):
        pos = {x: i for i, x in enumerate(pi)}
        labels = {}
        sign = 1
        for x, y in edges:
            if x in A and y in A:
                if pos[x] > pos[y]:
                    sign *= -1
                continue
            if x not in A:
                x, y = y, x
                sign *= -1
            labels.setdefault(y, []).append(pos[x])
        terms = Counter({(1,)*len(A): sign})
        for flips in labels.values():
            new = Counter()
            for a, c in terms.items():
                d = (-1)**len(flips)*c
                new[a] += d
                for j in sorted(flips):
                    d *= -1
                    new[a[:j]+(a[j]+1,)+a[j+1:]] += 2*d
            terms = new
        total += sum(c*coeff(k, a) for a, c in terms.items())
    return total


def source_checks():
    m, k, K = 15, 3, 4
    v = 4
    other = m-5
    row = build(m, k, 1)[1]
    # Direct comparison under the one-row law at v. For each order of the
    # four other specified labels, count their slots on either side of v.
    # Include signs to j designated extra labels among the remaining ten.
    @cache
    def multiplicity(t, j):
        total = 0
        for (r,), weight in row.items():
            if not t <= r <= other+t:
                continue
            u = r-t
            extra = sum((-1)**w*comb(u, w)*comb(other-u, j-w) for w in range(j+1))
            total += (weight*comb(r, t)*comb(m-1-r, 4-t)*extra
                      * factorial(j)*factorial(other-j))
        return total

    count = omit = high = 0
    for f in subsets(list(combinations(range(4), 2))):
        source = 0
        for links in subsets(list(range(4))):
            fixed = list(f)+[(v, x) for x in links]
            signs = [0]*5
            for pi in permutations(range(4)):
                pos = {x: i for i, x in enumerate(pi)}
                internal = prod(1 if pos[x] < pos[y] else -1 for x, y in f)
                for t in range(5):
                    signs[t] += internal*(-1)**len(links.intersection(pi[:t]))
            for j in range(other+1):
                edges = fixed+[(v, x) for x in range(5, 5+j)]
                mask = {tuple(sorted(e)) for e in edges}
                A = scan(tuple(range(m)), mask)[2]
                assert len(A) <= K
                omit += v not in A
                high += len(A) > k
                one = sum(s*multiplicity(t, j) for t, s in enumerate(signs))
                actual = projected(k, edges, A)
                assert actual*factorial(m) == one
                source += comb(other, j)*actual
                count += 1
        assert source == 0
    print("source cases, source omitted, above k", count, omit, high)


if __name__ == "__main__":
    escape()
    source_checks()
