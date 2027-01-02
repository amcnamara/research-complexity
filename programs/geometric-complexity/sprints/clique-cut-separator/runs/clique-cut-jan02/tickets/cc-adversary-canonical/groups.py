"""Exact finite tests for groups.md. Interpolations use no rounding."""
from itertools import combinations, product
from random import Random


def top(v,k):
    idx = sorted(range(len(v)), key=lambda i:(-v[i],i))
    t = v[idx[max(0,k-1)]]
    return set(idx[:k]),t


def check(v,I):
    chosen,t = top(v,len(I))
    left = sum(v[i] for i in chosen)-sum(v[i] for i in I)
    right = sum(max(0,t-x) if i in I else max(0,x-t) for i,x in enumerate(v))
    assert left == right >= 0
    return right


def threshold():
    count = 0
    for n in range(1,6):
        for a in product((-1,0,1), repeat=n):
            for mask in range(2**n):
                check(a,{i for i in range(n) if mask>>i&1})
                count += 1
    print("Order threshold identities",count)


def full():
    # Groups of three original labels at r=3. A negative reading on
    # arbitrary signed data is sufficient for the charge identity.
    rng = Random(20270102)
    r = 3
    labels = list(range(9))
    families = [labels[i:i+3] for i in (0,3,6)]
    edges = list(combinations(labels,2))
    cells = {}
    for edge in edges:
        cells.setdefault(tuple(i//3 for i in edge),[]).append(edge)

    def split(z):
        return (2*sum(z.values()),
                [-r*sum(w for e,w in z.items() if i in e) for i in labels],
                {e:r*(r-1)*w for e,w in z.items()})

    def layer(z,S):
        a,l,q = split(z)
        affine = a+sum(l[i] for i in S)
        base = a
        extra = 0
        for I in families:
            v = [-l[i] for i in I]
            sub = {j for j,i in enumerate(I) if i in S}
            chosen,_ = top(v,len(sub))
            base -= sum(v[i] for i in chosen)
            extra += check(v,sub)
        keys = set()
        for E in cells.values():
            k = sum(set(e) <= S for e in E)
            chosen,_ = top([q[e] for e in E],k)
            keys.update(E[i] for i in chosen)
        largest = sum(q[e] for e in keys)
        assert base + extra == affine
        assert largest >= sum(q[e] for e in edges if set(e) <= S)
        return affine,largest,base+largest,keys,q

    neg = tested = 0
    masks = list(combinations(labels,r))
    for _ in range(8):
        mixture = [(set(A),rng.randrange(1,4)) for A in rng.sample(masks,4)]
        x = {e:sum(w for A,w in mixture if set(e) <= A) for e in edges}
        y = {e:rng.randrange(-8,9) for e in edges}
        for bits in range(512):
            S = {i for i in labels if bits>>i&1}
            lx,ux,bx,I,qx = layer(x,S)
            ly,uy,_,_,qy = layer(y,S)
            assert bx >= 0
            surplus = 0
            for E in cells.values():
                sub = {i for i,e in enumerate(E) if e in I}
                surplus += check([qy[e] for e in E],sub)
            d = -ly-uy
            directed = lx-ly+sum(qx[e]-qy[e] for e in I)
            assert directed == lx+ux+d+surplus
            tested += 1
            if d > 0:
                assert directed >= d and lx+ux+surplus >= 0
                neg += 1
    assert neg > 0
    print("Counts, selected negative readings", tested, neg)


def same_part(q=4):
    # On these actual fixed-interaction readings it is the numerator
    # after differencing that survives every regrouping.
    tests = 0
    for a,b in product(range(2**q),repeat=2):
        j = (a&b).bit_count()
        if j > 1:
            continue
        g = (j-1)*(j-2)//2
        for beta in (2**10,2**128):
            for delta in (0,1):
                d = 2-delta
                score = beta*g+2
                excess = beta*g+delta
                assert score == d+excess
                assert (excess >= beta) == (j == 0)
                tests += 1
    print("Common-interaction differences", tests)


if __name__ == "__main__":
    threshold()
    full()
    same_part()
