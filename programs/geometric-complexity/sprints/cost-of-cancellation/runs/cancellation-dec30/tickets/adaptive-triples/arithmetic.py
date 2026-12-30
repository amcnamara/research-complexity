"""Exact finite tests for the singleton, interpolation and line estimates."""

from fractions import Fraction as F
from itertools import combinations, product

p = F(1, 3072)
s = 3 * p * (1 - p)**2
tau = 1 / s


def subsets(n):
    for weight in range(n + 1):
        for seq in combinations(range(n), weight):
            yield frozenset(seq)


def center(a, order, n):
    # One order for each triple suffices to test the constants.
    payload = [i for i in order if i not in a]
    scale = 1 + len(payload)**2
    w = [1 if i in a else F(1, scale) for i in range(n)]
    for i, j in combinations(range(n), 2):
        if i in a and j in a:
            w.append(-2)
        elif i not in a and j not in a:
            w.append(F(2, scale))
        else:
            rank = payload.index(j if i in a else i)
            w.append(-F(2*rank+1, scale))
    return w


def line_gap(u, v, multiplier):
    return multiplier * sum(abs(x)+abs(y)-abs(x+y) for x, y in zip(u, v))


def paired():
    n = 7
    words = list(subsets(n))
    law = {w: p**len(w) * (1-p)**(n-len(w)) for w in words}
    rows = {}
    for idx, a in enumerate(w for w in words if len(w) == 3):
        price = center(a, range(n) if idx % 2 else reversed(range(n)), n)
        assert sum(map(abs, price)) <= 13
        readings = [n*price[i]-sum(price[:n]) for i in range(n)]
        events = {w for w in words if len(w & a) == 1}
        assert sum(law[w] for w in events) == s
        rows[a] = (price, readings, events)
    pairs = 0
    for (u, g, x), (v, h, y) in combinations(rows.values(), 2):
        both = sum(law[w] for w in x & y)
        assert both >= s*s
        for gap in (line_gap(g, h, 4*tau), line_gap(u, v, 2*17*tau)):
            assert gap > 2*tau
            # With two rows only the shared events have a nonzero Jensen gap.
            assert gap * both / (2*s) >= F(1, 2)
        pairs += 1
    return pairs


def interpolation():
    n = 6
    words = list(subsets(n))
    keys = [u for u in words if len(u) <= 2]
    count = 0
    for base, x in product(words, repeat=2):
        changed = base ^ x
        k = len(changed)
        # Coefficients from the one- and two-bit differences.
        coeff = {base: 1-k+k*(k-1)//2}
        coeff.update({base ^ {i}: 2-k for i in changed})
        coeff.update({base ^ {i, j}: 1 for i, j in combinations(changed, 2)})
        assert sum(map(abs, coeff.values())) <= 1 + 2*n + 2*n*(n-1)
        for monomial in keys:
            assert sum(c for y, c in coeff.items() if monomial <= y) == (monomial <= x)
        count += 1
    return count


def endpoints():
    # Fractional readings, both signs of the determinant, real line scaling.
    count = 0
    for b, c, d, e in product([F(1), F(3, 2)], [F(3, 5), F(-2, 3)],
                              [F(-5, 4), F(7, 6)], [F(4, 3), F(-6, 5)]):
        det = b*e-c*d
        if abs(det) < 1:
            continue
        sign = 1 if det > 0 else -1
        bound, m = 2, 8
        g = 8*m*bound**3
        radius = 2*bound*g
        end = F(1, 4*bound)
        ratios = [c/b, (c+end*(e-c))/(b+end*(d-b))]
        lo = -(-g*min(ratios)//1)
        hi = (g*max(ratios))//1
        assert -radius <= lo <= hi <= radius and hi-lo >= m
        samples = []
        for i in range(lo, lo+m+1):
            r, t = sign*(e*g-d*i), sign*(b*i-c*g)
            assert min(r, t) >= 0 and r+t <= 2*g*abs(det)
            assert r*b + t*d == abs(det)*g and r*c + t*e == abs(det)*i
            assert max(2*i*j-j*j for j in range(-radius, radius+1)) == i*i
            samples.append(g*abs(det)*i*i)
        assert all(x-2*y+z == 2*g*abs(det)
                   for x, y, z in zip(samples, samples[1:], samples[2:]))
        count += 1
    return count


def balanced():
    count = 0
    for g in range(1, 6):
        for r in range(1, 4):
            groups = [set(range(r*i, r*i+r)) for i in range(g)]
            ones = set(range(g*r, 2*g*r))
            for i, j in product(subsets(g), repeat=2):
                active = ones.union(*(groups[z] for z in j))
                cut = ones.union(*(groups[z] for z in i))
                cut.update(range(2*g*r, 2*g*r+2*r*(g+1)-len(cut)))
                assert len(cut) == 2*r*(g+1) and max(cut) < (3*g+2)*r
                score = len(cut & active)*len(cut - active)
                assert (r*(g+1))**2 - score == r**2*(1-len(i & j))**2
                count += 1
    return count


if __name__ == "__main__":
    print("triple pairs", paired())
    print("interpolations", interpolation())
    print("fractional reading matrices", endpoints())
    print("padded cuts", balanced())
