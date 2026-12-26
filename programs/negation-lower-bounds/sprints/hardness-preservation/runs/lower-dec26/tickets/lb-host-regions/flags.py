"""Finite controls for the field choice and the degree lower bound."""
from itertools import combinations, permutations, product
from math import prod


def elim(rows, prime):
    # Row keys are coordinate names. Pivots are computed on feature rows.
    basis, chosen = {}, set()
    for name, x in rows:
        y = list(x)
        for j in range(len(x)):
            if not y[j]:
                continue
            if j not in basis:
                scale = pow(y[j], -1, prime)
                basis[j] = [z * scale % prime for z in y]
                chosen.add(name)
                break
            y = [(z - y[j] * b) % prime for z, b in zip(y, basis[j])]
    return chosen


def det(rows):
    if not rows:
        return 1
    return sum((-1) ** j * a * det([r[:j] + r[j+1:] for r in rows[1:]])
               for j, a in enumerate(rows[0]))


def pivot_test():
    # 101 exceeds the absolute value of every minor of these matrices.
    inputs = list(product(range(2), repeat=3))
    tests = changes = 0
    for order in permutations(inputs, 5):
        rows = list(enumerate(order))
        piv = elim(rows, 101)
        keep = [rows[i][1] for i in sorted(piv)]
        delta = next(abs(v) for cols in combinations(range(3), len(keep))
                     if (v := det([[r[j] for j in cols] for r in keep])))
        for prime in (2, 3, 5):
            trial = elim(rows, prime)
            if piv != trial:
                changes += 1
                assert delta % prime == 0
            tests += 1
    return tests, changes


def earliest_test():
    rows = [(1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 0, 0), (0, 1, 0)]
    counts = [0] * len(rows)
    for order in permutations(list(enumerate(rows))):
        selected = set.union(*(elim(order, p) for p in (2, 3, 5)))
        for i in selected:
            counts[i] += 1
    for prime in (2, 3, 5):
        for coeff in product(range(prime), repeat=3):
            support = [i for i, r in enumerate(rows)
                       if sum(a*b for a, b in zip(coeff, r)) % prime]
            for i in support:
                assert counts[i] * len(support) >= 120
    return counts


def equality():
    # The clause indexed by (block,left,right) fails just at that pair.
    words = list(product(range(4), repeat=3))
    tests = 0
    for a in words:
        for b in words:
            failures = sum(a[i] == x and b[i] == y
                           for x, y in permutations(range(4), 2) for i in range(3))
            assert failures == sum(x != y for x, y in zip(a, b))
            assert prod(j - failures for j in range(1, 4)) == (6 if a == b else 0)
            tests += 1
    return tests


if __name__ == "__main__":
    print("pivot orders and fields, changes:", *pivot_test())
    print("orders with a pivot in some field:", *earliest_test())
    print("word pairs:", equality())
