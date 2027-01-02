"""Two-control transport and exact signed-grid tests, standard library only."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import sys

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parents[4]))
sys.path.insert(0, str(here.parents[1] / "cc-marginal-coupling"))
from controls import block_pairs, field_size, g, moments  # noqa: E402
from faces import Grid, trade, total  # noqa: E402
from coupling import corner  # noqa: E402


def scaled(z):
    unit = lcm(*(v.denominator for v in z.values()))
    return {e: int(v*unit) for e, v in z.items()}, unit


def signed(s, Y, fill):
    E = s*(s-1)
    k = 3*s
    a, b = k, k+1
    names = {e: (max(0, w)+fill, max(0, -w)+fill) for e, w in Y.items()}
    fields = {}
    for sign in (0, 1):
        col = {e: p[sign] for e, p in names.items()}
        M = 2*sum(col.values())
        H = [s*sum(v for e, v in col.items() if i in e) for i in range(k)]
        coef = {(): M, (a, b): M, (a,): -M, (b,): -M}
        for i in range(k):
            coef[i,] = -H[i]
            coef[i, a] = coef[i, b] = H[i]
        for e, v in col.items():
            coef[e] = E*v
        for I, v in coef.items():
            fields.setdefault(I, [0, 0])[sign ^ (len(I) == 1)] = abs(v)
    w = field_size(s)
    width = w+(4*k*k).bit_length()
    assert all(max(pair).bit_length() <= w for pair in names.values())
    assert all(max(pair).bit_length() <= width for pair in fields.values())
    assert all(fields[e] == [E*p, E*n] for e, (p, n) in names.items())
    return fields


def decode(fields):
    return {e: p-n for e, (p, n) in fields.items()}


def evaluate(P, S):
    return sum(v for e, v in P.items() if all(i in S for i in e))


def transfer(s, Y):
    p = signed(s, Y, 0)
    q = signed(s, Y, 17)
    assert p != q and decode(p) == decode(q)
    P = decode(p)
    k = 3*s
    M = 2*sum(Y.values())
    B = [s*sum(v for e, v in Y.items() if i in e) for i in range(k)]
    assert sum(v for e, v in P.items() if len(e) == 1) == -(s+2)*M
    assert 2*sum(v for e, v in P.items() if len(e) == 2) == (s+2)*(s+1)*M
    assert all(P[i,] == -M for i in (k, k+1))
    return P, B


def parity_and_zero():
    s = 3
    p = []
    checks = 0
    for b in (0, 1):
        law = {frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
               for x in product((0, 1), repeat=3) if sum(x) % 2 == b}
        Y, unit = scaled(moments(law, 9)[1])
        P, _ = transfer(s, Y)
        p.append(P)
        for mask in range(1 << 11):
            S = {i for i in range(11) if mask >> i & 1}
            value = sum(w*g(len((A | {9, 10}) & S)) for A, w in law.items())
            assert evaluate(P, S) == unit*s*(s-1)*value
            checks += 1
    assert p[0] == p[1]
    Z = dict.fromkeys(Y, 0)
    assert not any(transfer(s, Z)[0].values())
    for e in Y:
        P, _ = transfer(s, Z | {e: -1})
        assert evaluate(P, {*e, 9}) == -6
    return checks, len(Y)


def blocks():
    t2, t15, free = [block_pairs(Q(x, 2)) for x in (4, 3, 5)]
    cases = [(t2, Q()), (free, Q(1, 16))]
    for b in (0, 1, 37, 257, 2048):
        eps = Q(1, 1 << b)
        cases.append((tuple((1-eps)*x+eps*y for x, y in zip(t2, t15)), -eps/8))
    cnt = 0
    for weights, target in cases:
        Y, unit = scaled({e: weights[sum(i >= 5 for i in e)]
                          for e in combinations(range(15), 2)})
        P, B = transfer(5, Y)
        assert P[()] == 20*unit
        values = []
        for a, b in product(range(6), range(11)):
            S = set(range(a)) | set(range(5, 5+b))
            J = sum(Y[e] for e in combinations(sorted(S), 2))
            for u, v in product((0, 1), repeat=2):
                z = evaluate(P, S | {15+i for i, bit in enumerate((u, v)) if bit})
                assert z == (g(u+v)*20*unit+(u+v-1)*sum(B[i] for i in S)+20*J)
                if u+v == 0:
                    values.append(Q(z, 20*unit))
                else:
                    assert z >= 0
                cnt += 1
        assert min(values) == target
    return cnt


def defects():
    grid = Grid(5, [(1, 2), (2, 1)])
    diff = trade(*grid.markers[:2], *grid.fill[:2])
    tests = 0
    for x, S in grid.cuts.items():
        tie = total((1, grid.H), *((grid.B**11, grid.unit(i, 1-b)) for i, b in enumerate(x)))
        old, A = transfer(5, tie)
        assert evaluate(old, S) == 0
        for sign in (-1, 1):
            other = total((1, tie), (sign, diff))
            new, B = transfer(5, other)
            assert old[()] == new[()] and A == B and evaluate(new, S) == sign*20
            for fill in (0, 18, 254):
                p, q = corner(tie, fill), corner(other, fill)
                assert sum((x ^ y).bit_count() for e in p for x, y in zip(p[e], q[e])) == 4
                assert decode(p) == tie and decode(q) == other
                tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Equal-pair words and negative entries", *parity_and_zero())
    print("Block readings", blocks())
    print("Four-bit fixed-profile neighbors", defects())
