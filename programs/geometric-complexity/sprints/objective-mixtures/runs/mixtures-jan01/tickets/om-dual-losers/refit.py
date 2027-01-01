"""Finite direct-mask and cap identities. No implementation of the external lift."""
from itertools import combinations, product
from math import factorial
from fractions import Fraction as F
from checks import loss, mod_rank


def basis(rows):
    p = 1000003
    pivots = {}
    out = []
    for a, row in rows:
        v = list(row)
        for i in range(len(v)):
            h = v[i] % p
            if h:
                if i not in pivots:
                    c = pow(h, -1, p)
                    pivots[i] = [(x*c) % p for x in v]
                    out.append((a, row))
                    break
                v = [(x-h*y) % p for x, y in zip(v, pivots[i])]
    return out


def exact(r):
    k = 3*r
    coords = list(combinations(range(k), 2))
    d = len(coords)
    rows = [(set(a), [int(i in a and j in a) for i, j in coords])
            for a in combinations(range(k), r)]
    eps = F(1, d**(3*d//2))
    # Smaller proxy than the first-round resolution. Only use the bound on diameter.
    K0 = 1 << ((d**(2*d)).bit_length()-1)
    assert 2*d*F(1, K0) < eps/2
    error = 100*d*d*factorial(d)*eps
    assert error*8*d*F(3, 2)**(2*(r-2)) < 1
    count = 0
    for size in range(2, 2*r+1):
        V = set(range(size))
        select = basis((a, row) for a, row in rows if len(a & V) in (1, 2))
        assert len(select) == d-1
        disjoint = next((a, y) for a, y in rows if a.isdisjoint(V))
        assert mod_rank([row for a, row in select+[disjoint]]) == d
        core = [row for a, row in rows if (a & V) == {0}]
        y = [F(99*sum(u), 100*len(core)) + F(sum(v), 100*(d-1))
             for u, v in zip(zip(*core), zip(*(row for a, row in select)))]
        assert sum(y) == r*(r-1)//2
        for t in (0, eps/100, eps):
            # The two terms are genuine mixture vectors. Check the one
            # fixed linear contrast used in the geometric argument.
            dy = [(1+t)*a-t*b for a, b in zip(y, disjoint[1])]
            assert min(dy) > 0 and max(dy) <= 2
            assert sum(dy) == sum(y)
            b = [2-r*((i in V)+(j in V))+r*(r-1)*(i in V and j in V) for i, j in coords]
            assert sum(q*c for q, c in zip(b, dy)) == -r*(r-1)*t
            for val, (i, j) in zip(dy, coords):
                if i != 0:
                    continue
                z = val/max(dy)
                margin = F(2, K0)
                if j in V:
                    assert z+margin < F(1, 16)
                else:
                    assert z-margin > F(1, 5)
                count += 1
    print("r", r, count, "tight-basis and pin-pair tests")


def caps():
    count = 0
    # Check the four high-slot tests including an exact upper endpoint.
    for power in range(4, 11):
        K = 2**power
        for n in range(K, 2*K+1):
            high = (power+1, power-1, power-2, power-3)
            selected = all(((n >> j) & 1) == 0 for j in high)
            assert selected == (n < K+K//8)
            count += 1
    for digits in product(range(5), repeat=4):
        prob = 4-max(digits)
        assert 0 <= prob <= 4
        assert 4-sum(digits) <= prob <= min(4-x for x in digits)
        count += 1
    print(count, "slot checks")

    # Direct fractional lifts. All coordinates are integer numerators
    # with denominator 4^k, including the tested pair marginals.
    k, r = 9, 3
    coords = list(combinations(range(k), 2))
    masks = [set(a) for a in combinations(range(k), r)]
    total = 0
    for pin in (0, 4, 8):
        p = [4 if i == pin else (2*i+pin) % 5 for i in range(k)]
        dist = []
        for bits in product((0, 1), repeat=k):
            mass = 1
            for i, bit in enumerate(bits):
                mass *= p[i] if bit else 4-p[i]
            if mass:
                dist.append((bits, mass))
        assert sum(x[1] for x in dist) == 4**k
        for a in masks:
            paid = 0
            for i, j in coords:
                y = int(i in a and j in a)
                bins = [[y*(p[i] if s else 4-p[i])*(p[j] if t else 4-p[j])
                         for t in (0, 1)] for s in (0, 1)]
                assert sum(map(sum, bins)) == 16*y
                for s in (0, 1):
                    assert sum(bins[s]) <= 4*(p[i] if s else 4-p[i])
                    assert sum(row[s] for row in bins) <= 4*(p[j] if s else 4-p[j])
                    for t in (0, 1):
                        paid += (2-r*(s+t)+r*(r-1)*s*t)*bins[s][t]
            expected = sum(mass*loss(0, 1, sum(bits[i] for i in a)) for bits, mass in dist)
            assert paid*4**k == 16*r*(r-1)*expected >= 0
            total += 1
    print(total, "fractional cap payments")


if __name__ == "__main__":
    for size in (3, 4, 5):
        exact(size)
    caps()
