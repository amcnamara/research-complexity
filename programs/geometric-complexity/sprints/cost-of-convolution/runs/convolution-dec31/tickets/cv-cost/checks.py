"""Exact controls for the polygon times cube in counts.md. No optimization."""
from collections import Counter
from math import comb, factorial, gcd


def smooth(m):
    """Primitive consecutive boundary directions and supporting orientations."""
    points = [(i, i * (i - 1) // 2) for i in range(1, m + 1)]
    points.extend([(m, m * m), (1, m * m)])
    directions = []
    for (a, b), (x, y) in zip(points, points[1:] + points[:1]):
        u, v = x - a, y - b
        g = gcd(u, v)
        directions.append((u // g, v // g))
        assert all(u * (j - b) > v * (i - a)
                   for i, j in points if (i, j) not in ((a, b), (x, y)))
    for (u, v), (x, y) in zip(directions, directions[1:] + directions[:1]):
        assert u * y - v * x == 1


def prism(p):
    out = Counter()
    for word, coeff in p.items():
        out[word + "c"] += coeff
        for i, symbol in enumerate(word):
            for term in (("d", "d") if symbol == "c" else ("cd", "dc")):
                out[word[:i] + term + word[i+1:]] += coeff
    return out


def flag_from_cd(d, p):
    """Expand c and d into ab-words, then sum over subsets."""
    f = [0] * (1 << d)
    for word, coeff in p.items():
        words = [""]
        for symbol in word:
            terms = ("a", "b") if symbol == "c" else ("ab", "ba")
            words = [s + t for s in words for t in terms]
        for s in words:
            assert len(s) == d
            f[sum(1 << i for i, t in enumerate(s) if t == "b")] += coeff
    for i in range(d):
        bit = 1 << i
        for mask in range(1 << d):
            if mask & bit:
                f[mask] += f[mask ^ bit]
    return f


def product_faces(d, m):
    # Count each pair of nonempty faces, including the two whole factors.
    f = [0] * (d + 1)
    for i, a in enumerate([m + 2, m + 2, 1]):
        for j in range(d - 1):
            f[i+j] += a * comb(d - 2, j) * 2 ** (d - 2 - j)
    return f


def compare(d, m):
    p = Counter(cc=1, d=m)
    for _ in range(d - 2):
        p = prism(p)
    f = product_faces(d, m)
    for mask, count in enumerate(flag_from_cd(d, p)):
        dims = [i for i in range(d) if mask & (1 << i)] + [d]
        direct = f[dims[0]]
        # The interval above any nonempty face of a simple polytope is Boolean.
        for i, j in zip(dims, dims[1:]):
            direct *= comb(d - i, j - i)
        assert direct == count
    # Normal fan of a simple polytope, indexed by primal face dimension.
    h = [sum(f[i] * comb(i, j) * (-1) ** (i - j) for i in range(j, d + 1))
         for j in range(d + 1)]
    b = [comb(d - 2, j) for j in range(d - 1)]
    b = [0, 0] + b + [0, 0]
    assert h == [b[j+2] + m * b[j+1] + b[j] for j in range(d + 1)]
    assert p["c" * d] == h[0] == h[-1] == 1
    assert min(a for w, a in p.items() if "d" in w) >= m
    assert min(h[i] - h[i-1] for i in range(1, d // 2 + 1)) >= m - 2 ** (d - 2)
    return 1 << d


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for m in (4, 8, 16, 32):
        smooth(m)
    flags = 0
    for d in range(2, 12):
        phi = factorial(d) * factorial(d + 1)
        m = 1 << (8**d * phi - 1).bit_length()
        assert 4**d * phi <= m - 2 ** (d - 2)
        for size in (4, 8, m):
            flags += compare(d, size)
    print("4 smooth polygons, 30 prism and toric comparisons,", flags, "flag counts")


if __name__ == "__main__":
    main()
