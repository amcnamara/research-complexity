"""Asymmetric support test. Integer scores and exact normalization."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def pair(z):
    return z & 1, z >> 1


def score(a, b, c):
    x, y = pair(a)
    s, t = pair(b)
    u, v = pair(c)
    return -(x+s-1)**2 - y*(1-s) - t - u - v


def maps(z):
    x, y = pair(z)
    return z, 1-x, 2*(1-y)


def test(w, hole):
    return int((w & 1) == (hole & 1)) + 2*int((w >> 1) == (hole >> 1))


def unpack(x):
    return x & 7, (x >> 3) & 7, x >> 6


def legal(values):
    # Unique multilinear coefficients of a 9-bit score.
    coef = list(values)
    for i in range(9):
        for mask in range(512):
            if mask & (1 << i):
                coef[mask] -= coef[mask ^ (1 << i)]
    for mask, c in enumerate(coef):
        if c:
            a, b, z = unpack(mask)
            assert max(a, b, z) < 7
            assert not (z and (a or b))


def pulled(x, hole, perm, slot):
    a, b, c = unpack(x)
    return score(maps(test(a, hole))[perm[slot]], int(slot != 0), 0)


def main():
    ties = {v for v in product(range(4), repeat=3) if score(*v) == 0}
    assert ties == {(1, 0, 0), (0, 1, 0), (2, 1, 0)}
    perms = list(permutations(range(3)))
    support = set(range(1, 7))
    words = range(512)
    for hole, perm, slot in product((0, 7), perms, range(3)):
        legal([pulled(x, hole, perm, slot) for x in words])
    hits = [0]*512
    loose = set()
    nonempty = 0
    prior = [10**6, 1, 3, 2, 4, 7, 5, 10**6]
    ext = [prod(prior[w] for w in unpack(x)) for x in words]
    noisy = [e * (100 + x % 3 - 1) for x, e in enumerate(ext)]
    final = [0]*512
    for p, q in product(perms, repeat=2):
        grouped = {}
        for x in words:
            a, b, c = unpack(x)
            if any(pulled(x, h, r, j) for (h, r) in ((0, p), (7, q)) for j in range(3)):
                continue
            if not (b in support and c in support):
                loose.add(x)
                continue
            grouped.setdefault((b, c), []).append(x)
        for cell in grouped.values():
            nonempty += 1
            z = sum(noisy[x] for x in cell)
            for x in cell:
                hits[x] += 1
                final[x] += z * F(noisy[x], z)
    valid = [all(w in support for w in unpack(x)) for x in words]
    assert hits == [4 * ok for ok in valid]
    assert loose and not any(valid[x] for x in loose)
    goal = [v * ok for v, ok in zip(ext, valid)]
    assert F(sum(goal), sum(ext)) < F(1, 10**14)
    # Scale the unnormalized masses before returning the deficit.
    kept = [F(v, 4 * 101) for v in final]
    left = [g - k for g, k in zip(goal, kept)]
    assert min(left) == 0 and sum(left) <= F(2, 101) * sum(goal)
    assert all(g == k + r for g, k, r in zip(goal, kept, left))
    print(len(ties), "ties,", len(loose), "false positives without pins,",
          nonempty, "nonempty slices,", sum(valid), "supported words")
    print("Residual fraction", F(sum(left), sum(goal)))


if __name__ == "__main__":
    main()
