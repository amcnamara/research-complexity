"""Exact checks of the column projections, including arbitrary common fibers."""
from itertools import product
from math import prod


def columns(points, q):
    return [{tuple(u < j for u in x) for x in points} for j in range(1, q + 1)]


def all_fibers():
    a, q = 2, 3
    grid = list(product(range(q + 1), repeat=a))
    for bits in range(1, 1 << len(grid)):
        f = [x for i, x in enumerate(grid) if bits >> i & 1]
        n = prod(map(len, columns(f, q)))
        # The q binary vectors determine each grid point.
        assert n >= len(f)
        # Lower bound log_2(n) by floor(log_2(n^64))/64.
        low = (n ** 64).bit_length() - 1
        assert (64 * a + 4 * low) ** a >= (64 * a) ** a * len(f)
    print("arbitrary nonempty fibers", (1 << len(grid)) - 1)


def interval_boxes():
    count = 0
    for a in range(1, 4):
        for size in range(1, 10):
            for width in range(1, size + 1):
                for left in product(range(size - width + 1), repeat=a):
                    f = list(product(*(range(s, s + width) for s in left)))
                    n = prod(map(len, columns(f, size - 1)))
                    assert n == 2 ** (a * (width - 1))
                    count += 1
    print("interval boxes", count)


def gate():
    # Enumerate binary supports of both slots on two array labels and
    # two columns, enforcing disjointness on the forward side alone.
    rows = list(product(range(2), repeat=2))
    checked = 0
    split = 0
    for fw in product(range(3), repeat=4):
        if any(1 in fw[i:i+2] and 2 in fw[i:i+2] for i in (0, 2)):
            continue
        for bw in product(range(4), repeat=4):
            def term(b, k, a, j):
                pos = fw[2 * a + j]
                return pos and bw[2 * b + k] & (1 << (pos - 1))
            if any(term(b, k, a, j) for b, k in rows for a, j in rows if k != j):
                continue
            active = [{j for b in range(2) for a, j in rows
                       if fw[2 * a + j] == pos and term(b, j, a, j)}
                      for pos in (1, 2)]
            assert all(len(z) <= 1 for z in active)
            split += len(set.union(*active)) == 2
            checked += 1
    assert split
    print("off-free support pairs / reaching two columns", checked, split)


if __name__ == "__main__":
    all_fibers()
    interval_boxes()
    gate()
