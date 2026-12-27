"""Exact marginal checks for marginals.md. Bit x of a column is its value on row x."""

from itertools import combinations, permutations
from math import comb


def column(m, bit):
    return sum(int(bit(x)) << x for x in range(m))


def digits(a):
    return tuple(column(1 << a, lambda x: (x >> i) & 1) for i in reversed(range(a)))


def admissible(cols, m):
    full = (1 << m) - 1
    return len({min(c, full ^ c) for c in cols}) == len(cols)


def histogram(cols, m, k):
    """All named patterns, including inconsistent outcomes with count zero."""
    for order in range(k + 1):
        for mask in combinations(cols, order):
            bins = [(1 << m) - 1]
            for bits in mask:
                bins = [piece for b in bins for piece in (b & ~bits, b & bits)]
            yield from (b.bit_count() for b in bins)


def endpoint():
    a, m = 3, 8
    base = digits(a) + (0,)
    allowed = [c for c in range(1 << m) if admissible(base + (c,), m)]
    pairs = set()
    triples = set()
    size = 0
    for f, g in permutations(allowed, 2):
        cols = base + (f, g)
        if not admissible(cols, m):
            continue
        profile = bytes(histogram(cols, m, 3))
        pairs.add(profile[:1 + 2 * len(cols) + 4 * comb(len(cols), 2)])
        triples.add(profile)
        size += 1
    assert size == 248 * 246 and len(pairs) < size == len(triples)
    # Explicit order a-1 ambiguity on half the cube, with g supported off it.
    p, q = base + (6, 16), base + (9, 16)
    assert all(admissible(cols, m) for cols in (p, q))
    assert tuple(histogram(p, m, 2)) == tuple(histogram(q, m, 2))
    print(f"a=3 w=2: {size} admissible tables, {len(pairs)} pair profiles, "
          f"{len(triples)} triple profiles")


def example(k, switches, reserve):
    # Four blocks. Switch ordinary parity on a (k+1)-face. In the variant
    # use a k-face in block zero to set the first differing order exactly.
    ell = k + 2
    a, h = ell + 2, 1 << ell
    m = 1 << a

    def data(x, j):
        block, v = divmod(x, h)
        if reserve and block == 0:
            active = v % 4 == 0
        else:
            if j:
                return v == 2 * j - 1
            active = v % 2 == 0
        return j == 0 and active and ((v.bit_count() + switches[block]) % 2)

    cols = digits(a) + (0,) + tuple(column(m, lambda x: data(x, j)) for j in range(3))
    assert admissible(cols, m)
    return cols, m


def compare(k, reserve):
    p, m = example(k, (0, 0, 0, 0), reserve)
    q, _ = example(k, (1, 0, 1, 1), reserve)
    assert p != q
    full = (1 << m) - 1
    # Directly form both signed rows and independently flip alternating columns.
    def signed(cols):
        return tuple((b | ((b ^ full) << m)) ^ (((1 << (2 * m)) - 1) if j % 2 else 0)
                     for j, b in enumerate(cols))

    for x, y, rows in ((p, q, m), (signed(p), signed(q), 2 * m)):
        left = tuple(histogram(x, rows, k))
        assert left == tuple(histogram(y, rows, k))
        assert len(left) == sum((1 << i) * comb(len(p), i) for i in range(k + 1))
    if reserve:
        def first(cols):
            hits = cols[-3]
            for c in cols[2:2+k]:
                hits &= ~c
            return hits.bit_count()
        assert first(q) - first(p) == 1
    else:
        # Even the full block name may be fixed before k local queries.
        h = m // 4
        for b in range(4):
            def local(cols):
                return tuple((c >> (b * h)) & ((1 << h) - 1) for c in cols[2:])
            assert tuple(histogram(local(p), h, k)) == tuple(histogram(local(q), h, k))
    return len(left)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    endpoint()
    for k in range(2, 6):
        count = compare(k, False)
        assert compare(k, True) == count
        print(f"k={k}: {count} counts per profile matched, reserved gap at k+1 = 1")
