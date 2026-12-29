"""Small exact controls for layer truncation and parity weighting."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def layer_tests():
    count = 0
    for q in range(2, 37):
        for m in range(1, q):
            for t in range(q+1):
                for j in range(m+1):
                    assert comb(j, t)*q**t <= m**t*comb(q, t)
                    count += 1
    return count


def averages():
    count = 0
    for q in range(2, 9):
        members = [tuple(i for i in range(q) if x >> i & 1)
                   for x in range(2**q)]
        table = [[y for y in range(2**q) if len(members[y]) == j]
                 for j in range(q+1)]
        for x in range(2**q):
            t = len(members[x])
            for j, layer in enumerate(table):
                hit = sum(y & x == x for y in layer)
                assert Q(hit, len(layer)) == Q(comb(j, t), comb(q, t))
                count += 1
    return count


def sign_edges():
    count = 0
    for m in range(1, 19):
        for parity in (0, 1):
            positions = list(range(parity, m+1, 2))
            for mask in range(1 << len(positions)):
                successes = {j for i, j in enumerate(positions) if mask >> i & 1}
                changes = {i for i in range(m) if
                           (i in successes) != (i+1 in successes)}
                assert len(changes) >= len(successes)
                if len(successes) == len(positions):
                    assert len(changes) == m
                count += 1
    return count


def weighted_test():
    count = 0
    for d in range(1, 6):
        bits = list(product((0, 1), repeat=d))
        for biases in product((Q(1, 4), Q(3, 4)), repeat=d):
            law = {x: prod(p if bit else 1-p for bit, p in zip(x, biases))
                   for x in bits}
            for v in (Q(1), Q(2, 3), Q(1, 9)):
                weight = {x: law[x]*(-v)**sum(x) for x in bits}
                for mask in bits:
                    direct = sum(weight[x] for x in bits if
                                 all(a <= b for a, b in zip(mask, x)))
                    formula = prod(-p*v if keep else 1-p-p*v
                                   for keep, p in zip(mask, biases))
                    assert direct == formula
                    assert abs(direct) <= Q(3, 4)**d
                    count += 1
    return count


def remainder():
    # Membership in an initial base and its extensions. The same tag
    # that survives on the base always keeps its old sign.
    count = 0
    for q in range(2, 8):
        domain = set(range(q))
        tags = [set(c) for j in range(4) for c in combinations(domain, j)]
        for row in product((0, 1, 2), repeat=q):
            x = {a for a in domain if row[a] == 1}
            y = {a for a in domain if row[a] == 2}
            if not y:
                continue
            original = {i for i, tag in enumerate(tags) if tag <= x}
            combined = {i for i, tag in enumerate(tags) if tag <= x | y}
            added = combined - original
            assert added and original <= combined
            # Unnormalized equality underlying the square-root split.
            for block in range(3):
                def value(indices):
                    return sum(1-2*((i >> block) & 1) for i in indices)

                assert value(combined) == value(original)+value(added)
                count += 1
    return count


if __name__ == "__main__":
    print("degree bounds", layer_tests())
    print("slice averages", averages())
    print("edge counts", sign_edges())
    print("weighted parity", weighted_test())
    print("sign increments", remainder())
