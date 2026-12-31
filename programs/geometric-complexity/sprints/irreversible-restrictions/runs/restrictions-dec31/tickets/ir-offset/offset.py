"""Exact checks of the transfer on two supplied four-entry lists."""
from itertools import product


def table(field, j):
    a, b = field
    return 0, a, b, a + b + j


def sign(x):
    return int(x > 0) - int(x < 0)


def test(a, b, j, s, share=0, *, gaps=None):
    signs = []

    def pos(x):
        if gaps is not None:
            gaps.append(x)
        signs.append(sign(x))
        return max(x, 0)

    def low(x, y):
        return x - pos(x - y)

    def clip(x, r):
        return pos(x + r) - pos(x - r) - r

    def supplied(f):
        # Three comparisons in the given four-entry example.
        _, x, y, w = table(f, j)
        l = pos(x)
        p = l + pos(y - l)
        return p, w - p, p + pos(w - p)

    d = [x - y for x, y in zip(a, b)]
    u = [pos(x) for x in d]
    v = [p - x for p, x in zip(u, d)]
    U, P = sum(u), sum(u) + sum(v)
    t = U - s
    e = 2 * pos(j) - j
    d0, d1, buffer = 2 * e, 4 * e, 3 * e
    c0, c1 = U, U - t + P
    w0, w1 = t + d0, P - t + d1
    p0, p1 = pos(w0), pos(w1)
    # Subtract cap of z from b and cap of complementary z from a.
    c0 -= w0 - p0
    c1 -= U + w1 - p1
    f0, f1 = [], []
    for x, y, l, r in zip(a, b, u, v):
        z0, z1 = low(l, p0), low(r, p0)
        r0, r1 = low(r, p1), low(l, p1)
        c0 -= z0
        c1 -= r0
        f0.append(y + z0 - z1)
        f1.append(x + r0 - r1)

    base, h, H0 = supplied(f0)
    _, _, H1 = supplied(f1)
    H0, H1 = H0 + c0, H1 + c1
    g = H1 - H0
    left, right = t - P - d1, -t - d0
    T = left + pos(right - left)
    r = pos(T)
    u0 = h - g + buffer
    G = g + clip(u0, r) - low(buffer, r)
    marked = len(signs)
    z = pos(G)
    o = pos(P + d1 - t) - pos(P + 2 * e - t)
    bridge = z - clip(z - o, 2 * r)
    assert bridge == max(g, 0)
    Q = H0 + bridge
    if share:
        Q += share * (pos(g) - bridge)
    size = 2 * pos(u0) - u0 + 2 * buffer
    radius = pos(T - size)
    alt = c0 + base + z + o + 5 * (r - T)
    result = Q + clip(alt - Q, radius)
    assert len(signs) == 6 + 5 * 2 + 17 + bool(share)
    target = max(max(table(a, j)), s + max(table(b, j)))
    assert result == Q == target == max(H0, H1)
    if T > size:
        assert alt == target and G == h
        assert signs[-2:] == [1, -1]
    if T < 0:
        assert G == g
    return result, G, marked, signs, radius


def wall_checks():
    # Use large separated prices. The two binary words vary independently.
    j = 7
    pairs = set()
    for sa, sb, ta, tb in product((-1, 1), repeat=4):
        a = (10007 * sa, 100003 * sb)
        b = (1000003 * ta, 10000019 * tb)
        A, B = table(a, j), table(b, j)
        pairs.add((A.index(max(A)), B.index(max(B))))
        runs = [test(a, b, j, max(A) - max(B) + k) for k in (-1, 0, 1)]
        assert [out for out, *_ in runs] == [max(A), max(A), max(A) + 1]
        assert [val for _, val, *_ in runs] == [-1, 0, 1]
        hot = runs[0][2]
        for index, signs in enumerate(zip(*(run[3] for run in runs))):
            if index == hot:
                assert signs == (-1, 0, 1)
            else:
                assert len(set(signs)) == 1, (a, b, j, index, signs)
        for share in (-9, 1, 6):
            minus, plus = (test(a, b, j, max(A) - max(B) + k, share) for k in (-1, 1))
            assert sum(x != y for x, y in zip(minus[3], plus[3])) == 2
    return len(pairs)


def tails():
    # Small projected directions at four scaled centers.
    count = 0
    for side in (-1, 1):
        for v in ((0, 0), (13, -17)):
            shift = 10 ** 6
            s = side * 50 * shift
            for i, k, j in product(range(-3, 4), repeat=3):
                a = (i + (side > 0) * shift * v[0], k + (side > 0) * shift * v[1])
                b = (i + (side < 0) * shift * v[0], k + (side < 0) * shift * v[1])
                out, gap, _, _, radius = test(a, b, j, s, share=6)
                assert radius > 0
                assert out - max(s, 0) == max(table((i, k), j))
                assert gap == i + k + j - max(0, i, k)
                count += 1
    return count


if __name__ == "__main__":
    print("independent wall pairs", wall_checks())
    print("projected directions", tails())
    total = 0
    for i, k, l, m, j, s in product(range(-2, 3), repeat=6):
        test((i, k), (l, m), j, s)
        total += 1
    print("all-price grid including ties", total)
