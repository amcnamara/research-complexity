"""Exact local Walsh prices, obstruction sizes, and XOR pullback checks."""
from fractions import Fraction as F
from itertools import product

FREE = -1


def words(m):
    return list(product((0, 1), repeat=m))


def matches(mask, x):
    return all(b == FREE or b == a for b, a in zip(mask, x, strict=True))


def nearest(domain, legal):
    rows = {}
    for x in domain:
        costs = {y: sum(a != b for a, b in zip(x, y, strict=True)) for y in legal}
        best = min(costs.values())
        rows[x] = [y for y, d in costs.items() if d == best]
    return rows


def weights(domain, rows, mask):
    """Transform by successive exact 2-point Walsh butterflies."""
    values = [F(sum(matches(mask, y) for y in rows[x]), len(rows[x])) for x in domain]
    stride = 1
    while stride < len(values):
        for base in range(0, len(values), 2 * stride):
            for i in range(base, base + stride):
                a, b = values[i], values[i + stride]
                values[i], values[i + stride] = (a + b) / 2, (a - b) / 2
        stride *= 2
    return sum(abs(c) * F(3, 2) ** j.bit_count() for j, c in enumerate(values))


def check_block(name, domain, legal, rows):
    m = len(domain[0])
    assert all(rows[x] and set(rows[x]) <= set(legal) for x in domain)
    assert all(rows[x] == [x] for x in legal)
    maxima = [F(0) for _ in range(m + 1)]
    for mask in product((FREE, 0, 1), repeat=m):
        t = m - mask.count(FREE)
        v = weights(domain, rows, mask)
        maxima[t] = max(maxima[t], v)
        assert v <= F(119, 64) ** t
        if not any(matches(mask, y) for y in legal):
            assert v == 0
            # With at most one pair left free there are at most four old terms.
            assert mask.count(FREE) <= 1
    assert maxima[0] == 1
    print(name, " ".join(map(str, maxima[1:])))
    return maxima[1:]


def switches():
    expected = {
        (4, 2): [F(119, 64), F(191, 96), F(175, 96), F(175, 96)],
        (3, 1): [F(43, 24), F(35, 24), F(35, 24)],
        (3, 2): [F(43, 24), F(35, 24), F(35, 24)],
        (2, 1): [F(5, 4)] * 2,
        (2, 0): [F(1)] * 2,
        (2, 2): [F(1)] * 2,
    }
    for (m, k), target in expected.items():
        domain = words(m)
        legal = [y for y in domain if sum(y) == k]
        got = check_block(f"slice {m},{k}", domain, legal, nearest(domain, legal))
        assert got == target


def comparisons():
    domain = words(3)
    legal = [(0, 0, 0), (1, 1, 1)]
    copy = {x: [(x[0],) * 3] for x in domain}
    got = check_block("copy activity", domain, legal, copy)
    assert got == [F(5, 4)] * 3
    # Majority is a tempting repair. Its one-coordinate weighted norm is too high.
    bad = weights(domain, nearest(domain, legal), (1, FREE, FREE))
    assert bad == F(79, 32) and bad > 2
    print("nearest equality countercheck", bad)
    for b in (0, 1):
        check_block(f"constant {b}", words(1), [(b,)], {x: [(b,)] for x in words(1)})


def check_xor():
    for r in (0, 1):
        preimage = [(0, r), (1, 1 - r)]
        for mask in product((FREE, 0, 1), repeat=2):
            v = F(sum(matches(mask, x) for x in preimage), 2)
            if FREE not in mask:
                assert v == F((mask[0] ^ mask[1]) == r, 2)
            else:
                assert v == (1 if mask == (FREE, FREE) else F(1, 2))
    print("both fibres, all nine partial pair assignments")


if __name__ == "__main__":
    switches()
    comparisons()
    check_xor()
