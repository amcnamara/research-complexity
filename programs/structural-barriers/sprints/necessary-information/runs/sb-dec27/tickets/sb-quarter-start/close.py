"""Tests for arbitrary column locations. Compare to a physical source oracle.

Use small dilation, reduced row sets and shorter guards. The guard slots
are supplied by set-aside rows. No attempt to simulate the movement proof.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def runs(seed, counts, seen):
    gen = Random(seed)
    m, n, c = 64, 6, 2
    N = 5*m+4*c
    G = (4*m-2*n)//4
    last = 4*m-2*n-3*G
    H = 12
    slots = list(range(N))
    gen.shuffle(slots)
    if seed == 0:
        # The signed column pairs are early. Two signed row pairs have
        # identical width and differ by exactly the chosen dilation 8.
        assigned = [*range(8), 20, 21, 28, 29]
        slots = assigned + [x for x in slots if x not in assigned]
    cols = [tuple(sorted(slots[2*u:2*u+2])) for u in range(2*c)]
    rows = [tuple(sorted(slots[4*c+2*j:4*c+2*j+2])) for j in range(2*m)]
    regular = sorted(rows[:n])
    bits = [[gen.randrange(2) for _ in range(c)] for _ in range(m)]
    if seed == 0:
        bits[0][0] = 1
    ok = lambda x, u: bits[x//2][u//2] == ((x ^ u) & 1)
    accepts = {tuple(sorted(pair+cols[u])) for x, pair in enumerate(rows)
               for u in range(2*c) if ok(x, u)}
    colslots = [v for pair in cols for v in pair]
    for j, (p, r) in enumerate(regular):
        base = n-1-j+G
        P = p-p%H
        for u, parity in product(range(2*c), range(2)):
            c1, c2 = cols[u ^ parity]
            outside = [x for x in (c1, c2) if x > r]
            fixed = [x for x in (c1, c2) if x < p]
            pattern = [p, r] + [x for x in (c1, c2) if p < x < r]
            kind = (len(fixed), len(outside))
            seen.add(kind)
            true = ok(rows.index((p, r)), u ^ parity)
            actual = (base+u, 2*c-1+G, 2*c-1-u+G+j, n-1-j+last)
            avoids = [abs(x-y) for x, y in combinations(colslots, 2)]
            if kind == (1, 1):
                avoids += [c2-p, c2-r]
            L = next(t for t in range(8, N+2) if all(z%t for z in avoids))

            def read(i, raw, compensate=True):
                h, v = divmod(p-P, i)
                received = raw[0]-(base-h)
                if not 0 <= received <= H+2*c:
                    return False
                decoded = (received - (h % (2*c))) % (2*c)
                assert decoded == u
                hh = received-decoded
                if not 0 <= hh <= H:
                    return False
                assert hh-h == raw[0]-actual[0]

                def spend(s, D, adjust):
                    if adjust and compensate:
                        assert D-i*h >= 0
                        return raw[s]-(D-i*h)-i*hh
                    return raw[s]-D

                def gap(s, goal, speed, adjust=False):
                    delay, rem = divmod(goal, speed)
                    rest = spend(s, actual[s]-delay, adjust)
                    if rest < 0:
                        raise ValueError("early separator")
                    return rest*speed+rem

                used = list(fixed)
                if not fixed:
                    pp = P+i*hh+v
                    if not P <= pp < P+H:
                        return False
                else:
                    start = fixed[-1]+1
                    pp = start+gap(1, p-start, i*L)
                used.extend(pp+x-p for x in pattern)
                stop = pp+r-p+1
                old = r+1
                for s in range(1+bool(fixed), 3):
                    if outside and s-1-bool(fixed) < len(outside):
                        col = outside[s-1-bool(fixed)]
                        z = stop+gap(s, col-old, L)
                        used.append(z)
                        stop, old = z+1, col+1
                    elif spend(s, actual[s], bool(fixed)) != 0:
                        return False
                end = stop+gap(3, N-old, L, kind == (1, 1))
                return end == N and tuple(sorted(used)) in accepts

            dev = (-2, -1, 0, 1, 2)
            for changes in product((-2*c, 0, 2*c), dev, dev, dev):
                raw = tuple(x+y for x, y in zip(actual, changes))
                decisions = []
                for i in range(1, 5):
                    try:
                        decisions.append(read(i, raw))
                    except ValueError:
                        decisions.append(False)
                if not any(changes):
                    assert decisions == [true]*4
                else:
                    assert sum(decisions) <= 1
                    counts["false positives"] += sum(decisions)
                    counts["wrong lengths"] += sum(decisions) if sum(changes) else 0
                counts["trials"] += 1
            if fixed and true and p-P+2*c <= H:
                bad = (actual[0]+2*c, *actual[1:])
                assert all(read(i, bad, False) for i in range(1, 5))
                # An early separator aborts, just as in the loop above.
                for i in range(1, 5):
                    try:
                        assert not read(i, bad)
                    except ValueError:
                        pass
                counts["misses without compensation"] += 1


if __name__ == "__main__":
    stats, cases = Counter(), set()
    for seed in range(14):
        runs(seed, stats, cases)
    assert len(cases) == 6 and stats["misses without compensation"]
    assert stats["false positives"]
    print(sorted(cases))
    print(dict(stats))
