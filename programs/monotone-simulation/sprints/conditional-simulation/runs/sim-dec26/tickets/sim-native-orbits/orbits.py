"""Finite checks for the orbit comparison and the native weight shift."""
from itertools import combinations, permutations
from math import comb, factorial, prod


def coords(v):
    return {e: 1 << i for i, e in enumerate(combinations(range(v), 2))}


def block(index, vertices):
    return sum(index[e] for e in combinations(sorted(vertices), 2))


def six_vertices():
    index = coords(6)
    edges = list(index.values())
    triangles = [block(index, s) for s in combinations(range(6), 3)]
    cube = range(1 << 15)
    hc = [any(x & z == z for z in triangles) for x in cube]
    # Attach a path of length three to a triangle.
    images = {block(index, p[:3]) + sum(index[tuple(sorted(p[j:j+2]))]
                                        for j in range(2, 5))
              for p in permutations(range(6))}
    assert len(images) == factorial(6) // 2
    assert all(hc[x] and x.bit_count() == 6 for x in images)
    columns = {tuple(hc[x & ~e] for x in sorted(images)) for e in edges}
    assert len(columns) == 15 and {sum(c) for c in columns} == {288}
    assert all(sum(hc[x & ~e] for e in edges) == 12 for x in images)

    pairs = [e | g for e, g in combinations(edges, 2)]
    matchings = [index[e] | index[g] for e, g in combinations(index, 2)
                 if not set(e) & set(g)]
    assert len(matchings) == 45
    # A common weight-six word with opposite residual answers at weight five.
    layer = [x for x in cube if x.bit_count() == 6]
    signature = {}
    for s in pairs:
        rails = [0, 0]
        for i, x in enumerate(layer):
            y = x & ~s
            if y.bit_count() == 5:
                rails[hc[y]] |= 1 << i
        signature[s] = rails
    for s, t in combinations(pairs, 2):
        a, b = signature[s]
        c, d = signature[t]
        assert a & d or b & c

    # Stronger test. Even an arbitrary bit between the low and high
    # restrictions must see e, while any bit ignoring t must miss e.
    pivots = 0
    for s, t in permutations(pairs, 2):
        e = (t & ~s) & -(t & ~s)
        assert any(not (y & (s | t)) and not hc[y | s] and hc[y | e]
                   for y in layer)
        pivots += 1

    # A bottom guard can pass only if the whole deletion misses the input.
    positives = [x for x in layer if hc[x]]
    counts = [sum(not (x & s) for s in matchings) for x in positives]
    assert min(counts) > 0
    split = block(index, range(3)) | block(index, range(3, 6))
    assert hc[split] and all(split & t for t in triangles)
    print("Images, one-edge columns, positives per column", len(images),
          len(columns), sum(next(iter(columns))))
    print("Equal-layer pairs, ordered sandwich tests", comb(len(pairs), 2), pivots)
    print("Two-edge matchings avoiding positive weight-six graphs",
          min(counts), "to", max(counts), "of", len(matchings))


def native_padding(v):
    """All inputs and offsets at small odd and even lengths, independent clique masks."""
    small, large = coords(v), coords(3 * v)
    k = (v + 1) // 2
    center = len(large) // 2
    new = range(v, 2 * v)
    base = block(large, new) | sum(large[i, j] for i in range(v) for j in new)
    extra = [large[i, j] for i in new for j in range(2 * v, 3 * v)]
    old = block(large, range(v))
    possible = base | old | sum(extra)
    # Only those large cliques whose edges can all be present.
    masks = [block(large, u) for u in combinations(range(3 * v), v + k)]
    masks = [m for m in masks if not m & ~possible]
    original = [block(small, u) for u in combinations(range(v), k)]
    # A larger old clique may replace some new vertices. Its projection
    # contains a minimal old witness, and each minimal witness lifts.
    minimal = [block(large, u) for u in combinations(range(v), k)]
    assert len(masks) == comb(2 * v, v + k)
    assert all(any(m & w == w for w in minimal) for m in masks)
    assert set(minimal) <= {m & old for m in masks}
    count = 0
    for a in range(1, len(small) + 1):
        f = center - base.bit_count() - a
        assert 0 <= f <= len(extra)
        fixed = base | sum(extra[:f])
        for x in range(1 << len(small)):
            image = fixed | sum(large[e] for e in small if small[e] & x)
            assert image.bit_count() == center + x.bit_count() - a
            assert any(image & m == m for m in masks) == any(x & m == m for m in original)
            count += 1
    return count


def padded_endpoints():
    # 7v allows every central starting weight. Restoring a small set of
    # spare edges still cannot supply the k old vertices needed.
    for v in range(3, 10001):
        n = comb(v, 2)
        big = comb(7 * v, 2)
        c = 3 * v
        assert (7 * v + 1) // 2 == c + (v + 1) // 2
        base = c * v + comb(c, 2)
        assert 3 * (base + n) <= big
        assert 3 * (base + c * c) >= 2 * big
    for k in range(2, 40):
        for t in range(k - 1):
            assert max(j for j in range(k + 1) if comb(j, 2) <= t) < k


def sizes():
    for v in range(3, 10001):
        k = (v + 1) // 2
        n = comb(v, 2)
        offset = comb(3 * v, 2) // 2 - v * v - n
        assert n <= offset <= v * v
        if v >= 128:
            t = v // 128
            assert 4 * t + k <= v and t < k - 1
            lo = comb(k, 2) - 1
            hi = lo + (k - 2) * (v - k - 4 * t)
            assert 3 * (lo + 1) <= n and 3 * (hi + 1) >= 2 * n
            assert n // 3 - 2 * t * v >= n / 4
    for v in (32, 128, 512, 2048):
        t = v.bit_length() - 1
        orbit = prod(comb(v - 2 * i, 2) for i in range(t)) // factorial(t)
        assert orbit == comb(v, 2 * t) * factorial(2 * t) // (2 ** t * factorial(t))
        if 128 * t <= v:
            assert (comb(v, 2) + 1) * 4 ** t < orbit
        print("Vertices, deleted matching size, orbit", v, t, orbit)


if __name__ == "__main__":
    six_vertices()
    print("Native input-offset tests", sum(native_padding(v) for v in (3, 4, 5)))
    padded_endpoints()
    sizes()
