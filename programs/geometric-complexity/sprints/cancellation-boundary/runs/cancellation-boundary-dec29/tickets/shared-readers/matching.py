"""Small matching controls and exact skew-line checks for the polygon product."""
from fractions import Fraction as F
from itertools import permutations, product
from random import Random


def matchings():
    perms = [p for p in permutations(range(3)) if p[0] != 1]
    diag = [tuple(int(p[i] == i) for i in range(3)) for p in perms]
    assert sorted(diag) == [(0,0,0), (0,1,0), (1,0,0), (1,1,1)]
    edges = sorted({(i, p[i]) for p in perms for i in range(3)})
    ties = cases = 0
    for weights in product(range(-1, 2), repeat=len(edges)):
        w = dict(zip(edges, weights))
        scores = {d[:2]: sum(w[i, p[i]] for i in range(3))
                  for p, d in zip(perms, diag)}
        for f in (0, 1):
            a, b = scores[0, f], scores[1, 1-f]
            val = a+max(0, b-a)
            winners = {p for p, (x, y, z) in zip(perms, diag)
                       if (x^y) == f and scores[x, y] == val}
            assert len(winners) == 1+int(a == b)
            assert all(scores[x, y] <= val for x, y, z in diag if (x^y) == f)
            cases += 1
            ties += int(a == b)
    return cases, ties


def projection_checks():
    # One common old signed map for all words. Repeated reading of
    # a shared segment with positive and negative signs.
    count = 0
    for w in product(range(-2, 3), repeat=3):
        for signs in product((-1, 1), repeat=3):
            block = [max(0, u) for u in w]
            total = sum(b - (u if s < 0 else 0) for b, u, s in zip(block, w, signs))
            assert total == sum(max(0, u*s) for u, s in zip(w, signs))
            count += 1
    return count


def fold(p, u, v):
    M = 2**p
    x, y = u+(M-1)*v, -v
    z = 0
    for j in range(p, 0, -1):
        h = max(0, x+2**j*y)
        z += 2**j*h
        x -= 2*h
    return z + max(0, x+y)


def scores(p, x, y, t):
    result = F(0)
    for (a,b), (c,d) in zip(x,y):
        u, v = 3*2**p*(a+c*t), 3*(b+d*t)
        result += fold(p, u, v) + max(u, v)
    return result


def chord_checks():
    rng = Random(178)
    rho, p = F(1, 16), 18
    M = 2**p
    count = 0
    for _ in range(64):
        x = [(F(rng.randrange(-3, 4), 64), F(3,2)+F(rng.randrange(-3, 4), 64))
             for _ in range(3)]
        y = [(F(rng.randrange(-8, 9), 8), F(rng.randrange(-8, 9), 8)) for _ in x]
        j = rng.randrange(3)
        a, b = x[j]
        if rng.randrange(2):
            c, d = F(1), y[j][1]
            shift = (F(0), rho/2)
        else:
            c, d = y[j][0], F(-1)
            shift = (rho/2, F(0))
        y[j] = c, d
        x[j] = a, b = max(((a+s*shift[0], b+s*shift[1]) for s in (-1,1)),
                          key=lambda z: abs(c*z[1]-d*z[0]))
        assert abs(c*b-d*a) >= rho/2
        def optimum(t):
            return (M-1 + M*(a+c*t)/(b+d*t))/2
        lo, hi = sorted((optimum(-rho/2), optimum(rho/2)))
        assert 0 < lo and hi < M and hi-lo >= M*rho**2/16
        start = int(lo)+1
        for i in range(start, start+60, 2):
            t = []
            for k in (i, i+1, i+2):
                r = F(2*k-M+1, M)
                t.append((r*b-a)/(c-r*d))
                assert abs(t[-1]) <= rho/2 and optimum(t[-1]) == k
            l, mid, h = sorted(t)
            lam = (mid-l)/(h-l)
            gap = (1-lam)*scores(p,x,y,l)+lam*scores(p,x,y,h)-scores(p,x,y,mid)
            assert gap >= 3
            count += 1
    return count


if __name__ == "__main__":
    for p in range(1, 7):
        M = 2**p
        for u, v in product(range(-8, 9), repeat=2):
            assert fold(p,u,v) == max(i*u+((M-1)*i-i*i)*v for i in range(M+1))
    print("full matching prices and ties", matchings(), "shared signs", projection_checks(),
          "three-factor chords", chord_checks())
