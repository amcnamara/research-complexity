"""Exact checks of (3)-(6) on an actual register-controlled relay subgraph."""

from fractions import Fraction
from itertools import product


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def route(a):
    # Each pair gives constant and slope in z_j. Use z_j = 1/8 for
    # each of three copies. Every tested nonzero sign persists nearby.
    # Raw x_i U_0 / 2 = a_i, U_0 / (2u-1) = 1 and -U_0 y_j = z_j.
    one, z, zero = (1, 0), (0, 1), (0, 0)
    log = []

    def hinge(p):
        value = 8*p[0]+p[1]
        assert value or p == zero
        s = (value > 0) - (value < 0)
        log.append((s, p[1]))
        return p if s > 0 else zero

    def visit(k, prefix, v):
        if k == len(a):
            return [hinge(v)]
        leaves = []
        for bit in (-1, 1):
            t = hinge(add(prefix, add((bit*a[k], 0), neg(one))))
            # t is 1 for the matching prefix and 0 elsewhere.
            child = add(add(hinge(add(v, t)), neg(hinge(add(v, neg(t))))), neg(t))
            leaves.extend(visit(k+1, t, child))
        return leaves

    leaves = visit(0, one, z)
    assert leaves == [z if b == a else zero for b in product((-1, 1), repeat=len(a))]
    # Include all mixed raw readings at the end, giving initial rank
    # at most 4 per channel independently of the routing tree.
    for bit in a:
        hinge((0, bit))
    return log


def extend(basis, row):
    row = [Fraction(x) for x in row]
    for i in range(len(row)):
        if not row[i]:
            continue
        if i not in basis:
            basis[i] = [x / row[i] for x in row]
            return True
        row = [x - row[i]*y for x, y in zip(row, basis[i])]
    return False


def potential(basis, n):
    private = 0
    for i in range(n):
        private += int(not extend(basis.copy(), [int(j == i) for j in range(n)]))
    return 2*len(basis) - private


def check():
    signs = list(product((-1, 1), repeat=3))
    labels = list(zip(*(route(a) for a in signs)))
    active = [sum(bool(f) for _, f in gate) for gate in labels]
    assert sum(t == 1 for t in active) >= 8
    gains = splits = 0
    for mask in range(1, 1 << len(signs)):
        sample = [i for i in range(len(signs)) if (mask >> i) & 1]
        n = len(sample)
        basis = {}
        for row in zip(*[(1, *signs[i]) for i in sample]):
            extend(basis, row)
        phi = potential(basis, n)
        initial = len(basis)
        eligible = 0
        for gate in labels:
            row = [gate[i][1] for i in sample]
            assert not extend(basis.copy(), row)
            used = [gate[i][0] for i in sample if gate[i][1]]
            mixed = 1 in used and -1 in used
            eligible += int(mixed and sum(bool(f) for _, f in gate) >= 3)
            if extend(basis, [gate[i][1] if gate[i][0] > 0 else 0 for i in sample]):
                assert mixed
                after = potential(basis, n)
                if len(used) <= 2:
                    assert after <= phi
                    splits += 1
                assert after <= phi + 2
                gains += int(after > phi)
                phi = after
        assert n == len(basis) == phi
        assert n <= 2*initial + 2*eligible
    print("samples", 255, "gates per channel", len(labels),
          "two-query rank increases", splits, "potential increases", gains)
    assert splits and gains


if __name__ == "__main__":
    check()
