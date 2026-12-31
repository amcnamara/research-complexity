"""Exact coordinate and interval checks for the physical switch stress test."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def add(*pairs):
    result = {}
    for scale, vector in pairs:
        for key, value in vector.items():
            result[key] = result.get(key, 0) + scale * value
    return {key: x for key, x in result.items() if x}


def unit(*x):
    return {tuple(sorted(x)): 1}


def word(*indices):
    return {k: 1 for r in (1, 2) for k in combinations(sorted(indices), r)}


def toggle(i, r):
    return add((1, unit(r)), (1, unit(i, r)))


def difference(v, w):
    return add((1, v), (-1, w))


def test_atom_identities():
    # Four labels, two controls and three payloads. Include every choice of
    # auxiliary labels. The large-n sparse triple selection is a hand argument.
    labels = set(range(4))
    x, x2 = 4, 5
    payload = [6, 7, 8]
    eps = F(1, 128 * 100)
    ntests = nswaps = 0
    for signs in combinations(sorted(labels), 2):
        for j, a, b in product(sorted(labels.difference(signs)), sorted(labels.difference(signs)), signs):
            for k, y in enumerate(payload):
                def score(v, l):
                    return v.get((x, l), 0) + sum(v.get((i,), 0) - v.get((i, x), 0)
                                                   - v.get((i, l), 0) for i in signs)

                def root(v):
                    # One-selector square with its constant removed.
                    return -sum(v.get((i,), 0) for i in labels) + 2*sum(
                        v.get(key, 0) for key in combinations(sorted(labels), 2))

                other = [x2] + payload[k+1:]
                for flag in product((0, 1), repeat=len(other)):
                    tail = [r for r, take in zip(other, flag) if take]
                    center = add((F(3, 4), word(a, x, y)), (F(1, 4), word(b, x, y)))
                    c = word(j, x, y, *tail)
                    d = difference(c, center)
                    assert score(c, y) == 1 and score(center, y) == F(3, 4)
                    assert all(score(c, l) == score(center, l) == 0 for l in payload[:k])
                    A = toggle(b, y)
                    lo = add((1, word(b, x)), (eps, A))
                    hi = add((1, word(b, x)), (-eps, A))
                    terms = [(1, toggle(j, y)), (F(3, 4), add((-1, toggle(a, y))))]
                    terms += [(1, toggle(j, r)) for r in tail]
                    terms += [(1, unit(r, s)) for r, s in combinations([x, y] + tail, 2)
                              if r in tail or s in tail]
                    weight = sum(t for t, _ in terms)
                    swaps = [(1, word(j, x), lo), (F(3, 4), hi, word(a, x)),
                             (F(1, 4), hi, word(b, x))]
                    swaps += [(t, atom, add((eps, A))) for t, atom in terms]
                    swaps += [(F(1, 4) - (2 + weight)*eps, {}, A)]
                    for t, pos, neg in swaps:
                        assert t > 0 and root(pos) == root(neg)
                        assert all(score(pos, l) == score(neg, l) for l in payload[:k])
                        assert score(pos, y) > score(neg, y)
                    assert 4*sum(t for t, _, _ in swaps) <= 1600
                    assert d == add(*[(t, difference(u, v)) for t, u, v in swaps])
                    assert c == add((F(3, 4), center), (F(1, 4), add((1, center), (4, d))))
                    ntests += 1
                    nswaps += len(swaps)
    return ntests, nswaps


def test_orders():
    masks = list(map(frozenset, combinations(range(4), 2)))
    count = 0
    for order in permutations(masks):
        for bitmap in range(1 << len(order)):
            positions = [i for i in range(len(order)) if (bitmap >> i) & 1]
            heights = [F(1 + sum(x), 8) for x in order]
            paid = sum((heights[i] for i in positions), F(0))
            total = F(0)
            for start, end in zip(positions, positions[1:]):
                assert order[start] - order[end]
                total += heights[end]
            assert total >= paid-1
            count += 1
    return count


if __name__ == "__main__":
    print("columns, uphill swaps", test_atom_identities())
    print("ordered sublists", test_orders())
