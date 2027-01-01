"""Exact controls for the uniform floor and the two full-support cube tests."""
from fractions import Fraction as F
from math import comb
from itertools import product


def g(j):
    return (j-1)*(j-2)//2


def uniform(r, v, shift):
    # Evaluate the mean from the first two factorial moments.
    mean = g(shift) + (shift - 1)*F(v, 3)
    return mean + comb(v, 2)*F(comb(r, 2), comb(3*r, 2))


def margin():
    count = 0
    for r in range(3, 51):
        for v, shift in product(range(3*r+1), range(3)):
            lo = max(0, v-2*r)
            hi = min(r, v)
            mx = max(g(shift+lo), g(shift+hi))
            total = sum(comb(v, j)*comb(3*r-v, r-j)*g(shift+j)
                        for j in range(lo, hi+1))
            u = uniform(r, v, shift)
            assert u == F(total, comb(3*r, r))
            assert mx <= 504*u
            count += 1
    return count


def test(r, m, ell):
    # Integrate out fillers and toggles. Track actual singleton marginal
    # signs, the exact deficit from the optimum and the uniform word loss.
    changing = (r != m)
    assert not changing or r in (2*m, 2*m+1)
    rho = F(1, 2**(12*m*ell))
    scale = (m+1) / (1-rho)
    delta = 8*m**3*rho
    assert 81**m * 8*m**5 < 2**(12*m)
    assert 8*m**5 * 81**m * rho <= 1
    assert delta < 1
    d = 0
    seen = set()
    cols = {}
    rows = {}

    def perturb(value):
        return (1-rho)*value + rho/3

    for a in range(2**m):
        recipes = [(a, 0)] + [(0 if (a >> i) & 1 else (1 << i), 1)
                              for i in range(m)]
        fillers = [m-pin-x.bit_count() for x, pin in recipes]
        assert all(0 <= f <= m for f in fillers)
        freq = [F(sum((x >> i) & 1 for x, _ in recipes), m+1)
                for i in range(m)]
        assert freq == [F(1, m+1)]*m
        freq += [F(m, m+1)] + [F(sum(fillers), m*(m+1))]*m
        if changing:
            for i in range(m):
                bias = rho if (a >> i) & 1 else -rho
                freq.extend([F(1, 2)+bias, F(1, 2)-bias])
            freq += [F(1)]*(r-2*m)
        freq.extend([F(0)]*(3*r-len(freq)))
        assert len(freq) == 3*r and sum(freq) == r
        coeff = [2*perturb(f)-1 for f in freq]
        assert all(coeff)
        opt = tuple(int(c > 0) for c in coeff)
        cols[a] = opt
        seen.add(opt)
        rows[a] = recipes, coeff, sum(max(0, c) for c in coeff)
    assert len(seen) == (2**m if changing else 1)
    for a, (recipes, coeff, height) in rows.items():
        for b, vertex in cols.items():
            loss = F(sum(g((x & b).bit_count()+pin) for x, pin in recipes), m+1)
            slack = height - sum(c*bit for c, bit in zip(coeff, vertex))
            assert 0 <= slack <= 6*m*rho
            assert bool(slack) == (changing and a != b)
            value = scale*((1-rho)*loss + rho*uniform(r, b.bit_count()+1, 0) + slack)
            j = (a & b).bit_count()
            assert g(j) <= value <= g(j)+delta
            assert 0 < value <= m*m
            d += 1
    return d


if __name__ == "__main__":
    print("uniform moment cases", margin())
    print("cube entries", sum(test(r, m, ell) for m in range(3, 7)
                              for r in (m, 2*m, 2*m+1) for ell in (1, m)))
