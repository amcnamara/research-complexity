"""Exact first-violation identities on interlocking forbidden events."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import prod


def run(m, tilted, order):
    # Literal triples are (record, slot, name). The first three events form a
    # triangle so that two realized events force the third.
    a, b, c = [(i, 0, 0) for i in range(3)]
    d, e, f = [(i, 1, 1) for i in range(1, 4)]
    family = [(a, b), (a, c), (b, c), (d, f), (e, f), (a, d, e),
              ((0, 1, 1), (1, 0, 1), (2, 2, 2)),
              ((1, 0, 0), (2, 0, 1)), ((3, 2, 2),)]
    events = [frozenset(family[i]) for i in order]
    triples = list(permutations(range(m), 3))
    stats = Counter()

    @cache
    def single(i, req):
        # Weights for conditioning the row to output zero, averaged over its table.
        weights = [1 if not tilted or i % 2 in t else 2 for t in triples]
        num = sum(w for w, t in zip(weights, triples) if all(t[j] == v for j, v in req))
        return Fraction(num, sum(weights))

    @cache
    def raw(D):
        return prod(single(i, frozenset((s, x) for r, s, x in D if r == i)) for i in range(4))

    @cache
    def joint(D, S):
        if not S:
            return raw(D)
        return joint(D, S[:-1]) - joint(D | events[S[-1]], S[:-1])

    def avoid(S):
        return joint(frozenset(), S)

    def cond(D, S):
        return joint(D, S)/avoid(S)

    def visit(D, S, depth):
        p = raw(D)
        if not p:
            stats["incompatible"] += 1
            assert cond(D, S) == 0
            return Fraction(), Fraction()
        if any(events[i] <= D for i in S):
            stats["redundant"] += 1
            assert cond(D, S) == 0
            return Fraction(), Fraction()
        rows = {i for i, _, _ in D}
        adjacent = [i for i in S if any(j in rows for j, _, _ in events[i])]
        past = tuple(i for i in S if i not in adjacent)
        den = avoid(past)
        assert joint(D, past) == p*den
        end = avoid(S)/den
        value = cond(D, S)
        identity = end*value
        flat = value
        approx = p
        budget = Fraction()
        for i in adjacent:
            large = D | events[i]
            assert len(large) > len(D)
            nxt = cond(large, past)
            identity += (avoid(past)/den)*nxt
            flat += nxt
            child, cost = visit(large, past, depth+1)
            approx -= child
            budget += cost
            past += (i,)
        assert identity == p
        assert flat >= p and end*flat <= p
        if end >= Fraction(1, 2):
            assert flat <= 2*p and flat-p <= 2*(1-end)*p
            stats["half"] += 1
        budget += (1-end)*p/end
        assert abs(approx-value) <= budget
        stats["nodes"] += 1
        stats["max depth"] = max(stats["max depth"], depth)
        return approx, budget

    factor = Fraction(1)
    for i, event in enumerate(events):
        past = tuple(range(i))
        factor *= 1-cond(event, past)
        visit(event, past, 0)
    assert factor == avoid(tuple(range(len(events))))
    return stats


if __name__ == "__main__":
    totals = Counter()
    depth = 0
    for m in (4, 5, 6):
        for tilted in (True, False):
            for order in (list(range(9)), list(reversed(range(9))), [0, 4, 7, 8, 1, 5, 3, 6, 2]):
                result = run(m, tilted, order)
                depth = max(depth, result.pop("max depth"))
                totals.update(result)
    assert totals["redundant"] and totals["incompatible"] and depth >= 3
    print("identities, half bounds, redundant, incompatible, max depth",
          totals["nodes"], totals["half"], totals["redundant"], totals["incompatible"], depth)
