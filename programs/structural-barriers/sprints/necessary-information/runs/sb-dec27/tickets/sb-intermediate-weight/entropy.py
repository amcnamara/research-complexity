"""Check conditional potential losses on small fractional incidence covers."""
from fractions import Fraction as F
from itertools import product
from math import log
from functools import lru_cache

K = F(3, 2)
SCALES = (F(1, 4), F(1, 2), F(1), F(2), F(4))


def entropy(a):
    return -sum(float(p)*log(float(p)) for p in (a, 1-a) if p)


def test(stars, prior):
    # Each incidence gets half from its row and half from its column.
    rects = [(1 << i, u) for i, u in enumerate(stars) if u]
    for j in (1, 2, 4):
        left = sum(1 << i for i, u in enumerate(stars) if u & j)
        if left:
            rects.append((left, j))
    w = F(len(rects), 2)

    @lru_cache(None)
    def mass(l):
        return sum(a for i, a in enumerate(prior) if l >> i & 1)

    def incidence(cell, g):
        return [i for i, (u, v) in enumerate(rects) if u & cell and v & g]

    b = [K*u.bit_count()/3 for u, _ in rects]

    @lru_cache(None)
    def charges(support):
        r = [K*mass(support & u)/mass(support) for u, _ in rects]
        val = [sum(l*t/(l+t) for l in SCALES)/len(SCALES) for t in r]
        gap = [sum(l*t*t/(l+t)**2 for l in SCALES)/len(SCALES) for t in r]
        return (sum(v/(2*d) for v, d in zip(val, b)),
                [(1+g/d)/2 for g, d in zip(gap, b)])

    def phi(cell, support):
        if not mass(support):
            return F(0)
        return F(len(incidence(cell, 7)), 2) + charges(support)[0]

    leaves = []
    calls = losses = zero = 0

    def descend(cell, support):
        nonlocal calls, losses, zero
        calls += 1
        chosen = None
        for g in range(1, 8):
            a_set = cell & sum(1 << i for i, c in enumerate(stars) if c & g)
            pos = support & a_set
            neg = support & ~a_set
            a = F(mass(pos), mass(support))
            if a > F(1, 2):
                continue
            lost = sum(charges(support)[1][i] for i in incidence(cell, g))
            drop = (phi(cell, support) - a*phi(cell, pos)
                    - (1-a)*phi(cell & ~a_set, neg))
            assert drop >= (1-a)*lost
            losses += 1
            if lost > 2*K*entropy(a):
                chosen = a_set, pos, neg, a
        if chosen is None:
            leaves.append((cell, support))
            return 0
        a_set, pos, neg, a = chosen
        if not pos:
            zero += 1
        return (entropy(a) + (a*descend(cell, pos) if pos else 0)
                + (1-a)*descend(cell & ~a_set, neg))

    # This checks the entropy bound with the actual initial potential.
    # The uniform global law above need not maximize the logarithm.
    ent = descend(7, 7)
    direct = sum(-float(p)*log(float(p))
                 for _, s in leaves if (p := F(mass(s), mass(7))))
    assert abs(ent-direct) < 1e-12
    assert K*ent <= float(phi(7, 7))+1e-12
    assert sum(mass(s) for _, s in leaves) == mass(7)
    assert all((c & s) == s for c, s in leaves)
    assert all(phi(c, s) >= 0 for c, s in leaves)
    assert w >= 0
    return calls, losses, zero, len(leaves)


if __name__ == "__main__":
    results = [test(x, law) for x in product(range(8), repeat=3)
               for law in ((1, 1, 1), (1, 2, 7), (7, 1, 2))]
    print("trees, nodes, loss checks, null branches, leaves",
          len(results), *map(sum, zip(*results)))
