"""Signed encodings and product controls for bands.md. Exact arithmetic only."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def block(i, g, a=None, shift=0):
    x = 2 + i*(3*g+1)
    ans = {x+2*g+j for j in range(g) if j != a}
    if a is None:
        ans.add(x+3*g)
    else:
        ans.update((x+a, x+g+(a+shift) % g))
    assert len(ans) == g+1
    return ans


def array(edges, masks, weight):
    a = [0]*len(edges)
    for mask in masks:
        for j, (x, y) in enumerate(edges):
            if x in mask and y in mask:
                a[j] += weight
    return a


def example(t=2, g=4, length=3):
    r = t*(g+1)+1
    k = 3*r
    edges = list(combinations(range(k), 2))
    base = [{1} | set().union(*(block(i, g) for i in range(t)))]
    z = array(edges, base, g**2)
    offset = g*g
    width = (2*offset).bit_length()
    low = 20*r
    mul = 1 << (16*r)
    top = low+width*length+10
    mass = 1 << top
    noise = comb(k-2, r-2)
    seen_base = None
    seen_digit = {}
    checks = 0
    assert t == 2
    locs = [subset for j in range(1, length+1)
            for subset in combinations(range(length), j)]
    for sigma in product(range(2), repeat=t):
        groups = [[{1} | set().union(*(block(i, g, x if i == j else None, sigma[i])
                                      for i in range(t))) for x in range(g)] for j in range(t)]
        active = [{0} | set().union(*(block(i, g, x[i], sigma[i]) for i in range(t)))
                  for x in product(range(g), repeat=t)]
        one = [array(edges, group, g) for group in groups]
        joint = array(edges, active, 1)
        b = [joint[j] - sum(u[j] for u in one) + (t-1)*z[j] for j in range(len(edges))]
        if seen_base is None:
            seen_base = b
        assert seen_base == b
        for bands in product(locs, repeat=t):
            active_weight = [sum(1 << (low+width*j) for j in band)//mul for band in bands]
            assert all(w >= 1 for w in active_weight)
            blank = mass+t-1-sum(active_weight)
            assert blank > 0
            digits = {}
            for e, (x, y) in enumerate(edges):
                low_part = mul*b[e]+noise
                assert abs(low_part) < 1 << low
                p = max(low_part, 0) + mass*mul*z[e]
                n = max(-low_part, 0)
                owners = sorted({(u-2)//(3*g+1) for u in (x, y) if 2 <= u < 2+t*(3*g+1)})
                for pos in range(length):
                    for side in range(2):
                        val = offset
                        if len(owners) > side:
                            i = owners[side]
                            val += (-1)**side*(pos in bands[i])*(one[i][e]-z[e])
                            key = (e, side, sigma[i], pos in bands[i])
                            assert seen_digit.setdefault(key, val) == val
                        assert 0 <= val < 1 << width
                        if side == 0:
                            p += val << (low+width*pos)
                        else:
                            n += val << (low+width*pos)
                expected = noise+mul*(joint[e]+blank*z[e]+sum(
                    (active_weight[i]-1)*one[i][e] for i in range(t)))
                assert p-n == expected > 0
                digits[x, y] = p
                checks += 1
            for i in range(t):
                x = 2+i*(3*g+1)
                y = x+g
                entries = [(digits[x, y] >> (low+width*j)) % (1 << width)
                           for j in range(length)]
                assert (any(z != offset for z in entries)) == (sigma[i] == 0)
    return checks


def interpolation():
    count = 0
    for d in range(1, 16):
        nodes = [1] + [1024*j*j for j in range(1, d+1)]
        weights = [prod((Q(y, y-x) for y in nodes if y != x), start=Q(1))
                   for x in nodes]
        assert sum(weights) == 1
        assert sum(abs(w) for w in weights[1:]) <= Q(1, 128)
        for power in range(1, d+1):
            assert sum(w*comb(x, power) for x, w in zip(nodes, weights)) == 0
            count += 1
    return count


def predictions():
    count = 0
    for g in (4, 6, 8, 10, 12):
        for size in range(1, g//2+1):
            for choice in combinations(range(g), size):
                assert set(choice) != {(i+1) % g for i in choice}
                count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Exact paired cells", example())
    print("Vanishing binomial moments", interpolation())
    print("Distinct choices under shift", predictions())
