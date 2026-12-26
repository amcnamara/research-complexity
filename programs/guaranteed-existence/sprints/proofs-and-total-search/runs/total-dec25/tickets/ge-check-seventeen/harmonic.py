"""Exact harmonic kernels from products of paired coordinate differences.
The routing adversary chooses a final-switch incoming wire using the
whole requested permutation, before seeing any particular activity word.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, prod


def words(m, z):
    return [sum(1 << i for i in s) for s in combinations(range(m), z)]


def fall(x, j):
    return prod(x-i for i in range(j))


def dim(m, j):
    return comb(m, j)-(comb(m, j-1) if j else 0)


def numerator(m, x, y, j):
    # Ordered lists of j disjoint pairs. Both words must change across
    # each selected pair. Opposite changes give a minus sign.
    a, b = (x & y).bit_count(), m-(x | y).bit_count()
    c, d = (x & ~y).bit_count(), (y & ~x).bit_count()
    return dim(m, j)*sum((-1)**(j-i)*comb(j, i)*fall(a, i)*fall(b, i)
                         * fall(c, j-i)*fall(d, j-i) for i in range(j+1))


def den(m, z, j):
    return fall(z, j)*fall(m-z, j)


def matmul(a, b):
    cols = list(zip(*b))
    return [[sum(u*v for u, v in zip(row, col)) for col in cols] for row in a]


def kernels(m, z):
    xs = words(m, z)
    size = len(xs)
    layers = []
    for j in range(z+1):
        n = [[numerator(m, x, y, j) for y in xs] for x in xs]
        d = den(m, z, j)
        assert all(n[i][i] == d*dim(m, j) for i in range(size))
        layers.append((n, d))
    for j, (a, d) in enumerate(layers):
        for k, (b, _) in enumerate(layers[:j+1]):
            c = matmul(a, b)
            assert all(c[i][h] == (size*d*a[i][h] if j == k else 0)
                       for i in range(size) for h in range(size))
    for x, row in enumerate(zip(*[a for a, _ in layers])):
        for y in range(size):
            assert sum(F(r[y], d) for r, (_, d) in zip(row, layers)) == size*(x == y)
    print("M,z", m, z, "dimensions", [dim(m, j) for j in range(z+1)])
    return layers


def adversary(m=8):
    # The final switch has outputs 0 and 1. Its first incoming wire can
    # carry either requested label by reversing one alternating cycle.
    z = 2
    xs = words(m, z)
    index = {x: i for i, x in enumerate(xs)}
    layers = kernels(m, z)
    size, count = len(xs), factorial(m)
    v = [((x & 1)-((x >> 1) & 1))*(((x >> 2) & 1)-((x >> 3) & 1)) for x in xs]
    sign = [[1-2*((y >> i) & 1) for y in xs] for i in (0, 1)]
    fixed = [[0]*size for _ in xs]
    chosen = [[0]*size for _ in xs]
    picked = Counter()
    pairs = list(combinations(range(m), z))
    for p in permutations(range(m)):
        perm = [index[(1 << p[i]) | (1 << p[j])] for i, j in pairs]
        value = sum(v[r]*v[s]*sign[0][s] for s, r in enumerate(perm))
        pick = int(value < 0)
        picked[pick] += 1
        for s, r in enumerate(perm):
            chosen[r][s] += sign[pick][s]
            fixed[r][s] += sign[0][s]
    assert all(sum(row) == (count//size)*sum(sign[0]) for row in fixed)
    assert sum(v[r]*v[s]*chosen[r][s] for r in range(size) for s in range(size)) > 0
    top, d = layers[-1]
    assert not any(any(row) for row in matmul(fixed, top))
    # Check the contraction on this full top space using a Frobenius cap.
    cur = matmul(chosen, top)
    hs2 = F(sum(x*x for r in cur for x in r), (count*size*d)**2)
    assert hs2 <= F(m, dim(m, z))
    print("tie choices", sorted(picked.items()), "masked HS squared", hs2)
    for depth in range(1, 6):
        peak = F(max(abs(x) for row in cur for x in row), count**depth*d)
        assert peak
        print("banks", depth, "top kernel peak", peak)
        cur = matmul(chosen, cur)


if __name__ == "__main__":
    for m, z in ((6, 3), (9, 2), (9, 3)):
        kernels(m, z)
    adversary()
