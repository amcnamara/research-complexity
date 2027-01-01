"""Exact tests of the simplex control and a sparse interior displacement."""
from fractions import Fraction as F
from itertools import product


def read(m, distribution):
    """Read the output, individual marginals and payments of the fixed table."""
    word, neg = {}, {0: F(0), 1: F(0)}
    height, w, aux = F(0), [F(0)] * m, [F(0)] * m
    assert sum(distribution.values()) == 1
    for (h, j, q), mass in distribution.items():
        assert mass >= 0
        word[h, j] = word.get((h, j), 0) + mass
        neg[q] += mass
        height += (h + q) * mass
        for i in range(m):
            w[i] += (q + (j == i)) * mass
        if h == 0 and q == 1 and j < m:
            aux[j] += mass
    lows = (0, height - 1, (sum(w) - 1) / m)
    highs = (1, height, *w)
    assert max(lows) <= min(highs)
    assert sum(aux) <= min(height, *w)
    return height, w, word, neg, [height - sum(aux), *aux]


def check(m):
    # Horizontal vertex m is zero. Negative endpoints are 0 and the ones vector.
    for key in product(range(2), range(m + 1), range(2)):
        _, _, _, _, pay = read(m, {key: F(1)})
        if key[2] == 0:
            assert pay == [key[0]] + [0] * m
    # Vary individual corners without changing either marginal.
    count = 0
    for denom, t in product((4 * m + 4, 10**6), (F(1), F(1, 3), F(1, 10**6))):
        e = F(1, denom)
        c = F(1, m + 1)
        y = c - e / (2 * (1 - e))
        assert y > 0 and m * y < 1
        mass = {(h, j, 0): t * (1 - e) * (y if j < m else 1 - m*y) / 2
                for h, j in product(range(2), range(m + 1))}
        mass[0, m, 0] += 1 - t
        delta = t * e / (4 * (m + 1))
        for j, q in product(range(m + 1), range(2)):
            key = (0, j, q)
            mass[key] = mass.get(key, 0) + 2 * delta
        H, w, word, neg, pay = read(m, mass)
        assert H == t / 2 and w == [t * c] * m and neg[1] == t * e / 2
        for j in range(m):
            other = mass.copy()
            for a, b, sign in ((j, 1, 1), (m, 1, -1), (j, 0, -1), (m, 0, 1)):
                other[0, a, b] += sign * delta
            h2, w2, word2, neg2, pay2 = read(m, other)
            assert (h2, w2, word2, neg2) == (H, w, word, neg)
            change = [(b - a) / delta for a, b in zip(pay, pay2)]
            assert change == [-1] + [int(i == j) for i in range(m)]
            count += 1
    return count


def check_center(n):
    """Check uniform first and second coordinates of the short binary average."""
    words = [tuple((u & mask).bit_count() % 2 for mask in range(1, n + 1))
             for u in range(1 << n.bit_length())]
    assert len(words) < 2 * (n + 1)
    columns = list(zip(*words))
    for i, x in enumerate(columns):
        assert sum(x) * 2 == len(words)
        for y in columns[:i]:
            assert sum(a * b for a, b in zip(x, y)) * 4 == len(words)


def check_affine(m):
    """Point negative, cube target. Split its first axis into auxiliary slacks."""
    words = list(product(range(2), repeat=m + 1))
    zero = (0,) * (m + 1)
    ref = (1,) + (0,) * m
    t = F(1, 100)
    base = {x: t / len(words) for x in words}
    base[zero] += 1 - t
    step = t / (2 * len(words))

    def read_cube(weights):
        assert min(weights.values()) > 0 and sum(weights.values()) == 1
        out = [sum(a * x[j] for x, a in weights.items()) for j in range(m + 1)]
        assert out == [t / 2] * (m + 1)
        parts = [weights[(1,) + tuple(int(i == j) for j in range(m))] for i in range(m)]
        assert sum(parts) < out[0]
        return [out[0] - sum(parts), *parts]

    initial = read_cube(base)
    for i in range(m):
        v = tuple(int(i == j) for j in range(m))
        other = base.copy()
        other[(1,) + v] += step
        other[zero] += step
        other[(0,) + v] -= step
        other[ref] -= step
        change = [(b - a) / step for a, b in zip(initial, read_cube(other))]
        assert change == [-1, *v]


if __name__ == "__main__":
    for n in range(1, 65):
        check_center(n)
    for m in range(1, 10):
        check_affine(m)
    print("64 binary centers and 45 fixed-output affine dependencies")
    print("Marginal-preserving tests", sum(check(m) for m in range(2, 19)))
