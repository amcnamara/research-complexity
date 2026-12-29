"""Exact finite checks of the one-sided residual filter."""
from collections import Counter
from itertools import product

results = Counter()


def guards():
    # Two vertices share one edge. Each list is a two-bit mask.
    for x, y, p, q in product(range(4), repeat=4):
        raw, prop = x | (y << 2), p | (q << 2)
        if x & y & ~(p & q):
            continue   # propagation must preserve each raw row
        for yes, no in product(range(16), repeat=2):
            complete = (yes | no) == 15
            conflict = bool(yes & no)
            uncovered = bool(prop & no)
            valid = complete and not (conflict or uncovered)
            sol = yes & (yes >> 2) & 3
            pass_test = bool(sol and (sol & x) and (sol & y))
            reject = not (p and q) or (valid and not pass_test)
            assert not (x & y and reject)
            results["rail cases"] += 1
            if not (complete and not conflict):
                results["malformed"] += 1
            if p and q and valid and not pass_test:
                results["certified failures"] += 1
            # Left pinned, right is opened before propagation.
            if x in (1,2) and y and p == x and q == 3 and valid:
                if yes == prop:
                    assert reject == (not (x & y))
                    results["installed"] += 1
                elif not reject and not (x & y):
                    results["overbroad proposals"] += 1
    assert results["overbroad proposals"]


def masks():
    # Boundary conditions: a switch vector is determined by the
    # simultaneous equations with permissions opened. Several
    # projections per system are allowed in the adverse control.
    for admitted in range(256):
        W = [w for w in range(8) if admitted >> w & 1]
        for raw in product(range(1,4),repeat=3):
            ok = all(any(raw[i] >> (w >> i & 1) & 1 for w in W)
                     for i in range(3))
            row = any(all(raw[i] >> (w >> i & 1) & 1 for i in range(3))
                      for w in W)
            assert ok or not row
            if len(W) <= 1:
                assert ok == row
                results["forced cases"] += 1
            elif ok and not row:
                results["nonunique failures"] += 1
    assert results["nonunique failures"]


def ranks():
    # All star profiles on a three-atom lattice with three possible
    # signed excesses. Count decreases and transitions from zero to
    # nonpositive excess on the first activation.
    for q in product((-1,0,1),repeat=7):
        q = (0,) + q
        level = [0]
        for j in range(1,8):
            level.append(max(level[i] + int(q[i] > q[j] or
                                              (i == 0 and q[j] <= 0))
                             for i in range(j) if not i & ~j))
        for i in range(8):
            for j in range(i+1,8):
                if i & ~j:
                    continue
                assert level[i] <= level[j]
                if level[i] == level[j]:
                    assert q[i] <= q[j]
                    assert i or q[j] > 0
                results["star pairs"] += 1


def scores():
    # Exact selector signs for two binned sources and a guard.
    for a,b,g in product(range(9), range(13), range(2)):
        zeros = (a//3,b//4)
        y = sum(zeros)
        for t in range(6):
            clipped = y > t or (y >= t and g)
            if t == y:
                assert clipped == g
            else:
                assert clipped == (t < y)
            results["clipped flags"] += 1
        bits = [i <= a//3 for i in range(1,3)]
        bits += [i <= b//4 for i in range(1,4)]
        bits += [y > t or (y >= t and g) for t in range(6)]
        for i,b0 in enumerate(bits):
            assert (sum(bits[:i]+bits[i+1:]) >= sum(bits)) == (not b0)
            results["omitted counts"] += 1


if __name__ == "__main__":
    guards()
    masks()
    ranks()
    scores()
    print(dict(results))
