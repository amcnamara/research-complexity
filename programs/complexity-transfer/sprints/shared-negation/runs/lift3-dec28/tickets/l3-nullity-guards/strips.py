"""Finite controls for strips.md. Only two-bit vectors, and integer parameters."""
from itertools import product


def toy():
    # Label 0 is always a zero. The mark is 1. Fix a 2 by 4 matrix.
    masks = range(16)
    inclusion = [(x, y) for x in masks for y in masks if x & y == x]
    matrices = chains = comparisons = equal_rise = equal_data = 0
    for cols in product(range(4), repeat=4):
        if len({1, *cols} - {0}) < 2:
            continue
        matrices += 1
        data = []
        for x in masks:
            present = {c for i, c in enumerate(cols) if x >> i & 1} - {0}
            r = min(len(present), 2)
            f = int(r == 2 or 1 in present)
            d = x.bit_count() - r
            # Explicitly restrict the four linear functionals on the rows.
            forms = [a for a in range(4)
                     if all((a & c).bit_count() % 2 == 0 for c in present)]
            ds = sum(1 for a in forms if a & 1 == 0)
            assert ds == 2 ** (2-r-1+f)
            assert int(any(a & 1 for a in forms)) == 1-f
            data.append((d, r, r+1-f, f))
        for x, y in inclusion:
            assert all(a <= b for a, b in zip(data[x], data[y]))
            chains += 1
        for pos in (0, 1, 2):
            values = [z[pos] for z in data]
            for lo in range(5):
                for hi in range(lo, 5):
                    extension = [v > hi or (v >= lo and z[3]) for v, z in zip(values, data)]
                    assert all(extension[x] <= extension[y] for x, y in inclusion)
        for x, (d, r, a, f) in enumerate(data):
            if not f:
                continue
            for y, (D, R, A, F) in enumerate(data):
                if F:
                    continue
                comparisons += 1
                if d+r == D+R:
                    equal_rise += D > d and R < r
                    equal_data += D == d
                    assert x & y not in (x, y)
                if d > D or r > R:
                    continue
                assert A-a == R-r+1
                g = D+R-d-r+1
                for p in range(g+1):
                    q = g+1-p
                    assert D < d+p or A < a+q
    assert equal_rise and equal_data
    print("toy", matrices, chains, comparisons, equal_rise, equal_data)


def sharp():
    # Every choice of costs. Check a bad pair against *all* strips.
    # The same contraction has the equal-weight controls.
    count = 0
    for g in range(16, 49):
        for p in range(g+1):
            for q in range(g+2):
                j = max(q-1, 0)
                bad = p+j < g
                assert bad == any(i >= p and g-1-i+1 >= q for i in range(g))
                if bad:
                    for width, shift in ((p, p), (q, j+1)):
                        assert all(not (lo <= 0 and shift < lo+width)
                                   for lo in range(-width, shift+1))
                count += 1
    print("budgets", count)


def padding():
    count = 0
    for g in (224, 256, 512, 1024, 2048, 4096):
        for w in (16, g//14):
            n = 16 * (1 << (g-6))
            m = 64*n
            for i in range(0, g-14*w+1, 7):
                j = g-14*w-i
                a, z, b = g-w, i+6*w, j+7*w
                k = m-n-a
                assert k+n+2*w+b <= m+2*g
                assert k >= m*2//3 and m+2*g-k <= m//16+3*g
                disabled = 2*m-k-2*n-a-z-b
                assert m+2*g-k-disabled <= -m//2
                points = list(product((w, 7*w), (n, n+w-1)))
                for (dx, x), (dy, y) in product(points, repeat=2):
                    assert m <= k+a+x < m+g and m <= k+a+y+z+b < m+g
                    assert g <= a+dx <= a+dy+z <= 7*g
                    assert dx+i <= dy+z and x-dx+j <= y-dy+b
                    count += 1
    print("padding corners", count)


if __name__ == "__main__":
    toy()
    sharp()
    padding()
