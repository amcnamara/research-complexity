"""Small exact checks of face identities and response ranks. No optimization oracle."""

from itertools import combinations, product
from math import comb


def coordinates(n):
    return [(i,) for i in range(n)] + list(combinations(range(n), 2))


def point(word, coords):
    return tuple(prod_in_word(word, c) for c in coords)


def prod_in_word(word, c):
    return int(all(i in word for i in c))


def det(rows):
    """Integer determinant by fraction-free elimination."""
    a = list(map(list, rows))
    d = len(a)
    assert all(len(row) == d for row in a)
    sign = prev = 1
    for j in range(d):
        t = next((i for i in range(j, d) if a[i][j]), None)
        if t is None:
            return 0
        if t != j:
            a[t], a[j] = a[j], a[t]
            sign *= -1
        pivot = a[j][j]
        for i in range(j + 1, d):
            for l in range(j + 1, d):
                v = pivot * a[i][l] - a[i][j] * a[j][l]
                assert v % prev == 0
                a[i][l] = v // prev
        prev = pivot
    return sign * prev


def rank(rows):
    """Rows in binary, least significant bit first."""
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length() - 1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def facet(n, i):
    """The signed score agrees with the distance polynomial on every word."""
    coords = coordinates(n)
    normal = [-int(t == i) for t in range(n)] + [
        1 if i in c else -1 for c in coords[n:]]
    out = []
    for size in range(n + 1):
        for word in combinations(range(n), size):
            d = len(set(word) ^ {i})
            v = point(word, coords)
            score = sum(a*b for a, b in zip(normal, v, strict=True))
            assert score * 2 == -(d - 1) * (d - 2)
            assert (score == 0) == (d in (1, 2))
            if d in (1, 2) and size:
                assert size <= 3
                out.append(v)
    assert len(out) + 1 == len(coords)
    # After adjoining the omitted axis, determinant +-1 checks both rank
    # and saturation. The axis has primitive normal pairing -1.
    assert abs(det(out + [point((i,), coords)])) == 1
    return out


def profile(vectors, cols):
    """Pack all coordinate determinant parities using the exterior expansion."""
    terms = {0}
    for v in vectors:
        active = [1 << i for i, a in enumerate(v) if a % 2]
        new = set()
        for mask in terms:
            for bit in active:
                if not mask & bit:
                    new.symmetric_difference_update((mask | bit,))
        terms = new
    return sum(1 << cols[mask] for mask in terms)


def simplex_rows(n, k):
    d = len(coordinates(n))
    cols = {sum(1 << t for t in c): j
            for j, c in enumerate(combinations(range(d), k))}
    for i in range(n):
        for vs in combinations(facet(n, i), k):
            row = profile(vs, cols)
            if n <= 3:
                direct = sum((det([[v[j] for j in c] for v in vs]) % 2) << t
                             for t, c in enumerate(combinations(range(d), k)))
                assert direct == row
            yield row


def ranks():
    for n, ks in [(3, (1, 2, 4)), (4, (1, 2, 4, 8)), (5, (1, 2, 4, 8))]:
        d = len(coordinates(n))
        for k in ks:
            r = rank(simplex_rows(n, k))
            deficit = comb(d - n, k - n) if k >= n else 0
            assert r + deficit == comb(d, k)
            print(f"n={n} k={k} rank={r}/{comb(d, k)}")


def common_price(k):
    coords = coordinates(k + 1)
    # All k pair words through 0 are on the same translated facet.
    vs = [point((0, t), coords) for t in range(1, k + 1)]
    choices = list(combinations(range(1, k + 1), k // 2))
    for a, b in product(choices, repeat=2):
        axes = [(t,) for t in a] + [(0, t) for t in range(1, k + 1) if t not in b]
        assert len(set(axes)) == k
        vol = abs(det([[v[coords.index(j)] for j in axes] for v in vs]))
        assert vol == (a == b)
    print(f"one price k={k} identity={len(choices)}")


def mixed():
    for k in range(1, 13):
        # Products of standard simplices in complementary coordinate planes.
        for p in range(k + 1):
            q = k - p
            volume = comb(k, p) * 2**q
            assert volume % 2 == int(p == k)
            if k & (k - 1) == 0 and p and q:
                assert comb(k, p) % 2 == 0
        # Dilates in the same k-space, allowing either to be a point.
        for a, b in product(range(5), repeat=2):
            expansion = sum(comb(k, t)*a**(k-t)*b**t*2**t for t in range(k + 1))
            assert expansion == (a + 2*b)**k
            assert expansion % 2 == a**k % 2
    print("mixed controls up to ambient dimension 12 passed")


if __name__ == "__main__":
    mixed()
    ranks()
    for size in (2, 4, 8):
        common_price(size)
