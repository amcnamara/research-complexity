"""Finite controls for Split.lean, cost bounds and scope conditions. No MCSP oracle."""
from functools import cache
from itertools import product
from math import comb


def norm(v):
    return v.bit_count()


def dot(u, v):
    return norm(u & v) % 2


def truth(n, pred):
    return sum(int(pred(x)) << x for x in range(1 << n))


@cache
def linear_forms(n):
    return {truth(n, lambda x: dot(a, x) ^ c): a
            for a in range(1, 1 << n) for c in range(2)}


def delta(n, table, v):
    return table ^ truth(n, lambda x: (table >> (x ^ v)) & 1)


def directions(n, table, width, exact=None):
    # All nonconstant affine differences reachable at the allowed weight.
    # Every nonzero difference drops degree. Ignore constant zero.
    forms = linear_forms(n)
    layer, seen = {table}, set()
    steps = [v for v in range(1, 1 << n) if norm(v) <= width]
    for j in range(n):
        if exact is None or j == exact:
            seen |= layer
        layer = {delta(n, t, v) for t in layer for v in steps} - {0}
    return {forms[t] for t in seen if t in forms}


def degree(bits):
    coeff = list(bits)
    for j in range(len(bits).bit_length() - 1):
        for mask in range(len(coeff)):
            if mask & (1 << j):
                coeff[mask] ^= coeff[mask ^ (1 << j)]
    return max((norm(x) for x, bit in enumerate(coeff) if bit), default=0)


def coset_degrees(table, space, n):
    # Parameterize the subspace via any basis, then enumerate translates.
    pts = [0]
    for x in sorted(space):
        if x not in pts:
            pts += [y ^ x for y in pts]
    assert set(pts) == space
    return {degree([(table >> (v ^ z)) & 1 for v in pts]) for z in range(1 << n)}


def check_flat():
    n = 3
    pts = range(1 << n)
    spaces = set()
    for mask in range(1 << len(pts)):
        s = frozenset(x for x in pts if mask >> x & 1)
        if 0 in s and all(x ^ y in s for x in s for y in s):
            spaces.add(s)
    assert len(spaces) == 16
    pairs = drops = 0
    for table in range(1, (1 << len(pts)) - 1):
        choices = {r: directions(n, table, r + 1) for r in range(1, n + 1)}
        q = degree([(table >> v) & 1 for v in pts])
        top = {r: directions(n, table, r + 1, exact=q-1) for r in range(1, n+1)}
        for s in spaces:
            rank = n - (len(s).bit_length() - 1)
            degrees = coset_degrees(table, s, n)
            if min(degrees) < q:
                assert max(degrees) < q
                assert any(all(not dot(a, x) for x in s) for a in top[rank])
                drops += 1
            if any(len({(table >> (x ^ z)) & 1 for x in s}) == 1 for z in pts):
                assert any(all(not dot(a, x) for x in s) for a in choices[rank])
                pairs += 1
    print("pairs with a degree drop", drops)
    print("nonconstant table / direction-space pairs with a flat coset", pairs)

    # x1 x2 x3 = (1 + x1 + x2) x1 x3. Need a direction of weight two.
    cubic = truth(3, lambda x: x == 7)
    assert 3 not in directions(3, cubic, 1)
    assert 3 in directions(3, cubic, 2)

    # Without a constant coset: two nonconstant leaves, split on x5.
    quartic = truth(5, lambda x: (x & 15 == 15) ^ (x & 19 == 19))
    assert 16 not in directions(5, quartic, 5)
    assert all(len({(quartic >> x) & 1 for x in range(32) if x >> 4 == b}) == 2
               for b in (0, 1))
    print("unit-only and two-nonconstant-leaf failures reproduced")


def check_pins():
    # Two overlapping masks with incompatible requests at row 0.
    # Free rows are the complement of their union.
    masks = ({0: 0, 1: 1}, {0: 1, 2: 1})
    n = 5
    free = [j for j in range(n) if all(j not in m for m in masks)]
    tests = 0
    for order in (masks, masks[::-1]):
        for center in product(range(2), repeat=n):
            parent = list(center)
            for mask in reversed(order):
                for j, bit in mask.items():
                    parent[j] = bit
            assert parent[0] == order[0][0]
            for z in product(range(2), repeat=len(free)):
                lift = parent.copy()
                for j, bit in zip(free, z):
                    lift[j] = bit
                assert sum(a != b for a, b in zip(lift, parent)) == sum(
                    bit != center[j] for bit, j in zip(z, free))
                tests += 1
    print("ordered mask lifts", tests)


def check_costs():
    @cache
    def cost(n, d):
        if not d or not n:
            return 0
        return cost(n - 1, d) + cost(n - 1, d - 1) + 4 * 2 ** (n - 1)

    for n in range(1, 36):
        for d in range(n + 1):
            assert cost(n, d) <= 4 * d * 2 ** n
        full_adders = sum(j * 2 ** (n - j) for j in range(1, n + 1))
        assert full_adders == 2 ** (n + 1) - n - 2

    # An address example where 2p+1 disjoint radius-D blocks fit by volume.
    n, d, p = 32, 2, 80
    assert 2 * p * sum(comb(n, j) for j in range(2*d + 1)) < 2 ** n
    print("expansion and count cost checks passed")


if __name__ == "__main__":
    check_flat()
    check_pins()
    check_costs()
