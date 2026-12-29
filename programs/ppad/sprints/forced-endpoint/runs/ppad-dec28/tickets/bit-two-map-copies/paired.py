"""The two-address obstruction of bit-linear-subdivision, in both directions."""
from collections import Counter
from itertools import product
from lanes import diagram


def fixture(side, col, a, b):
    # First bit q, tag t, second path bit z. The table index is left + 2*right.
    q, t, z, flag = 0, 1, 2, 7
    s = [(t, q, 2), (t, q, 10), (t, q, 13)]
    p = [(t, z, 8), (t, flag, 8), (t, q, 0)]
    work = [(4+w, flag, 10) if col == 0 else (q, 4+w, 12) for w in (a, b)]
    keep = [(j, q, 10) for j in range(3, 8)]
    compute = [work[0], (t, 4, 8), (t, 5, 8), work[1], (3, 6, 6)]
    return (s+keep, p+compute) if side else (s+compute, p+keep)


if __name__ == '__main__':
    stats = Counter()
    for side, col in product(range(2), repeat=2):
        points = {}
        for a, b in product(range(2), repeat=2):
            s, p = fixture(side, col, a, b)
            old, path, counts = diagram(s, p, 2, 1, stats)
            assert old[0] == 4 and 4 not in old and 0 not in old.values()
            assert len(old) == (1 if a == b else 5)
            assert counts == (128, 128)
            # Both hits have selector 3 (free bit 6). In different blocks,
            # exactly one is first and takes the remaining miss's pulse.
            hits = [y for x, y in old.items() if x & 1 and not y & 1]
            assert all(y & 6 == 6 for y in hits)
            if hits:
                assert len({y & ~64 for y in hits}) == 2
                assert sum(not y & 64 for y in hits) == 1
            assert path == (256 if a == b else 256-4-2)
            points[a, b] = path
        print('side', side, 'column', col, 'source path crossings', points)
