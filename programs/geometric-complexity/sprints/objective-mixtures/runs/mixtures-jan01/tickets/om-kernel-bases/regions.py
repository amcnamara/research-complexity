"""Exact contact and guard calculations at a small direct mask layer.

This tests the identities. The simultaneous strict word margins at large l,
the stability neighborhood and the input body's cells are hand arguments.
"""

from fractions import Fraction as F
from itertools import combinations, product

from marker import g, beta

l, r = 5, 24
k = 3*r
a, b, u, v = range(4*l, 4*l+4)
pool = tuple(range(4*l+4, k))
delta, theta = F(1, 512), F(1, 256)
eta = rho = delta/2**100
base = (1-delta)*(beta(l)-eta)
signs = tuple(product((-1, 1), repeat=l))
keys = tuple((i, j) for i in range(k) for j in range(i, k))


def at(w, i, j):
    return w[min(i, j), max(i, j)]


def mix(w, z, p):
    return {ij: (1-p)*w[ij]+p*z[ij] for ij in keys}


def check_layer(w):
    for i in range(k):
        assert (r-1)*w[i, i] == sum(at(w, i, j) for j in range(k) if j != i)
    assert sum(w[i, i] for i in range(k)) == r


def mask(selected):
    assert len(selected) == r
    return {ij: F(int(ij[0] in selected and ij[1] in selected)) for ij in keys}


def law(m):
    """Four heads, independent quarter pairs, markers, then uniform padding."""
    mean = r-4-F(1, 2)-F(l+1, 2)
    var = F(1, 4)+2*m+F(3*(l+1), 4)
    n = len(pool)

    def p(i):
        return F(2, l) if i < 2*l else mean/n if i in pool else F(1, 4)

    def joint(i, j):
        if i == j:
            return p(i)
        if i < 2*l:
            return F(6, l*(2*l-1)) if j < 2*l else p(i)*p(j)
        if i in pool:
            return (mean**2-mean+var)/(n*(n-1))
        if j in pool:
            cov = F(1, 8)+m if i in (a, b) else F(3, 8)
            return (mean/4-cov)/n
        if (i, j) == (a, b):
            return m
        return F(1, 4) if i//2 == j//2 else F(1, 16)

    w = {ij: joint(*ij) for ij in keys}
    check_layer(w)
    return w


mu = law(beta(l)-eta)
H = law(0)
common = {a, b, *pool[:r-l-2]}


def selected(y):
    return {2*i+int(s < 0) for i, s in enumerate(y)}


def signal(pattern):
    taken = {u}
    for i, bit in enumerate(pattern):
        if bit > 0:
            taken.update((2*i, 2*l+2*i))
    return mask(taken.union(pool[:r-len(taken)]))


def word(w, J):
    return 1-sum(w[i, i] for i in J)+sum(at(w, i, j) for i, j in combinations(J, 2))


def gates(w, y, t, p, h):
    check_layer(w)
    z = [w[j, j]-w[j+1, j+1] for j in range(2*l, 4*l, 2)]
    D = [w[2*i, 2*i]-w[2*i+1, 2*i+1]-z[i] for i in range(l)]
    assert t == (w[u, u]-w[u, v])/delta
    assert p == w[a, b]-base*t and h == 1-t-p
    assert 0 <= p <= 1-rho and h >= 0
    mag = p+theta*h
    assert D == [mag*j for j in y]
    for i in range(l):
        j = 2*l+2*i
        test = (3*(w[j+1, j+1]-w[j, j+1])+z[i]-w[j, u]+w[j+1, u]
                +w[j, v]-w[j+1, v])
        assert test == 0

    def modeled(i, j):
        if i >= 2*l:
            return mag*int(i in common and j in common)
        xi = 1-2*(i % 2)
        if j >= 2*l or i == j:
            return (mag+xi*D[i//2])/2*int(j in common or i == j)
        if i//2 == j//2:
            return 0
        xj = 1-2*(j % 2)
        pair = abs(D[i//2]+D[j//2])-mag
        return (mag+xi*D[i//2]+xj*D[j//2]+xi*xj*pair)/4

    A = selected(y).union(common)
    for i, j in keys:
        value = modeled(i, j)
        assert value == mag*int(i in A and j in A)
        diff = w[i, j]-t*(1-delta)*mu[i, j]-value-(1-theta)*h*H[i, j]
        assert abs(diff) <= delta*t+theta*h
        if j < 2*l:
            if i % 2 or j % 2:
                assert diff == 0
            elif i == j:
                assert diff == z[i//2]
            else:
                ii, jj = 2*l+i, 2*l+j
                assert diff == w[ii, jj]-w[ii+1, jj]-w[ii, jj+1]+w[ii+1, jj+1]
    assert word(w, selected(y))-w[a, b]*g(l) > 0


def check():
    for bits in product(range(2), repeat=4):
        x, y, s, t = bits
        e = 3*y*(1-x)+(x-y)*(1-s+t)
        assert e >= 0
        assert (e == 0) == (x == y or bits == (1, 0, 1, 0))

    rows = {I: mix(mu, signal(I), delta) for I in signs}
    for y in signs:
        J = selected(y)
        A = mask(J.union(common))
        B = mask(J.union(common-{b}, {pool[-1]}))
        C = mix(H, B, theta)
        probe = mix(A, C, rho)
        gates(rows[y], y, 1, 0, 0)
        gates(C, y, 0, 0, 1)
        gates(probe, y, 0, 1-rho, rho)
        gates(mix(rows[y], probe, F(1, 2)), y, F(1, 2), (1-rho)/2, rho/2)
        for I, w in rows.items():
            hits = sum(i == j == 1 for i, j in zip(I, y))
            assert word(w, J)-base*g(l) == delta*g(hits)+(1-delta)*eta*g(l)
    eps = F(1, 16*4**l*(l+1)**2)
    err = (g(l)+1)*(r-1)*r*rho/(1-rho)
    assert (eta*g(l)+beta(l)*err)/delta < eps
    print("region tests", len(signs)*4, "coordinates", len(signs)*4*len(keys),
          "tied entries", len(rows)**2)


if __name__ == "__main__":
    check()
