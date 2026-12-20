"""Exact crossed-cut recovery and adaptive mask concentration controls."""

from fractions import Fraction as F
from itertools import product
from random import Random


def cross():
    rng = Random(442)
    # Coordinate vectors are visible edge differences on the cycle
    # after deleting the last row and column coordinates.
    edge = {(j, (j+d) % 3): tuple(int(a == b) for a in (j, (j+d) % 3)
                                  for b in (0, 1))
            for j in range(3) for d in (0, 1)}
    diffs = {tuple(u-v for u, v in zip(x, y)) for x in edge.values() for y in edge.values()}
    assert all(tuple(int(i == j) for i in range(4)) in diffs for j in range(4))
    sites, copies = 8, 5
    J = [[rng.randrange(-100, 101)*2**(120*((i+j) % 3)) for j in range(4*sites)]
         for i in range(4*sites)]
    tests = 0
    for trial in range(20):
        # Zero is an unselected column. Rotate selected columns differently
        # at each site to force recovery from different slot pairs.
        U, V = [[[None if r == 4 else 4*i+r for r in rng.sample(range(copies), copies)]
                 for i in range(sites)] for _ in range(2)]
        omit = {(a, b): ({(a+2*b) % 3}, {(b+3*a) % 4})
                for a, b in product(range(copies), repeat=2)}
        left = set(range(sites)) - set.union(*(s for s, _ in omit.values()))
        right = set(range(sites)) - set.union(*(s for _, s in omit.values()))
        for _ in range(10):
            x, y = [[rng.choice((-1, 1)) for _ in row] for row in (J, J)]
            expected = sum(x[i]*J[i][j]*y[j] for i, j in product(range(4*sites), repeat=2)
                           if i//4 in left and j//4 in right)
            observed = 0
            for (a, b), (ol, oright) in omit.items():
                # Distinct, arbitrarily large inverse gauges for each factor pair.
                scale = F(2)**rng.randint(-300, 300)
                for s in left:
                    i = U[s][a]
                    if i is None:
                        continue
                    assert s not in ol
                    # Compressed masks use half differences, substituted signs double.
                    f = 2*x[i] * scale
                    g = sum(F(J[i][V[t][b]]*2*y[V[t][b]], 4) for t in right
                            if V[t][b] is not None and t not in oright) / scale
                    observed += f*g
            assert observed == expected
            tests += 1
    return tests


def masks():
    # Matrix-valued Walsh check, including nonlinear monotone mask functions.
    # Each grouped input activates at most three terms of trace <= 1/3 per side.
    n = 8
    directions = [(1, 0), (0, 1), (3, 4), (4, -3)]*2
    def outer(x, y):
        return tuple(F(z, 3*(x*x+y*y)) for z in (x*x, x*y, x*y, y*y))
    blocks = [outer(x, y) for x, y in directions]
    def moment(S):
        return tuple(sum(blocks[i][a] if S[i] or S[(i+1)%n] or S[(i+2)%n] else 0 for i in range(n))
                     for a in range(4))
    M = list(product(range(2), repeat=n))
    D = [tuple(x-y for x, y in zip(moment(s), moment([1-i for i in s]))) for s in M]
    assert all(sum(z[j] for z in D) == 0 for j in range(4))
    norm = lambda v: sum(x*x for x in v)
    variance = sum(map(norm, D)) / F(len(M))
    edge_energy = sum(norm([a-b for a, b in zip(D[i], D[i ^ (1 << k)])])
                      for i in range(len(M)) for k in range(n)) / F(4*len(M))
    assert variance <= edge_energy <= n
    # Maximize after observing each mask over several different projections.
    reflected = [tuple(6*a-b for a, b in zip(U, (1, 0, 0, 1))) for U in blocks]
    charge = sum(max(sum(a*b for a, b in zip(d, w)) for w in reflected) for d in D)/len(M)
    assert charge**2 <= 2*variance
    # If A maps only to e1 and B to e2, the restricted cut is zero.
    # P must include e2 for the zero factorization to dominate the maps.
    for x, y in directions:
        a, b = (x, y), (-y*2**500, x*2**500)
        assert sum(i*j for i, j in zip(a, b)) == 0
        P = tuple(3*z for z in outer(*b))
        def apply(z):
            return (P[0]*z[0]+P[1]*z[1], P[2]*z[0]+P[3]*z[1])
        assert apply(a) == (0, 0) and apply(b) == b and norm(b) > 0
    return len(M), variance, edge_energy


if __name__ == "__main__":
    print("cross checks", cross())
    print("masks, variance, edge energy", masks())
