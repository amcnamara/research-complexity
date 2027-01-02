"""Exact signed products and physical folds, with no integer auxiliaries."""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
sys.path[:0] = [str(HERE.parents[4]), str(HERE.parents[1]/"cc-marginal-coupling"),
                str(HERE.parents[1]/"cc-marginal-selected")]
from controls import block_pairs, field_size, table
from coupling import corner
from faces import Grid, pairs, total, trade
from edge import all_cuts, boundary, parity


def read(p, n, width):
    """Build one primal solution, and check both extremal prices at each step."""
    lim = (1 << width)-1
    assert 0 <= p <= lim and 0 <= n <= lim
    x = p-n
    if x < 0:
        # The bottom state is zero and the first coordinate never increases.
        return None
    # Above active bits the local products vanish and the folds keep x unchanged.
    m = max(1, p.bit_length(), n.bit_length())
    y = 0
    for i in range(m):
        b, c = (p >> i) & 1, (n >> i) & 1
        upper, lower = min(x, lim*b), max(0, x-lim*(1-c))
        assert upper == x*b and lower == x*c
        y += (upper-lower) << i
    assert y == x*x

    u = answer = 0
    for j in range(m, 0, -1):
        C = (1 << j)-1
        t = min(x, C-x)
        a, b = x-t, C-x-t
        lo, hi = max(u-a, 1-u-b), min(u+a, 1-u+b)
        assert lo == hi and lo in (0, 1)
        u = lo
        answer = 2*answer+u
        y -= C*(x-t)
        assert y == t*t and a*b == 0
        x = t
    assert x == y == 0 and answer == p-n
    return answer


def small():
    enc = interior = 0
    for w in range(1, 9):
        for p, n in product(range(1 << w), repeat=2):
            assert read(p, n, w) == (p-n if p >= n else None)
            enc += 1
        C = (1 << w)-1
        for x in range(C+1):
            for h in (1, 2, 3):
                t = min(x, C-x)-F(h, 4)
                # Any shorter fold needs excess even with a fractional bit choice.
                assert t*t+C*(x-t)-x*x == (x-t)*(C-x-t) > 0
                interior += 1
    return enc, interior


def parity_squares():
    for r in (3, 10):
        core = frozenset(range(6, r+3))
        q = [{core | frozenset(2*i+v for i, v in enumerate(bits)): 1
              for bits in product((0, 1), repeat=3) if sum(bits) % 2 == tag}
             for tag in (0, 1)]
        assert pairs(q[0]) == pairs(q[1]) and not set(q[0]) & set(q[1])
        for e, t in pairs(q[0]).items():
            for law in q:
                sq = sum(a*b for A, a in law.items() for B, b in law.items()
                         if set(e) <= A & B)
                assert sq == read(37+t, 37, 6)**2
    # The one-edge calibration at e misses the variance at a different edge.
    q = {frozenset(a): 1 for a in [(0, 1, 2), (0, 1, 3)]}
    assert all({0, 1} <= a for a in q)
    assert pairs(q)[0, 2]**2 == 1
    assert F(sum(pairs({a: 2}).get((0, 2), 0)**2 for a in q), 2) == 2
    return parity()


def blocks():
    width, count = boundary()
    tie, bad = block_pairs(F(2)), block_pairs(F(3, 2))
    test = [tie, block_pairs(F(5, 2))]
    for b in (0, 1, 37, 257, 2048):
        v = tuple(a+(c-a)/2**b for a, c in zip(tie, bad))
        test.append(v)
    for v in test:
        den = lcm(*(a.denominator for a in v))
        actual = tuple(F(read(31+int(a*den), 31, 1+(31+den).bit_length()), den) for a in v)
        assert actual == v and table(actual) == table(v)
    # boundary() also does the near-field-limit test in exact rationals.
    return width, count, len(test)


def fixed_mass():
    g = Grid(5, [(1, 1)]*2, markers=3)
    delta = trade(*g.markers[:2], *g.fill[:2])
    M = sum(g.base.values())
    scale, readings = g.r*(g.r-1), 0
    for x, cut in g.cuts.items():
        z = pairs(g.padded(x))
        baseline = corner(z, 18)
        for sign in (-1, 0, 1):
            altered = total((1, z), (sign, delta))
            raw = corner(altered, 18)
            assert sum((u ^ v).bit_count() for e in raw
                       for u, v in zip(raw[e], baseline[e])) == 4*abs(sign)
            recovered = {e: read(p, n, M.bit_length()+2) for e, (p, n) in raw.items()}
            assert recovered == altered
            assert sum(recovered.values()) == comb(g.r, 2)*M
            vals = all_cuts(recovered, g.r, scale)
            assert vals.pop(sum(1 << i for i in cut)) == scale*sign
            assert min(vals) > 0
            readings += 1+len(vals)
    return readings


if __name__ == "__main__":
    print("raw pairs, interior folds", small())
    print("parity calibrations", parity_squares())
    print("field width, masks, block replays", blocks())
    print("fixed-mass cut readings", fixed_mass())
