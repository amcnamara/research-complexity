"""Exact finite checks for deletion.md and polygon.md, standard library only."""

from itertools import combinations, combinations_with_replacement, product


def words(n):
    return product((0, 1), repeat=n)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def join(s=3, ell=1):
    codes = list(words(ell))
    p = len(codes)
    n = (s + 1) * p + 1  # one spare
    k = s + ell + 1
    m = n + k
    penalty = 10 * (m + 1) ** 3
    winners = []
    for word in words(m):
        r = word[0]
        z, u, x = word[1:s + 1], word[s + 1:k], word[k:]
        misc = -r - sum(z) - r * x[-1] - penalty * (1 - r) * (sum(z) + sum(u))
        value = misc
        for j, code in enumerate(codes):
            d = sum(r - v if b else v for b, v in zip(code, u, strict=True))
            block = x[j * (s + 1):(j + 1) * (s + 1)]
            value += (r - 2 * d) * block[0]
            value += sum((2 * a - r - 2 * d) * b for a, b in zip(z, block[1:], strict=True))
        expected = word[:k] == (0,) * k
        if r:
            t = codes.index(u) * (s + 1)
            expected = x == (0,) * t + (1,) + z + (0,) * (n - t - 1 - s)
        assert value <= 0 and (value == 0) == expected, (word, value, expected)
        if expected:
            winners.append(word)
    assert len(winners) == 2**n + p * 2**s
    for j, code in enumerate(codes):
        def evaluate(word, a):
            t = k + j * (s + 1)
            return -(word[0] - dot(a, word[1:s + 1])) * (
                word[t] - dot(a, word[t + 1:t + s + 1])
            )

        signs = set()
        for a in words(s):
            block_scores = {}
            for w in winners:
                score = evaluate(w, a)
                if w[0] == 1 and w[s + 1:k] == code:
                    b = w[1:s + 1]
                    assert -score == (1 - dot(a, b)) ** 2
                    block_scores[b] = score
                else:
                    assert score == 0
            segment_values = tuple(
                block_scores[(0,) * s] - 2 * block_scores[tuple(int(i == h) for i in range(s))]
                for h in range(s)
            )
            assert segment_values == tuple(1 - 2 * bit for bit in a)
            signs.add(segment_values)
        assert len(signs) == 2**s
    for ordering in (range(p), reversed(range(p))):
        alive = winners[:]
        for j in ordering:
            alive = [w for w in alive if w[0] * w[k + j * (s + 1)] == 0]
        assert [w[k:] for w in alive] == list(words(n))
    print(f"join m={m}, {2**m} words, {len(winners)} winners, {p} blocks, {2**n} retained")


def collisions(r=6):
    coords = list(combinations(range(r), 2))
    previous = {}
    forms = set()
    seen = 0
    for a, b in combinations_with_replacement(words(r), 2):
        key = tuple(x + y for x, y in zip(a, b, strict=True))
        pairs = tuple(a[i] * a[j] + b[i] * b[j] for i, j in coords)
        for old in previous.setdefault(key, []):
            g = tuple(x - y for x, y in zip(pairs, old, strict=True))
            assert any(g) and max(map(abs, g)) == 1
            forms.add(g)
            seen += 1
        previous[key].append(pairs)
    u = tuple(2**i for i in range(len(coords)))
    q = (1,) * len(coords)
    data = [(dot(g, q), dot(g, u)) for g in forms]
    assert all(b != 0 for _, b in data)
    slope = min(abs(b) for a, b in data if a == 0)
    scale = 100 * sum(u)
    for t in range(-9, 10):
        assert min(abs(scale * a + t * b) for a, b in data) == abs(t) * slope
    print(f"pair sums r={r}, {seen} collisions, {len(forms)} forms, derivative weight {slope}")


def moving_polygon():
    # First six hinges are the positive and negative parts of three inputs.
    # Last four change the slopes at the midpoints of 1,3,5 and 1,9,25.
    vertices = [(0, 0), (1, 0), (0, 1)]
    N = 10
    A = [[0] * N for _ in range(N)]
    for h, (j, t) in enumerate(((1, 2), (1, 4), (2, 5), (2, 17)), start=6):
        A[h][0:2] = [-t] * 2
        A[h][2*j:2*j+2] = [1, 1]
    c = [(-1, -1)] * 2 + [(1, 0)] * 2 + [(0, 1)] * 2
    c += [(-2, 0), (2, 0), (0, -2), (0, 2)]
    b, cap = [0] * N, [0] * N
    for i in reversed(range(N)):
        bound = max(abs(dot(c[i], y)) for y in vertices)
        bound += sum(abs(A[h][i]) * cap[h] for h in range(i + 1, N))
        b[i], cap[i] = bound + 1, 2 * bound + 1
    pts = []
    for y in vertices:
        for pattern in words(N):
            p = [0] * N
            for i in reversed(range(N)):
                width = b[i] + dot(c[i], y) + sum(A[h][i] * p[h] for h in range(i + 1, N))
                assert 1 <= width <= cap[i]
                p[i] = width * pattern[i]
            pts.append(tuple(p[j] - p[j + 1] for j in (0, 2, 4)))
    for w in product(range(-1, 3), repeat=3):
        raw = [v for x in w for v in (x, -x)] + [0] * 4
        r = [0] * N
        for i in range(N):
            r[i] = max(0, raw[i] + dot(A[i], r))
        psi = tuple(dot(r, row) for row in zip(*c, strict=True))
        expected = dot(b, r) + max(dot(psi, y) for y in vertices)
        assert max(dot(w, x) for x in pts) == expected
    for i, t in enumerate([1, 3, 5]):
        w = (1, t, t*t)
        best = max(dot(w, x) for x in pts)
        face = {((-1)**i * x[1], (-1)**i * x[2]) for x in pts if dot(w, x) == best}
        off = min(face)
        assert {(x - off[0], y - off[1]) for x, y in face} == set(vertices)
    print(f"variable widths {len(pts)} endpoint patterns, 64 prices, 3 translated triangles")


if __name__ == "__main__":
    join()
    join(2, 2)
    collisions()
    moving_polygon()
