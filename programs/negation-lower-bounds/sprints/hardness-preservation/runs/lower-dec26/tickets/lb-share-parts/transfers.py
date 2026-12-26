"""Exact small checks of the extreme-count transfers and quantile comparisons."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod
from quantiles import graph_layers


def score(x):
    y = tuple(sorted(x, reverse=True))
    return (y[0]+y[-1], y[0], y)


def injections(d, gap):
    # Include every tie pattern. Use a translation to keep the shifts feasible.
    one = {}
    two = {}
    many = 0
    for x in product(range(2*gap, 2*gap+4), repeat=d):
        t = score(x)[0]
        for sign in (1, -1):
            # In (20) every tied extreme is marked separately.
            marks = [i for i in range(d) if sign*x[i] == max(sign*z for z in x)]
            for i in marks:
                for dist in range(1, gap+1):
                    y = list(x)
                    y[i] += 2*sign*dist
                    y[(i+1) % d] -= sign*dist
                    y[(i+2) % d] -= sign*dist
                    assert sum(x) == sum(y) and sign*(score(y)[0]-t) >= dist
                    key = (t, sign, tuple(y))
                    assert key not in one
                    one[key] = (x, i, dist)

            # Upper transfer from the minimum and a third count into the
            # maximum, or lower transfer out of the minimum into two counts.
            i = x.index(max(x))
            j = next(k for k in range(d) if k != i and x[k] == min(x))
            r = next(k for k in range(d) if k not in (i, j))
            for v in range(2, gap+1):
                for z in range(1, v):
                    y = list(x)
                    y[i] += v + (z if sign == 1 else 0)
                    y[j] -= v + (z if sign == -1 else 0)
                    y[r] -= sign*z
                    assert sum(y) == sum(x) and score(y)[0] == t+sign*z
                    assert y.count(max(y)) == y.count(min(y)) == 1
                    key = (t, max(x), sign, tuple(y))
                    assert key not in two
                    two[key] = (x, v, z)

            # In (26) only injectivity from a single source is asserted.
            images = set()
            i = marks[0]
            for shifts in product(range(1, gap+1), repeat=d-1):
                y = list(x)
                y[i] += sign*sum(shifts)
                for offset, z in enumerate(shifts, 1):
                    y[(i+offset) % d] -= sign*z
                assert sign*(score(y)[0]-t) > 0 and sum(y) == sum(x)
                assert tuple(y) not in images
                images.add(tuple(y))
            many += len(images)
    return len(one), len(two), many


def groups(N, D):
    # Unlabeled tuples suffice to find thresholds. Restore all labelings
    # for the incidence comparison.
    from itertools import combinations_with_replacement
    rows = [{} for _ in range(N*D+1)]
    for x in combinations_with_replacement(range(N+1), D):
        num = len(set(permutations(x)))
        rows[sum(x)][score(x)] = num*prod(comb(N, k) for k in x)
    assert all(sum(row.values()) == comb(N*D, h) for h, row in enumerate(rows))
    return rows


def check(ps, D, floor, require):
    Q = len(ps)-1
    N, rem = divmod(Q, D)
    rows = groups(N, D)
    cuts = {}
    for h, row in enumerate(rows):
        for l in range(rem+1):
            p = ps[h+l]
            f = (p if floor <= p <= 1-floor else F(p > F(1, 2)))
            cut = (2*N+1,) if not f else (-1,)
            if 0 < f < 1:
                need = f*sum(row.values())
                for u in sorted(row, reverse=True):
                    need -= row[u]
                    if need <= 0:
                        cut = u
                        break
            cuts[h, l] = cut
            mass = sum(m for u, m in row.items() if u >= cut)
            assert mass >= f*sum(row.values())
            assert mass - f*sum(row.values()) <= row.get(cut, 0)
    for (h, l), u in cuts.items():
        for z in ((h+1, l), (h, l+1)):
            if z in cuts and cuts[z] > u:
                if not require:
                    return False
                raise AssertionError((h, l, z, u, cuts[z]))
    for h, row in enumerate(rows):
        for l in range(rem+1):
            u = cuts[h, l]
            got = [0]*D
            count = 0
            for y, mass in row.items():
                if y < u:
                    continue
                count += mass
                orbit = set(permutations(y[-1]))
                for x in orbit:
                    weight = prod(comb(N, a) for a in x)
                    for i, v in enumerate(x):
                        got[i] += weight*v
            assert all(D*b == h*count for b in got)
    return True


if __name__ == "__main__":
    for d in (3, 4, 5):
        print("classes, one, two, many", d, *injections(d, 3))

    # An increasing profile alone does not ensure ordered thresholds.
    adverse = [F(0)]*5 + [F(1, 40), F(1, 4), F(3, 4), F(39, 40)] + [F(1)]*4
    assert not check(adverse, 3, F(1, 1000), False)

    # Consecutive nonconstant rows with a bounded remainder.
    for d in (3, 4, 5, 6):
        for rem in range(3):
            Q = 5*d+rem
            middle = [F(1, 2)] if d >= 4 else []
            ps = [F(0)]*9 + [F(1, 10**5)] + middle + [1-F(1, 10**5)]
            ps += [F(1)]*(Q+1-len(ps))
            assert check(ps, d, F(1, 10**6), True)
    print("ordered synthetic examples", 12)
    for w in (5, 6, 7):
        ps = graph_layers(w)
        good = []
        for d in range(3, min(7, (len(ps)-1)//2)+1):
            if check(ps, d, F(1, 10**8), False):
                good.append(d)
        print("HC at w, ordered D", w, good)
