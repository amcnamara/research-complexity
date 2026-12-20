"""Small exact controls for the projection and affine-coset probability bounds."""
from fractions import Fraction as F
from itertools import product


def spaces(bits):
    # RREF with first pivot at the least-significant nonzero bit.
    def extend(basis, free):
        V = {0}
        for vec in basis:
            V |= {x ^ vec for x in V}
        yield V
        for col in range(free,bits):
            bit = 1 << col
            for v in range(bit,1<<bits,2*bit):
                if not any(u & bit for u in basis):
                    yield from extend(basis+[v], col+1)
    # Earlier rows have zeros at later pivots. No row duplication.
    yield from extend([],0)


def project():
    mats = [sum(x << (2*j) for j,x in enumerate(v))
            for v in product((1,2,3),repeat=3)]
    def wt(x):
        return sum(bool(x&mask) for mask in (3,12,48))
    def dim(S):
        return len(S).bit_length()-1
    count = peeled = 0
    seen = set()
    for V in spaces(6):
        assert frozenset(V) not in seen
        seen.add(frozenset(V))
        score = lambda m: dim({v for v in V if v&m==v})-wt(m)
        m = max([0,3,12,15,48,51,60,63],key=score)
        W = {v & ~m for v in V}
        if m:
            peeled += 1
        assert wt(m) <= dim(V)
        assert all(dim({v for v in W if v&k==v})<=wt(k)
                   for k in (0,3,12,15,48,51,60,63))
        # Choose one linear functional per block. Sum of the two
        # coordinates is also allowed, so a choice may use both bits.
        def code(x,a):
            return sum((((x&a&mask).bit_count() % 2)<<i)
                       for i,mask in enumerate((3,12,48)))
        a = next(t for t in mats if len({code(x,t) for x in W})==len(W))
        assert all(code(x,a).bit_count()<=wt(x) for x in W)
        assert sum(F(1,4)**wt(v) for v in W)<=F(5,4)**dim(W)
        count += 1
    assert (count,peeled)==(2825,790)
    return count,peeled


def cosets():
    # Test every nonempty event on 3 bits and all 51 distinct affine subspaces.
    def chi(x,y):
        return 1-2*((x&y).bit_count()%2)
    vals = range(8)
    density = [1,4,2,3,3,2,1,8]  # sums to 24
    total = sum(density)
    hat = [sum(a*chi(x,y) for x,a in enumerate(density)) for y in vals]
    tests = tight = 0
    for V in spaces(3):
        peak = max(sum(hat[y]*chi(x,y) for y in V) for x in vals)
        assert peak == max(len(V)*sum(density[w] for w in vals
                             if all(chi(w^x,y)==1 for y in V)) for x in vals)
        for C in {frozenset(v^a for v in V) for a in vals}:
            for mask in range(1,256):
                E = [x for x in vals if mask>>x&1]
                z = sum(chi(x,y)*hat[y] for y in C for x in E)
                assert abs(z) <= len(E)*peak
                tight += abs(z)==len(E)*peak
                tests += 1
    assert total==24 and tests==51*255
    return tests,tight


if __name__=="__main__":
    print("subspaces and peelings",project())
    print("coset tests and equalities",cosets())
