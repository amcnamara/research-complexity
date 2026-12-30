"""Same numbers of intervals with two-pattern and full-cell caps."""
from itertools import product
from fractions import Fraction as Q
from random import Random
from cells import words


def two_patterns(x, y, a, b):
    return len(set(x[:a] + x[a+1:] + y[:b] + y[b+1:])) == 1


def caps():
    checked = 0
    for k in range(2, 7):
        for a, b in product(range(k), repeat=2):
            counts = dict.fromkeys(words(2), 0)
            pairs = dict.fromkeys(words(2), 0)
            for x, y in product(words(k), repeat=2):
                counts[x[a], y[b]] += 1
                pairs[x[a], y[b]] += two_patterns(x, y, a, b)
                checked += 1
            assert set(counts.values()) == {4**(k-1)}
            assert set(pairs.values()) == {2}
    return checked


def payments():
    rng = Random(2291)
    k, r = 3, 2
    m = p = k*r
    d = m*m
    scale = p*d
    count = 0
    for _ in range(24):
        # Units of 1/(p*d) for the prices. Equal label masses of two,
        # two equiprobable patterns per block. Odd parity around the cycle.
        theta = [[rng.randint(-1, 1) for _ in range(m)] for _ in range(m)]
        for j in range(p):
            xside = rng.randrange(2) == 0
            q = [rng.randrange(2) for _ in range(m)]
            base_x, base_y = [[rng.choice(words(k)) for _ in range(r)] for _ in range(2)]
            loss = mixed = whole = thin = thin_min = residual = coarse = minimum = 0
            for i, l, t in product(range(r), range(r), range(2)):
                x = tuple(z ^ t for z in base_x[i])
                y = tuple(z ^ t ^ (i*l) for z in base_y[l])
                # Each positive pattern has unit mass. Compute the block
                # slope and both versions of the pattern price.
                price = slope = 0
                for a, b in product(range(k), repeat=2):
                    left, right = i*k+a, l*k+b
                    u, v, z = ((x[a], y[b], q[left]) if xside
                               else (y[b], x[a], q[right]))
                    term = (u-z)*v*theta[left][right]
                    mixed += term
                    # Price the mixed part of a fine pattern at minimal
                    # intercept. Its complement uses only subblock bits.
                    paid = int(u != z)*v
                    minimum += paid+term
                    xa = x[:k//2] if a < k//2 else x[k//2:]
                    yb = y[:k//2] if b < k//2 else y[k//2:]
                    xx = xa[a if a < k//2 else a-k//2]
                    yy = yb[b if b < k//2 else b-k//2]
                    fixed, free = (xx, yy) if xside else (yy, xx)
                    coarse += int(fixed != z)*(scale//m-free)
                    price += int(u != z)
                    slope += term
                    # Vary each split freely, including both endpoints.
                    frac = Q(rng.randrange(5), 4)
                    w = int(u != z)+term
                    assert w >= 0
                    whole += w*frac+w*(1-frac)
                    count += 1
                loss += price*(scale//m)
                residual += price*(scale//m-1)
                assert abs(slope) <= price
                thin += price*(scale//m)+slope
                thin_min += price+slope
            assert loss == m*scale
            assert minimum+coarse == thin == whole+residual == thin_min+residual == loss+mixed
    return count


def moments():
    # Enumerate all sign words for the coefficient matrix and for both
    # banks in dimensions through three.
    count = 0
    for m in range(1, 4):
        signs = [tuple(2*b-1 for b in x) for x in words(m)]
        outer = [tuple(a*b for a, b in product(x, y)) for x, y in product(signs, repeat=2)]
        for v in words(m*m):
            total = sum(sum((2*a-1)*b for a, b in zip(v, z))**4 for z in outer)
            assert total <= 9*m**4*len(outer)
            count += 1
    return count


if __name__ == "__main__":
    print("pattern checks", caps())
    print("fractional coordinates", payments())
    print("fourth moments", moments())
