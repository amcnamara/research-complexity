"""Exhaustive small binary laws, with no simulation. Run with Python 3.12."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


@cache
def masks(n):
    # One bit per subset S. A nonzero word w rules out the S avoiding w.
    size = [0]*(n+1)
    hits = [0]*(1 << n)
    for s in range(1 << n):
        size[s.bit_count()] |= 1 << s
        for w in range(1, 1 << n):
            if s & w:
                hits[w] |= 1 << s
    return size, hits


def spaces(n, k):
    # Generate each k-dimensional binary subspace of length n once by
    # pivot positions and free entries to the right of each leading 1.
    for pivots in combinations(range(n), k):
        choices = []
        for i in pivots:
            values = [1 << i]
            for j in range(i+1, n):
                if j not in pivots:
                    values += [v | (1 << j) for v in values]
            choices.append(values)
        for basis in product(*choices):
            words = [0]
            for v in basis:
                words += [u ^ v for u in words]
            yield words[1:]


@cache
def full(k, m):
    return prod((1 << m)-(1 << i) for i in range(k)) if k <= m else 0


@cache
def ranks(k, c):
    # Count c-row arrays by adding one random row at a time.
    if not c:
        return (1,)+(0,)*k
    counts = [0]*(k+1)
    for r, count in enumerate(ranks(k, c-1)):
        counts[r] += count << r
        if r < k:
            counts[r+1] += count*((1 << k)-(1 << r))
    assert sum(counts) == 1 << (k*c) and counts[k] == full(k, c)
    return tuple(counts)


@cache
def profiles(n, k):
    size, hits = masks(n)
    result = Counter()
    for words in spaces(n, k):
        accepted = (1 << (1 << n))-1
        for w in words:
            accepted &= hits[w]
        result[tuple((accepted & a).bit_count() for a in size)] += 1
    assert sum(result.values())*full(k, k) == full(k, n)
    return result


def compare(n, k, counts):
    total = prod(comb(n, m) for m in counts)
    shared = full(k, k)*sum(h*prod(a[m] for m in counts)
                            for a, h in profiles(n, k).items())
    shared = Fraction(shared, total << (k*n))

    # G[j] counts tuples containing a particular j-set in every subset.
    g = [prod(comb(n-j, m-j) for m in counts) for j in range(min(counts)+1)]
    hist = [comb(n, c)*sum((-1)**(j-c)*comb(n-c, j-c)*g[j]
                           for j in range(c, len(g))) for c in range(len(g))]
    assert min(hist) >= 0 and sum(hist) == total

    other = 0
    for c, weight in enumerate(hist):
        if not weight:
            continue
        good = sum(number*prod(full(k-r, m-c) << (r*(m-c)) for m in counts)
                   for r, number in enumerate(ranks(k, c)) if number)
        # Bring every count to the same binary denominator.
        other += (weight*good) << (k*c*(len(counts)-1))
    return shared, Fraction(other, total << (k*sum(counts)))


def four_vertices():
    # In dimension two, a successful edge needs two distinct nonzero colors.
    assignments = Counter()
    moments = 0
    for x in product(range(4), repeat=4):
        def edge(i, j):
            return x[i] != 0 and x[j] != 0 and x[i] != x[j]
        if all(edge(i, j) for i in (0, 1) for j in (2, 3)):
            assignments[edge(0, 1), edge(2, 3)] += 1
        moments += sum(edge(i, j) for i, j in combinations(range(4), 2))**6
    assert assignments == {(True, False): 6, (False, True): 6, (False, False): 6}
    a, b = compare(4, 2, (2,)*6)
    assert a == Fraction(moments, 4**4 * 6**6)
    common_two, common_one = 6, 4*(3**6-3)
    assert b == (common_two*Fraction(3, 8) + common_one*Fraction(3, 4)*Fraction(1, 2)**6
                 + (6**6-common_one-common_two)*Fraction(3, 8)**6) / 6**6
    print("four positions, six independent edge draws", a, b, "difference", a-b)


def check():
    cases = strict = equal = 0
    for n in range(1, 9):
        for k in range(1, n+1):
            for ell in range(1, 9):
                for counts in combinations_with_replacement(range(k, n+1), ell):
                    a, b = compare(n, k, counts)
                    assert 0 < b <= a <= 1, (n, k, counts, a, b)
                    if ell <= 2 or counts[0] == n:
                        assert a == b
                    cases += 1
                    equal += a == b
                    strict += a > b
    print("nontrivial-size inputs, equal, strict", cases, equal, strict)


if __name__ == "__main__":
    four_vertices()
    check()
