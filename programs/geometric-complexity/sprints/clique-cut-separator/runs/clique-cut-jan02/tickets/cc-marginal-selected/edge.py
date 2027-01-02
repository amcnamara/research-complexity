"""Exact rigidity, parity, boundary and four-bit controls on the registered grid."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve()
sys.path[:0] = [str(ROOT.parents[4]), str(ROOT.parents[1] / "cc-marginal-coupling")]
from controls import block_pairs, field_size, moments, table
from faces import Grid, pairs, total, trade
from coupling import corner


def rigid(q, a, b):
    r = len(next(iter(q)))
    support = list(q)
    Z = pairs(q)
    mass = sum(q.values())
    H = {i: sum(Z.get(tuple(sorted([i, j])), 0)
                for j in range(3*r) if i != j) // (r-1) for i in range(3*r)}
    assert all(int(t) == t for t in Z.values())
    if len(support) == 1:
        assert all(H[i] == mass*(i in support[0]) for i in H)
    else:
        x, y = support
        anchor = next(iter(x - y))
        assert H[anchor] == q[x]
        for i in H:
            hit = H[i] if i == anchor else Z.get(tuple(sorted([anchor, i])), 0)
            assert hit == q[x]*(i in x) and H[i]-hit == q[y]*(i in y)
    return Z.get((a, b), 0)


def calibrate(q, r):
    count = 0
    for a, b in combinations(range(3*r), 2):
        hi = [A for A in q if {a, b} <= A]
        lo = [A for A in q if A not in hi]
        t = sum(q[A] for A in hi)
        u = sum(q[A] for A in lo)
        avg = defaultdict(F)
        for A in hi or [None]:
            for B in lo or [None]:
                row = {}
                prob = 1
                if t:
                    row[A] = t
                    prob *= F(q[A], t)
                if u:
                    row[B] = u
                    prob *= F(q[B], u)
                assert rigid(row, a, b) == t
                count += 1
                for mask, w in row.items():
                    avg[mask] += prob*w
        assert avg == q
    return count


def parity():
    count = 0
    for r in (3, 10):
        core = frozenset(range(6, r+3))
        laws = [{core | frozenset(2*i+v for i, v in enumerate(bits)): 1
                 for bits in product((0, 1), repeat=3) if sum(bits) % 2 == p}
                for p in (0, 1)]
        assert pairs(laws[0]) == pairs(laws[1])
        target = core | {0, 2, 4}
        assert len(target) == r and target in laws[0] and target not in laws[1]
        for q in laws:
            count += calibrate(q, r)
    return count


def boundary():
    r = 5
    width = field_size(r)
    laws = {frozenset(a+b): F(1, comb(5, 2)*comb(10, 3))
            for a in combinations(range(5), 2) for b in combinations(range(5, 15), 3)}
    _, z = moments(laws, 15)
    tie = block_pairs(F(2))
    assert all(v == tie[2-int(i < 5)-int(j < 5)] for (i, j), v in z.items())
    assert table(tie)[5, 0] == 0
    bad = block_pairs(F(3, 2))
    for b in (0, 1, 37, 257, 2048, width-20):
        e = F(1, 2**b)
        v = tuple((1-e)*a+e*c for a, c in zip(tie, bad))
        assert table(v)[5, 0] == -e/8
        den = lcm(*(w.denominator for w in v))
        for w in v:
            a = int(w*den)
            assert (a+31).bit_length() <= width and F((a+31)-31, den) == w
    free = block_pairs(F(5, 2))
    assert min(table(free).values()) == F(1, 16)
    assert F(5, 2)+20*free[0] == F(5, 2)**2
    return width, len(laws)


def all_cuts(Z, r, scale):
    # Incremental unnormalized loss, in exact integer units r(r-1).
    k = 3*r
    H = [r*sum(w for e, w in Z.items() if i in e) for i in range(k)]
    values = [2*sum(Z.values())]
    for i in range(k):
        for mask in range(1 << i):
            values.append(values[mask]-H[i]+scale*sum(
                Z.get((j, i), 0) for j in range(i) if mask >> j & 1))
    return values


def four_bits():
    grid = Grid(5, [(1, 1)]*2, markers=3)
    delta = trade(*grid.markers[:2], *grid.fill[:2])
    count = 0
    M = sum(grid.base.values())
    assert int(M).bit_length()+1 < field_size(grid.r)
    for x, S in grid.cuts.items():
        q = grid.padded(x)
        assert sum(q.values()) == M
        Z = pairs(q)
        center = corner(Z, 18)
        for sign in (-1, 0, 1):
            changed = total((1, Z), (sign, delta))
            end = corner(changed, 18)
            assert sum((a ^ b).bit_count() for e in center
                       for a, b in zip(center[e], end[e])) == 4*abs(sign)
            assert sum(changed.values()) == comb(grid.r, 2)*M
            scale = grid.r*(grid.r-1)
            readings = all_cuts(changed, grid.r, scale)
            assert readings.pop(sum(1 << i for i in S)) == scale*sign
            assert min(readings) > 0
            count += 1+len(readings)
    return count


if __name__ == "__main__":
    print("rigid calibrations", parity())
    print("width and tight masks", boundary())
    print("fixed-mass cut readings", four_bits())
