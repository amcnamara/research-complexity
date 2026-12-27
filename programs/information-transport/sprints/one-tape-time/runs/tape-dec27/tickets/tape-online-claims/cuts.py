"""Check the cross ranks, exact rectangle sizes and a small-rank cut.

Only the standard library is used. Integers here are finite sets of indices.
"""

from itertools import product


def rows(n):
    return [sum(1 << (i - (1 << j)) for j in range(i.bit_length()))
            for i in range(n)]


def signature(matrix, side):
    return [row & (~side if side >> i & 1 else side)
            for i, row in enumerate(matrix)]


def rank(matrix):
    pivots = {}
    for row in matrix:
        while row:
            k = row.bit_length() - 1
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def check_fibers(n, matrix):
    """Generate valid streams by shifting each individual data bit."""
    labels = []
    for x in range(1 << n):
        a = 0
        for j in range(n.bit_length()):
            a ^= x << (1 << j)
        labels.append(a & ((1 << n)-1))
    tests = 0
    for side in range(1 << n):
        # Mixing with the zero word characterizes the fiber of zero.
        kernel = [x for x, a in enumerate(labels) if labels[x & side] == a & side]
        assert len(kernel) == 1 << (n-rank(signature(matrix, side)))
        if n <= 4:
            for x, y in product(range(1 << n), repeat=2):
                z = (x & side) | (y & ~side)
                claim = (labels[x] & side) | (labels[y] & ~side)
                assert (claim == labels[z]) == ((x ^ y) in kernel)
                tests += 1
    return tests


def all_cuts():
    prev = None
    fibers = tests = checked = 0
    for p in range(5):
        n = 1 << p
        matrix = rows(n)
        if n <= 8:
            fibers += 1 << n
            tests += check_fibers(n, matrix)
        this = []
        for side in range(1 << n):
            r = rank(signature(matrix, side))
            m = n // 2
            if m:
                a, b = side & ((1 << m)-1), side >> m
                assert r >= max(prev[a]+prev[b], (a ^ b).bit_count())
            k = side.bit_count()
            assert p*(r*n)**2 >= 2*(k*(n-k))**2
            this.append(r)
            checked += 1
        prev = this
    print(checked, "cuts,", fibers, "kernel sizes,", tests, "pairwise mixes passed")


def gray(i):
    return i ^ (i >> 1)


def small_cuts():
    for p in range(3, 15):
        n = 1 << p
        matrix = rows(n)
        for d in sorted({p - (p+1) % 2, 2*(p//4)+1}):
            # Threshold on the changes in the top d binary digits.
            w = [gray(i >> (p-d)).bit_count() for i in range(n)]
            assert len(set(gray(i) for i in range(1 << d))) == (1 << d)
            h = d // 2
            side = sum(1 << i for i in range(n) if w[i] <= h)
            assert side.bit_count() == n // 2
            for j in range(p):
                assert all(abs(a-b) <= 2 for a, b in zip(w, w[1 << j:]))
            s = signature(matrix, side)
            assert all(h-1 <= w[i] <= h+2 for i, row in enumerate(s) if row)
            r = rank(s)
            assert p*(r*n)**2 >= 2*(n*n//4)**2
            assert r <= sum(h-1 <= a <= h+2 for a in w)
            assert sum(a != b for a, b in zip(w, w[1:])) < (1 << d)
            if p in (4, 8, 12, 14):
                print(f"p={p}, n={n}, used digits={d}, cut rank={r}")
    print("Carry boundaries, balance and rank checks through 14 bits passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    all_cuts()
    small_cuts()
