"""Exact finite checks for records.md. Only the displayed tests are evaluated."""
from itertools import combinations, permutations, product
from math import factorial


def prefix_test(t, m):
    """Expand the historical score coordinate by coordinate, with no constants."""
    P = m * m + 1
    words = list(product((0, 1), repeat=t + m))
    pairs = list(combinations(range(t + m), 2))
    points = {w: w + tuple(w[i] * w[j] for i, j in pairs) for w in words}
    faces = set()
    for orders in product(permutations(range(m)), repeat=t):
        coeff = (P,) * t + (1,) * m + tuple(
            -2 * P if j < t else 2 if i >= t else -1 - 2 * orders[i].index(j - t)
            for i, j in pairs
        )
        winners = set()
        for w, point in points.items():
            value = sum(a * b for a, b in zip(coeff, point, strict=True))
            assert value <= (P if sum(w[:t]) == 1 else P - 1)
            if value == P:
                winners.add(w)
        assert len(winners) == t * (m + 1)
        for i, order in enumerate(orders):
            chain = sorted((w[t:] for w in winners if w[i]), key=sum)
            assert [sum(v) for v in chain] == list(range(m + 1))
            increments = [tuple(j for j in range(m) if u[j] != v[j])
                          for u, v in zip(chain, chain[1:])]
            assert increments == [(j,) for j in order]
        faces.add(frozenset(winners))
    assert len(faces) == factorial(m) ** t
    return len(faces), len(words) * len(faces)


def sign(x):
    return (x > 0) - (x < 0)


def network(x, y, bias=0):
    a = max(x + bias, 0)
    b = max(-x, 0)
    c = max(2 * a, 2 * a)
    d = max(y + c, 2 * a)
    return d - a + (x + b - a), tuple(map(sign, (x + bias, -x, 0, y + c - 2 * a)))


def degeneracy_test():
    targets = {}
    weak = {}
    for x, y in product(range(-2, 3), repeat=2):
        value, record = network(x, y)
        assert value == max(x, 0) + max(y, 0)
        assert network(x, y, 3)[0] == value
        face = frozenset((i, j) for i, j in product(range(2), repeat=2)
                         if i * x + j * y == value)
        assert targets.setdefault(record, face) == face
        for bits in product(*[(s,) if s else (-1, 1) for s in record]):
            weak.setdefault(bits, set()).add(record)
    assert len(targets) == len(set(targets.values())) == 9
    assert len(weak) == 16
    assert len(weak[1, 1, 1, 1]) == 2  # x=0 and y>=0
    assert len(weak[1, -1, 1, 1]) == 4
    assert sum(map(len, weak.values())) == sum(2**s.count(0) for s in targets)
    return len(targets), sum(map(len, weak.values()))


if __name__ == "__main__":
    for t, m in [(1, 1), (2, 2), (3, 3), (2, 4)]:
        print("selectors, payload, faces, tests", t, m, *prefix_test(t, m))
    print("records, incidences", *degeneracy_test())
