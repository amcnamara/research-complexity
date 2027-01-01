"""Exact scalar checks on two prescribed tight layers of the direct mixture."""

from itertools import combinations
from collections import Counter
from fractions import Fraction as Q


def layer(v, second):
    moments = Counter()
    total = 0
    for a in combinations(range(9), 3):
        hits = len(v.intersection(a))
        if hits in (1, 2):
            weight = 1 if hits == 1 else second
            total += weight
            for e in combinations(a, 2):
                moments[e] += weight
    return moments, total


def dot(b, v):
    return sum(q * v[e] for e, q in b.items())


def checks():
    v = frozenset(range(4))
    a, na = layer(v, 1)
    b, nb = layer(v, 2)
    assert len(a) == len(b) == 36
    assert (na, nb) == (70, 100)
    first = {e: a[e]-4 for e in a}
    second = {e: 3*(b[e]-4)-6*first[e] for e in a}
    assert set(first.values()) == {0, 1, 3}
    assert set(second.values()) == {0, 12}
    ratio = 10**80
    norm = na*ratio + nb
    w = {e: Q(a[e]*ratio+b[e], norm) for e in a}
    p = min(w.values())
    d = {e: x-p for e, x in w.items()}
    r = {e: 3*x-max(d.values())*first[e] for e, x in d.items()}
    a1, a2 = max(d.values()), max(map(abs, r.values()))
    assert p == Q(4*ratio+4, norm) > 0
    assert a1 == Q(3*ratio+6, norm) and a2 == Q(12, norm)
    assert all(12*r[e] == a2*second[e] for e in r)
    h = 36**4
    assert a1 > 10**60*a2 and 2*h*a2 < a1
    strict = later = tied = 0
    # A second version mixes in all triples inside V at the small scale.
    c, nc = Counter(a), na
    c.update(b)
    nc += nb
    for triple in combinations(sorted(v), 3):
        c.update(combinations(triple, 2))
        nc += 1
    other = {e: 3*(c[e]-8)-9*first[e] for e in a}
    assert set(other.values()) == {0, 18}
    nw = {e: Q(a[e]*ratio+c[e], na*ratio+nc) for e in a}
    other_scale = Q(18, na*ratio+nc)
    for size in range(10):
        for wset in combinations(range(9), size):
            coef = {(i, j): 2 - 3*((i in wset)+(j in wset))
                    + 6*((i in wset) and (j in wset)) for i, j in a}
            mass = sum(coef.values())
            assert 0 < mass <= h
            # Prescribed digits from the fixed V contact. These also test
            # dominance for every other cardinality without choosing any word.
            s1, s2 = 4*mass, -12*mass
            p1 = 3*mass*p - a1*s1
            assert -h*a2 <= p1 == -mass*a2 < 0
            assert 12*p1 - a2*s2 == 0
            assert p1 + dot(coef, r) + a1*(s1 + dot(coef, first)) == 3*dot(coef, w)
            if s1 > -dot(coef, first):
                strict += 1
                assert 3*dot(coef, w) >= a1-2*h*a2 > 0
            else:
                assert s1 == -dot(coef, first)
                assert a2*(s2+dot(coef, second)) == 36*dot(coef, w)
                assert s2 >= -dot(coef, second)
                if s2 > -dot(coef, second):
                    later += 1
                else:
                    tied += 1
                    assert set(wset) in (v, set(range(9))-v) and dot(coef, w) == 0
                    assert 54*dot(coef, nw) == other_scale*(s2+dot(coef, other)) > 0
                    later += 1
            # With no charge for the error, the actual first witness could
            # be below its integer. The charged remainder closes that gap.
            assert 3*mass*p/a1 < s1 <= (3*mass*p+h*a2)/a1
            assert (3*mass*p+h*a2)/a1 < s1+Q(1,2)
            assert 12*p1/a2 == s2
    print('first strict, late perturbation strict, original equality', strict, later, tied)


if __name__ == '__main__':
    checks()
