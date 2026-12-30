"""Exact score and crossed-score tests on the paths and complements."""
from itertools import product


def coordinates(t, p, q):
    assert t == p and p % q == 0
    return list(product(range(t), range(q))), list(product(range(t), range(p), range(q)))


def footprint(s, b, dest, q):
    different = (s[1] - s[0] - dest[1] + dest[0]) % q != 0
    return int(different or (b and s == dest))


def verify(t, p, q, positions, X):
    options, triples = coordinates(t, p, q)
    a = t * p
    # Edge weights are X/16. Multiply all prices by 64.
    assert all(16 < v < 32 for row in X for v in row)
    total = sum(sum(row) for row in X)
    base = total + sum(row[l % q] for l, row in enumerate(X))
    u = lambda i, l: positions[i * p + l]
    bcost = [[sum(X[l][:u(i, l)]) for l in range(p)] for i in range(t)]
    cost = [sum(X[l][j] for l in range(p) if u(i, l) <= j) for i, j in options]
    masks, prices = {}, {}
    bonus = 64 * 256 * a ** 3
    for i, l, j in triples:
        margin = 64 * a * (sum(X[l][:j]) + X[l][j] // 2 - bcost[i][l])
        bit = u(i, l) <= j
        assert (margin > 0) == bit and abs(margin) > 32 * 16 * a
        masks[i, l, j] = bit
        for sign, b, c in product((-1, 1), range(2), range(2)):
            beta = 1 if sign == 1 else 3
            data = margin - sign * beta * (-1) ** (b + c) * (base + c * X[l][j])
            assert (data > 0) == bit
            prices[sign, i, l, j, b, c] = (data, margin)

    def scores(v):
        # Evaluate both options on u's prices with membership at v.
        baseline = sum(sum(pair) for (_, i, l, j, b, c), pair in prices.items()
                       if v[i, l, j])
        result = []
        for r, dest in enumerate(options):
            winners = []
            for sign in (-1, 1):
                beta = 1 if sign == 1 else 3
                value = baseline + bonus - sign * beta * cost[r]
                for (side, i, l, j, b, c), (data, extra) in prices.items():
                    if sign == side and v[i, l, j]:
                        value -= data if footprint((i, j), b, dest, q) else extra
                winners.append(value)
            result.append(winners)
        return result, baseline

    own, lower = scores(masks)
    assert len(set(sum(own, []))) == 1 and own[0][0] > lower
    checks = 0
    for i, l in product(range(t), range(p)):
        for h in range(q + 1):
            v = masks.copy()
            for j in range(q):
                v[i, l, j] = h <= j
            pairs, _ = scores(v)
            for (row, j), (minus, plus) in zip(options, pairs, strict=True):
                need = 4 * X[l][j] * (masks[i, l, j] - v[i, l, j]) if row == i else 0
                assert minus - plus == need
                checks += 1
    return checks


if __name__ == "__main__":
    cases = 0
    comparisons = 0
    for p, q in ((3, 3), (4, 4), (6, 3)):
        # Even numerator so the half-edge margin stays integral.
        X = [[18 + 2 * ((3 * l + 5 * j) % 7) for j in range(q)] for l in range(p)]
        for u in [[0] * (p * p), [q] * (p * p),
                  [(i * i + 5 * i + i // p) % (q + 1) for i in range(p * p)]]:
            cases += 1
            comparisons += verify(p, p, q, u, X)
    print("center tie checks / crossed positions and destinations", cases, comparisons)
