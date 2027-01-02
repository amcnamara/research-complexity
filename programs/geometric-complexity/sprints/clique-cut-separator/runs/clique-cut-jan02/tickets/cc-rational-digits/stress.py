"""Physical overlapping layouts, carries on every change, and the boundary controls."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

from carry import components, cliques
from visible import counts, observed, recover, oriented, total, edge
from intersect import read, Echelon

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parents[1] / "cc-rational-overlap"))
from slice import blocks, defects, parity_and_zero, decode, trade, g, block_pairs  # noqa: E402
from controls import table, moments  # noqa: E402


def rows(r, Y):
    return [Q(sum(Y[edge(i, j)] for j in range(3*r) if i != j), r-1)
            for i in range(3*r)]


def loss(r, Y, h, S):
    return (Q(sum(Y.values()), comb(r, 2))-sum(h[i] for i in S)
            +sum(Y[e] for e in combinations(sorted(S), 2)))


def carries(B, delta, t):
    rng = Random(178)
    for side in range(2):
        new = {}
        flips = []
        for e, base in B.items():
            v = delta.get(e, 0)
            x = v if side == 0 else -v
            pad = (rng.getrandbits(210) << t) + ((1 << t)-1 if x > 0 else 0)
            old = [base+pad, pad]
            new[e] = old.copy()
            new[e][side] += x
            if x:
                flips.append((new[e][side] ^ old[side]).bit_count())
                assert flips[-1] >= t-abs(x).bit_length()
            assert min(new[e]) >= 0 and max(new[e]).bit_length() < 512
        assert decode(new) == total((1, B), (1, delta))
        assert len(flips) == len(delta)
        yield min(flips)


def four(Y, change):
    # A zero low bit on the side to be incremented yields exactly four flips.
    name = {}
    other = {}
    for e, x in Y.items():
        v = change.get(e, 0)
        pad = 442 + (x % 2 if v == 1 else 0)
        name[e] = x+pad, pad
        other[e] = (x+pad+int(v == 1), pad+int(v == -1))
    assert sum((p ^ q).bit_count() for e in Y for p, q in zip(name[e], other[e])) == 4
    assert decode(name) == Y and decode(other) == total((1, Y), (1, change))


def physical():
    r, h = 32, 7
    n = 3*r
    markers = {0, 1}
    K = 1 << 330
    F = set(range(2+8*h, n))
    f, g0 = sorted(F)[:2]
    truth = []
    layout = [[], []]
    for k in range(2, 2+8*h, 8):
        A, B, C, D = [set(range(i, i+2)) for i in range(k, k+8, 2)]
        truth.append((A | B, C | D))
        layout[0].extend(((A, C), (B, D)))
        layout[1].extend(((A, D), (B, C)))
    base = total(*((K << j, counts(r, F, markers, L)) for j, L in enumerate(layout)))
    assert len(base) == comb(n, 2)
    terms = [(1, -1, 1, -1, 1, -1, 0), (1, -1, 1, -1, 1, 0, 1)]
    trades = []
    for p, term in enumerate(terms):
        # Distinct repeated copies at each scale. Hit polynomial is
        # 1 minus all singles plus all pairs.
        use = [sorted(truth[i][int(z < 0)])[2*p] for i, z in enumerate(term) if z]
        trades.append((1 << p, trade(0, 1, f, g0)))
        trades.extend((-(1 << p), trade(i, 1, f, g0)) for i in use)
        trades.extend((1 << p, trade(i, j, f, g0)) for i, j in combinations(use, 2))
    delta = total(*trades)
    Q0 = K*min(comb(len(F), r-i) for i in range(5))
    assert (max(map(abs, delta.values()))+1)*n**30 <= Q0
    minimum = min(carries(base, delta, 97))
    Y = total((1, base), (1, delta))
    change = {e: -v for e, v in trade(0, 1, f, g0).items()}
    Z = total((1, Y), (1, change))
    four(Y, change)
    profile = rows(r, Y)
    assert rows(r, base) == profile == rows(r, Z)
    assert sum(base.values()) == sum(Y.values()) == sum(Z.values())
    assert min(Z.values()) > 0
    m = Q(sum(Y.values()), comb(r, 2))
    heavy = {i for i, a in enumerate(profile) if 6*a >= m}
    assert F <= heavy and len(heavy-F) <= 60
    # One successful guess from the paid enumeration, no layer matrix
    # supplied. Read the exact orientations on the observed array.
    scale = Q(1 << (6*n.bit_length()), 1 << Q0.bit_length())
    while scale * Q0 > 2*n**6:
        scale /= 2
    assert n**6 <= scale * Q0 <= 2*n**6
    kernel = observed(r, F, (0, 1), Y, (0, 0, Q(1, 3)))
    signed = recover(kernel, scale)
    assert signed == set(map(oriented, truth))
    labels = sorted(signed, key=lambda a: min(a[0]))
    signs = [{i: (1 if i in A else -1) for i in A | B} for A, B in labels]
    M = {(i, j): sum(a*b*Y[edge(l, t)] for l, a in signs[i].items()
                      for t, b in signs[j].items()) for i, j in combinations(range(h), 2)}
    for t in terms:
        M, proposed = components(h, M, True)
        assert t in proposed
    assert not any(M.values())
    ties = 0
    for x in product((0, 1), repeat=h):
        S = markers.union(*(A if bit else B for (A, B), bit in zip(labels, x)))
        target = sum((1 << j)*g(sum(bit if u > 0 else 1-bit
                                   for bit, u in zip(x, term) if u))
                     for j, term in enumerate(terms))
        assert loss(r, Y, profile, S) == target
        assert loss(r, Z, profile, S) == target-1
        ties += int(target == 0)
    assert ties
    return len(delta), minimum, ties


def boundary():
    # Direct check of the single all-positive-support slot at cutoff four.
    for parity in (0, 1):
        law = {frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
               for x in product((0, 1), repeat=3) if sum(x) % 2 == parity}
        h, z = moments(law, 9)
        assert all(t == Q(1, 2) or not t for t in h)
        assert sum(z.values()) == 3 and min(z.values()) == 0
    for t, expected in ((Q(2), 0), (Q(5, 2), Q(1, 16))):
        assert min(t/5, (5-t)/10) >= Q(1, 4)
        assert min(table(block_pairs(t)).values()) == expected
    for j in (0, 1, 37, 257, 2048):
        eps = Q(1, 1 << j)
        z = tuple((1-eps)*a+eps*b for a, b in zip(block_pairs(Q(2)), block_pairs(Q(3, 2))))
        assert table(z)[5, 0] == -eps/8
    return (*parity_and_zero(), blocks(), defects())


def escape():
    # One common core and k disjoint choices of the final label.
    tests = 0
    for r in (16, 19):
        for k in range(7, 18):
            core = set(range(r-1))
            labels = range(3*r)
            sets = [core | {r-1+t} for t in range(k)]
            G = [[sum(i in A and j in A for A in sets) for j in labels] for i in labels]
            assert sum(6*G[i][i] >= k for i in labels) == r-1
            odd = [(i, j) for i, j in combinations(labels, 2) if G[i][j] % 2]
            assert cliques(3*r, odd) is None
            assert len(Echelon([sum((a % 2) << i for i, a in enumerate(row))
                                 for row in G]).indices) == k
            try:
                read(G, False, r)
            except AssertionError as exc:
                assert exc.__traceback__.tb_next.tb_next.tb_frame.f_code.co_name == "symmetric_lifts"
            else:
                raise AssertionError("dimension check did not fire")
            tests += 1
    return tests


if __name__ == "__main__":
    print("changed edges, minimum flips, ties", physical())
    print("parity, negative entries, block, four-bit", boundary())
    print("genuine exceptions", escape())
