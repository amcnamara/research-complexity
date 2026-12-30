"""Small exact controls for the signed factors and hit normalization.

Use one positive row factor per tested row, then cancel dummy leg pairs.
Thus this deliberately expensive matrix does not challenge Sinha's bound.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations

V = tuple(range(6))
E = tuple(combinations(V, 2))
U = tuple(x for k in (3, 5) for x in combinations(V, k))
EPS = Q(1, 4)
THETA = EPS / 10


def matchings(vertices):
    if not vertices:
        yield frozenset()
        return
    u, *tail = vertices
    for v in tail:
        for rest in matchings([w for w in tail if w != v]):
            yield rest | {(u, v)}


def relabel(p, e):
    i, j = map(p.__getitem__, e)
    return (min(i, j), max(i, j))


def edges(u):
    return set(combinations(sorted(u), 2))


def slack(u, m):
    return (len(u)-1)//2 - len(edges(u) & m)


def main():
    cols = list(matchings(V))
    affordable = [m for m in cols if (0, 1) not in m and (0, 2) not in m]
    cost = {}
    for m in affordable:
        # Put weight on one matched and one unmatched edge.
        cost[m] = {min(m): 3*THETA/4, min(set(E)-m): 3*THETA}
        for part in (m, set(E)-m):
            assert sum(cost[m].get(e, 0) for e in part) <= len(part)*THETA/4
        for u in U:
            a = edges(u)
            # Paired dummy row factors equal half their edge cover.
            naive = corrected = Q(slack(u, m))
            for e, y in cost[m].items():
                upper = int(e in a)
                f = Q(upper, 2)
                naive += y*f - y*f
                corrected += y*f + y*(upper-f)
            assert naive == slack(u, m)
            assert corrected == naive + sum(cost[m].get(e, 0) for e in a)
    # All permutations, plus identity to force different denominators.
    perm = list(permutations(V)) + [V]
    hits = set()
    for m in cols:
        avg = dict.fromkeys(E, Q(0))
        r = 0
        invariant = {}
        for p in perm:
            image = frozenset(relabel(p, e) for e in m)
            if image not in cost:
                continue
            r += 1
            for e in E:
                avg[e] += cost[image].get(relabel(p, e), 0)
            for u in U:
                row = tuple(sorted(p[i] for i in u))
                key = row, image
                if key not in invariant:
                    invariant[key] = slack(row, image)
                assert invariant[key] == slack(u, m)
        hits.add(r)
        assert r
        avg = {e: y / r for e, y in avg.items()}
        assert all(0 <= y <= THETA for y in avg.values())
        for u in U:
            a = edges(u)
            old = slack(u, m) + sum(avg[e] for e in a)
            leftover = EPS-len(a)*THETA
            assert leftover >= 0
            assert old + sum(THETA-avg[e] for e in a) + leftover == slack(u, m) + EPS
    assert len(hits) > 1
    print(f"K6: {len(U)} rows, {len(cols)} columns, {len(affordable)} selected, "
          f"hit counts {sorted(hits)}, exact residual on {len(U)*len(cols)} entries")


if __name__ == "__main__":
    main()
