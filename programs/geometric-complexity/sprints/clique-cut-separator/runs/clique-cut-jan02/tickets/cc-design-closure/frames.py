"""Exact checks for frames.md. Run with Python 3 and assertions enabled."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def root_test(s, m, h, z):
    """Nonnegative normalized pairs with degree identities. Edge keys sorted."""
    labels = range(len(h))
    diag = [Q(m, s) * x for x in h]
    if sum(diag) != m or not all(0 <= x <= 1 for x in diag):
        return False
    sq, sign = {}, {}
    for bit, ((i, j), x) in enumerate(z.items()):
        y = diag[i]*diag[j] - x*Q(m*(m-1), s*(s-1))
        if y < 0:
            return False
        sq[i, j] = sq[j, i] = y
        sign[i, j] = sign[j, i] = 1 << (bit+1)
    for i in labels:
        if sum(sq[i, j] for j in labels if i != j) != diag[i]*(1-diag[i]):
            return False

    pivots = {}
    for i, j in combinations(labels, 2):
        c = diag[i]+diag[j]-1
        terms = [(c*c*sq[i, j], sign[i, j] ^ int(c < 0))]
        terms.extend((sq[i, a]*sq[a, j], sign[i, a] ^ sign[a, j])
                     for a in labels if a not in (i, j))
        terms = sorted((v, e) for v, e in terms if v)
        if not terms:
            continue
        if len(terms) not in (2, 3):
            return False
        a, lead = terms.pop()
        b = terms[0][0]
        if len(terms) == 1:
            if a != b:
                return False
        else:
            c = terms[1][0]
            if a-b-c <= 0 or (a-b-c)**2 != 4*b*c:
                return False
        for _, other in terms:
            row = lead ^ other ^ 1
            while row > 1 and row.bit_length() in pivots:
                row ^= pivots[row.bit_length()]
            if row == 1:
                return False
            if row:
                pivots[row.bit_length()] = row
    return True


def accepts(s, h, z):
    return [m for m in range(s, len(h)+1) if root_test(s, m, h, z)]


def moments(law, labels):
    assert sum(law.values()) == 1
    return ([sum(p for a, p in law.items() if i in a) for i in labels],
            {(i, j): sum(p for a, p in law.items() if i in a and j in a)
             for i, j in combinations(labels, 2)})


def overlap():
    # Squared columns as independent categorical choices collide.
    assert 2*Q(1, 4)**2 == Q(1, 8)
    labels = range(18)
    blocks = [frozenset(range(i, i+4)) for i in (0, 4, 8)]
    choices = [[frozenset(x) for x in combinations(b, 2)] for b in blocks]

    def minor(b):
        if len(b) < 2:
            return Q(1, 2**len(b))
        if len(b) > 2:
            return Q(0)
        return Q(1, 4 if min(b)//2 == max(b)//2 else 8)

    def mass(a):
        return prod(minor(b & a) for b in blocks)

    law = {frozenset.union(*word): prod(map(minor, word)) for word in product(*choices)}
    h, z = moments(law, labels)
    assert accepts(6, h, z) == [6] and all(z[e] for e in combinations(range(12), 2))
    target = {0, 4, 8}
    for parity in (0, 1):
        alt = {a: 2*p for a, p in law.items() if len(a & target) % 2 == parity}
        assert len(alt) == 108 and moments(alt, labels) == (h, z)
        assert sum(p for a, p in alt.items() if a >= target) == Q(parity, 4)
    assert mass(target) == Q(1, 8)
    totals = defaultdict(Q)
    for a, p in law.items():
        for t in range(7):
            for prefix in combinations(a, t):
                totals[frozenset(prefix)] += p
    assert len(totals) == 11**3
    misses = 0
    for a, p in totals.items():
        assert mass(a) == p
        # Include terminal masks and all possible revealed sets.
        for b in blocks:
            if a & b:
                continue
            one = sum(totals.get(a | {i}, 0) for i in b)
            two = sum(totals.get(a | {i, j}, 0) for i, j in combinations(b, 2))
            assert one == 2*p and two == p and p-one+two == 0
            misses += int(bool(a))
    print(len(law), "masks,", len(totals), "positive prefixes,", misses, "nonempty miss ties")


def adversaries():
    h = [Q(3, 4)]*4
    z = {ij: Q(1, 2) for ij in combinations(range(4), 2)}
    assert root_test(3, 3, h, z)  # three terms per equation
    r = 5
    for scale in (4, 20, 120):
        eps, a = Q(1, 2**scale), Q(3, 2)
        b, aa = r-a, Q(1, 2)-eps/8
        ab = (r-1)*a-2*aa
        bb = comb(r, 2)-aa-ab
        z = {(i, j): aa/comb(r, 2) if j < r else
             bb/comb(2*r, 2) if i >= r else ab/(2*r*r)
             for i, j in combinations(range(3*r), 2)}
        h = [a/r]*r + [b/(2*r)]*(2*r)
        assert min(z.values()) > 0 and sum(z.values()) == comb(r, 2)
        assert 1-sum(h[:r])+sum(x for (i, j), x in z.items() if j < r) == -eps/8
        assert not accepts(r, h, z)
    for m in (17, 32, 302):
        h, z = Q(1, 2*m), Q(1, 4*m)
        assert z > h*h and z/h == Q(1, 2)
    print("Three-term signs, strict cases and mate covariance passed")


if __name__ == "__main__":
    for x, y in product((0, 1), repeat=2):
        assert max(0, x+y-1) == min(x, y) == x*y
    overlap()
    adversaries()
