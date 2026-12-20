"""Finite checks for the exchangeable posterior argument."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations


def restrict(weights, m):
    # Uniform on permutations, then restrict to m states and tilt by mass.
    law = defaultdict(F)
    n = len(weights)
    for p in sorted(set(permutations(weights))):
        d = sum(p[:m])
        if d:
            law[tuple(F(x, d) for x in p[:m])] += F(n*d, m)
    normalizer = sum(law.values())
    return {key: x/normalizer for key, x in law.items()}


def check(weights, m):
    law = restrict(weights, m)
    assert sum(law.values()) == 1
    for q in law:
        assert law[q] == law[tuple(sorted(q))]
    # After conditioning on true index 0, group by own weight and peer shape.
    shapes = defaultdict(dict)
    for p, mass in law.items():
        if p[0]:
            shapes[p[0], tuple(sorted(p[1:]))][p] = mass*m*p[0]
    assert sum(sum(rows.values()) for rows in shapes.values()) == 1
    tests = 0
    for (own, peers), rows in shapes.items():
        assert len(set(rows.values())) == 1
        for k in range(m):
            vals = [sum(p[1:k+1]) for p in rows]
            mean = sum(vals)/len(vals)
            assert mean == (1-own)*k/(m-1)
            var = sum((v-mean)**2 for v in vals)/len(vals)
            assert var <= sum(x*x for x in peers) <= max(peers)
            tests += 1
    return tests


def main():
    tests = 0
    for w in [(0, 0, 1, 1, 3), (0, 1, 1, 2, 3, 4), (1, 1, 1, 1, 1), (0, 0, 0, 1)]:
        for m in range(2, len(w)+1):
            tests += check(w, m)
    print(tests, "posterior shape and variance tests")
    count = 0
    for n in range(1, 11):
        for lam in [F(1, 256), F(1, 3), F(1, 2)]:
            k = int(n*lam)
            mix = n*lam-k
            incl = [F(0)]*n
            for length, weight in [(k, 1-mix), (k+1, mix)]:
                parts = list(combinations(range(n), length))
                for part in parts:
                    for i in part:
                        incl[i] += weight/len(parts)
            assert incl == [lam]*n
            count += 1
    print(count, "rounded subset laws")


if __name__ == "__main__":
    main()
