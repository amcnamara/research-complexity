"""Exact checks of the precision countercontrol. No optimization or graph search."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def roles(length):
    # Internal symbols in this fixture only use the active branch.
    p = [F(1, 2**(length - i)) for i in range(length + 1)]
    assert p[-1] == 1 and (2**length) * p[0] == 1
    left = [("X", i) for i in range(length + 1)] + [("Y", i) for i in range(length)]
    right = [(a, i) for a in ("C", "D") for i in range(length)]
    law = {}
    pair = {}
    for a, i in left + right:
        law[a, i] = {0: 1 - p[i], 1: p[i]} if a != "D" else {
            0: 1 - 2 * p[i], 1: p[i], 2: p[i]}
    for a, i in right:
        for b, j in left:
            if i == j:
                bit = 1 if a == "C" or b == "X" else 2
                both = {(int(x == bit), x): w for x, w in law[a, i].items()}
            elif a == "D" and b == "X" and j == i + 1:
                both = {(int(x != 0), x): w for x, w in law[a, i].items()}
            else:
                both = {(x, y): wx * wy for x, wx in law[b, j].items()
                        for y, wy in law[a, i].items()}
            for s, v in enumerate(((b, j), (a, i))):
                assert all(sum(w for xy, w in both.items() if xy[s] == x) == wx
                           for x, wx in law[v].items())
            pair[(b, j), (a, i)] = both
    return left, right, law, pair


def tables(length, k):
    # Small test with disjoint blocks. Enumerate all one-name restrictions
    # into the previous level. The flag is coordinate zero.
    left, right, law, pair = roles(length)
    blocks = {}
    n = 1
    for v in left + right:
        size = k // 2 if v in left else k - k // 2
        blocks[v] = tuple(range(n, n + size))
        n += size
    counts = 0
    prev = {(): {(): F(1)}}
    for size in range(1, k + 1):
        level = {}
        for names in combinations(range(n), size):
            ind = {x: i for i, x in enumerate(names)}
            visible = [v for v, s in blocks.items() if all(x in ind for x in s)]
            assert len(visible) <= 2
            projected = [defaultdict(F) for _ in names]
            table = {}
            for xs in product(*(range(2 if i == 0 else 4) for i in names)):
                val = {v: sum(xs[ind[x]] for x in blocks[v]) % 4 for v in visible}
                if 0 in ind:
                    f = xs[0]
                    if ("X", 0) in val and val["X", 0] != f:
                        continue
                    val["X", 0] = f
                if len(visible) == 2 and tuple(visible) in pair:
                    assert 0 not in ind
                    mass = pair[tuple(visible)].get(tuple(val.values()), 0)
                else:
                    mass = F(1)
                    for v, t in val.items():
                        mass *= law[v].get(t, 0)
                if not mass:
                    continue
                mass /= 4**(size - int(0 in ind) - len(visible))
                assert mass > 0
                if size < k:
                    table[xs] = mass
                for j in range(size):
                    projected[j][xs[:j] + xs[j + 1:]] += mass
            for j, marginal in enumerate(projected):
                assert marginal == prev[names[:j] + names[j + 1:]]
                counts += 1
            if size < k:
                level[names] = table
        prev = level
    return counts


def overlap():
    # Two four-position blocks share one position. Fix their two sums.
    # Deleting an exclusive coordinate hides the corresponding symbol.
    for first, second in product(range(4), repeat=2):
        retained = defaultdict(int)
        for x in product(range(4), repeat=7):
            if sum(x[:4]) % 4 == first and sum(x[3:]) % 4 == second:
                retained[x[1:]] += 1
        assert len(retained) == 4**5 and set(retained.values()) == {1}
        assert all(sum(x[2:]) % 4 == second for x in retained)


def agreement(r, width):
    # A sample of the short descriptions used in the counting argument.
    # A common nonzero difference controls all pairs of binary indices.
    rng = Random(r)
    m = r // 2
    matrices = [[rng.getrandbits(m) for _ in range(16)] for _ in range(width)]
    worst = max(sum(all((row & x).bit_count() % 2 == 0 for row in a) for a in matrices)
                for x in range(1, 2**m))
    assert 8 * worst <= r
    return worst


if __name__ == "__main__":
    for length in (1, 2, 5, 64, 1024):
        if length <= 64:
            roles(length)
        # Check the exact threshold for the coefficient against the score.
        p = F(1, 2**length)
        assert (2**length) * p == 1 and (2**length - 1) * p < 1
    print("deletions", tables(3, 2), tables(1, 4))
    overlap()
    print("worst agreements", [(r, agreement(r, r), agreement(r, r+1))
                               for r in (8, 12, 16, 20)])
    print("precision controls passed")
