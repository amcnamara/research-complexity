"""Finite tests of incidence, uniform profile weights and the anchor bound."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, ceil


def reshuffle():
    # Color 2 represents an outside degree that cannot be a data role.
    states = sorted(set(permutations((0, 0, 0, 1, 1, 1, 2))))
    good = records = bad = 0
    for size in (3, 5, 6):
        for highs in (1, 2):
            for j in range(7):
                nbr = [(j+i) % 7 for i in range(1, size+1)]
                mat = Counter()
                for x in states:
                    sets = [s for s in combinations(nbr, 3)
                            if all(x[i] < 2 for i in s) and sum(x[i] for i in s) == highs]
                    if not sets:
                        bad += 1
                        continue
                    good += 1
                    for s in sets:
                        for u in combinations(s, highs):
                            y = list(x)
                            for k in s:
                                y[k] = int(k in u)
                            mat[x, tuple(y)] += F(1, len(sets)*comb(3, highs))
                            records += 1
                for (x, y), p in mat.items():
                    assert p == mat[y, x]
                assert sum(mat.values()) == len(set(x for x, y in mat))
    print("good, aborted profiles, transition records", good, bad, records)


def flags():
    # Two threshold groups, one live bit per group, independent fillings.
    records = 0
    for b in (4, 6):
        for x in product([0, 1], repeat=2):
            paths = defaultdict(Counter)
            one = [(u, set(c)) for u in range(b)
                   for c in combinations([v for v in range(b) if v != u], b//2)]
            for (i, s), (j, t) in product(one, repeat=2):
                a = frozenset(s | ({i} if x[0] else set()))
                d = frozenset(t | ({j} if x[1] else set()))
                assert len(a)+len(d) == b+sum(x)
                paths[a, d][i, j] += 1
                records += 1
            for (a, d), placements in paths.items():
                expected = {(i, j) for i, j in product(range(b), repeat=2)
                            if (i in a) == bool(x[0]) and (j in d) == bool(x[1])}
                assert set(placements) == expected and set(placements.values()) == {1}
    print("conditional live-position records", records)


def bank(v, delta, density):
    # Stress test a prescribed core. The deficits here test row arithmetic
    # only, without needing a graph realization of every deficit vector.
    k = (v+1)//2
    p = k+23
    z = v-p
    t = ceil(16/delta)
    sizes = [z*(i+1)//t - z*i//t for i in range(t)]
    assert min(sizes) > 0 and sum(sizes) == z
    n = comb(v, 2)
    w = ceil(n*density)
    core = comb(p, 2)-197
    internal = comb(z, 2)-sum(comb(s, 2) for s in sizes)
    X = w-core-internal
    rho = F(X, p*z)
    q = int(rho*t)
    assert 0 < q < t-1
    # Two reserved singleton rows per group, going to the next q groups.
    special = [sum((sizes+sizes)[i+1:i+1+q]) for i in range(t)]
    assert all(abs(s-F(q*z, t)) < 1 for s in special)
    assert 2*sum(special) == 2*q*z
    h, residue = divmod(X-2*q*z, p-2*t)
    D = p-1+h
    W = ceil(delta*z/4)
    assert h >= 2*W and h+2*W <= z
    # Exactly half of twelve leaves are high, so their base degrees differ
    # by one before compensation. All nondesignated data are already fixed.
    loss = [6] + [18 - i%2 for i in range(12)] + [22]*5 + [17]*4
    assert sum(loss) == 394
    base = [p-1-i for i in loss]
    quota = [h] + [h+18]*12 + [h]*9
    data_end = len(quota)
    base.extend([p-1]*(p-2*t-len(base)))
    slot = len(quota)+W
    quota.extend(h+i for i in range(-W, W+1))
    quota.extend([h]*(p//8)+[h+1]*(p//8))
    change, rem = divmod(X-2*q*z-sum(quota), len(base)-len(quota))
    quota.extend([change+1]*rem+[change]*(len(base)-len(quota)-rem))
    assert sum(quota) == X-2*q*z and 0 <= residue < p-2*t
    assert len(base) == len(quota)
    assert all(base[i]+quota[i] == D+(i-1)%2 for i in range(1, 13))
    assert max(quota) <= z and min(quota) >= 0
    # Cyclic placement gives those exact column totals for any row order.
    a, b = divmod(sum(quota), z)
    spare_hist = Counter()
    start = 0
    for size in sizes:
        top = min(max(0, b-start), size)
        spare_hist[z-size+2*q+a+1] += top
        spare_hist[z-size+2*q+a] += size-top
        start += size
    hist = Counter([base[i]+quota[i] for i in range(len(base))])
    hist.update([p-1+x for x in special]*2)
    hist += spare_hist
    assert sum(hist.values()) == v and sum(x*c for x, c in hist.items()) == 2*w
    assert min(hist) >= D-W and max(hist) <= D+W
    assert min(hist[D], hist[D+1]) >= p//8 and data_end < slot
    old = base[0]+quota[0]
    for target in hist:
        j = slot+target-D
        inc = target-old
        assert base[j]+quota[j] == target
        assert base[0]+quota[0]+inc == target and base[j]+quota[j]-inc == old
        assert 0 <= quota[0]+inc <= z and 0 <= quota[j]-inc <= z
    return len(hist)


def anchors():
    # Tiny inputs with a designated triangle. V=6, K=3.
    v, k = 6, 3
    Q = set(combinations(range(k), 2))
    rest = sorted(set(combinations(range(v), 2))-Q)
    count = 0
    for mask in range(1 << len(rest)):
        Y = Q | {e for i, e in enumerate(rest) if (mask >> i) & 1}
        degrees = [sum(i in e for e in Y) for i in range(v)]
        if min(degrees) < k-1:
            assert degrees.index(min(degrees)) not in range(k)
            continue
        for j in range(k):
            anchor = min((i for i in range(k) if i != j), key=degrees.__getitem__)
            S = {i for i in range(v) if i != j and
                 (i == anchor or tuple(sorted((anchor, i))) in Y)}
            assert len(S) == degrees[anchor] and set(range(k))-{j} <= S
            missing = sum(tuple(sorted((i, j))) not in Y for i in S)
            assert missing*(k-1) <= 2*len(Y)-v*(k-1)
            count += 1
    print("degree and anchor tests", count)


if __name__ == "__main__":
    reshuffle()
    flags()
    anchors()
    sizes = [bank(v, delta, density)
             for v in (60000, 60001, 130000, 130001)
             for delta in (F(1, 8), F(1, 32), F(1, 64))
             for density in (F(1, 2)+delta, F(13, 20))]
    print("layouts, distinct degree swaps", len(sizes), sum(sizes))
