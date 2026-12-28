"""Finite comparison of three placements on auxiliary ordered ball laws."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import factorial, perm

from pair import weight

# Name 0 is isolated. Target nonisolate colours have capacities 3 and 4.
POOL = tuple(range(1, 8))
H = frozenset((1, 2, 3))
J = frozenset(POOL) - H
ALL = tuple(frozenset(s) for s in combinations(POOL, 3))
MIX = (101, 3, 1)
DEN = sum(MIX) * factorial(7)
GAP = Q(2*MIX[1] + 4*MIX[2], sum(MIX))
SETS = [frozenset(s) | iso for r in range(3) for s in combinations(POOL, r)
        for iso in (frozenset(), frozenset((0,)))]


def source():
    # Three components. Two edges and either a triangle, a triangle with
    # one vetoed root or a path. The ballot is degree two without a veto.
    # Root tags and order are observed, including the veto when queried.
    events = {s: Counter() for s in SETS}
    for i, num in enumerate(MIX):
        for p in permutations(POOL):
            a, b, c, d, e, f, g = p
            neigh = {0: (), a: (b,), b: (a,), c: (d,), d: (c,),
                     e: (f, g), f: (e, g), g: (e, f)}
            if i == 2:
                neigh[e], neigh[g] = (f,), (f,)
            veto = g if i == 1 else -1
            wins = frozenset(x for x in POOL if len(neigh[x]) == 2 and x != veto)
            assert len(wins) == 3-i
            balls = {}
            for x, row in neigh.items():
                triangle = len(row) == 2 and row[1] in neigh[row[0]]
                balls[x] = (x, tuple(sorted(row)), triangle, x == veto)
            for s in SETS:
                obs = tuple(balls[x] for x in sorted(s)), tuple(x for x in p if x in s)
                v = frozenset(y for x in s for y in (x,) + neigh[x]) - {0}
                events[s][obs, v, v & wins, len(wins)] += num
    return events


@cache
def pi(v, win):
    return Q(perm(3, win) * perm(4, v-win), perm(7, v))


def forget(obs, x):
    return tuple(b for b in obs[0] if b[0] != x), tuple(y for y in obs[1] if y != x)


def visible(obs):
    return frozenset(y for x, nbs, _, _ in obs[0] for y in (x,) + nbs) - {0}


def tv(p, q):
    a, b = sum(p.values()), sum(q.values())
    assert a > 0 and b > 0
    return sum(abs(p[i]/a - q[i]/b) for i in p.keys() | q.keys())/2


def laid(rows, s, part, old=None, tilt=True, guard=False):
    result, charge = Counter(), Counter()
    u = (s if old is None else old) - {0}
    a = len(u & part)
    for (obs, v, w, x), count in rows.items():
        if w != v & part:
            continue
        # Optional toy guard, triggered at the vetoed centre only.
        if guard and any(row[-1] for row in obs[0]):
            assert x == 2
            continue
        f = weight(x, 7-x, 3, 4, a, len(u)-a) if tilt else 1
        mass = Q(count, DEN)*f/pi(len(v), len(w))
        result[obs] += mass
        charge[obs] += mass*2*(3-x)
    return result, charge


def project(table, x):
    out = Counter()
    for obs, mass in table.items():
        out[forget(obs, x)] += mass
    return out


def total(s, tilt):
    r = len(s - {0})
    if tilt:
        return sum(Q(m, sum(MIX))*pi2(3-i, r, r) for i, m in enumerate(MIX))
    a = len(s & H)
    return sum(Q(m, sum(MIX))*pi2(3-i, a, r-a) for i, m in enumerate(MIX))


def pi2(x, a, b):
    return Q(perm(x, a)*perm(7-x, b), perm(3, a)*perm(4, b))

def verify(events):
    stats = Counter()
    for tilt in (False, True):
        tables = {s: laid(events[s], s, H, tilt=tilt) for s in SETS}
        trimmed = {s: laid(events[s], s, H, tilt=tilt, guard=True)[0] for s in SETS}
        for s in SETS:
            before, charge = tables[s]
            assert sum(before.values()) == total(s, tilt)
            assert all(0 <= trimmed[s][o] <= before[o] for o in before)
            assert sum(before.values()) - sum(trimmed[s].values()) <= sum(charge.values())
            if tilt:
                assert sum(charge.values()) <= 2*GAP
            for x in range(8):
                child = s | {x}
                if child == s or child not in tables:
                    continue
                rollback, _ = laid(events[child], child, H, old=s, tilt=tilt)
                middle = project(rollback, x)
                actual = tables[child][0]
                for obs in before.keys() | middle.keys():
                    v = visible(obs)
                    diff = middle[obs] - before[obs]
                    if not x or x in v:
                        assert not diff
                        kind = "isolate" if not x else "visible"
                    else:
                        cap, sign = (H, -1) if x in H else (J, 1)
                        assert diff == sign*charge[obs]/(2*len(cap-v))
                        kind = "fresh winner" if x in H else "fresh loser"
                    if before[obs] and tilt:
                        stats[kind] += 1
                net = sum(abs(middle[o]-before[o]) for o in before.keys() | middle.keys())
                assert net == abs(sum(middle.values())-sum(before.values()))
                change = sum(abs(actual[o]-rollback[o]) for o in actual.keys() | rollback.keys())
                assert change <= 10*GAP/8 if tilt else change == 0
                if x == 0:
                    assert not change
                err = tv(before, project(actual, x))
                guarded = tv(trimmed[s], project(trimmed[child], x))
                if tilt:
                    stats["positive TV"] += int(err > 0)
                    stats["guard changes TV"] += int(guarded != err)

        # Average over every prescribed partition on one set per orbit.
        for i in range(3):
            for iso in (set(), {0}):
                s = frozenset(range(1, i+1)) | iso
                back, expected, base = Counter(), Counter(), Counter()
                for part in ALL:
                    table, _ = laid(events[s], s, part, tilt=tilt)
                    for obs, mass in table.items():
                        back[obs] += mass / len(ALL)
                for (obs, _, w, x), count in events[s].items():
                    a = len(w & s)
                    f = weight(x, 7-x, 3, 4, a, i-a) if tilt else 1
                    expected[obs] += Q(count, DEN)*f
                    base[obs] += Q(count, DEN)
                assert back == expected
                if not tilt:
                    assert back == base
                else:
                    stats["averaged entries"] += len(back)
                    assert tv(back, base) <= 10*i*GAP/8
    assert min(stats.values()) > 0
    return dict(stats)


if __name__ == "__main__":
    print("ordered test laws", verify(source()))
