"""Check exact marginal trades and the embedding of all four modes."""
from collections import Counter
from itertools import combinations, product

from replay import g


def check(r, m, small):
    # Omit the common original pin throughout.
    width = r - 1
    fillers = 3 * r - 6 * m - 1
    k = 3 * small
    d = k + 2
    pin = 2 * d
    padding = list(range(pin + 1, fillers))
    assert len(padding) >= width + 2
    slots = [(2 * i, 2 * j) for i in range(k // 2) for j in range(k // 2, k)]
    p, q = padding[:2]
    core = set(padding[2:width - 1])
    assert len(core) == width - 3

    def inv(moves):
        return ([sum(c for a, c in moves.items() if i in a) for i in range(fillers)],
                [sum(c for a, c in moves.items() if i in a and j in a) for i, j in slots])

    def join(left, right):
        return frozenset(core | set(left) | {right})

    trades = []
    for h, (i, j) in enumerate(slots):
        a, b = (i, i + 1), (pin, p)
        change = Counter({join(a, j): 1, join(a, q): -1,
                          join(b, j): -1, join(b, q): 1})
        marginal, pairs = inv(change)
        assert not any(marginal)
        assert pairs == [int(ind == h) for ind in range(len(slots))]
        trades.append(change)

    # A fixed common base containing every tight mask used in a correction.
    def pad(labels, skip=()):
        rest = [z for z in padding if z not in skip and z not in labels]
        return frozenset(list(labels) + rest[:width - len(labels)])

    base = pad([pin])
    z = padding[-1]
    moves = []
    for i in range(fillers - 1):
        stable = [0, 1] if i == pin else [pin]
        old = pad([*stable, z], [i])
        new = old - {z} | {i}
        moves.append((old, new))
    corrections = []
    for a in combinations(range(k), small):
        mask = pad([*(2 * i for i in a), 2 * k, 2 * k + 2])
        change = Counter({mask: 1, base: -1})
        for i, (old, new) in enumerate(moves):
            diff = int(i in mask) - int(i in base)
            change[old] += diff
            change[new] -= diff
        assert change.total() == 0 and not any(inv(change)[0])
        corrections.append((a, mask, change))

    # Take the union of all four masks of each trade and every correction
    # mask. Each monitored pair occurs in exactly one member of this union.
    family = set().union(*[set(t) for t in trades], {base},
                         *[set(t) for t in moves])
    assert all(len(a) == width for a in family)
    assert len(set(inv(Counter(family))[1])) == 1
    for bits in product((0, 1), repeat=d):
        word = {pin} | {2 * i + 1 - v for i, v in enumerate(bits)}
        assert all(g(len(word & a)) == 0 for a in family)
        for a, mask, change in corrections:
            assert len(mask) == width and set(change) - {mask} <= family
            direct = g(bits[k] + bits[k+1] + sum(bits[i] for i in a))
            assert sum(c * g(len(word & y)) for y, c in change.items()) == direct

    # All numerators use a common denominator. Perturbing by one correction
    # preserves the ordering. Convex combinations preserve strict inequalities.
    amount = 10 * (fillers + len(slots))**2
    initial = Counter({a: amount for a in family})
    marginals = inv(initial)[0]
    n = len(slots)
    for i in range(n):
        anchor = initial.copy()
        relative = [(h - i) % n for h in range(n)]
        for j, trade in enumerate(trades):
            anchor.update({a: 4 * fillers * relative[j] * c for a, c in trade.items()})
        for _, mask, change in corrections:
            row = anchor.copy()
            row.update(change)
            marg, vals = inv(row)
            assert row.total() == initial.total() and min(row.values()) >= 0
            assert marg == marginals
            assert sorted(range(n), key=vals.__getitem__) == sorted(range(n), key=relative.__getitem__)
            assert len(set(vals)) == n
    print("sizes", r, m, small, "slots", n, "tests", n * len(corrections),
          "mode entries", len(corrections) * 2**d)


if __name__ == "__main__":
    check(16, 2, 1)
    check(32, 4, 2)
