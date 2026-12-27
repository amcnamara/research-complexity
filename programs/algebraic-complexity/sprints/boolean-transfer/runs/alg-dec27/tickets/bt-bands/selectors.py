"""F2 truth tables for (6)-(7) and the two displaced controls in selectors.md."""
from itertools import combinations, product
from random import Random


def linear_filter(bits, k):
    """Weights on evaluations, via subset inversion from requested coefficients."""
    top = (1 << bits) - 1
    high = [int(s.bit_count() > k) for s in range(top + 1)]
    for pos in range(bits):
        for s in range(top + 1):
            if not s & (1 << pos):
                high[s] ^= high[s | (1 << pos)]
    j = [int(s in (0, top)) for s in range(top + 1)]
    return high, [a ^ b for a, b in zip(high, j)], j


def dot(x, y):
    return (x & y).bit_count() % 2


def local(t, k, n):
    """Contract (7) directly on all pairs of tables, without using (6)."""
    width = k - t + t * n
    size = n**t
    vectors = list(product(range(n), repeat=t))
    tables = range(1 << width)
    h, low, j = linear_filter(width, k)
    pad = (1 << (k - t)) - 1

    def pools(x):
        return [(x >> (k - t + i*n)) & ((1 << n) - 1) for i in range(t)]

    rows = [pools(x) for x in tables]
    coeff = [sum(1 << a for a, labels in enumerate(vectors)
                 if x & pad == pad and
                 all(rows[x][i] >> v & 1 for i, v in enumerate(labels)))
             for x in tables]
    # Expand terminal columns in parallel as bit sets.
    outer = [[0] * size for _ in range(2)]
    direct = [[0] * size for _ in range(2)]
    for x in tables:
        if not coeff[x]:
            continue
        for a in range(size):
            if coeff[x] >> a & 1:
                for r, filt in enumerate((h, low)):
                    if filt[x]:
                        outer[r][a] ^= coeff[x]
        for y in tables:
            g = ((x & y & pad) == pad and
                 all(dot(u, v) for u, v in zip(rows[x], rows[y])))
            if not g:
                continue
            for r, filt in enumerate((h, low)):
                if filt[x] and filt[y]:
                    for a in range(size):
                        if coeff[x] >> a & 1:
                            direct[r][a] ^= coeff[y]

    identity = [1 << i for i in range(size)]
    assert outer[1] == identity
    assert outer[0] == [((1 << size) - 1) ^ z for z in identity]
    assert direct[0] == direct[1] == identity
    assert all(not coeff[x] for x in tables if x.bit_count() <= 1)
    # v0 and a filler have different filter signatures.
    active = (1 << (k+1)) - 1
    assert all(x & active != active for x in tables if x.bit_count() <= k)
    for monomial, expected in [(active, [1, 0, 1]), (1, [0, 1, 1])]:
        assert [sum(f[x] for x in tables if x & monomial == monomial) % 2
                for f in (h, low, j)] == expected
    return len(tables)**2


def pack(spec, transpose):
    groups = []
    for row, (s, cols, offsets) in enumerate(spec):
        entries = []
        for col, o in zip(cols, offsets):
            u, v = row*6 + s, col*6 + o
            p = [(u+i, v) for i in range(4)] + [(u+3, v+i) for i in range(1, 4)]
            entries.append(tuple((y, x) if transpose else (x, y) for x, y in p))
        groups.append(entries)
    return groups


def check(r, k, layout):
    b = r // 6
    t = min(k, b)
    g = b // t
    paths = [p for row in layout for p in row]
    assert len(paths) == b * g * t
    assert len({v for p in paths for v in p}) == 7 * len(paths)
    assert all(0 <= x < r and 0 <= y < r for p in paths for x, y in p)
    for i in (0, 1):
        start = {p[0][i] for p in paths}
        end = {p[-1][i] for p in paths}
        assert all(abs(x - y) >= 2 for x, y in product(start, end))
    assert 12*t >= k
    assert 2*b*g*k + k <= b*g*(4*k - 2) + k <= 9*r*r
    return frozenset((p[i], p[j]) for p in paths for i, j in ((0, 1), (-1, -2)))


def exhaustive():
    # r=12 has two tile rows and two columns. Each row is one group.
    specs = list(product(range(2), [(0, 1)], list(product(range(2), repeat=2))))
    signatures = set()
    routings = 0
    for spec in product(specs, repeat=2):
        for orient in (False, True):
            layout = pack(spec, orient)
            sig = check(12, 2, layout)
            assert len(sig) == 8 and all(sig - s and s - sig for s in signatures)
            signatures.add(sig)
            for choice in product(range(2), repeat=2):
                requested = {row[i][p] for row, i in zip(layout, choice) for p in (1, 2)}
                extra = layout[0][1 - choice[0]][1]
                assert len(requested) == 4 and extra not in requested
                for alt in product(range(2), repeat=2):
                    pairs = {row[i][p] for row, i in zip(layout, alt) for p in (1, 2)}
                    sentinel = layout[0][1 - alt[0]][1]
                    # The first test and its cancelling companion.
                    for high in (requested, requested | {extra}):
                        assert (high <= pairs | {sentinel}) == (alt == choice)
                routings += 1
    print("distinct terminal patterns and isolated routes:", len(signatures), routings)


def displaced():
    rng = Random(271229)
    count = 0
    for r in (12, 18, 25, 35, 48, 71, 97):
        b = r // 6
        for k in sorted({2, b, r, max(2, b//2), max(2, b-1), rng.randint(2, r)}):
            t = min(k, b)
            w = (b // t) * t
            for _ in range(9):
                spec = [(rng.randrange(2), sorted(rng.sample(range(b), w)),
                         [rng.randrange(2) for _ in range(w)]) for _ in range(b)]
                for orient in (False, True):
                    layout = pack(spec, orient)
                    check(r, k, layout)
                    count += 1
    print("seeded displaced layouts:", count)


if __name__ == "__main__":
    cases = [(2, 2, 2), (2, 3, 2), (2, 2, 4), (3, 3, 2), (3, 4, 2), (4, 4, 2)]
    print("paired truth settings:", sum(local(*args) for args in cases))
    exhaustive()
    displaced()
