"""Exact small cases for the mode pivots, permutation packing and payments."""
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in sorted(pivots):
            if v[i]:
                v = [x-v[i]*y for x,y in zip(v,pivots[i])]
        j = next((j for j,x in enumerate(v) if x), None)
        if j is not None:
            pivots[j] = [x/v[j] for x in v]
    return len(pivots)


def pivot_test():
    # Three free pivots on different chains, with an interfering second mode.
    count = 0
    for pos in product(range(3), repeat=3):
        pivot = tuple(3*i+p for i,p in enumerate(pos))
        rows = [[int(j == pivot[i]) if j in pivot else
                 ((2*i+3*j+1) % 7)-3 for j in range(18)] for i in range(3)]
        def read(bits):
            raw = [int(j < pos[i]+bits[i]) for i in range(3) for j in range(3)]
            raw += [0]*9
            return [sum(x*y for x,y in zip(r,raw)) for r in rows]
        off = read((0,0,0))
        for x,y in product(range(2), repeat=2):
            data = [x,y,x*y]
            z = read(data)
            assert z == [a+b for a,b in zip(data,off)]
            for u,v in ((1,0),(0,1),(1,1)):
                def eta(w):
                    return u*w[0]+v*w[1]-2*u*v*w[2]
                c = -1-eta(off)
                assert eta(z)+c == -(1-u*x-v*y)**2
                assert c*(3 if c >= 0 else -2) == max(c*h for h in range(-2,4))
                count += 1
    return count


def perm_rank(a,b):
    n = len(a)
    return rank([[int(x == k)-int(y == k) for k in range(n)]
                 for x,y in zip(a,b)])


def codes():
    count = 0
    for p,h in ((2,3),(3,2),(4,1),(5,1)):
        a = p*h
        terms = [1]
        for _ in range(h):
            for j in range(p):
                terms = [x+j*y for x,y in zip(terms+[0],[0]+terms)]
        observed = [0]*(a+1)
        for perm in product(permutations(range(p)), repeat=h):
            d = sum(perm_rank(range(p),t) for t in perm)
            observed[d] += 1
            count += 1
        assert observed == terms and sum(terms) == factorial(p)**h
        for r in range(a+1):
            assert terms[r] <= comb(a,r)*(p-1)**r
            assert sum(terms[:r+1]) <= 2**a*p**r
    return count


def payments():
    # A shared factorization of perturbed Hamming losses.
    # The example tests the incidence/rank step, not the extension hypothesis.
    pairs = 0
    readings = 0
    for p in (2,3,4):
        for a,b in product(permutations(range(p)), repeat=2):
            r = perm_rank(a,b)
            edges = [(j,x,y) for j,(x,y) in enumerate(zip(a,b)) if x != y]
            d = len(edges)
            common = {(j,x,y,u,v) for j,x,y in edges for u,v in product(range(2),repeat=2)}
            assert len(common) >= r
            # The same union of column slots serves all rows b.
            delta = []
            for word in product(range(2),repeat=p):
                z = {(j,x,y,word[x],word[y]) for j,x in enumerate(a)
                     for y in range(p) if y != x}
                paid = z & common
                assert len(paid) == d
                diffs = []
                for i in range(p):
                    def value(sign):
                        return sum(2+sign*(i == j)*(u-v) for j,x,y,u,v in paid)
                    gap = word[a[i]]-word[b[i]]
                    assert value(1) == 2*d+gap and value(-1) == 2*d-gap
                    diffs.append((value(1)-value(-1))//2)
                    readings += 2
                delta.append(diffs)
            assert rank(delta) == r
            pairs += 1
    return pairs,readings


if __name__ == "__main__":
    print("pivot scores",pivot_test(),"block permutations",codes())
    print("permutation pairs and side readings",payments())
