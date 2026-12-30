"""Rational tests of the ordered simplices, their slopes and boundary loss."""
from itertools import permutations, product

from arrays import cells


def arrays(p):
    d = p*p
    groups = cells(p)
    orders = list(product(*(permutations(g) for g in groups)))
    assert len(orders) == 3456
    swaps = tests = 0
    for idx, order in enumerate(orders):
        # r is the variable part of the price. b is scaled by d+1.
        r = {e: -j for g in order for j, e in enumerate(g, 1)}
        b = {e: 1+len(g)+r[e] for g in order for e in g}
        for sign in (1, -1):
            # Unit grid for perturbations scaled by four.
            z = {e: ((idx+e[0]*p+e[1]) % 3)-1 for e in r}
            z[idx % p, (idx//p) % p] = sign
            prices = [0]
            for g in order:
                total = 0
                for e in g:
                    total += z[e]
                    prices.append(total)
            assert sum(prices) == sum(z[e]*b[e] for e in r)
            assert (d+1)*max(prices)-sum(prices) >= 1
            tests += 1
        # All adjacent transpositions in every diagonal. The displacements
        # are perturbed towards collision by both boxes, the worst signs.
        for g in order:
            for e, f in zip(g, g[1:]):
                assert r[e]-r[f] == b[e]-b[f] == 1
                delta = {e: 2, f: -2}  # scaled by four
                assert sum(delta[j]*db for j, db in ((e, 1), (f, -1))) == 4
                # Two actual maximizers in a common segment of enormous width.
                direction = {e: 10**40, f: -(10**40)}
                active = sum((4*r[j]-(delta[j]//2))*direction[j] for j in delta)
                other = active-sum(delta[j]*direction[j] for j in delta)
                qa, qb = int(active >= 0), int(other > 0)
                assert qa == 1 and qb == 0
                mono = (qa-qb)*sum(delta[j]*direction[j] for j in delta)
                assert 4+(d+1)*mono > 0
                swaps += 1
    print(tests, "boundary tests and", swaps, "neighboring order tests")


def dip():
    # The two convex functions coincide on the integers. Between consecutive
    # samples their difference may have arbitrarily large negative depth.
    for width in (1, 1000, 10**40):
        def gap(twice):
            return width*(abs(twice-1)-max(1, abs(twice-1)))
        assert all(gap(2*t) == 0 for t in range(-8, 9))
        assert gap(1) == -width
    print("three unsampled dip depths passed")


if __name__ == "__main__":
    assert __debug__
    arrays(4)
    dip()
