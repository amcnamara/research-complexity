"""Exact antipodal allocations for the fixed-winner two-pattern control."""

from functools import lru_cache
from itertools import combinations, product
from math import comb, prod

from polygons import g, words


def opposite(z):
    return tuple(-x for x in z)


@lru_cache(maxsize=None)
def signs(d):
    return tuple(product((-1, 1), repeat=d))


def chi(z, s):
    return prod(z[i] for i in s)


@lru_cache(maxsize=None)
def split_table(h, y, gamma, a):
    """Product weights on every antipodal selector, scaled by W^(pairs-1)."""
    def amount(z):
        return gamma*sum(i != j for i, j in zip(z, y)) + a*(prod(z)-prod(y))
    representatives = [z for z in signs(h) if z[0] == 1]
    total = h*gamma - 2*a*prod(y)
    values = {z: amount(z) for z in signs(h)}
    assert min(values.values()) >= 0
    assert all(values[z]+values[opposite(z)] == total for z in signs(h))
    accum = {z: 0 for z in signs(h)}
    for orientations in signs(len(representatives)):
        selected = [z if bit == 1 else opposite(z)
                    for z, bit in zip(representatives, orientations)]
        weight = prod(values[z] for z in selected)
        assert weight >= 0
        for z in selected:
            accum[z] += weight
    assert all(accum[z] == values[z]*total**(len(representatives)-1) for z in signs(h))
    return values, total


def target(d):
    k = 3*d
    gamma = 2*(k+3)**2
    budget = gamma*(1+comb(d-1, 2))
    chars = [(i,) for i in range(d)]+[(0, i, j) for i, j in combinations(range(1, d), 2)]
    left = [budget-gamma*sum(i in s for s in chars) for i in range(d)]
    assert min(left) >= 0
    checks = den_zero = 0
    for f, literal in product(range(3), product(words(2), repeat=d)):
        loss = {z: g(f+sum(x[int(i == 1)] for i, x in zip(z, literal))) for z in signs(d)}
        pair = {z: v+loss[opposite(z)] for z, v in loss.items()}
        for y in signs(d):
            den_zero += int(pair[y] == 0)
            # Scale the share by den, then all character coefficients by 2^d.
            den = 2*max(pair[y], 1)
            scale = den*(2**d)
            raw = {z: pair[z]*(den//2+z[0]*y[0]*(loss[y]-loss[opposite(y)]))
                   for z in signs(d)}
            rem = {z: loss[z]*den-raw[z] for z in signs(d)}
            assert rem[y] == 0 and min(raw.values()) >= 0
            assert all(raw[z]+raw[opposite(z)] == den*pair[z] for z in signs(d))
            paid = {z: sum(x for x, i, j in zip(left, z, y) if i != j)*scale for z in signs(d)}
            common = sum(left)*scale
            for s in chars:
                a = sum(v*chi(z, s) for z, v in rem.items())
                assert 2*abs(a) <= gamma*scale
                column, mass = split_table(len(s), tuple(y[i] for i in s), gamma*scale, a)
                common += mass
                for z in signs(d):
                    paid[z] += column[tuple(z[i] for i in s)]
            assert common == scale*budget*d
            for z in signs(d):
                pure = loss[z]+budget*sum(i != j for i, j in zip(z, y))
                assert paid[z]+raw[z]*2**d == scale*pure
                assert paid[z]+paid[opposite(z)] == common
                for a, b in [(1, 0), (3, 1), (2, 1), (1, 1)]:
                    # Subtract b times the full common payment from the pure sum.
                    correction = a*paid[z]+b*paid[opposite(z)]-b*common
                    assert correction == (a-b)*paid[z] >= 0
                    got = correction+(a*raw[z]+b*raw[opposite(z)])*2**d
                    assert got == scale*((a-b)*pure+b*pair[z])
                checks += 1
    print("target", d, "entries", checks, "zero denominators", den_zero)


def offsets(d):
    """Twice the count-lift deficits on the full antipodal local cube."""
    checks = 0
    for c, index, sign in product(product((-1, 0, 1), repeat=d), range(d), signs(d)):
        mass = sum(map(abs, c))
        # Twice a vertex score = -mass + linear term. Midpoint readings vanish.
        linear = [2*x+(2*d-mass*int(i == index))*s
                  for i, (x, s) in enumerate(zip(c, sign))]
        delta = 2*d*d
        center = delta + mass
        assert sum(map(abs, linear)) <= center
        for z in signs(d):
            # Each orientation column is here multiplied by d.
            entries = [d*(abs(a)-a*t)+center-sum(map(abs, linear))
                       for a, t in zip(linear, z)]
            assert min(entries) >= 0
            assert sum(entries) == d*(delta+mass-sum(a*t for a, t in zip(linear, z)))
            for a, b in [(1, 0), (2, 1), (1, 1)]:
                support = delta*(a-b)
                reading = -(a+b)*mass+(a-b)*sum(u*v for u, v in zip(linear, z))
                assert (a-b)*sum(entries)+2*b*mass*d == (support-reading)*d
            checks += 1
    print("offsets", d, checks)


if __name__ == "__main__":
    for width in range(1, 5):
        target(width)
        offsets(width)
    print("distinct local antipodal tables", split_table.cache_info().currsize)
