"""Exact finite checks for the independent-input timing theorem. No dependencies."""
from itertools import product
from random import Random


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k in pivots:
                x ^= pivots[k]
            else:
                pivots[k] = x
                break
    return len(pivots)


def mul(x, y, modulus):
    out = 0
    while y:
        if y & 1:
            out ^= x
        x <<= 1
        if x.bit_length() == modulus.bit_length():
            x ^= modulus
        y >>= 1
    return out


def audit(width, modulus, layouts):
    size = 1 << width
    assert all(mul(x, y, modulus) for x in range(1, size) for y in range(1, size))
    cube = [mul(mul(x, x, modulus), x, modulus) for x in range(size)]
    tests = 0
    for v in layouts:
        h = rank(v)
        profile = []
        pivot = next(j for j in range(len(v)) if rank(v[:j+1]) >= rank(v[j+1:]))
        for j in range(1, len(v)):
            left, right = v[:j], v[j:]
            d, big = sorted((rank(left), rank(right)))
            k = d + big - h
            assert rank(left if j <= pivot else right) == d
            profile.append(d)
            polar = [[cube[x ^ y] ^ cube[x] ^ cube[y] for y in right] for x in left]
            values = []
            for mask in range(size):
                rows = [sum(((a & mask).bit_count() % 2) << i for i, a in enumerate(row))
                        for row in polar]
                r = rank(rows)
                assert r <= d
                values.append(1 << (d - r))
                tests += 1
            assert sum(values) * (1 << big) == size * ((1 << big) + (1 << d) + (1 << k) - 2)
            assert sum(values) <= 3 * size
        assert sum(profile) >= h*h//4
    return tests


def compare(h, g):
    basis = [1 << i for i in range(h)]
    near = basis + [0] * (h+g)
    far = basis + [0] * g + basis
    adjacent = [x for x in basis for _ in range(2)] + [0] * g

    def mass(v):
        return sum(min(rank(v[:i]), rank(v[i:])) for i in range(1, len(v)))

    assert len(near) == len(far) == len(adjacent)
    assert mass(near) == h*h//4
    assert mass(far) == h*(h+g)
    assert mass(adjacent) <= h*(2*h-1)
    return near, far, adjacent


def endpoint():
    # Bell-state Pauli measurements. Squared norm before dividing by sqrt(2).
    for x, y in product(range(2), repeat=2):
        left = [(1, 0), (0, 1)][x]
        right = (1, (-1)**y)
        assert sum(t*t for t in right) == 2
        assert sum(a*b for a, b in zip(left, right)) == (-1)**(x*y)


if __name__ == '__main__':
    rng = Random(885)
    for width, modulus in [(2, 0b111), (3, 0b1011), (4, 0b10011), (5, 0b100101)]:
        examples = list(compare(width, 2*width))
        examples.extend([rng.randrange(1 << width) for _ in range(10)] for _ in range(40))
        if width <= 3:
            examples.extend(product(range(1 << width), repeat=4))
        print(width, len(examples), audit(width, modulus, examples), 'mask-cut checks')
    endpoint()
    compare(32, 1024)
    print('Bell signs and rank-32 gap comparison passed')
