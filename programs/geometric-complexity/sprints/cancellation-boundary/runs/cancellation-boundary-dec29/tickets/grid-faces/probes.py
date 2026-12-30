"""Finite checks of the comparison lower bound, using only small face tables."""
from fractions import Fraction as F
from itertools import permutations, product
from math import ceil, comb, factorial
from random import Random


def scales(t, m, copies=1):
    d = copies*t*m
    h = 2048*d**4*m**2
    k = 16*d*m*h
    w = 2*m*k
    assert 64*d**3*w == h*h
    return d, h, k, w


def test_local(t, m, copies, rng):
    """Check the prescribed one-hot ties against all bit words at tiny sizes."""
    assert t+m <= 6 and copies <= 2
    d, h, k, w = scales(t, m, copies)
    base = (m*m+1)*k
    table = []
    for y in product((0, 1), repeat=t):
        for x in product((0, 1), repeat=m):
            pairs = [m*i+j for i in range(t) for j in range(m) if y[i] and x[j]]
            count = sum(x)
            high = k*(count+2*comb(count, 2))+base*(sum(y)-2*comb(sum(y), 2))
            assert high == k*count**2 + base*(1-(sum(y)-1)**2)
            table.append((y, x, pairs, high))

    def check_block(z, expected=None):
        values = [(c-sum(z[j] for j in p), y, x) for y, x, p, c in table]
        top = max(v for v, _, _ in values)
        if expected is not None:
            assert top == base
            assert {(y, x) for v, y, x in values if v == top} == expected
        assert top >= base
        assert all(v < top or sum(y) == 1 for v, y, _ in values)
        return top-base

    def check(z):
        return [check_block(z[b:b+t*m]) for b in range(0, d, t*m)]

    def convex(z):
        # Signed prices on a product of binary matching choices, with a large scale.
        return 10**40 * sum(max(z[i]-w//2, w//3-z[i]) for i in range(d))

    cases = triples = 0
    for orders in product(permutations(range(m)), repeat=t*copies):
        u = [k*(2*row.index(j)+1) for row in orders for j in range(m)]
        for b in range(copies):
            winners = set()
            for i, row in enumerate(orders[b*t:(b+1)*t]):
                y = tuple(int(i == a) for a in range(t))
                for size in range(m+1):
                    x = tuple(int(j in row[:size]) for j in range(m))
                    winners.add((y, x))
            check_block(u[b*t*m:(b+1)*t*m], winners)
        p = [a+rng.randint(h, 2*h) for a in u]
        assert check(p) == [0]*copies and max(p) <= w
        far = [rng.randrange(w//2)*2+(a % 2) for a in p]
        crossing = p[:]
        crossing[orders[0][0]] = k-4+((p[orders[0][0]]-k) % 2)
        for z in (far, crossing, [a % 2 for a in p], p):
            mid = [(a+b)//2 for a, b in zip(p, z, strict=True)]
            assert all(a+b == 2*c for a, b, c in zip(p, z, mid, strict=True))
            ends, halves = check(z), check(mid)
            for e, c in zip(ends, halves, strict=True):
                assert 2*c <= max(0, e-h)
            assert 2*sum(halves) <= max(0, sum(ends)-h)
            extra = convex(p)+convex(z)-2*convex(mid)
            assert extra >= 0
            if sum(ends) > 4:
                assert sum(ends)-2*sum(halves)+extra > 4
            triples += 1
        # Put all possible positive slack on one prefix, with others minimal.
        slacks = [-2*m*h]*d
        slacks[rng.randrange(d)] += 4*d*m*h
        assert sum(slacks) == 2*d*m*h
        v = u[:]
        for i, row in enumerate(orders):
            prev = 0
            for l, j in enumerate(row):
                now = slacks[m*i+l]
                v[m*i+j] += now-prev
                prev = now
        assert all(0 < b < w and 2*abs(a-b) <= k for a, b in zip(u, v, strict=True))
        recovered = [tuple(sorted(range(m), key=lambda j: v[m*i+j])) for i in range(len(orders))]
        assert recovered == list(orders)
        cases += 1
    return cases, triples


def sections(rng):
    # The columns (1,T,0) and (0,1,1) parametrize a primitive tilted plane.
    # Test parity in its own grid, then in the ambient one, at fractional endpoints.
    count = 0
    for slope in (-10**20, -3, 0, 1, 4, 10**20):
        def point(v):
            a, b = v
            return a+11, slope*a+b+12, b-23
        for den in (2, 5, 64, 4096):
            alpha = F(1, den)
            side = 2*den
            for _ in range(60):
                p = tuple(rng.randrange(side+1) for _ in range(2))
                z = tuple(F(rng.randrange(17*side+1), 17) for _ in range(2))
                low = [(1-alpha)*x for x in z]
                near = [a+2*ceil((b-a)/2) for a, b in zip(p, low, strict=True)]
                y = [(b-a)/alpha for a, b in zip(low, near, strict=True)]
                assert all(0 <= x <= side for x in y)
                for a, b, c, e in zip(point(p), point(z), point(y), point(near), strict=True):
                    assert (e-a) % 2 == 0 and e == (1-alpha)*b+alpha*c
                count += 1
    return count


def floor_count(n, copies=1):
    t, m = n//2, n-n//2
    d, _, k, _ = scales(t, m, copies)
    target = factorial(m)**(t*copies)
    lo, hi = -1, target.bit_length()
    while hi-lo > 1:
        g = (hi+lo)//2
        if (comb(g, min(d, g//2)) << g) >= target:
            hi = g
        else:
            lo = g
    return n, copies, d, hi, (2*(m*m+1)*k).bit_length()


if __name__ == "__main__":
    rng = Random(30616)
    counts = [test_local(*case, rng) for case in
              ((1, 2, 1), (1, 3, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1), (1, 3, 2))]
    print("prefix arrays, midpoint checks", tuple(map(sum, zip(*counts))))
    print("tilted plane tests", sections(rng))
    print("n, copies, dimension of slice, binary floor, radius bits")
    for n in (8, 16, 32, 64, 128):
        print(*floor_count(n))
    print(*floor_count(32, 4))
