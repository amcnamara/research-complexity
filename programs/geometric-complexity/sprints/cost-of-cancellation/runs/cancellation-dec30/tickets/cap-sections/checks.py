"""Exact finite checks, using only Python's standard library."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


def pairs(xs):
    return zip(xs, xs[1:] + xs[:1], strict=True)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def direction(v):
    k = gcd(*v)
    assert k
    if next(x for x in v if x) < 0:
        k = -k
    return tuple(x // k for x in v)


def face(points, w):
    scores = [dot(v, w) for v in points]
    best = max(scores)
    return best, {v for v, score in zip(points, scores, strict=True) if score == best}


def reviewed():
    # Fix t4, and keep all first-three-bit labels from the pinned review.
    def image(word, s):
        a, b, c = word
        t3, t2 = c * (3 - s), b * (1 + s)
        t1 = a * (4 + t2 - t3 + s)
        return t1 - s, t2 - t3 - s

    labels = list(product((0, 1), repeat=3))
    for s in range(3):
        points = [image(w, s) for w in labels]
        score, tied = face(points, (-1, 0))
        assert score == s
        assert {(-s, -3), (-s, 1)} <= tied
        assert all(-3 <= y <= 1 for _, y in tied)
        assert image((0, 0, 0), s) == (-s, -s)
        assert image((0, 1, 1), s) == (-s, s - 2)
        assert {(-s, -s), (-s, s - 2)} <= tied
    for alpha in range(10):
        b = 1 + 2 * max(0, alpha - 1)
        lengths = [b + s - alpha * s for s in range(3)]
        assert min(lengths) >= 1
        assert lengths[2] - lengths[1] == lengths[1] - lengths[0] == 1 - alpha
        for x in (-1, 0, 1):
            h = [max(alpha * s * x, (b + s) * x) for s in range(3)]
            assert max(0, h[1] - h[0]) == max(0, x)


def simplex(m):
    # Slot 0 here means the default winner, price u_1.
    def price(bits, tie):
        p = [2 * m]
        for i in range(1, m):
            gap = 0 if i == tie else (1 if i in bits else -1)
            p.append(max(p) + gap)
        return p

    cycles = 0
    for tail in permutations(range(1, m)):
        order = (0,) + tail
        seen, bits = [], set()
        for a, b in pairs(order):
            for i in (b, a):
                if not i:
                    continue
                p = price(bits, i)
                ties = {j for j, value in enumerate(p) if value == max(p)}
                assert max(p) > 0
                before = max(bits, default=0)
                bits.symmetric_difference_update({i})
                after = max(bits, default=0)
                assert ties == {before, after}
                seen.append((before, after))
        assert not bits
        assert [(a, b) for a, b in seen if a != b] == list(pairs(order))
        assert sum(a == b for a, b in seen) == m - 2
        cycles += 1
    return cycles


def binary_planes(d):
    """Four coplanar distinct binary points have coincident diagonal midpoints."""
    found = 0
    for a, b, c, f in combinations(product((0, 1), repeat=d), 4):
        u, v, t = sub(b, a), sub(c, a), sub(f, a)
        # The first two vectors are independent since a binary line has at most two points.
        i, j = next((i, j) for i, j in combinations(range(d), 2)
                    if u[i] * v[j] != u[j] * v[i])
        det = u[i] * v[j] - u[j] * v[i]
        r, s = t[i] * v[j] - t[j] * v[i], u[i] * t[j] - u[j] * t[i]
        if all(det * z == r * x + s * y for x, y, z in zip(u, v, t, strict=True)):
            assert sub(f, c) == sub(b, a) and sub(f, b) == sub(c, a)
            found += 1
    return found


def reflected(d):
    words = [()]
    for _ in range(d):
        words = [(0,) + w for w in words] + [(1,) + w for w in reversed(words)]
    return words


def cap(word, s):
    # Twice the image. None gives the centered target, not a section.
    d = len(word)
    t = [0] * d
    for i in reversed(range(d)):
        b = int(i > 0) if s is None else 1 + s * int(i > 0)
        t[i] = word[i] * (b + sum(t[i + 1:]))
    return tuple(2 * y - (1 if s is None else s) for y in t)


def matching(word):
    # A cycle cover encoded as a map from left to right copies.
    d = len(word)
    start, sink = (0, 0), (d + 1, 0)
    nodes = {(r, c) for r in range(d + 1) for c in range(r + 1)} | {sink}
    cover = {v: v for v in nodes}  # unused internal loops
    cover[sink] = start
    c = 0
    for r, b in enumerate(reversed(word)):
        cover[r, c] = (r + 1, c + b)
        c += b
    cover[d, c] = sink
    assert set(cover.values()) == nodes
    assert cover[start] != start and cover[sink] == start
    out = [-1] * d
    for (r, c), (nr, nc) in cover.items():
        if r < d and nr != r:
            assert nr == r + 1 and nc in (c, c + 1)
            i = d - 1 - r
            if nc > c:
                out[i] += 2 * ((1 << c) - int(i == 0))
    return tuple(out)


def gray(d):
    words = reflected(d)
    target = {w: cap(w, None) for w in words}
    images = [{w: cap(w, s) for w in words} for s in range(3)]
    assert len(set(target.values())) == 2**d - 1
    assert all(matching(w) == target[w] for w in words)
    assert all(len(set(K.values())) == 2**d for K in images)
    for w in words:
        assert sub(images[2][w], images[1][w]) == sub(images[1][w], images[0][w]) == target[w]

    def verify(signs):
        # Invert the triangular comparison map before scoring all vertices.
        w = tuple(g - sum(max(0, h) for h in signs[:i]) for i, g in enumerate(signs))
        z = 2 * sum(max(0, g) for g in signs[1:]) - sum(w)
        assert (z > 0) == any(w) and z >= 0
        labels = [b for b in words if all(
            g == 0 or x == (g > 0) for x, g in zip(b, signs, strict=True))]
        assert face(target.values(), w) == (z, {target[b] for b in labels})
        for s, K in enumerate(images):
            A = 2 * sum(max(0, g) for g in signs)
            assert face(K.values(), w) == (A + s * z, {K[b] for b in labels})

    if d <= 6:
        for signs in product((-1, 0, 1), repeat=d):
            verify(signs)

    changed, silent, seen, colors = Counter(), [], set(), [set(), set()]
    for a, b in pairs(words):
        i, = [j for j in range(d) if a[j] != b[j]]
        if d > 6:
            verify([0 if j == i else 2 * x - 1 for j, x in enumerate(a)])
        steps = [sub(K[b], K[a]) for K in images]
        dv = sub(target[b], target[a])
        assert sub(steps[2], steps[1]) == sub(steps[1], steps[0]) == dv
        assert len({direction(x) for x in steps}) == 1
        colors[a[i]].add(i)
        if any(dv):
            line = direction(dv)
            assert line not in seen and line == direction(steps[0])
            seen.add(line)
            changed[i] += 1
        else:
            silent.append((a, b))
    assert colors[0] == colors[1] == set(range(d))
    assert silent == [(words[-1], words[0])]
    assert [changed[i] for i in range(d)] == [2**i for i in range(d)]
    assert len(seen) == 2**d - 1
    return len(seen), len(silent), changed[d - 1]


if __name__ == "__main__":
    reviewed()
    print("Binary planar quadruples, dimensions 2 through 5:",
          [binary_planes(d) for d in range(2, 6)])
    print("Simplex orders, sizes 3 through 7:", [simplex(m) for m in range(3, 8)])
    print("Dimension, distinct visible directions, silent steps, last gate uses")
    for dim in range(3, 10):
        print(dim, *gray(dim))
