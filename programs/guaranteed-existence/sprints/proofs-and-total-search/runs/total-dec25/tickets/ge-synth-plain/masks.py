"""Exact-arithmetic checks of the mask and bin estimates. No optimization routines."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def gram(t, k):
    # Delta^k [binom(y,k) binom(t+k-1-y,k)] at y=x-1.
    def f(y):
        first = (-1)**k if y == -1 else comb(y, k)
        return first*comb(t+k-1-y, k)

    return [sum((-1)**(k-i)*comb(k, i)*f(x+i-1) for i in range(k+1))
            for x in range(t+1)]


def kernels():
    count = 0
    for t in range(2, 31):
        w = [Q(0)]*t
        for k in range(t):
            p = gram(t, k)
            assert p[0] == comb(t+k, k)
            assert all(sum(p[x]*x**j for x in range(1, t+1)) == 0 for j in range(k))
            norm = sum(q*q for q in p[1:])
            assert norm == comb(2*k, k)*comb(t+k, 2*k+1)
            assert Q(p[0]**2, norm) == Q(2*k+1, t)*prod(Q(t+j, t-j) for j in range(1, k+1))
            w = [u+Q(p[0]*v, norm) for u, v in zip(w, p[1:])]
            for j in range(k+1):
                assert sum(v*x**j for x, v in enumerate(w, 1)) == int(j == 0)
            count += 1
    print("Gram and kernel tests", count)


def weights(b):
    nodes = [j*j for j in range(1, b+1)]+[2]
    w = {s: prod(Q(t, t-s) for t in nodes if t != s) for s in nodes}
    assert sum(map(abs, w.values())) <= 17
    return w


def square(b):
    m = b*b
    w = weights(b)
    for h in range(b+1):
        assert sum(c*Q(comb(m-s, h), comb(m, h)) for s, c in w.items()) == 1
    if b <= 4:
        # Average B_S over each size by enumerating the S, independently of h.
        atoms = [(sum(1 << i for i in sel), w[s]/comb(m, s))
                 for s in w for sel in combinations(range(m), s)]
        assert sum(abs(z) for _, z in atoms) <= 17
        for h in range(m+1):
            v = (1 << h)-1
            r = 1-sum((z for a, z in atoms if not a & v), Q(0))
            assert r == 1-sum(c*Q(comb(m-s, h), comb(m, h)) for s, c in w.items())
            if h <= b:
                assert r == 0
            if h == m:
                assert r == 1
    if b in (2, 3, 4, 16, 32, 64):
        print("holes and square mask weight (<17, float for display)", b, float(sum(map(abs, w.values()))))


def all_boards():
    # Expand all 4-by-2 activity masks; supply a literal collision on the first
    # three active rows via a complete truth table there (small control only).
    m, b = 4, 2
    w = weights(b)
    count = 0
    for rows in product(range(1 << b), repeat=m):
        active = [i for i, x in enumerate(rows) if x]
        mask = sum(c*sum(all(not rows[i] for i in sel)
                         for sel in combinations(range(m), s))/comb(m, s)
                   for s, c in w.items())
        charge = 0
        for first in combinations(range(m), b+1):
            if tuple(active[:b+1]) != first:
                continue
            assert any(rows[i] & rows[j] for i, j in combinations(first, 2))
            charge += 1-mask
        assert mask+charge == 1
        count += 1
    print("full boards", count)


def projection():
    # A row cube is sampled at zero and at a uniform singleton.
    trials = 0
    for b in range(2, 9):
        for cube in product((0, 1, None), repeat=b):
            def accepts(bit):
                return all(x is None or x == (i == bit) for i, x in enumerate(cube))
            e = int(accepts(-1))
            u = Q(sum(map(accepts, range(b))), b)
            assert abs(u)+abs(e-u) <= 1
            trials += 1
    print("projected cubes", trials)


def conditional():
    # Extremal simple case of Tripodo's coupling. Difference of first-half and
    # full-interval interpolants at 1/4, as a function of the active bins.
    for b in (3, 5, 7, 9):
        t = 2*b
        x = Q(b, 2)
        def diff(a):
            def interp(step):
                grid = range(0, step*(b+1), step)
                return sum(Q(comb(t-a, j), comb(t, j))
                           *prod((x-l)/(j-l) for l in grid if l != j) for j in grid)
            return interp(1)-interp(2)
        f = [diff(a) for a in range(t+1)]
        assert f[-1] and not any(f[:b+1])
        # Mobius coefficients in the empty-bin variables.
        c = [sum((-1)**(k-i)*comb(k, i)*f[t-i] for i in range(k+1))
             for k in range(t+1)]
        p = gram(t, b)
        assert sum(comb(t, k)*c[k]*p[k] for k in range(t+1)) == 0
        price = sum(comb(t, k)*abs(c[k]) for k in range(t+1))
        assert price**2 * sum(v*v for v in p[1:]) >= (p[0]*f[-1])**2
        print("coupled b, all-active, projected mass", b, f[-1], price)


if __name__ == "__main__":
    kernels()
    projection()
    conditional()
    all_boards()
    for b in (*range(2, 17), 32, 64):
        square(b)
