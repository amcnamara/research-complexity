"""Exact finite diagnostics for thinning, grouped projection and the board control."""

from fractions import Fraction as Q
from itertools import product
from math import comb


def contained(n, mask):
    return [s for s in range(1 << n) if s & mask == s]


def thin(n, delta):
    size = 1 << n
    full = size-1
    g = delta/(1+delta)
    b = (1-delta)/2
    u = [(-1)**(i % 3)*(2*i*i+1) for i in range(size)]
    subsets = [contained(n, i) for i in range(size)]
    counts = 0
    for J in range(size):
        j = J.bit_count()
        differences = {a: sum((-1)**((J ^ i).bit_count())*u[a | i]
                              for i in subsets[J]) for a in subsets[full ^ J]}
        for p in [2, 3]:
            moment = g*(1-g)**p+(1-g)*g**p
            left = 0
            for X in subsets[full ^ J]:
                free = full ^ (X | J)
                k = X.bit_count()
                prior = b**k*(1-b)**(n-k)
                local = sum(g**y.bit_count()*(1-g)**(n-j-k-y.bit_count())*
                            abs(differences[X | y])**p for y in subsets[free])
                left += prior*moment**j*local
            walsh = sum(Q(abs(v), 2**j)**p for v in differences.values())/len(differences)
            assert left == ((1-b)*moment*2**p)**j*walsh
            assert left <= (16*g)**j*walsh
            counts += 1
    return counts


def layers():
    count = 0
    for m in range(2, 22):
        for q in [2*m, 5*m, 11*m]:
            for mu in [Q(1, 5), Q(m, 7), Q(3*m, 4)]:
                def probability(n, j):
                    return comb(n, j)*(mu/n)**j*(1-mu/n)**(n-j)
                values = [probability(m, j)/probability(q, j) for j in range(m+1)]
                for j in range(m):
                    ratio = (m-j)*(q-mu)/((q-j)*(m-mu))
                    assert values[j+1]/values[j] == ratio
                    assert (ratio <= 1) == (j >= mu)
                    count += 1
    return count


def group_projection(m, b):
    """Transform an explicit test by the law change, including address contrasts."""
    states = list(product(range(b+1), repeat=m))
    fair = {x: Q(1, 2**m*b**sum(bool(i) for i in x)) for x in states}
    def tau(x):
        return Q(7**x.count(0), 5**m)  # marking probability 1/50
    sparse = {x: fair[x]*tau(x)**2 for x in states}
    v = {x: (1+x[0]-3*x[1])*(1+x[0]+x[-1]) for x in states}
    assert sum(fair.values()) == sum(sparse.values()) == 1
    def spectrum(law, values):
        components = [values]
        for i in range(m):
            more = []
            for part in components:
                means = {x: sum(law[(0,)*i+(k,)+(0,)*(m-i-1)] *
                                part[x[:i]+(k,)+x[i+1:]] for k in range(b+1))
                         for x in states}
                factor = sum(law[(0,)*i+(k,)+(0,)*(m-i-1)] for k in range(b+1))
                means = {x: a/factor for x, a in means.items()}
                more += [means, {x: part[x]-means[x] for x in states}]
            components = more
        out = [Q(0)]*(m+1)
        for mask, part in enumerate(components):
            out[mask.bit_count()] += sum(law[x]*part[x]**2 for x in states)
        assert sum(out) == sum(law[x]*values[x]**2 for x in states)
        return out
    before = spectrum(sparse, v)
    assert not any(before[3:])
    after = spectrum(fair, {x: tau(x)*v[x] for x in states})
    assert sum(before) == sum(after)
    # Tensor check of the sharper one-step bound at rational exponential weights.
    for z in [Q(101, 100), Q(21, 20), Q(11, 10)]:
        # Use 1 + (z-1)*a + (z-1)^2 as a one-step upper estimate.
        a = Q(9, 25)
        top = 1+(z-1)*a+(z-1)**2
        assert (top-1-(z-1)*a)*(top-z/4) >= (z-1)**2/4
        assert sum(z**j*y for j, y in enumerate(after)) <= 4**2*top**m*sum(before)
    return len(states)


def control():
    n, m, b, base = 512, 64, 4, 256
    H = 6*n*n*(50+550*2+49*2+1100*6)+5
    degree = max(t for t in range(m//2+1) if 4*H*H <= (2*b-1)**(m-2*t))
    assert degree >= 1
    for x, y, r in product(range(3), range(3), range(n+1)):
        if r < x+y:
            continue
        a = -50+550*x+49*y-1100*comb(x+y, 2)
        c = -50+550*y+49*x-1100*comb(x+y, 2)
        f, g = 3*(1+2*a*r*r), 3*(1+2*c*r*r)
        assert (f > 0 and g > 0) == (r == 0)
        assert 6*r*r*(50+550*x+49*y+1100*comb(x+y, 2))+5 <= H
    totals, odd, fitted = [0]*3, [0]*3, [0]*3
    for j in range(m):
        for c, a, mark, copies in [(-50, -50, 0, 2), (500, -1, 1, 1), (-1, 500, 1, 1)]:
            r = base+j+mark
            multiplicity = comb(m-1, j)*copies
            f, g = 3*(1+2*r*r*c), 3*(1+2*r*r*a)
            for i, value in enumerate([f, g, f*g]):
                mass = multiplicity*abs(value)
                totals[i] += mass
                odd[i] += mass*(value > 0)*(r % 2)
                fitted[i] += mass*(8*(value > 0)-3)*(mark == 0)
    assert all(8*a > 3*b for a, b in zip(odd, totals))
    assert fitted[0] < 0 and fitted[1] < 0
    return H, degree, [float(Q(a, b)) for a, b in zip(odd, totals)]


if __name__ == "__main__":
    print("thinned projections", sum(thin(n, d) for n in range(1, 7)
                                   for d in [Q(1, 7), Q(1, 2), Q(2, 3)]))
    print("layer ratios", layers())
    print("group states", sum(group_projection(m, b)
                             for m, b in [(3, 2), (3, 4), (4, 2), (5, 2)]))
    print("control cap, degree, odd shares", control())
