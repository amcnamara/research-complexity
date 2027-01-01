"""Exact loss and correction identities for the fixed-winner segment only."""

from itertools import combinations, product
from math import comb


def verify(r):
    k = 3 * r
    masks = tuple(sum(1 << i for i in a) for a in combinations(range(k), r))
    plus = [a for a in masks if a & 3 == 1]
    minus = [a for a in masks if a & 3 == 2]
    pairs = tuple(product(plus, minus))
    assert len(pairs) == comb(k - 2, r - 1) ** 2
    # The pure or midpoint feature vector is twice its singleton and pair moments.
    probes = tuple(1 << i for i in range(k)) + tuple(
        (1 << i) + (1 << j) for i, j in combinations(range(k), 2)
    )

    def features(a, b):
        return tuple(int(a & p == p) + int(b & p == p) for p in probes)

    pure = {a: features(a, a) for a in masks}
    mid = {(a, b): features(a, b) for a, b in pairs}
    assert len(set(pure.values()) | set(mid.values())) == len(masks) + len(pairs)
    for (a, b), vector in mid.items():
        assert vector[0] == vector[1] == 1
        for i in range(2, k):
            assert vector[probes.index(1 + (1 << i))] == (a >> i) & 1
            assert vector[probes.index(2 + (1 << i))] == (b >> i) & 1

    # Pure coordinates are forced by singleton readings. Each midpoint has
    # its own private negative coordinate in the normalized correction.
    price = {a: (a & 1) - ((a >> 1) & 1) for a in masks}
    weights = [
        {a: 1 for a in masks},
        {a: 2 + price[a] for a in masks},
        {a: 2 - price[a] for a in masks},
        {a: int(price[a] == 1) for a in masks},
        {a: int(price[a] == 0) for a in masks},
    ]
    # For each mixture record integer numerators, cancelling opposite masses
    # proportionally. Denominator L clears the products.
    data = []
    for weight in weights:
        p = sum(weight[a] for a in plus)
        m = sum(weight[b] for b in minus)
        loss = min(p, m)
        scale = max(p, m, 1)
        transfer = {(a, b): weight[a] * weight[b] for a, b in pairs}
        assert sum(transfer.values()) == loss * scale
        rem = {a: weight[a] * scale for a in masks}
        for (a, b), amount in transfer.items():
            rem[a] -= amount
            rem[b] -= amount
        assert min(rem.values()) >= 0
        data.append((weight, p, m, loss, scale, transfer, rem))

    checks = 0
    for s, t, v in product((0, 1), (0, 1), range(1 << k)):
        g = {}
        for a in masks:
            j = (a & v).bit_count()
            h = s + 1 - t + j
            g[a] = t - s * t + (s - t) * j + comb(j, 2)
            assert g[a] == (h - 1) * (h - 2) // 2 >= 0
        for q in (0, 1):
            row = {a: g[a] + max(price[a], 0) - q * price[a] for a in masks}
            twice = {(a, b): g[a] + g[b] for a, b in pairs}
            for (a, b), value in twice.items():
                assert row[a] + row[b] - value == 1
            for w, p, m, loss, scale, transfer, rem in data:
                target = sum(w[a] * g[a] for a in masks)
                exact = target + max(p - m, 0) - q * (p - m)
                assert sum(w[a] * row[a] for a in masks) - loss == exact
                assert target + (p - loss) * (1 - q) + (m - loss) * q == exact
                corrected = sum(rem[a] * row[a] for a in masks)
                corrected += sum(transfer[ab] * twice[ab] for ab in pairs)
                assert corrected == scale * exact
            checks += 1
    print(f"r={r}, masks={len(masks)}, opposite pairs={len(pairs)}, "
          f"columns={checks}, pair identities={len(pairs)*checks}, "
          f"mixture checks={len(data)*checks}")


if __name__ == "__main__":
    for size in (1, 2, 3):
        verify(size)
