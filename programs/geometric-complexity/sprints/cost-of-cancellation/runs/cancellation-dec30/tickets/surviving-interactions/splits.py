"""Replay the midpoint decoder on tiny adaptive systems using exact arithmetic."""
from itertools import product
from fractions import Fraction as Q
from check import dot, reduce_rows


def decode(u, q, s, scale, stop, equations):
    # One left label. The known information supplies the chosen systems and
    # true right sides on uncorrupted rows, as in (12).
    t = len(u)
    low = [s+(v-s)//scale*scale for v in u]
    seen = set()
    saved = repaired = 0
    while scale > stop:
        half = scale//2
        new = low.copy()
        for start in sorted(set(low)):
            j = start+half
            assert j not in seen
            seen.add(j)
            active = [i for i, x in enumerate(low) if x == start]
            truth = [int(v < j) for v in u]
            pivot, matrix, deleted = equations.get(j, ([], [], set()))
            # All decisions outside this bin are known from the low endpoints.
            values = [int(v < j) if v != start else None for v in low]
            targets = [i for i in pivot if i in active]
            saved += len(targets)
            for i in active:
                if i not in targets:
                    values[i] = truth[i]
            keep = [r for h, r in enumerate(matrix) if h not in deleted]
            rest = [[r[i] for i in targets] for r in keep]
            ix = reduce_rows(rest, len(targets))[1]
            extra = [i for h, i in enumerate(targets) if h not in ix]
            assert len(extra) <= len(deleted)
            repaired += len(extra)
            for i in extra:
                values[i] = truth[i]
            left = [targets[h] for h in ix]
            # On each retained equation subtract all current known bits.
            aug = [[r[i] for i in left]+[dot(r, truth)-sum(
                x*y for x, y in zip(r, values) if y is not None)] for r in keep]
            rows, piv = reduce_rows(aug, len(left))
            assert len(piv) == len(left)
            for r, col in zip(rows, piv):
                values[left[col]] = r[-1]
            assert values == truth
            for i in active:
                new[i] += half*(1-int(values[i]))
        low = new
        scale = half
    tail = [(v-s) % stop for v in u]
    assert [x+y for x, y in zip(low, tail)] == list(u)
    return saved, repaired


def check_grid(t, q):
    scale = 1 << q.bit_length()
    cases = gross = repair = 0
    for u in product(range(q+1), repeat=t):
        # The pivot subset and lost rows may vary with the data and threshold.
        weighted = sum((i+1)*x for i,x in enumerate(u))
        equations = {}
        for j in range(1, q):
            h = (weighted+j) % (t+1)
            P = [(weighted+2*j+i) % t for i in range(h)]
            A = [[(i+1)**r for i in range(t)] for r in range(h)]
            assert len(reduce_rows([[r[i] for i in P] for r in A], h)[1]) == h
            deleted = {r for r in range(h) if (weighted+r+j) % 3 == 0}
            equations[j] = P,A,deleted
        for stop in [1,2,4]:
            total = 0
            for s in range(scale):
                x, y = decode(u, q, s, scale, stop, equations)
                gross += x
                total += x
                repair += y
                cases += 1
            # Average of actual pivot hits over shifts at all levels.
            w = scale
            mean = Q(0)
            while w > stop:
                mean += Q(sum(1 for j, (P,_,_) in equations.items()
                              for i in P if j-w//2 <= u[i] < j+w//2), w)
                w //= 2
            assert Q(total, scale) == mean
    assert gross > repair > 0
    print("selectors, q, decodings, pivot hits, repairs", t, q, cases, gross, repair)


if __name__ == "__main__":
    check_grid(3, 5)
    check_grid(4, 4)
