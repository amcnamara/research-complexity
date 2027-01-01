"""A single exact r=3 comparison example for the two orientations.

Only a finite control. Its full list of word hinges gives no asymptotic
size assertion. All word vectors and their readings use six times the
original units unless explicitly converted.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


E = list(combinations(range(9), 2))
TRIPLES = [tuple(E.index(e) for e in combinations(A, 2))
           for A in combinations(range(9), 3)]
f, g, h = (E.index(e) for e in ((0, 1), (2, 3), (4, 5)))
grid = [F(i, 8) for i in range(9)]


def unit(e):
    return tuple(6*int(j == e) for j in range(len(E)))


def data():
    readings = {}
    count = 0
    for s, t, *v in product((0, 1), repeat=11):
        a = tuple(2*t*(1-s)+3*(s-t)*(v[i]+v[j])+6*v[i]*v[j] for i, j in E)
        row = []
        for T in TRIPLES:
            labels = {i for e in T for i in E[e]}
            hits = sum(v[i] for i in labels)
            loss = t*(1-s)+(s-t)*hits+comb(hits, 2)
            assert 0 <= loss <= 6 and 6*loss == sum(a[e] for e in T)
            row.append(6*loss)
        if any(a):
            assert sum(row) > 0
            readings[a] = row
        count += 1
    assert all(unit(e) in readings for e in range(len(E)))
    print("words, distinct nonzero directions", count, len(readings))
    return readings


def rows(readings):
    laws = []
    for banned in ({f}, {g, h}, {f, g, h}):
        allowed = [int(banned.isdisjoint(T)) for T in TRIPLES]
        laws.append((allowed, sum(allowed)))
        zero = set()
        for a, row in readings.items():
            val = sum(x*y for x, y in zip(row, allowed))
            if not val:
                zero.add(a)
            if banned == {f} and a != unit(f):
                # Still strictly positive on perturbing this price by -e_f/10000.
                assert 10**4*val > a[f]*sum(allowed)
        assert zero == {unit(e) for e in banned}
    print("support sizes", *(N for _, N in laws))

    # Square of active maximizers for eps>0. At zero an additional
    # interval of length nine becomes a winner, including the excluded z.
    _, (on, n), (off, m) = laws
    cases = entries = wins = losses = 0
    for den in (0, 1, 2, 7, 10**60):
        weights = ([n*y for y in off] if den == 0 else
                   [m*x+(den-1)*n*y for x, y in zip(on, off)])
        pair = [sum(a for a, T in zip(weights, TRIPLES) if e in T)
                for e in range(len(E))]
        x = F(pair[f], sum(weights))
        assert x == (0 if den == 0 else F(1, 10*den))
        assert pair[g] == pair[h] == 0
        assert 9*x >= x and (9*x == 0) == (den == 0)
        # A zero vertex, assigned z, two other boundary vertices, and
        # a vertex losing at every actual price. Use common dilation 7.
        all_hinges = [sum(a[e] for a in readings)+8*unit(f)[e]
                      for e in range(len(E))]
        for minus_z in ([0]*len(E), [9*b for b in unit(f)], unit(g), unit(h),
                        all_hinges):
            gap = sum(a*b for a, b in zip(minus_z, pair))
            col = [sum(minus_z[e] for e in T) for T in TRIPLES]
            assert min(col) >= 0
            if minus_z is all_hinges:
                assert min(col) > 0
            for a, row in list(readings.items())+[((0,)*len(E), [0]*len(TRIPLES))]:
                direct = sum(c*b for c, b in zip(a, pair))+7*gap
                fixed = sum(weight*(u+7*v) for weight, u, v in zip(weights, row, col))
                assert direct == fixed >= 0
                entries += 1
                wins += gap == 0
                losses += gap > 0
        cases += 1
    print("laws, entries, winners, losers", cases, entries, wins, losses)


def flow(p, q, theta):
    # u=max(0,-x), v=max(2u,-2x), t=max(3v,6u).
    # p is the left fraction at v. q is the right fraction at u.
    vtot = 1+3*theta
    utot = 1+2*p*vtot+6*(1-theta)
    return ((1-q)*utot, q*utot, p*vtot, (1-p)*vtot, theta, 1-theta)


def slacks(x, u, v, t):
    return (u, u+x, v-2*u, v+2*x, t-3*v, t-6*u)


def dot(s, r):
    return sum(a*b for a, b in zip(s, r))


def comparisons():
    checks = contacts = flips = 0
    for p, q, theta in product(grid, repeat=3):
        s = flow(p, q, theta)
        left, right, v0, v1, t0, t1 = s
        assert min(s) >= 0
        assert left+right == 1+2*v0+6*t1
        assert v0+v1 == 1+3*t0 and t0+t1 == 1
        charge = right+2*v1
        assert left+charge == 9 and 0 <= charge <= 9
        for x, u, v, t in ((-2, 3, -4, 1), (1, -2, 0, -8), (0, 0, 1, 3)):
            assert dot(s, slacks(x, u, v, t)) == u+v+t+x*charge
        for x in (F(0), F(1, 10), F(1, 10**61)):
            gap = dot(s, slacks(x, 0, 0, 0))
            # On actual rows A=x. Choose V(s)=A*s, allowing unit
            # gap on the row excluding the right branch at u.
            assert 0 <= x*right <= gap == x*charge
            assert (gap == 0) == (x == 0 or (p == 1 and q == 0))
            if x:
                contacts += gap == 0
        checks += 1

    # Flip just the middle choice. Both flows project to -9 on the
    # f coordinate, with different upstream masses.
    for theta in (0, 1):
        a, b = flow(1, 1, theta), flow(0, 1, theta)
        assert a[1] != b[1] and a[4:] == b[4:]
        for X, V, T in product(range(-2, 3), repeat=3):
            witness = slacks(X, -X, V, T)
            assert dot(a, witness) == dot(b, witness)
            assert witness[1] == 0 and witness[2] == witness[3]
            flips += 1

    # At x=0 a lift with inflated comparison height passes coupling
    # alone at the excluded vertex. The middle tie witness rules it out.
    fake = flow(F(1, 2), 1, F(1, 2))
    excess = slacks(0, 0, 1, 3)
    assert fake[1]+2*fake[3] == 9
    assert all(0 <= excess[j] <= 6*fake[j ^ 1] for j in range(6))
    assert excess[2]+excess[3] > 2*excess[1] == 0
    print("flows, positive-price contacts, signed flips", checks, contacts, flips)


def square():
    # Extra simplex coordinates for the g,h hinge choices are feasible
    # pointwise. At every corner their marginal equations force a unit.
    corners = {}
    count = 0
    for p, q, theta in product(grid, repeat=3):
        s = flow(1, 0, theta)
        assert s[1]+2*s[3] == 0
        assert s == tuple((1-theta)*a+theta*b
                          for a, b in zip(flow(1, 0, 0), flow(1, 0, 1)))
        lambdas = ((1-p)*(1-q), (1-p)*q, p*(1-q), p*q)
        assert min(lambdas) >= 0 and sum(lambdas) == 1
        assert lambdas[2]+lambdas[3] == p and lambdas[1]+lambdas[3] == q
        if p in (0, 1) and q in (0, 1):
            assert max(0, p+q-1) == min(p, q) == lambdas[3]
            corners[p, q] = lambdas
        count += 1
    for j in range(4):
        assert (corners[0, 0][j]+corners[1, 1][j] !=
                corners[0, 1][j]+corners[1, 0][j])
    print("active preimage samples, incompatible coordinates", count, 4)


if __name__ == "__main__":
    rows(data())
    comparisons()
    square()
