"""Exact controls for the transfer of full slack matrices in flags.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def words(n):
    return list(product(range(2), repeat=n))


def states():
    count = 0
    for z0, z1, w, a0, a1, u, y in words(7):
        # Displayed restrictions used in this order.
        if a0 != z0 or a1 != z1 or a0*z1:
            continue
        s = a0+a1
        if w*(1-s):
            continue
        loss = u*(z0+z1)+w-2*u*w
        assert loss >= 0
        if loss or a0*y+a1*(1-y):
            continue
        assert (s == 0 and w == 0) or (s == 1 and u == w and y == z1)
        count += 1
    return count


def special(x, t, invert=0, targets=(0, 1)):
    # One ordinary bit on each side represents an arbitrary such position.
    return ((x ^ invert, 1-t, t), (targets[t], 1-t, t, x))


def cells(points):
    return {(i, j, a, b) for left, right in points
            for i, a in enumerate(left) for j, b in enumerate(right)}


def test_cells():
    ordinary = {((u, 0, 0), (v, 0, 0, 0)) for u, v in words(2)}
    zeros = cells([special(x, t) for x, t in words(2)])
    unexplained = cells(ordinary) - zeros
    assert unexplained == {(1, 0, 0, 0), (2, 0, 0, 1), (0, 3, 1, 0),
                           (1, 2, 0, 0), (2, 1, 0, 0)}
    for side, val in words(2):
        target = (0, 1) if side == 0 else (val, val)
        inv = val if side == 0 else 0
        witnesses = [special(x, t, inv, target) for x, t in words(2)]
        # Atoms where the literal vanishes are zeros as well.
        witnesses += [pt for pt in ordinary if pt[side][0] != val]
        assert cells(ordinary) <= cells(witnesses)
    return len(unexplained)


def price():
    n = 0
    for alpha, beta, gamma, delta in product(range(-2, 3), repeat=4):
        for inv, y0, y1 in words(3):
            def cost(x, t):
                u, v = x ^ inv, (y0, y1)[t]
                return alpha + beta*u + gamma*v + delta*u*v
            q = (1-2*inv)*(y1-y0)*delta
            for x, t in words(2):
                assert cost(x, t) == ((1-t)*cost(0, 0)+t*cost(0, 1)
                    + x*(cost(1, 0)-cost(0, 0)) + t*x*q)
                n += 1
    return n


def mixed():
    # k=4, two blocks on each side. One free bit per block is fair in
    # the ordinary branch. The other ordinary bits are set to zero there.
    def atom(i, j, x, t):
        left, right = special(x, t)
        return (left + (x,), right if j == 0 else (t,)*4)

    tested = 0
    for flips in words(4):
        if sum(flips) % 2 == 0:
            continue
        for weights in product((0, 1, 2), repeat=4):
            mass = 1-Q(sum(weights), 9)
            tables = {}
            for i, j in words(2):
                table = Counter()
                for u in (0, 1):
                    v = u ^ flips[2*i+j]
                    table[((u, 0, 0, 0), (v, 0, 0, 0))] += mass/2
                for (x, t), weight in zip(words(2), weights):
                    table[atom(i, j, x, t)] += Q(weight, 9)
                tables[i, j] = table
            for remove in (False, True):
                marg = {}
                for (i, j), table in tables.items():
                    if remove:
                        for (x, t), weight in zip(words(2), weights):
                            table[atom(i, j, x, t)] -= Q(weight, 9)
                    assert min(table.values()) >= 0
                    assert sum(table.values()) == (mass if remove else 1)
                    for side, idx in enumerate((i, j)):
                        marginal = Counter()
                        for pair, weight in table.items():
                            marginal[pair[side]] += weight
                        key = side, idx
                        assert marg.setdefault(key, +marginal) == +marginal
            tested += 1
    return tested


if __name__ == "__main__":
    print("allowed patterns, remaining cells", states(), test_cells())
    print("label price identities, fractional mixtures", price(), mixed())
