"""Small checks of the source law, packet coloring, patterns and exponents.

Only operations on finite tables and record positions are tested here.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def field_product(a, b):
    """Four binary coordinates with X^4 = X + 1."""
    value = 0
    for _ in range(4):
        if b & 1:
            value ^= a
        a = (a << 1) ^ (0b10011 if a & 8 else 0)
        b >>= 1
    return value


def check_law():
    size = 16
    length = 5
    words = []
    for a in range(size):
        assert len({field_product(a, b) for b in range(size)}) == (size if a else 1)
        powers = [1]
        for _ in range(1, length):
            powers.append(field_product(a, powers[-1]))
        for b in range(size):
            words.append(sum(((x & b).bit_count() % 2) << i for i, x in enumerate(powers)))
    for mask in range(1, 1 << length):
        imbalance = sum((-1) ** (word & mask).bit_count() for word in words)
        assert abs(imbalance) <= (length - 1) * size

    tests = values = 0
    counts = Counter(words)
    for r in (1, 2, 3):
        for rows in combinations(range(1, 1 << length), r):
            span = {0}
            for row in rows:
                span |= {u ^ row for u in span}
            if len(span) != 1 << r:
                continue
            tests += 1
            dist = Counter()
            for word, copies in counts.items():
                code = sum(((word & row).bit_count() % 2) << i for i, row in enumerate(rows))
                dist[code] += copies
            # A fixed base word or affine offset just permutes these cells.
            for cell in range(1 << r):
                values += 1
                assert abs(dist[cell] * 2**r - size**2) <= (2**r - 1) * (length - 1) * size
    return tests, values


def check_grouping():
    k, d, m, slots, packets = 2, 10, 2, 12, 13
    owners = [tuple(range(slots)), tuple(range(1, slots + 1))]
    assert len(owners) * slots ** (k + 1) < m**k * d ** (k + 1)
    codes = set()
    bad = 0
    for coloring in product(range(m), repeat=packets):
        failed = []
        for i, pos in enumerate(owners):
            for c in range(m):
                weights = Counter(o for o in pos if coloring[o] == c)
                if sum(sorted(weights.values(), reverse=True)[k:]) >= d:
                    failed.append((i, c))
        if not failed:
            continue
        bad += 1
        i, c = failed[0]
        for choices in product(range(d), repeat=k + 1):
            used, seq = [], []
            for j in choices:
                left = [p for p, o in enumerate(owners[i]) if coloring[o] == c and o not in used]
                assert len(left) >= d
                seq.append(left[j])
                used.append(owners[i][left[j]])
            for new in product(range(m), repeat=k + 1):
                paint = list(coloring)
                for o, a in zip(used, new):
                    paint[o] = a
                record = (i, c, tuple(seq), tuple(paint))
                assert record not in codes
                codes.add(record)
    assert 0 < bad < m**packets
    assert len(codes) == bad * (m * d) ** (k + 1)
    return m**packets, bad, len(codes)


def check_splices():
    # Owner -1 is the pre-cut coordinate. Other owners can recur in any order.
    size, k, d = 6, 1, 2
    positives = (0, 63, 21, 42)
    low = high = nontrivial = 0
    for tail in product(range(3), repeat=size-1):
        owners = (-1,) + tail
        masks = [sum(1 << i for i, u in enumerate(owners) if u == o) for o in range(3)]
        visits = 1 + sum(u != v for u, v in zip(owners, owners[1:]))
        for x in range(1 << size):
            # A hypothetical positive hybrid forces every original fragment
            # to be listed, by preservation of the outside flags.
            extending = [next((y for y in positives if not ((x ^ y) & mask)), None)
                         for mask in masks]
            if None in extending:
                continue
            for paint in range(1, 8):
                changed = [i for i in range(3) if paint >> i & 1]
                changed.sort(key=lambda i: -masks[i].bit_count())
                if sum(masks[i].bit_count() for i in changed[k:]) >= d:
                    continue
                movable = sum(masks[i] for i in changed)
                stored = sum(masks[i] for i in changed if masks[i].bit_count() >= d)
                for y in positives:
                    if (x ^ y) & ~movable:
                        continue
                    # Few visits use k extensions plus the hypothetical positive.
                    low += 1
                    selected = changed[0]
                    indicators = [int(o == selected) for o in owners]
                    runs = 1 + sum(a != b for a, b in zip(indicators, indicators[1:]))
                    assert runs <= visits
                    pattern = (y & ~masks[selected]) | (extending[selected] & masks[selected])
                    assert (pattern ^ x).bit_count() < d
                    if x not in positives:
                        nontrivial += 1
                    # With enough visits the large fragments are fixed instead.
                    if not ((x ^ y) & stored):
                        high += 1
                        assert (x ^ y).bit_count() < 2 * d
    assert nontrivial and high
    return low, high, nontrivial


def check_covers():
    cases = 0
    for pieces, radius in product((1, 2, 3), (0, 1)):
        length = 2 if radius == 0 else 3
        dictionary = tuple(range(4)) if radius == 0 else (0, 7)
        mask = (1 << length) - 1
        for x in range(1 << ((pieces + 1) * length)):
            blocks = [(x >> (i * length)) & mask for i in range(pieces + 1)]
            nearest = [min(dictionary, key=lambda w: (w ^ b).bit_count()) for b in blocks]
            test = x ^ nearest[0]
            # Each piece is zero off its own segment. Two dependent zeros follow.
            pattern = sum(w << (i * length) for i, w in enumerate(nearest[1:], 1))
            assert (test ^ pattern).bit_count() <= radius * (pieces + 1)
            cases += 1
    return cases


def check_tower():
    # Binary basis ordered by the quadratic tower, c_d its last basis vector.
    def multiply(x, y, d):
        if d == 1:
            return x & y
        e = d // 2
        mask = (1 << e) - 1
        x0, x1 = x & mask, x >> e
        y0, y1 = y & mask, y >> e
        a = multiply(x0, y0, e)
        b = multiply(x1, y1, e)
        h = multiply(x0 ^ x1, y0 ^ y1, e)
        return (a ^ constant(b, e)) | ((h ^ a) << e)

    def constant(x, d):
        if d == 1:
            return x
        e = d // 2
        x0, x1 = x & ((1 << e) - 1), x >> e
        return constant(constant(x1, e), e) | (constant(x0 ^ x1, e) << e)

    checked = 0
    for d in (1, 2, 4, 8):
        c = 1 << (d - 1)
        powers = c
        trace = 0
        for _ in range(d):
            trace ^= powers
            powers = multiply(powers, powers, d)
        assert powers == c and trace == 1
        for x in range(1 << d):
            assert multiply(x, c, d) == constant(x, d)
            assert multiply(x, x, d) ^ x != c
            products = {multiply(x, y, d) for y in range(1 << d)}
            assert len(products) == (1 << d if x else 1)
            checked += len(products)
    return checked


def check_constants():
    # r(1-H(a/b)) > u/v via exact integer arithmetic.
    for r, a, b, u, v in [(8, 1, 4, 3, 2), (8, 1, 8, 365, 100),
                          (6, 1, 12, 351, 100), (8, 1, 256, 15, 2)]:
        assert (2**b * a**a * (b-a)**(b-a)) ** (r*v) > b**(r*v*b) * 2**(u*b)
    for j in range(1, 257):
        sigma, nu = Fraction(1, 2*j+2), Fraction(1, j+2)
        mu, alpha = 1 - sigma / 2, (j+2) * sigma
        k = 4*j + 5
        eta = (Fraction(1, k) + sigma/2) / 2
        assert eta*k > 1 and eta + mu < 1
        assert 1 + (k+1) * sigma <= Fraction(7, 2)
        assert 2*sigma < mu and sigma == alpha*nu == nu/(1+j*nu)
        assert 1 + j*nu == 1/alpha and 2*mu == 2-sigma
        assert 1 + (k+1)*2*sigma <= 6 and 2*sigma <= Fraction(1, 2)
        low = mu*sigma/(1-sigma)
        mid = sigma/(1-sigma)
        assert sigma < low < mid < 2*sigma
        assert low*(2*j+1) == mu and mid*(2*j+1) == 2*sigma*(j+1) == 1
    assert 3**4 < 2**7
    return j


if __name__ == "__main__":
    print("independent tests, target values", check_law())
    print("colorings, failing colorings, encodings", check_grouping())
    print("short, charged, changed from negative", check_splices())
    print("cover tests", check_covers())
    print("tower products", check_tower())
    print("degrees", check_constants())
