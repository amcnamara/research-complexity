"""Exhaustive small-order controls for the two additional tests in result.md."""
from collections import Counter
from itertools import combinations, product

from normal import stable, cuts
from verify import Game, LETTERS, STAR

stats = Counter()


def feasible(g, masks):
    # Take the maximal set of wildcards without a degree-one vertex.
    core = {e for e in g.E if masks[e] & 4}
    while True:
        single = [set(star) & core for star in g.inc]
        peel = {next(iter(s)) for s in single if len(s) == 1}
        if not peel:
            break
        core -= peel
    if any(e not in core and masks[e] & 3 == 0 for e in g.E):
        return False
    # Binary elimination on the untouched vertices, with the RHS at bit m.
    pivots = {}
    for v in g.V:
        if core.intersection(g.inc[v]):
            continue
        rhs = g.c[v]
        coeff = 0
        for e in g.inc[v]:
            options = masks[e] & 3
            if options == 3:
                coeff |= 1 << e
            elif options == 2:
                rhs ^= 1
        while coeff:
            pivot = coeff.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = coeff, rhs
                break
            c, b = pivots[pivot]
            coeff ^= c
            rhs ^= b
        if not coeff and rhs:
            return False
    return True


def audit(g):
    domain = [x for x in product(LETTERS, repeat=len(g.E)) if stable(g, x)]
    pos = [sum(1 << (3*e+x[e]) for e in g.E) for x in domain]
    neg_zero = [sum(1 << (3*e+(2 if x[e] == STAR else 1-x[e])) for e in g.E) for x in domain]
    table = [((~mask & 1) << 1) | ((~mask & 2) >> 1) | (~mask & 4) for mask in range(8)]
    m = len(g.E)
    for masks in product(range(8), repeat=m):
        word = sum(x << (3*e) for e, x in enumerate(masks))
        yes = any(word & p == p for p in pos)
        no = any(word & q == 0 for q in neg_zero)
        assert not (yes and no)
        direct = feasible(g, masks)
        assert yes == direct and no == feasible(g, [table[x] for x in masks])
        weight = word.bit_count()
        for p in range(m, 2*m+1):
            # The monotone simulation is specified only on the tie layer.
            for D in ((not direct,) if weight == p else (True, False)):
                out = not (weight >= p and (weight >= p+1 or D))
                assert not (yes and weight <= p) or out
                assert not (no and weight >= p) or not out
        stats["list words"] += 1


def audit_disclosure(g):
    domain = [x for x in product(LETTERS, repeat=len(g.E)) if stable(g, x)]
    for x in domain:
        for S, _, _ in cuts(g,x):
            border = [e for e in g.E if sum(v in S for v in g.edges[e]) == 1]
            assert all(x[e] != STAR for e in border)
            for y in domain:
                common = [v for v in S if STAR in g.read(y, v)]
                if common:
                    assert any(x[e] == y[e] == STAR for e in g.inc[common[0]])
                    stats["common wildcard"] += 1
                else:
                    assert sum(x[e]^y[e] for e in border) % 2 == 1
                    stats["opposite boundary parity"] += 1


if __name__ == "__main__":
    assert __debug__
    for n in (2, 3, 4):
        g = Game(combinations(range(n), 2), (1,) + (0,) * (n-1))
        audit(g)
        audit_disclosure(g)
    audit_disclosure(Game(product(range(3), range(3,6)), (1,0,0,0,0,0)))
    # Two disjoint cyclic regions can have opposite boundary parity.
    audit_disclosure(Game([(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(2,3)], (1,0,0,0,0,0)))
    assert stats["opposite boundary parity"] > 0
    for key, value in sorted(stats.items()):
        print(key, value)
