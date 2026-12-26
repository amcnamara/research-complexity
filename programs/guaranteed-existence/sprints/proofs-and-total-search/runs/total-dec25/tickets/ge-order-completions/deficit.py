"""Direct disjoint-star and overlapping winner checks at tight row widths."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, perm, prod

from completions import ranks
from gaps import ordinary, split


def wins(m, laws):
    @cache
    def evaluate(h):
        # Assign each marked center its rank and count slots for its leaves
        # starting from the last center, without using normalized gaps.
        if not h:
            return Q(1)
        total = 0
        for order in permutations(h):
            for row, w in laws[len(h)].items():
                count = 1
                used = 0
                for i, z in zip(reversed(row), reversed(order)):
                    count *= perm(max(0, m-1-i-used), z)
                    used += 1+z
                total += w*count
        return Q(total, perm(m, len(h)+sum(h)))

    return lambda h: evaluate(tuple(sorted(h)))


def stars():
    m, t, b = 31, 2, 4
    laws = []
    for law in ranks(m, 4, 2):
        laws.append(law)
        if len(laws) == t+2:
            break
    value = wins(m, laws)
    cases = positive = 0
    for h in combinations_with_replacement(range(15), 2):
        for j in range(15-sum(h)):
            d = value(h) - (1+j)*value(h+(j,))
            expected = (prod(Q(1, a+1) for a in h) if min(*h, j) >= b else 0)
            assert d == expected
            cases += 1
            positive += d > 0
    assert 4*(t*b+b) <= 7*t*b
    assert value((4, 4))-5*value((4, 4, 4)) == Q(1, 25)
    print("window cases, positive", cases, positive)
    # Further counts are allowed in the forgetting step with no restriction.
    for j in range(4):
        for z in (13, 17, 21, 25):
            assert (1+j)*value((z, 0, j)) == value((z, 0))


def overlap():
    m, b = 15, 4
    _, one, two, _ = list(ranks(m, 3, 2))
    passed, changed = 0, []
    for i in range(m):
        # One entire marked row is fixed. Only the earliest occupied gap
        # matters. Any extra literals in that row are already determined.
        for start, g in ((0, i), (i+1, m-1-i)):
            for h in range(1, g+1):
                count = sum(two.get(tuple(sorted((i, start+j))), 0)*comb(g-1-j, h-1)
                            for j in range(g))
                base = one.get((i,), 0)*comb(g, h)
                if h <= b:
                    assert count == base
                    passed += 1
                elif count != base:
                    changed.append(h)
    assert min(changed) == b+1
    print("overlap below threshold, first failure", passed, min(changed))


def alter():
    # Keep all required congruences but change one *covered* free coefficient.
    m = 15
    laws = [{(): 1}]
    poly = {(m,): 1}
    for t, width in enumerate((8, 4, 2), 1):
        pieces = [split(poly, i, width) for i in range(1, t+1)]
        poly = {}
        for a in set().union(*pieces):
            p = {terms.get(a, 0) for i, terms in enumerate(pieces, 1) if a[i] < width}
            assert len(p) == 1
            poly[a] = p.pop()
        if t == 2:
            alpha = (5, 4, 4)
            assert alpha not in poly
            poly[alpha] = Q(factorial(m), 2*25*prod(map(factorial, alpha)))
        law = ordinary(poly)
        assert all(row[0] >= width-1 for row in law)
        assert sum(law.values()) == comb(m, t)
        laws.append(law)
    orig, new = (wins(m, x) for x in (list(ranks(m, 3, 2)), laws))
    d = [f((4,))-5*f((4, 4)) for f in (orig, new)]
    assert d == [Q(1, 5), 0]
    print("deficit with canonical/changed row law", *d)


def tail():
    # Average over every assignment of the N unmarked tail labels.
    # The exterior center wins its J assigned leaves with chance 1/(1+J).
    ncases = 0
    for N, d in product(range(7), range(1, 4)):
        for p in (Q(1, 9), Q(1, d)):
            direct = Q(0)
            for roles in product(range(d+1), repeat=N):
                z = roles.count(0)
                weight = (1-d*p)**z*p**(N-z)
                direct += weight/prod(1+roles.count(i) for i in range(1, d+1))
            integral = sum((-1)**i*comb(d, i)*(1-i*p)**(N+d) for i in range(d+1))
            bound = 1/(p**d*perm(N+d, d))
            assert direct == integral*bound <= bound
            ncases += 1
    print("tail cases", ncases)


if __name__ == "__main__":
    stars()
    overlap()
    alter()
    tail()
