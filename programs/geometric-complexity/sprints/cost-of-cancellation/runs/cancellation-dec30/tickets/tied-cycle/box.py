"""Exact stress tests for the plane and the two folded polygons in box.md."""
from itertools import combinations, product
from math import gcd


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def evaluate(w, t):
    value = 0
    for digit in reversed(w):
        value = value*t + digit
    return value


def fold(u, v, scale, radius):
    """Support recursion on the normalized dyadic graph, including ties."""
    p = (2*radius).bit_length() - 1
    assert 2**p == 2*radius
    a = 4*scale*radius*v + 4*radius**2*u
    b = -4*radius**2*u
    total = -2*scale*radius*v - radius**2*u
    for _ in range(p):
        assert a % 2 == b % 4 == 0
        g = max(0, a+b)
        total += g
        a, b = a//2 - g, b//4
    return total + max(0, a+b)


def samples(u, v, scale, radius):
    """Independent check from parabola rounding and the two endpoints."""
    choices = {-radius, radius}
    if u > 0:
        k = scale*v//u
        choices.update(i for i in (k, k+1) if abs(i) <= radius)
    return max(2*scale*v*i - u*i*i for i in choices)


def test_box(dim, height):
    t = 2**(5 + 3*height.bit_length())
    bound = (2*t)**dim
    scale, radius, denom = 16*bound**4, 32*bound**5, 4*bound**2

    def support(u, v):
        for a, b in ((u, v), (-u, -v)):
            assert fold(a, b, scale, radius) == samples(a, b, scale, radius)
        return samples(u, v, scale, radius) + samples(-u, -v, scale, radius)

    rays = {}
    for w in product(range(-height, height+1), repeat=dim):
        if not any(w):
            continue
        common = gcd(*w)
        u, v = evaluate(w, t), evaluate(w, 2*t)
        assert u != 0 and max(abs(u), abs(v)) < bound
        ray = tuple(z//common for z in w)
        coords = u//common, v//common
        assert rays.setdefault(ray, coords) == coords
    values = {p: support(*p) for p in rays.values()}
    independent = 0
    for x, y in combinations(rays, 2):
        p, q = rays[x], rays[y]
        a, b = p
        c, d = q
        assert (a*d == b*c) == (x == tuple(-r for r in y))
        assert values[p] + values[q] - support(*add(p, q)) >= 15
        if a*d == b*c:
            continue
        independent += 1
        for i in (1, bound//2, bound-1):
            vals = [support((denom-j)*a+j*c, (denom-j)*b+j*d)
                    for j in (i-1, i, i+1)]
            assert vals[0]+vals[2]-2*vals[1] >= denom*31*bound
    print(dim, height, "rays", len(rays), "independent pairs", independent)


if __name__ == "__main__":
    for r in (1, 2, 4, 8):
        for a, b in product(range(-8, 9), repeat=2):
            assert fold(a, b, 1, r) == max(2*b*i - a*i*i for i in range(-r, r+1))
    for case in ((2, 3), (3, 2), (4, 1)):
        test_box(*case)
