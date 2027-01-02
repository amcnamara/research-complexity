"""Exact endpoint payments. No numerical rank estimates."""
from itertools import product


def signs(m):
    return [tuple(1-2*((i & j).bit_count() % 2) for i in range(m))
            for j in range(1 << (m-1).bit_length())]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def cube(m):
    frame = signs(m)
    t = len(frame)
    for i, j in product(range(m), repeat=2):
        assert sum(b[i]*b[j] for b in frame) == t*(i == j)
    names = list(product(range(2), repeat=m))
    pos = [x for x in names if sum(x) % 2]
    neg = [y for y in names if not sum(y) % 2]
    centers = range(-2*(m//2), m+1, 2)
    rows = [[dot(b, x) for b in frame] for x in pos]
    cols = [[dot(b, y) for b in frame] for y in neg]
    for i in range(t):
        assert all(c[i] in centers for c in cols)
        for z in centers:
            readings = [(a[i]-z)**2-1 for a in rows]
            assert min(readings) >= 0
            if m >= 3:
                assert sum(readings) == sum((a[i]-z)**2-1 for a in cols)
    for x, a in zip(pos, rows):
        for y, c in zip(neg, cols):
            assert sum((u-v)**2-1 for u, v in zip(a, c)) == t*(dist(x, y)-1)
    return len(rows)*len(cols)


def grouped(h):
    m = 3
    copies = [2*(1+(i*5 % 7)) for i in range(h*m)]
    low = min(copies)
    words = list(product(range(2), repeat=h*m))
    u = {x: [all(x[i:i+h]) for i in range(0, h*m, h)] for x in words}
    frame = signs(m)
    found = 0
    pairs = 0
    for x in words:
        if sum(u[x]) % 2 == 0:
            continue
        for y in words:
            if sum(u[y]) % 2:
                continue
            pairs += 1
            gate = 0
            for i in range(0, m*h, h):
                a, b = x[i], y[i]
                for j in range(i+1, i+h):
                    s = (a != b)+(x[j] != y[j])-((a & x[j]) != (b & y[j]))
                    assert s >= 0
                    gate += s
                    a, b = a & x[j], b & y[j]
            raw = sum(z*(a != b) for z, a, b in zip(copies, x, y))
            rest = sum((z-low)*(a != b) for z, a, b in zip(copies, x, y))
            residual = [(dot(b, u[x])-dot(b, u[y]))**2-1 for b in frame]
            assert min(residual) >= 0
            assert (raw-low)*len(frame) == (rest+low*gate)*len(frame)+low*sum(residual)
            found += raw == low
    assert found > 0
    return pairs, found


if __name__ == "__main__":
    print("parity pairs", sum(cube(m) for m in range(1, 10)))
    for size in (2, 3):
        print("height, pairs, tight", size, *grouped(size))
