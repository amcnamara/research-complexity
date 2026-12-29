"""Constant-size controls for the code-independent boundary argument."""
from itertools import combinations, product
from collections import Counter


def planes():
    # Every 2-plane in four coordinates has three nonzero vectors.
    spaces = {tuple(sorted((x, y, x ^ y))) for x, y in combinations(range(1, 16), 2)}
    assert len(spaces) == 35
    counts = Counter()
    bad = 0
    for U in spaces:
        usable = 0
        for a, b in product(range(4), repeat=2):
            # Columns for two initial unit slots and their four graph values.
            w = [0, 1 | (a << 2), 2 | (b << 2), 3 | ((a ^ b) << 2)]
            if any(v in U for v in w):
                bad += (not a and not b)
                continue
            usable += 1
            # Clearing the first slots leaves every tail unit available.
            residues = {v ^ w[v & 3] for v in (0, *U)}
            assert residues == {0, 4, 8, 12}
        assert usable
        counts[usable] += 1
    print("planes by available graphs", sorted(counts.items()),
          "failures of unmodified initial units", bad)


def index():
    # Six independent entries grouped into three requests. For each
    # possible projection onto four bits, two arrays must collide.
    collisions = 0
    for keep in combinations(range(6), 4):
        missing = next(i for i in range(6) if i not in keep)
        for x in range(64):
            y = x ^ (1 << missing)
            assert all((x >> i & 1) == (y >> i & 1) for i in keep)
            column = missing // 2
            assert ((x >> (2*column)) & 3) != ((y >> (2*column)) & 3)
            collisions += 1
    print("projected collisions detected by a unit", collisions)


def erasures():
    # A toy repetition code, two data bits on six positions.
    # 0 means absent, 1 and 2 the one-hot signs, 3 contradictory.
    repetitions = 0
    for word in range(4):
        exact = [1 << (word >> (i//3) & 1) for i in range(6)]
        for i, value in product(range(6), range(4)):
            got = exact[:]
            got[i] = value
            for j in range(2):
                bits = got[3*j:3*j+3]
                accepted = {v for v in (0, 1)
                            if sum(bool(z & (1 << v)) for z in bits) >= 2}
                assert accepted == {word >> j & 1}
            repetitions += 1
    print("one-fault decodes", repetitions)


if __name__ == "__main__":
    planes()
    index()
    erasures()
