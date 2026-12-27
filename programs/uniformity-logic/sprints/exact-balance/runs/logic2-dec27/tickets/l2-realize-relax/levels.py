"""Arithmetic tests for the growing-level argument. No feasibility search."""
from fractions import Fraction
from itertools import product
from math import lcm
from random import Random


def slope_step(alpha):
    p, q = (2, 1) if alpha <= 3 else (1, 3)
    beta = p*alpha/q
    assert 1 <= beta <= 6
    return p, q, beta


def segments(w, start, length):
    seq = [(start+i) % w for i in range(length)]
    if length >= w:
        return [(0, w)]
    if seq[-1] < seq[0]:
        return [(seq[0], w-seq[0]), (0, seq[-1]+1)]
    return [(start, length)]


def patch(alpha, column, height, width):
    # Reconstruct floors up to a common integer affine offset per row.
    period = 3**height
    phase = (column * alpha) % period
    shift = (column * alpha) // period
    factor = Fraction(1)
    row = alpha
    for _ in range(height):
        p, q, nxt = slope_step(row)
        future = factor*p/q
        assert (period * future).denominator == 1
        left = right = None
        for j in range(width+1):
            x = ((column+j)*row)//1
            y = ((column+j)*nxt)//1
            u = (factor*(phase+j*alpha))//1
            v = (future*(phase+j*alpha))//1
            assert u == x-shift*period*factor and v == y-shift*period*future
            assert -p < p*x-q*y == p*u-q*v < q
            if j:
                assert 1 <= x-left == u-right <= 6
            left, right = x, u
        row, factor = nxt, future
    return height*(width+1)


def slopes():
    checks = tiles = 0
    alphas = [Fraction(1)]
    for _ in range(250):
        alphas.append(slope_step(alphas[-1])[2])
    for w in (1, 2, 3, 7, 15, 41, 173):
        for r in (1, 3, 7):
            for i, j in [(0, 0), (w//2, w//2), (w-1, w-1)]:
                for y, height in segments(w, (i-r) % w, 2*r+1):
                    for x, width in segments(w, (j-r) % w, 2*r+1):
                        checks += patch(alphas[y], x, height, width)
                        tiles += 1
    for a in alphas[::19]+[Fraction(3), Fraction(6), Fraction(3000001, 1000000)]:
        checks += patch(a, 10**97+17, 12, 11)
        tiles += 1
    print("Floor strips and column checks", tiles, checks)


def adjust(masses, counts, base, n):
    """Counts give positive integral directions of bounded mass."""
    w = max(masses)
    s = len(masses)
    total = base + sum(x*y for x, y in zip(masses, counts))
    budget = s*w*w
    assert base+budget+s*w <= n and total > base+s*w*n
    assert all((total-n) % d == 0 for d in masses)
    pick = [(n-base-budget)*x//(total-base) for x in counts]
    chosen = pick.copy()
    heavy = counts.index(max(counts))
    d = masses[heavy]
    for i in range(s):
        if i != heavy:
            chosen[i] += (counts[i]-pick[i]) % d
    left = n-base-sum(x*y for x, y in zip(masses, chosen))
    assert 0 <= left and left % d == 0
    chosen[heavy] += left//d
    assert all(0 <= a <= b <= c for a, b, c in zip(pick, chosen, counts))
    assert n == base+sum(x*y for x, y in zip(masses, chosen))
    # Distinguish all mass contributions as separate coordinates.
    err = base*(total-n) + sum(d*abs(total*k-n*z)
                                for d, k, z in zip(masses, chosen, counts))
    assert err <= 2*(base+budget+s*w)*total
    return chosen


def tests():
    rng = Random(341)
    count = 0
    for s in range(1, 9):
        for _ in range(500):
            ds = [rng.randrange(1, 26) for _ in range(s)]
            base = rng.randrange(1, 45)
            zs = [rng.randrange(20) for _ in range(s)]
            zs[rng.randrange(s)] += 10**28
            total = base+sum(x*y for x, y in zip(ds, zs))
            small = base+s*max(ds)**2+s*max(ds)
            n = small+(total-small) % lcm(*ds)
            adjust(ds, zs, base, n)
            count += 1
    print("Unequal masses", count)

    def vector(z):
        x, y, w = z
        return (1, 8+4*(x+y+2*w), 4+4*(y+w))

    def sign_row(row, v):
        a, b, c, d = row
        value = a*v[0]+b*v[1]+c*v[2]-d
        return (value > 0)-(value < 0)

    rows = list(product(range(-1, 2), repeat=4))
    for _ in range(100):
        z = [rng.randrange(10**6, 10**7) for _ in range(3)]
        old = vector(z)
        n = 500+(sum(old)-500) % 24
        new = vector(adjust([4, 8, 12], z, 13, n))
        assert sum(new) == n and new[0] == 1
        assert all(sign_row(row, new) == sign_row(row, old) for row in rows)
        assert all((a-b) % 4 == 0 for a, b in zip(old, new))
    print("Affine sign comparisons", 100*len(rows))

    for excluded in range(1, 61):
        for n in range(1, 4*excluded+1):
            w = n//(excluded+1)
            assert ((excluded+1)*w <= n <= excluded-1+(excluded+2)*w) == (n != excluded)
    print("Single omitted size checks", sum(4*i for i in range(1, 61)))


if __name__ == "__main__":
    slopes()
    tests()
