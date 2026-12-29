"""Check both eligible-side tests and the forbidden-rectangle assembly."""

from itertools import product


def lists():
    rows = cols = 0
    for n in range(1, 7):
        paths = [(left, mid, right, f)
                 for left, mid, right in product(range(n+1), repeat=3)
                 if left <= mid <= right and abs(right+left-2*mid) <= 1
                 for f in (0, 1)]

        def out(path, cut):
            left, _, right, f = path
            return int(cut <= left or (cut <= right and f))

        for x, y in product(paths, repeat=2):
            c, d = x[1], y[1]
            for h in range(1, n+1):
                if not c <= d < c+h:
                    continue
                if x[2]-c >= h:
                    assert out(x, d+1) == x[3] and out(y, d+1) <= y[3]
                    rows += 1
                if d-y[0] >= h:
                    assert out(x, c) >= x[3] and out(y, c) == y[3]
                    cols += 1
    return rows, cols


def check_rectangles():
    # Attributes stand for the raw and midpoint counts and the two list
    # bits at cut 1. Use a constant zero list at the last cut 2.
    points = [(0, 0, 2), (0, 1, 3), (1, 0, 0), (1, 1, 1), (2, 0, 3), (2, 1, 3)]
    sets = [[p for i, p in enumerate(points) if m >> i & 1]
            for m in range(1 << len(points))]
    assembly = forbidden = 0
    for h in (1, 2):
        def allowed(x, y):
            a, c, u = x
            b, d, v = y
            return a <= b and c <= d and (
                b-a >= h or d-c >= h or d == 1 or not u & ~v
            )

        for A, B in product(sets, repeat=2):
            if any(allowed(x, y) for x in A for y in B):
                continue
            forbidden += 1

            def gate(a, b, c, d, z):
                pool = [u for r, s, u in A if r == a and s == c]
                if b-a >= h or d-c >= h or d == 1:
                    return bool(pool)
                return any((u & ~z[2]) == 0 for u in pool)

            def answer(z):
                return any(all(gate(a, b, c, d, z)
                               for b in range(a, 3) for d in range(c, 2))
                           for a in range(z[0]+1) for c in range(z[1]+1))

            assert all(answer(z) for z in A)
            assert all(not answer(z) for z in B)
            assembly += len(A)+len(B)
    return forbidden, assembly


if __name__ == "__main__":
    print(*lists(), "row and column endpoint comparisons")
    print(*check_rectangles(), "forbidden rectangles and required answers")
