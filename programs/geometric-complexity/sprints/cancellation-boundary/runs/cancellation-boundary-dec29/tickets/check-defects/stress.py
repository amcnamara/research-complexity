"""Exact checks of the inner chord, tied restrictions and simultaneous rank."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor


def integer_rank(rows):
    """Independent right-to-left elimination without division."""
    work = [list(map(int, row)) for row in rows]
    assert all(x == list(y) for x, y in zip(work, rows, strict=True))
    count = 0
    while work and work[0]:
        p = next((i for i, row in enumerate(work) if row[-1]), None)
        if p is None:
            for row in work:
                row.pop()
            continue
        u = work.pop(p)
        a = u.pop()
        count += 1
        for row in work:
            b = row.pop()
            if b:
                row[:] = [a * x - b * y for x, y in zip(row, u, strict=True)]
    return count


def rank(rows):
    rows = list(rows)
    basis = {}
    for x in rows:
        v = list(map(F, x))
        for i in range(len(v)):
            a = v[i]
            if a:
                if i not in basis:
                    basis[i] = [t / a for t in v]
                    break
                v = [t - a * s for t, s in zip(v, basis[i], strict=True)]
    assert len(basis) == integer_rank(rows)
    return len(basis)


def pivot(a, b, c, d):
    if max(abs(c), abs(d)) > max(abs(a), abs(b)):
        a, b, c, d = c, d, a, b
    if abs(b) > abs(a):
        a, b, c, d = b, a, d, c
    if a < 0:
        a, c = -a, -c
    if a * d < b * c:
        b, d = -b, -d
    return a, b, c, d


def tie_test(matrix, B, M, D):
    a, b, c, d = pivot(*matrix)
    G, K = 8 * M * B**3, 2 * (D + 1)
    N = 2 * B * G
    det = a * d - b * c
    assert 1 <= det and max(abs(b), abs(c), abs(d)) <= a <= B
    lo, hi = (F(G * ((z - 1) * b + d), (z - 1) * a + c) for z in (8, 4))
    first, last = ceil(lo - F(1, 2)), floor(hi - F(1, 2))
    assert -N <= first <= last < N and last - first + 1 >= B * M

    def score(u, v, i):
        return K * i * (2 * G * v - i * u)

    prev = 0
    for j in (first, (first + last) // 2, last):
        p = 2 * j + 1
        t = F(p * a - 2 * G * b, 2 * G * (d - b) - p * (c - a))
        assert F(1, 8) <= t <= F(1, 4) and t > prev
        prev = t
        u, v = a + t * (c - a), b + t * (d - b)
        assert F(a, 2) <= u <= a and 2 * G * v == p * u
        assert score(u, v, j - 1) < score(u, v, j) == score(u, v, j + 1)
        assert score(u, v, j + 1) > score(u, v, j + 2)
        left = score(a, b, j) - score(a, b, j + 1)
        right = score(c, d, j + 1) - score(c, d, j)
        assert left + right == 2 * K * G * det / u > 10 * D
        # The midpoint of the two tied vertices already loses at both ends.
        assert min(left, right) > 2 * D


def check_matrices():
    counts = [0, 0]
    for a, b, c, d in product(range(-4, 5), repeat=4):
        det = a * d - b * c
        if not det:
            continue
        tie_test((a, b, c, d), 4, 8, 64)
        counts[det < 0] += 1
    # Without integral readings, det can be nonzero but too small.
    G = 8 * 8 * 4**3
    tiny = F(1, 4 * G)
    assert 0 < G * tiny < F(1, 2)  # u=1, v=t*tiny, so nearest index is zero.
    print("positive and negative determinants", *counts)


def edges(n):
    return list(combinations(range(n), 2))


def corr(n, x):
    bits = [x >> i & 1 for i in range(n)]
    return tuple(bits + [bits[i] * bits[j] for i, j in edges(n)])


def alternate(w):
    return tuple(a - b - c + d for a, b, c, d in zip(*w, strict=True))


def restrictions(m):
    n, y, z = m + 2, m, m + 1
    T = 2**140 + 1
    idx = {e: n + k for k, e in enumerate(edges(n))}
    short = idx[2, y]

    def penalty(p, i, j, k):
        return p[idx[i, j]] - 2 * (p[idx[i, k]] + p[idx[j, k]]) + 3 * p[k]

    def middle(p):
        v = list(p)
        v[idx[0, y]] = 0  # Drop a coordinate.
        v[short] = 1 + F(v[short], T)
        return tuple(v)

    def unpack(v):
        p = list(v)
        p[short] = T * (p[short] - 1)
        return p

    def image(v):
        p = unpack(v)
        # Bits 1,... are switched by bit 0. The new bit 0 is its complement.
        out = [1 - p[0]] + [p[i] + p[0] - 2 * p[idx[0, i]] for i in range(1, m)]
        for i, j in edges(m):
            if i == 0:
                out.append(p[j] - p[idx[0, j]])
            else:
                out.append(p[idx[i, j]] - p[idx[0, i]] - p[idx[0, j]] + p[0])
        ghost = p[idx[1, y]] - p[y]
        return tuple(v + (i + 1) * (T * ghost + F(penalty(p, 2, y, z), T))
                     for i, v in enumerate(out))

    source = {x: corr(n, x) for x in range(2**n)}
    first = {x: middle(p) for x, p in source.items() if penalty(p, 0, 1, y) == 0}
    final = {x: image(v) for x, v in first.items() if penalty(unpack(v), 2, y, z) == 0}
    assert min(penalty(p, 0, 1, y) for p in source.values()) == 0
    assert min(penalty(unpack(v), 2, y, z) for v in first.values()) == 0
    assert len(first) == 2**(n-1) and len(final) == 2**m
    assert set(final.values()) == {corr(m, x) for x in range(2**m)}
    def on_direction(v):
        assert penalty(v, 0, 1, y) == 0
        assert penalty(unpack(middle(v)), 2, y, z) == 0
        return image(middle(v))

    return source, final, on_direction


def directions(m, limit):
    n = m + 2
    source, final, A = restrictions(m)
    zero = A(source[0])
    images = {}
    count = 0
    for x in final:
        near = [y for y in final if x < y and (x ^ y).bit_count() <= limit]
        for y, z in combinations(near, 2):
            w = x ^ y ^ z
            if (x ^ y) & (x ^ z) or w not in final:
                continue
            rect = x, y, z, w
            vector = alternate([source[i] for i in rect])
            assert vector[:n] == (0,) * n
            assert set(vector) <= {-1, 0, 1}
            # A checks both pulled exposures on the direction.
            image = alternate([final[i] for i in rect])
            assert image == tuple(v - u for v, u in zip(A(vector), zero, strict=True))
            assert all(int(k) == k for k in image)
            assert images.setdefault(vector[n:], image) == image
            count += 1
    pairs = edges(n)
    missing = len(pairs) - rank(images)
    worst = 0
    for split in range(2**(n - 1)):
        cut = [k for k, (a, b) in enumerate(pairs) if (split >> a ^ split >> b) & 1]
        cross = [tuple(v[k] for k in cut) for v in images]
        # Restrict to vectors *supported* on the cut, never truncate one.
        local = {u for u, v in zip(cross, images, strict=True)
                 if sum(map(abs, u)) == sum(map(abs, v))}
        worst = max(worst, len(cut) - rank(local))
    assert missing <= 2 * worst
    print("m, flip limit, rectangles, masks, missing, worst cut", m, limit,
          count, len(images), missing, worst)
    return sorted(set(images.values()))


def traces(m, vectors):
    n = m + 2
    B = 1 << (4 * n**2 - 1).bit_length()
    cap = m + len(edges(m)) - rank(vectors) + 1
    largest = 0
    tested = 0
    for h in range(1, m + 1):
        groups = {}
        dots = {}
        for a in range(2**m):
            if a.bit_count() < h:
                continue
            w = tuple((2*h - 1 if i < m else -2) * x for i, x in enumerate(corr(m, a)))
            d = tuple(sum(u*v for u, v in zip(w, vec, strict=True)) for vec in vectors)
            assert max(map(abs, d)) <= B
            j = next((x for x in d if x), None)
            key = tuple(F(x, j) for x in d) if j else None
            groups.setdefault(key, []).append(a)
            dots[a] = d
        quiet = groups.pop(None, [])
        for group in list(groups.values()) or [[]]:
            candidates = quiet + group
            # On a fixed h, prices rescale the single and pair columns by
            # nonzero constants. They have the same rank as correlation rows.
            assert rank(corr(m, a) for a in candidates) <= cap
            for s in range(2**m):
                if len({x & s for x in candidates}) == 2**s.bit_count():
                    size = s.bit_count()
                    assert size * (size + 1) <= 2 * cap
                    largest = max(largest, size)
        # One nonsingular pair of columns for each pair of nonzero lines.
        for x, y in combinations(groups.values(), 2):
            p, q = dots[x[0]], dots[y[0]]
            i = next(k for k, v in enumerate(p) if v)
            j = next(k for k in range(len(q)) if p[i]*q[k] != q[i]*p[k])
            tie_test((p[i], p[j], q[i], q[j]), B, 2**n, n**2)
            tested += 1
    print("tested line pairs, largest VC in candidate classes", tested, largest)


if __name__ == "__main__":
    assert rank([(1, 1), (1, 0)]) == 2
    assert rank([(1, 1), (1, 1)]) == 1
    check_matrices()
    for size in (4, 5, 6):
        for radius in (2, size + 2):
            traces(size, directions(size, radius))
