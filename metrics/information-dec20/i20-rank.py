"""Exact controls for full cuts, interval orientation, and repetition counts."""

from itertools import combinations, permutations, product
from math import prod

I = range(3)


def choi(u, v):
    return (sum((u[i]**2 + u[i-1]**2) * v[i]**2 for i in I)
            - 2 * sum(u[i] * u[j] * v[i] * v[j] for i, j in combinations(I, 2)))


def matrix(u, reverse=False):
    step = 1 if reverse else -1
    return [[u[i]**2 + u[(i+step) % 3]**2 if i == j else -u[i]*u[j]
             for j in I] for i in I]


def transpose(m):
    return list(zip(*m, strict=True))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in transpose(b)] for row in a]


def quadratic(m, v):
    return mul(mul([v], m), transpose([v]))[0][0]


def check_psd(m):
    for n in range(1, len(m)+1):
        for s in combinations(range(len(m)), n):
            det = 0
            for p in permutations(s):
                inv = sum(a > b for a, b in combinations(p, 2))
                det += (-1)**inv * prod(m[i][j] for i, j in zip(s, p, strict=True))
            assert det >= 0


def cuts():
    # One bit per coordinate, denominator of the dyadic grid cleared.
    total = 0
    for bits in product((0, 1), repeat=12):
        x, a, b, z = (bits[j:j+3] for j in range(0, 12, 3))
        u = [x[i]-a[i] for i in I]
        v = [z[i]-b[i] for i in I]
        w = choi(u, v)
        assert w >= 0
        total += w
        for k in range(1, 12):
            if k == 6:
                m, point = matrix(u), v
            else:
                # At the left cuts the prefix supplies part of u. At the
                # right cuts the suffix supplies part of v, in reverse order.
                if k < 6:
                    point = [x[i] * (i < k) - a[i] * (i+3 < k) for i in I]
                    shift = [u[i]-point[i] for i in I]
                    base = matrix(v, reverse=True)
                else:
                    point = [z[i] * (i+9 >= k) - b[i] * (i+6 >= k) for i in I]
                    shift = [v[i]-point[i] for i in I]
                    base = matrix(u)
                h = [[int(i == j) for j in I] + [shift[i]] for i in I]
                m = mul(transpose(h), mul(base, h))
                point.append(1)
            assert quadratic(m, point) == w
            check_psd(m)
    assert total == 6144
    print("45056 full cut entries and all principal minors, mass", total)


def interval():
    # Small Gaussian integers. Pairs of integers avoid floating point entirely.
    def times(x, y):
        a, b = x
        c, d = y
        return a*c-b*d, a*d+b*c

    def norm_sum(values):
        re, im = zip(*values, strict=True)
        return sum(re)**2 + sum(im)**2

    def conj(x):
        return x[0], -x[1]

    basis = ((1, 0), (0, 1), (1, -1))
    indices = tuple(product(range(2), repeat=2))
    controls = 0
    for psi, phi, op in product(product(basis, repeat=2), product(basis, repeat=2),
                                product(basis, repeat=4)):
        direct = norm_sum(times(conj(phi[j]), times(op[2*j+i], psi[i]))
                          for i, j in indices)
        # Squared inner product of vec(op) with conjugate(psi) tensor phi.
        def lifted(first):
            return norm_sum(times(conj(op[2*j+i]), times(first(psi[i]), phi[j]))
                            for i, j in indices)
        assert direct == lifted(conj)
        controls += direct != lifted(lambda x: x)
    assert controls > 0
    print("6561 interval entries, omitting transpose failed", controls)


def schedule():
    counts = [0]*16
    length = 0
    for j in range(1, 2**15):
        m = (j & -j).bit_length()
        counts[m] += 1
        length += 12*m
        assert length <= 24*j
        assert all(counts[k] == j//2**(k-1) - j//2**k for k in range(1, 16))
    print("32767 schedule prefixes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    cuts()
    interval()
    schedule()
