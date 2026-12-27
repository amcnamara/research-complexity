"""Exact leaf probabilities and checks of the single-pair trigger."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from unittest.mock import patch

import levels as L
from encoding import control


# Four artificial orbits with repeated queries and a varying common answer.
group = (0, 0, 1, 1, 1, 2, 2, 2, 3, 3)
members = tuple(tuple(i for i, z in enumerate(group) if z == a) for a in range(4))


def run(f, rank):
    log = []

    def read(i):
        log.append(i)
        return f[i]

    bit = read(rank % 2)
    idx = 1+bit
    common = bit ^ read(members[idx][rank % 3])
    if rank == 0:
        return common, log
    first = read(9)
    x = read(9 if rank % 3 == 0 else 8)
    if x != first:
        return common ^ 1, log
    a = members[2-bit]
    y = read(a[(rank+first) % 3])
    if rank % 2 == 0:
        return common, log
    z = read(a[(rank+first+1) % 3])
    return common ^ (z != y), log


def leaf_test():
    pinned = defaultdict(list)
    for b in product((0, 1), repeat=4):
        f = tuple(b[a] for a in group)
        c, log = run(f, 0)
        assert all(run(f, r)[0] == c for r in range(12))
        key = tuple(sorted({(group[i], f[i]) for i in log}))
        pinned[c, key].append(f)
    seen = set()
    for (c, key), tables in pinned.items():
        pins = dict(key)
        free = [i for i, a in enumerate(group) if a not in pins]
        assert len(tables) == 1 << (4-len(pins))
        for rank in range(12):
            keep = bill = 0
            for f in tables:
                _, log = run(f, rank)
                queried = set(log).intersection(free)
                s = len(queried)-len({group[i] for i in queried})
                seen.add(s)
                keep += Q(1, 1 << s)
                bill += len(log)
            assert 4*(len(tables)-keep) <= bill
            consistent = changed = 0
            for bits in product((0, 1), repeat=len(free)):
                g = [pins.get(z, 0) for z in group]
                for i, val in zip(free, bits):
                    g[i] = val
                out, log = run(g, rank)
                ok = all(len({g[i] for i in log if group[i] == a}) <= 1 for a in range(4))
                assert not ok or out == c
                consistent += int(ok)
                changed += int(out != c)
            assert Q(consistent, 1 << len(free)) == keep/len(tables)
            assert 4*Q(changed, 1 << len(free)) <= Q(bill, len(tables))
    assert seen == {0, 1, 2}
    return len(pinned)*12


def corrections():
    # Jensen applies before flooring. Flooring alone can reverse the inequality.
    rows = [[2, 2, 4, 4], [0]]
    fine = L.single_units(12, 12, 16)
    coarse = L.average_smaller(rows, 12, 16, L.single_units)
    assert fine == 8 and coarse == Q(15, 2)
    for row in product(range(6), repeat=4):
        for last in (0, 1, 5):
            y = L.single_units(sum(row)+last, 12, 16)
            z = L.average_smaller([row, [last]], 12, 16, L.single_units)
            assert y-z <= 1
    ell = 9
    M = 4**ell
    K = M*M
    data = [[0]*k for a, k in L.layout(ell)]
    assert L.threshold(ell, ell, data, True) == K
    data[-1][0] = 9*M*L.repetition(ell)**2
    assert L.threshold(ell, ell, data, True) == 2*L.single_units(9, M, K)-K


def routing():
    with patch.object(L, "FIRST", 0), patch.object(L, "repetition", lambda ell: 1), \
         patch.object(L, "gap", lambda ell: 1), patch.object(L, "base", lambda n: (2, 1)):
        need = L.bits(1, 2, 2)
        block = 1 << (4+need)
        with patch.object(L, "design", lambda u, cap: (4*block, (1, need))):
            for digit, coin, table in product(range(2), range(16), ("flip", "zero", "invariant")):
                j = L.level(1, digit)
                reference = list(L.addresses(2, 1, j, 0))[2:]
                assert reference[:2] == [1, 8]
                for adaptive in (False, True):
                    log = []

                    def source(u, x):
                        log.append(x)
                        if table == "flip":
                            return x == 1
                        return table == "invariant" and x in (1, 8)

                    bit = L.evaluate_rank(2, coin*2+digit, source, adaptive=adaptive, single=True)
                    assert bit == int(table == "flip" and coin < 8)
                    assert log == (reference[:2] if adaptive and table != "flip" else reference)
    for w in permutations(range(1, 8)):
        log = []

        def invariant(u, x):
            log.append(x)
            return x.bit_count() & 1

        assert not L.evaluate(7, control["path"](w), invariant, adaptive=True, single=True)
        assert len(log) <= 2


if __name__ == "__main__":
    corrections()
    routing()
    print(f"{leaf_test()} cylinder/rank pairs, rounding reversal, 3888 arrays,"
          " both modes on a reduced walk and all 5040 invariant fallback orders")
