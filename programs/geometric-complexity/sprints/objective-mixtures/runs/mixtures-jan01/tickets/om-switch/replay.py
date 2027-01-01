"""Finite exact checks for the two displays in orders.md. Standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def g(hits):
    return (hits - 1) * (hits - 2) // 2


def subsets(labels):
    for size in range(len(labels) + 1):
        yield from map(frozenset, combinations(labels, size))


def balanced_orders(r, m):
    p = r - 2
    assert 2 * (m + p) <= 3 * r
    choices = list(permutations(range(m)))
    sets = list(subsets(range(m)))
    signatures = set()
    checks = 0
    for orders in product(choices, repeat=p):
        # Each order lists the payload positions from first to last.
        masks = []
        for i, j in combinations(range(m), 2):
            mask = {2 * i, 2 * j + 1}
            for u, pi in enumerate(orders):
                mask.add(2 * (m + u) + int(pi.index(i) < pi.index(j)))
            assert len(mask) == r
            masks += [mask, {a ^ 1 for a in mask}]
        counts = Counter(a for mask in masks for a in mask)
        assert [counts[i] for i in range(3 * r)] == (
            [m - 1] * (2 * m) + [comb(m, 2)] * (2 * p) + [0] * (3 * r - 2 * m - 2 * p)
        )
        zeros = []
        for u, pi in enumerate(orders):
            for s in sets:
                word = {2 * i + int(i not in s) for i in range(m)} | {2 * (m + u)}
                loss = sum(g(len(word & mask)) for mask in masks)
                defects = sum(
                    i not in s and j in s
                    for pos, i in enumerate(pi)
                    for j in pi[pos + 1:]
                )
                assert loss == 2 * defects
                if not loss:
                    zeros.append((u, s))
                checks += 1
        signatures.add(tuple(zeros))
    assert len(signatures) == factorial(m) ** p
    print("orders", r, m, "profiles", len(signatures), "entries", checks)


def anchor(r):
    d = r - 1
    k = 3 * r
    pin = 2 * d
    last = k - 1
    pairs = list(combinations(range(k), 2))
    words = [(s, {pin} | {2 * i + int(i not in s) for i in range(d)})
             for s in subsets(range(d))]
    tight = [
        a for a in map(frozenset, combinations(range(k), r))
        if all(g(len(a & word)) == 0 for _, word in words)
    ]
    start = frozenset(range(pin, pin + r))
    assert start in tight
    tight.remove(start)
    tight.append(start)
    weights = {a: 1 << i for i, a in enumerate(tight)}
    # Exact integer numerators. The same denominator is used for every test.
    unit = 4 * k
    base = Counter({a: unit * w for a, w in weights.items()})
    moves = []
    for i in range(last):
        keep = next(a for a in tight if last in a and i not in a and
                    (a - {last}) | {i} in weights)
        moves.append((keep, (keep - {last}) | {i}))

    def singles(w):
        return [sum(z for a, z in w.items() if i in a) for i in range(k)]

    def joint(w):
        return [sum(z for a, z in w.items() if i in a and j in a) for i, j in pairs]

    marginal = singles(base)
    joint0 = joint(base)
    assert len(set(joint0)) == len(pairs)
    order = sorted(range(len(pairs)), key=joint0.__getitem__)
    for b in subsets(range(d)):
        test = frozenset({2 * i for i in b} | set(range(pin + 1, pin + 1 + r - len(b))))
        assert len(test) == r
        change = Counter({test: 1, start: -1})
        for i, (keep, put) in enumerate(moves):
            coeff = int(i in test) - int(i in start)
            change[keep] += coeff
            change[put] -= coeff
        assert change.total() == 0 and min(base[a] + w for a, w in change.items()) >= 0
        assert not any(singles(change))
        joint1 = [x + y for x, y in zip(joint0, joint(change))]
        assert all(joint1[i] < joint1[j] for i, j in zip(order, order[1:]))
        for s, word in words:
            assert sum(z * g(len(word & a)) for a, z in change.items()) == g(len(s & b))
    print("anchor", r, "tight", len(tight), "pairs", len(pairs), "entries", len(words) ** 2)


if __name__ == "__main__":
    for values in [(4, 4), (5, 3), (6, 3)]:
        balanced_orders(*values)
    for size in [4, 5, 6]:
        anchor(size)
