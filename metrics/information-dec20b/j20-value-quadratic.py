"""Exact small controls for pooled quadratic statistical measurements."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()-1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def monomial(a,b):
    return (1<<a)|(1<<b)


def polar(q,d):
    return [sum(t^(1<<j) for t in q if t.bit_count()==2 and t>>j&1)
            for j in range(d)]


def sign(q,x):
    return (-1)**sum(x&t==t for t in q)


def signs():
    # All pairs of 2-bit records, with a score on each.
    blocks = [{3},{12}]
    terms = [1,2,4,8] + [monomial(a,b) for a,b in combinations(range(4),2)]
    X = list(range(16))
    tests = 0
    for mask in range(1<<len(terms)):
        q = {t for j,t in enumerate(terms) if mask>>j&1}
        r = rank(polar(q,4))
        z = sum(sign(q,x) for x in X)
        assert z*z*(1<<r) <= 256
        for pivot in range(4):
            # Count restrictions after fixing a subset of the records.
            active = sum(3<<(2*j) for j in range(2) if pivot>>j&1)
            rows = polar(q,4)
            rr = rank(row&active for j,row in enumerate(rows) if active>>j&1)
            fixed = 15^active
            for y in X:
                if y&active:
                    continue
                A = [x for x in X if x&fixed==y]
                assert sum(sign(q,x) for x in A)**2*(1<<rr)<=len(A)**2
                tests += 1
        # Exact shifted expansion of the unnormalized likelihood.
        lhs = sum(sign(q,x)*prod(2+sign(f,x) for f in blocks) for x in X)
        rhs = 0
        for s in range(4):
            shifted = q.copy()
            for j,f in enumerate(blocks):
                if s>>j&1:
                    shifted ^= f
            rhs += (1<<(2-s.bit_count())) * sum(sign(shifted,x) for x in X)
        assert lhs == rhs
    return tests


def packed():
    # Four assigned pairs in each record. Enumerate shifts on several supports.
    n,m = 4,3
    perms = list(permutations(range(n)))
    mats = [[1<<j for j in perm] for perm in perms]
    count = 0
    for a,b in combinations(mats,2):
        for s,t in product(range(1<<m), repeat=2):
            if not (s or t):
                continue
            rows = []
            for j in range(m):
                rows.extend(((x*((s>>j)&1))^(y*((t>>j)&1)))<<(j*n)
                            for x,y in zip(a,b))
            # Distinct permutations differ in at least two entries.
            assert rank(rows) >= (s|t).bit_count()
            count += 1
    # The same support on three selected, independent assignments has
    # rank equal to the sum of the separate nonzero block ranks.
    A = [mats[0],mats[1],mats[2]]
    shifts = set()
    for ss in product(range(1<<m),repeat=3):
        cols = tuple(tuple((x*((ss[0]>>j)&1))^(y*((ss[1]>>j)&1))^
                           (z*((ss[2]>>j)&1)) for x,y,z in zip(*A))
                     for j in range(m))
        assert sum(map(rank,cols)) >= (ss[0]|ss[1]|ss[2]).bit_count()
        shifts.add(cols)
    assert len(shifts)==512
    return count,len(shifts)


def failure_of_single_queries():
    # On two assigned pairs the exact centered score is f-E f.
    # Half of a parity is seen at two replies through an independent mask.
    n = 2
    f = {monomial(0,2),monomial(1,3)}
    g = {monomial(0,3),monomial(1,2)}
    h = {16}
    X = range(32)
    def avg(t,q):
        return sum((1+(sign(t,x)-F(1,4))/2)*sign(q,x) for x in X)/32
    assert avg(f,h)==avg(g,h)==avg(f,f^h)==avg(g,f^h)==0
    assert avg(f,f)>avg(g,f)
    return avg(f,f),avg(g,f)


if __name__=="__main__":
    print("slices",signs())
    print("assignment shifts and distinct tuple sums",packed())
    print("individual means zero, paired",failure_of_single_queries())
