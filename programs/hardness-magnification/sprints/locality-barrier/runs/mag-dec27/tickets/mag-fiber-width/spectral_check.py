"""Exact finite checks for (16) and (17) with four words and two real slots."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, isqrt, prod


def walsh(values):
    # Unnormalized. Work entirely with integers.
    result = values.copy()
    span = 1
    while span < len(result):
        for base in range(0, len(result), 2 * span):
            for i in range(base, base + span):
                x, y = result[i], result[i+span]
                result[i], result[i+span] = x+y, x-y
        span *= 2
    return result


def words(x):
    return [(x >> shift) & 15 for shift in range(0, 16, 4)]


def pack(lst):
    return sum(v << (4*i) for i, v in enumerate(lst))


def hit(lst):
    # One specified pattern of projection bits plus one affine equation
    # and one adaptive agreement bit. No true collision can survive.
    if any(lst[i] ^ lst[j] in (0, 1, 2) for i, j in combinations(range(4), 2)):
        return 0
    if sum(lst) % 2:
        return 0
    mask = 0x493a if lst[0] & 1 else 0xa39c
    return int((pack(lst) & mask).bit_count() % 2 == 0)


def extension(z):
    law = [0]*(1 << 16)
    for i, j in permutations(range(4), 2):
        k, h = sorted(set(range(4)) - {i, j})
        for relabel in permutations(range(16), 2):
            parts = [0]*4
            parts[i], parts[j] = relabel[z[0]], relabel[z[1]]
            for parts[k], parts[h] in product(range(16), repeat=2):
                law[pack(parts)] += 1
    return law


def averaging():
    size = 1 << 16
    support = [sum(v != 0 for v in words(x)) for x in range(size)]
    values = [hit(words(x)) for x in range(size)]
    distinct = [int(len(set(words(x))) == 4) for x in range(size)]
    assert 0 < sum(values) < sum(distinct)
    assert all(f <= d for f, d in zip(values, distinct))
    coeff = walsh(values)
    for z in product(range(2), repeat=2):
        law = extension(z)
        total = sum(law)
        assert total == 12 * 240 * 256
        fiber_mass = Fraction(sum(x*y for x, y in zip(values, law)), total)
        b = Fraction(14*13, 16**2)
        assert fiber_mass == b * Fraction(sum(values), sum(distinct)) * (z[0] != z[1])
        signs = walsh(law)
        assert all(abs(x)*(1 << j) <= total for x, j in zip(signs, support))
        terms = [x*y for x, y in zip(coeff, signs)]
        assert sum(terms) == fiber_mass * total * size
        for limit in range(5):
            tail = sum(v for v, j in zip(terms, support) if j > limit)
            assert abs(tail)*(1 << limit) <= sum(map(abs, coeff))*total
    print("m=4, width of lists=16 bits, fiber size", sum(values),
          "extensions", 4*total, "damping checks", 4*size, "tails", 20)


def chebyshev(n, x):
    u, v = Fraction(1), x
    for _ in range(n):
        u, v = v, 2*x*v-u
    return u


def approximation(width, t):
    levels = []
    a = t
    while a < width:
        d = 1 + isqrt((9*t*t*width - 1)//a)
        scale = chebyshev(d, Fraction(width + a, width - a))
        levels.append((a, d, scale))
        a *= 2
    degree = t + sum(d for _, d, _ in levels)
    assert degree**2 <= 16**2 * width*t
    readings = []
    for x in range(width+1):
        value = prod(Fraction(i-x, i) for i in range(1, t+1))
        for a, d, scale in levels:
            value *= chebyshev(d, Fraction(width + a - 2*x, width - a))/scale
        assert abs(value - int(x == 0))*(1 << t) <= 1
        readings.append(value)
    # Coefficient of a j-set of disagreement bits by finite differences.
    for j in range(width + 1):
        coefficient = sum((-1)**(j-i)*comb(j, i)*readings[i] for i in range(j+1))
        assert abs(coefficient) <= 2**(j+1)
        if j > degree:
            assert coefficient == 0
    print(f"W={width}, t={t}, raw degree={degree}, Boolean weights={width+1}")


if __name__ == "__main__":
    averaging()
    for case in ((10, 9), (18, 9), (37, 9), (79, 12), (352, 2)):
        approximation(*case)
