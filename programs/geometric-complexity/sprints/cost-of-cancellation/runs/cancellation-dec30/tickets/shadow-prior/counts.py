"""Exact comparisons of published numerical bounds. No test of realizability."""

from math import comb, perm


def vertices(s, h):
    """Dual cyclic vertex count, Eq. (3) in the archived polygon report."""
    q = h // 2
    if h % 2:
        return 2 * comb(s - q - 1, q)
    return comb(s - q, q) + comb(s - q - 1, q - 1)


def cyclic_faces(s, h, r):
    """Faces of dimensions 0 through r of the dual cyclic comparator."""
    # Symmetric h-vector of the cyclic h-polytope with s vertices.
    weights = [comb(s - h - 1 + min(t, h - t), min(t, h - t))
               for t in range(h + 1)]
    return [sum(c * comb(t, j) for t, c in enumerate(weights)) for j in range(r + 1)]


def product_faces(m, k):
    """All nonempty face numbers for an m-gon times a (k-2)-simplex."""
    f = [0] * (k + 1)
    for i, count in enumerate((m, m, 1)):
        for j in range(k - 1):
            f[i + j] += count * comb(k - 1, j + 1)
    assert f[-1] == 1 and sum(f) == (2 * m + 1) * (2 ** (k - 1) - 1)
    return f


def main():
    # Earlier report, Section 5, both rows of capacities, not extension sizes.
    budgets = range(3, 17)
    assert [vertices(s, (s + 1) // 2) for s in budgets] == [
        3, 4, 6, 8, 14, 20, 30, 42, 77, 112, 168, 240, 450, 660]
    assert [max(vertices(s, h) for h in range(2, s)) for s in budgets] == [
        3, 4, 6, 9, 14, 20, 30, 50, 77, 112, 182, 294, 450, 672]
    assert cyclic_faces(10, 6, 1) == [50, 150]
    assert cyclic_faces(10, 5, 1) == [42, 105]
    # Compare the high-dimensional example with gamma before taking logs.
    assert 4**10 * 29**29 > 27**10 * 11**11 * 18**18
    print("14 capacity pairs and high-dimensional exponent comparison passed")
    print("s k h bit_length(f0) bit_length(V) flag_endpoint_pairs")
    for s, k in [(11, 2)] + [(r*r, r + 1) for r in (4, 8, 16, 32, 64)]:
        r = k - 1
        h = (s + r) // 2
        assert 2*h == s + r and k < h < s and h >= 2*k - 1
        v = vertices(s, h)
        m = v // 2**(k + 1)
        assert m >= 3
        f = product_faces(m, k)
        assert sum(f) <= v
        g = cyclic_faces(s, h, r)
        assert g[0] == v
        pairs = 0
        for i in range(k):
            assert g[i] * comb(s - h + i, i) >= v * comb(h, i)
            assert v <= g[i]
            assert f[i] <= min(g[i], g[r - i])
            for j in range(i, k):
                # Multiply each flag count by the same product of gap factorials.
                # Lower intervals in the simplicial polar use the last face.
                cap = g[i] * perm(h - i, j - i)
                assert f[i] * perm(k - i, j - i) <= cap
                assert f[r - j] * perm(j + 1, j - i) <= cap
                pairs += 1
        print(s, k, h, f[0].bit_length(), v.bit_length(), pairs)


if __name__ == "__main__":
    main()
