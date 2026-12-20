"""Exact checks for fixed exterior blocks. Run with Python 3.13."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("i20-timing.py")))
rank = base["rank"]
words = range(4)


def apply(rows, z):
    return sum(((row & z).bit_count() % 2) << i for i, row in enumerate(rows))


def transpose(rows):
    return tuple(sum(((r >> j) & 1) << i for i, r in enumerate(rows)) for j in range(2))


def ranks(m, f, q):
    r = rank(m)
    l = rank([a | (b << 2) for a, b in zip(m, f, strict=True)]) - r
    k = rank([a | (b << 2) for a, b in zip(transpose(m), q, strict=True)]) - r
    return r, l, k


def fourier(m, s, t):
    def coeff(i, j):
        return sum((-1)**((x & (apply(m, y) ^ s ^ i)).bit_count()
                          + (y & (t ^ j)).bit_count()) for x, y in product(words, repeat=2))
    a = [[coeff(i, j) for j in words] for i in words]
    left = frozenset(i for i in words if any(a[i]))
    right = frozenset(j for j in words if any(a[i][j] for i in words))
    size = 1 << rank(m)
    assert len(left) == len(right) == size
    assert left == {s ^ apply(m, y) for y in words}
    assert right == {t ^ apply(transpose(m), x) for x in words}
    for i, j in product(left, right):
        assert abs(a[i][j])*size == 16
    for i, j in product(left, repeat=2):
        assert size*sum(a[i][v]*a[j][v] for v in words) == 256*(i == j)
    return left, right


def all_tables():
    matrices = list(product(words, repeat=2))
    table = {(m, s, t): fourier(m, s, t)
             for m, s, t in product(matrices, words, words)}
    for m, f, q in product(matrices, repeat=3):
        r, p, k = ranks(m, f, q)
        pairs = [table[m, apply(f, z), apply(q, z)] for z in words]
        for side, d in enumerate((p, k)):
            counts = Counter(pair[side] for pair in pairs)
            assert len(counts) == 1 << d
            assert all(num*(1 << d) == 4 for num in counts.values())
            assert len(set.union(*(set(a) for a in counts))) == 1 << (r+d)
    print('4096 matrix triples, 256 signed Fourier tables')


def times(x, y):
    # F_256 = F_16[T]/(T^2 + T + 8), low nibble the constant term.
    def small(a, b):
        return base["mul"](a, b, 0b10011)

    a, b = x % 16, x >> 4
    c, d = y % 16, y >> 4
    tail = small(b, d)
    return (small(a, c) ^ small(8, tail)) | ((small(a, d) ^ small(b, c) ^ tail) << 4)


def layouts():
    assert all(times(x, y) for x in range(1, 256) for y in range(1, 256))
    cube = [times(times(i, i), i) for i in range(256)]

    def form(x, y):
        return cube[x] ^ cube[y] ^ cube[x ^ y]

    for perm, expected in [((1, 6, 8, 13), (4, 0, 12)),
                           ((1, 8, 6, 13), (2, 6, 8)),
                           ((1, 13, 6, 8), (1, 9, 6))]:
        left, right = perm[:2], perm[2:]
        center = (16, 32, 64, 128)
        assert rank(perm + center) == 8
        polar = [form(x, y) for x, y in product(left, right)]
        masks = Counter()
        exponents = Counter()
        by_m = defaultdict(dict)
        for a in range(256):
            def block(xs, ys):
                return tuple(sum(((a & form(x, y)).bit_count() % 2) << j
                                 for j, y in enumerate(ys)) for x in xs)
            m = block(left, right)
            r, p, q = ranks(m, block(left, center), block(right, center))
            masks[r] += 1
            exponents[r+p+q] += 1
            by_m[m].setdefault(r+p+q, a)
        assert [masks[r] for r in range(3)] == [16*k for k in expected]
        assert any(len(x) > 1 for x in by_m.values())
        print(perm, 'polar', polar, 'rank counts /16', expected,
              'finite exponents /256', sorted(exponents.items()),
              'zero matrix exponent to mask', by_m[(0, 0)])


if __name__ == '__main__':
    all_tables()
    layouts()
