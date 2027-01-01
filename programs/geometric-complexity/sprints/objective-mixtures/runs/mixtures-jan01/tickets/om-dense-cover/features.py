"""Finite identities for the common third-label test. No optimization."""
from itertools import combinations, permutations, product
from math import comb


def config(d):
    # Use d distinct knots for the first tensor argument and 2d-1
    # for the second. All occurrences below have distinct labels.
    n = 2*d-1
    knots = list(range(d))
    def u(x):
        return tuple(x**i for i in knots)
    def tensor(x,y):
        a,b = u(x),u(y)
        z = a+tuple(a[i]*b[j]-a[j]*b[i] for i,j in combinations(knots,2))
        return tuple(h*v for h in z for v in b)
    def lag(size,x,i):
        if x < size:
            return int(i == x)
        return (-1)**(size-1-i)*comb(x,i)*comb(x-i-1,size-i-1)
    # Six earlier bases, then three stages of disjoint pairs and a final pair.
    groups = [[(x,x) for x in knots], list(product(knots,range(n))),
              [(x,x) for x in knots], [(n+1,n+2)]]
    labels = [*knots]*6+[x for group in groups for pair in group for x in pair]
    # An extra independent coordinate at just one label is zero everywhere
    # else. A first failed attempt to take six bases discards this label
    # together with one basis of the ordinary coordinates.
    labels = [None]+knots+labels
    assert labels[1+d:1+7*d] == knots*6
    assert len(labels) == 1+7*d+2*(2*d+d*n+1)
    # After the first stage, each later feature is a combination of pair
    # sums using coefficients L_i/2. Repeat for the third stage.
    for x in range(n+3):
        L = [lag(d,x,i) for i in knots]
        assert sum(L) == 1
        assert tuple(sum(L[i]*u(i)[j] for i in knots) for j in knots) == u(x)
    selected = {(i,j):tensor(i,j) for i,j in groups[1]}
    tests = 0
    for x,y in product(range(n+3),repeat=2):
        recon = [0]*len(selected[0,0])
        for (i,j),val in selected.items():
            c = lag(d,x,i)*lag(n,y,j)
            for h,r in enumerate(val):
                recon[h] += c*r
        assert tuple(recon) == tensor(x,y)
        tests += 1
    return tests


def cyclic():
    # Check the off-diagonal extension on a basis and 15 more labels
    # with nonconstant row values. The first three label vectors are
    # the coordinate basis. All coordinate sums are one.
    labels = range(18)
    u = [(1,0,0),(0,1,0),(0,0,1)]*3
    u += [(i,i*i,1-i-i*i) for i in range(-4,5)]
    def F(i,v,w):
        return sum(((i+3)*(a+2)+(b+5)*i*i)*(v[a]*w[b]-v[b]*w[a])
                   for a,b in combinations(range(3),2))
    def g(i,j,k):
        assert i != j
        return F(i,u[j],u[k])+F(j,u[i],u[k])
    def G(i,j,k):
        return -sum(u[k][b]*g(i,b,j) for b in range(3))
    def symmetric(i,j,k):
        return G(i,j,k)+G(i,k,j)  # twice the symmetric part
    def T(i,j,k):
        return -sum(u[j][b-3]*u[k][c-6]*(symmetric(b,i,c)+symmetric(c,i,b))
                    for b in range(3,6) for c in range(6,9))
    def corrected(i,j,k):
        return 6*G(i,j,k)-3*symmetric(i,j,k)+T(j,i,k)-T(k,i,j)
    for i,j,k in combinations(labels,3):
        assert g(i,j,k)+g(j,k,i)+g(k,i,j) == 0
    tests = 0
    for i,j,k in product(range(9,18), repeat=3):
        assert T(i,j,k) == symmetric(i,j,k)
        assert corrected(i,j,k) == -corrected(i,k,j)
        if i != j:
            assert corrected(i,j,k)+corrected(j,i,k) == 6*g(i,j,k)
        tests += 1
    return comb(len(labels),3), tests


def full_coordinates():
    # A positive control with one indicator function per label.
    # At triangle i,j,k use one third of the deficit at each pair.
    tests = 0
    n = 8
    labels = range(n)
    def matchings(rem):
        if not rem:
            yield set()
        else:
            i,*others = rem
            for j in others:
                for rest in matchings([x for x in others if x != j]):
                    yield rest | {(i,j)}
    for pairs in matchings(labels):
        def slack(i,j,k):
            return 1-sum(e in pairs for e in combinations(sorted((i,j,k)),2))
        for t in combinations(labels,3):
            factors = [slack(i,j,k) for i,j,k in permutations(t) if i < j]
            assert min(factors) >= 0
            assert sum(factors) == 3*slack(*t)
            tests += 1
    return tests


if __name__ == "__main__":
    print("ordered tensor incidences:", sum(config(d) for d in range(1,7)))
    print("cyclic and corrected triples:", *cyclic())
    print("full-coordinate triple checks:", full_coordinates())
