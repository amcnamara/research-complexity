"""Finite comparison for arbitrary products on different partitions."""
from fractions import Fraction as F
from math import prod
from random import Random


def normalize(weights):
    total = sum(weights)
    return [F(w, total) for w in weights]


def sample_checks():
    rng = Random(6703)
    pts = range(64)
    parts = ((3, 12, 48), (9, 18, 36), (21, 42))
    checks = missed = zeros = 0
    for _ in range(45):
        limit = rng.choice([24, 48, 64])
        true = normalize([rng.randrange(3) if x < limit else 0 for x in pts])
        event = {x for x in pts if rng.randrange(3) == 1}
        laws = []
        for masks in parts:
            assert sum(masks) == 63 and sum(m.bit_count() for m in masks) == 6
            component = []
            for mask in masks:
                values = sorted({x & mask for x in pts})
                actual = {u: sum(true[x] for x in pts if x & mask == u)
                          for u in values}
                weights = [rng.randrange(4) for u in values]
                if not any(weights):
                    weights[0] = 1
                target = dict(zip(values, normalize(weights)))
                zeros += sum(not a for a in actual.values())
                component.append((mask, actual, target))
            laws.append(component)
        mix = normalize([1, 2, 5])
        for factor in (1, 3, 8, 32):
            good = set(pts)
            for law in laws:
                for mask, a, q in law:
                    bad = {x for x in pts if q[x & mask] > factor * a[x & mask]}
                    assert factor * sum(true[x] for x in bad) <= 1
                    good -= bad
            assert factor * sum(true[x] for x in pts if x not in good) <= sum(map(len, parts))
            missed += len(set(pts) - good)
            lhs = rhs = 0
            for law, weight in zip(laws, mix):
                lhs += weight * sum(prod(q[x & m] for m, _, q in law)
                                    for x in event & good)
                rhs += weight * factor**len(law) * sum(prod(a[x & m] for m, a, _ in law)
                                                      for x in event)
            assert lhs <= rhs
            checks += 1
    assert zeros and missed
    return checks, missed, zeros


if __name__ == "__main__":
    assert F(1, 2) - 3*F(1, 2) + 4*(F(1, 5) + F(1, 32)) == -F(3, 40)
    assert 4*F(1, 5) - F(1, 2) == F(3, 10) > F(1, 4)
    print("mixture checks, discarded words, zero marginals", sample_checks())
