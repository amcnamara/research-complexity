"""Paid endpoint comparison on group trees. Integer pairs and rational charges."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
from typing import NamedTuple
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE.parent/'cc-marginal-coupling')]
from controls import block_pairs, field_size, moments
from faces import Grid, pairs, trade, total
from coupling import corner

field_size = lru_cache(None)(field_size)


def binary(seq):
    leaves = list(seq)
    if len(leaves) == 1:
        return leaves[0]
    middle = len(leaves)//2
    return binary(leaves[:middle]), binary(leaves[middle:])


def encoding(values, cancel=18):
    unit = lcm(*(Q(v).denominator for v in values.values()))
    return {e: (int(unit*a)+cancel, cancel) for e, a in values.items()}


def twins(Z):
    groups = []
    for i in range(len(Z)):
        for G in groups:
            j = G[0]
            if all(Z[i][v] == Z[j][v] for v in range(len(Z)) if v not in (i, j)):
                G.append(i)
                break
        else:
            groups.append([i])
    return binary(binary(G) for G in groups)


class Record(NamedTuple):
    T: tuple
    a: int
    cross: tuple
    debt: Q


def compress(records, outside, cap, stats):
    """Read the most variable outside column. Retain true endpoints and pay
    the exact excess at their interpolation, over all outside indicators."""
    stats['visits'] += len(records)
    unique = {}
    for x in records:
        key = tuple(x.cross[i] for i in outside)
        if key not in unique or x.a-x.debt < unique[key].a-unique[key].debt:
            unique[key] = x
    group = list(unique.values())
    stats['distinct'] += len(group)
    if len(group) <= cap:
        return group
    span, col = max((max(x.cross[i] for x in group)-min(x.cross[i] for x in group), i)
                    for i in outside)
    assert span > 0
    lo, hi = min(x.cross[col] for x in group), max(x.cross[col] for x in group)
    L, H = (min((x for x in group if x.cross[col] == v), key=lambda x: x.a-x.debt)
            for v in (lo, hi))
    required = Q(0)
    for x in group:
        b = x.cross[col]-lo
        a = span-b
        assert a >= 0 and b >= 0
        stats['interior'] += a*b > 0
        cross = sum(max(0, a*L.cross[i]+b*H.cross[i]-span*x.cross[i]) for i in outside)
        gap = Q(a*L.a+b*H.a-span*x.a+cross, span)
        stats['positive'] += gap > 0
        required = max(required, gap+x.debt)
    assert required >= max(L.debt, H.debt)
    return [x._replace(debt=required) for x in (L, H)]


def run(s, fields, tree=None, cap=2, forest=None):
    k = 3*s
    assert len(fields) == comb(k, 2) and cap >= 2
    # field_size involves large powers. Use a provable smaller bound when enough.
    largest = max(x.bit_length() for pq in fields.values() for x in pq)
    assert min(x for pq in fields.values() for x in pq) >= 0
    assert largest <= comb(k, 2)**2 or largest <= field_size(s)
    y = {e: p-q for e, (p, q) in fields.items()}
    stats = Counter()
    if min(y.values()) < 0:
        return 'entry', stats
    M = 2*sum(y.values())
    if M == 0:
        return 'zero', stats
    Z = [[0]*k for _ in range(k)]
    h = [0]*k
    for (i, j), u in y.items():
        Z[i][j] = Z[j][i] = s*(s-1)*u
        h[i] += s*u
        h[j] += s*u

    def merge(node):
        if isinstance(node, int):
            return {node}, [Record((), 0, (0,)*k, Q(0)),
                            Record((node,), -h[node], tuple(Z[node]), Q(0))]
        A, X = merge(node[0])
        B, Y = merge(node[1])
        assert not A & B
        outside = sorted(set(range(k))-(A | B))
        parts = defaultdict(list)
        for x in X:
            for y in Y:
                cost = x.a+y.a+sum(x.cross[i] for i in y.T)
                z = tuple(u+v for u, v in zip(x.cross, y.cross))
                T = x.T+y.T
                parts[len(T)].append(Record(T, cost, z, x.debt+y.debt))
        records = [p for values in parts.values()
                   for p in compress(values, outside, cap, stats)]
        assert len(records) <= cap*(len(A | B)+1)
        return A | B, records

    if forest is not None:
        bundles = [merge(t) for t in forest]
        assert sorted(i for S, _ in bundles for i in S) == list(range(k))
        def final(rows):
            bill = sum((z.a-z.debt for z in rows), Q(0))
            for x, y in combinations(rows, 2):
                bill += sum(x.cross[i] for i in y.T)
            return M+bill
        stats['final'] = 1
        for _, records in bundles:
            stats['final'] *= len(records)
        return min(final(rows) for rows in product(*(a for _, a in bundles)))/M, stats
    labels, end = merge(twins(Z) if tree is None else tree)
    assert labels == set(range(k))
    return min((M+x.a-x.debt)/M for x in end), stats


def common():
    laws = [{frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
             for x in product(range(2), repeat=3) if sum(x) % 2 == p} for p in range(2)]
    a, b = (encoding(moments(law, 9)[1]) for law in laws)
    assert a == b and run(3, a)[0] == 0
    zero = dict.fromkeys(a, (2**44+1, 2**44+1))
    assert run(3, zero)[0] == 'zero'
    zero[0, 2] = (2**44, 2**44+1)
    assert run(3, zero)[0] == 'entry'
    good, bad, free = (block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2)))
    cases = [(good, 0), (free, Q(1, 16))]
    for scale in (0, 1, 37, 257, 2048):
        frac = Q(1, 2**scale)
        cases.append(([x+frac*(y-x) for x, y in zip(good, bad)], -frac/8))
    for weights, reading in cases:
        Z = {(i, j): weights[int(i >= 5)+int(j >= 5)] for i, j in combinations(range(15), 2)}
        for cancel in (0, 27):
            assert run(5, encoding(Z, cancel))[0] == reading
    return 2*len(cases)


def coupled():
    grid = Grid(5, [(1, 1)]*2, markers=3)
    delta = trade(*grid.markers[:2], *grid.fill[:2])
    tried = Counter()
    for x in product((-1, 0, 1), repeat=2):
        z = pairs(grid.padded(x))
        for step in (-1, 0, 1):
            fields = corner(total((1, z), (step, delta)), 18)
            mass = sum(z.values())//10
            assert sum(p-q for p, q in fields.values()) == 10*mass
            assert sum((v ^ w).bit_count() for e, pq in corner(z, 18).items()
                       for v, w in zip(pq, fields[e])) == 4*abs(step)
            assert run(5, fields, cap=16)[0]*mass == step
            for cap in (2, 4, 8, 16):
                value, stats = run(5, fields, cap=cap)
                assert value*mass <= step
                if value*mass == step:
                    tried[cap] += 1
                    break
            else:
                raise AssertionError('profile cap did not cover fixture')
    return tried


if __name__ == '__main__':
    print('signed block encodings', common(), 'first exact widths', coupled())
