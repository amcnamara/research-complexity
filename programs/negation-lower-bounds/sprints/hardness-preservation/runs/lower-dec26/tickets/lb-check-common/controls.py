"""Exact common-rank controls. Only two fixed pairs and their mixtures
are used for the adverse game, even though the projections are full-cube.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb

V, L, EPS = 26, 3, F(5, 64)
N = comb(V, 2)
raw = 64 * (N + 1) * L**2 / EPS**2
M = ceil(raw)
assert M - 1 < raw < M

# Three disjoint 2 by 2 complete graphs. Each group of four bits is in
# row-major order. Matchings are the two diagonals, failures one full row.
match = (9, 6)
fail = (3, 12)
full = (15,)
words = range(1 << 12)


def yes(z):
    return all(any((z >> i) & m == m for m in match) for i in (0, 4, 8))


def endpoints(i):
    group, offset = divmod(i, 4)
    return 2 * group + offset // 2, 2 * group + offset % 2


# Six fillers and one selector accompany a clique of six compatible leaves.
# Only the twelve selector wires and the spare edge can change. A pins the
# spare to zero, B repeats flag 0. All other coordinates are constant.
def wire(z, image):
    return z | ((image & z) << 12)


def check_image():
    compatible = []
    for leaves in combinations(range(12), 6):
        rows, cols = zip(*(endpoints(i) for i in leaves))
        if len(set(rows)) == len(set(cols)) == 6:
            compatible.append(sum(1 << i for i in leaves))
    assert len(compatible) == 8
    assert all(yes(z) == any(z & c == c for c in compatible) for z in words)
    assert all(any(yes(z) != yes(z ^ (1 << i)) for z in words) for i in range(12))
    images = [{wire(z, t) for z in words} for t in (0, 1)]
    assert len(images[0] & images[1]) == 2048


def law(uniform_blocks, image, sign):
    samples = [a + 16 * b + 256 * c
               for blocks in uniform_blocks for a, b, c in product(*blocks)]
    assert all(yes(z) == sign for z in samples)
    return [wire(z, image) for z in samples]


def means(samples):
    return tuple(F(sum((z >> i) & 1 for z in samples), len(samples))
                 for i in range(13))


def gap(u, v):
    return max([0] + [x - y for x, y in zip(u, v)])


def adverse_game():
    pa = law([(match, match, match)], 0, True)
    qa = law([(full, fail, match), (fail, full, match)], 0, False)
    pb = law([(full, match, match), (match, full, match)], 1, True)
    qb = law([(full, full, fail)], 1, False)
    p, q, u, v = map(means, (pa, qa, pb, qb))
    assert gap(p, q) == gap(u, v) == gap(q, u) == 0
    # With middle B weight t, even the most favorable endpoint choices
    # charge (1-t)/4 then t/4 on each marked wire. Their sum is 1/4.
    assert all((p[j], q[j], u[j], v[j]) == (F(1, 2), F(3, 4), F(3, 4), 1)
               for j in range(8))
    assert 1 - 4 * EPS > 4 * EPS
    mid_p = tuple((x + y) / 2 for x, y in zip(p, u))
    mid_q = tuple((x + y) / 2 for x, y in zip(q, v))
    assert gap(q, mid_p) == gap(mid_q, u) == F(1, 8)

    # Split a draw between the tests (link 1, wire 0), (link 2, wire 1).
    a = M // 2 - 1
    b = M - a
    assert abs(F(a, M) - F(1, 2)) < EPS / (4 * L)
    pairs = [(p, q), (u, v)]
    inc = [min(a * y[0] for x, y in pairs),
           min(b * y[1] - a * x[0] for x, y in pairs),
           min(-b * x[1] for x, y in pairs)]
    cuts = [sum(inc[:i]) for i in range(4)]
    assert cuts == [0, F(3*a, 4), F(a+3*b, 4), F(a, 4)]
    totals = [a * (y[0] - r[0]) + b * (s[1] - w[1])
              for (_, y), (r, s), (w, _) in product(pairs, repeat=3)]
    assert min(totals) == cuts[3] > 0
    assert a*a + b*b <= M*M
    for z in words:
        first = (z & 1) * a >= ceil(cuts[1])
        second = ((z >> 1) & 1) * b >= ceil(cuts[2])
        assert first + (first and second) == rank(z)
        if z == 2:
            assert second and not first
    # Fresh laws on the same image can defeat this restricted-game rank.
    pp = law([((6,), (9,), match)], 0, True)
    qq = law([((6,), (9,), fail)], 0, False)
    assert means(pp) == means(qq) and all(rank(z) == 0 for z in pp + qq)
    print("restricted game: optimum 1/8, M =", M, "cumulative", *cuts)


def rank(z):
    return (z & 1) + ((z & 3) == 3)


def level(z, spare, image, k):
    # Constants for the known bits of the rank cell. The extra OR in
    # image A is harmless there and can be wrong on the other image.
    fixed = (z & ~1) if k == 0 else ((z & ~3) | (1 if k == 1 else 3))
    return yes(fixed) or (image == 0 and spare)


def check_clip():
    off_level = cross = count = 0
    for image, z, k in product((0, 1), words, range(L)):
        spare = bool(wire(z, image) >> 12)
        b = level(z, spare, image, k)
        r = rank(z)
        if r == k:
            assert b == yes(z)
            cross += level(z, spare, 1 - image, k) != yes(z)
        else:
            off_level += b != yes(z)
        assert ((r >= k+1) or (r >= k and b)) == (r >= k + (not yes(z)))
        count += 1
    assert off_level and cross
    print("clip checks, off-level errors, wrong-image errors:", count, off_level, cross)


if __name__ == "__main__":
    check_image()
    adverse_game()
    check_clip()
