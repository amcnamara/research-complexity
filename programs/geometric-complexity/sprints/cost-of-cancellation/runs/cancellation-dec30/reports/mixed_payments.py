"""Finite structural checks on moment words, GP projections and nonnegative rows."""
from itertools import combinations, product
from math import comb
from random import Random


def check_gp():
    checked = 0
    for n, a in ((2, 4), (3, 2), (4, 2)):
        words = list(product(range(n), repeat=a))
        projections = []
        for d in range(1, a+1):
            for I in combinations(range(a), d):
                for vals in product(range(1, n), repeat=d):
                    buckets = [0] * (1 << d)
                    for j, w in enumerate(words):
                        if all(w[i] <= q for i, q in zip(I, vals)):
                            key = sum((w[i] == q) << r for r, (i, q) in enumerate(zip(I, vals)))
                            buckets[key] |= 1 << j
                    projections.append((d, buckets))
        for mask in range(1, 1 << len(words)):
            k = max((d for d, b in projections if all(mask & s for s in b)), default=0)
            assert mask.bit_count() <= sum(comb(a, i)*(n-1)**i for i in range(k+1))
            checked += 1
    return checked


def check_chart():
    # Use two rows and columns. A bank can be reassigned on the other block.
    charts = tests = ties = 0
    for L, h in ((1, 2), (2, 1)):
        N = 2**L
        C = 2*h*L*2 + L + 2
        M = 4*N + 1
        for start in range(0, 2, h):
            for data in product(range(-1, N), repeat=2*h):
                q = [-1]*4
                q[2*start:2*(start+h)] = data
                allowed = {i for i in range(4) if q[i] >= 0}
                def bit(i, j, l):
                    return (max(0, q[2*i+j]) >> l) & 1
                records = []
                for word in product(range(2), repeat=4+h*L):
                    x, y, z = word[:2], word[2:4], word[4:]
                    xy = tuple(a*b for a in x for b in y)
                    gate = ((sum(x)-sum(y))**2 + x[0]*x[1] + y[0]*y[1]
                            + sum(xy[e] for e in range(4) if e not in allowed))
                    loss = C * gate
                    for u in range(h):
                        i = start+u
                        for l in range(L):
                            v = z[u*L+l]
                            loss += v*(3-2*x[i]) + sum(
                                bit(i, j, l)*(x[i]-2*v)*y[j] for j in range(2))
                    assert loss >= 0
                    if loss == 0:
                        if any(word):
                            e = xy.index(1)
                            assert e in allowed
                            assert sum(v << (l % L) for l, v in enumerate(z)) == q[e]
                    records.append((loss, xy, sum(v << (l % L) for l, v in enumerate(z))))
                assert sum(d == 0 for d, _, _ in records) == len(allowed)+1
                charts += 1
                for A in product(range(N), repeat=4):
                    target = [(sum(c*b for c, b in zip(A, xy)) - v - M*d, xy)
                              for d, xy, v in records]
                    value = max(z for z, _ in target)
                    labels = {xy.index(1) if any(xy) else -1 for z, xy in target if z == value}
                    model = {-1: 0}
                    for e in range(4):
                        i, j = divmod(e, 2)
                        price = 2*M*C + A[e] - M*(C*(e not in allowed) + max(q[e], 0).bit_count())
                        model[e] = price - 2*M*C + sum((M - (1 << l))*bit(start+i%h, j, l)
                                                        for l in range(L))
                    assert value == max(model.values())
                    assert labels == {e for e, z in model.items() if z == value}
                    if all(A[e] <= q[e] for e in allowed):
                        assert labels == {-1} | {e for e in allowed if A[e] == q[e]}
                    tests += 1
                    ties += len(labels) > 1
    return charts, tests, ties


def check_rows():
    rng = Random(173002)
    comparisons = exceptions = discarded = 0
    for B, h in ((13, 0), (21, 1), (48, 2), (64, 3)):
        for _ in range(20):
            U = [[rng.randrange(4) for _ in range(B)] for _ in range(8)]
            D = [[rng.randrange(6) for _ in range(B)] for _ in range(96)]
            for a in D:
                for i in rng.sample(range(B), h):
                    a[i] = -1
            def visit(rows, cells):
                nonlocal comparisons, exceptions, discarded
                if len(cells) <= h:
                    return
                q = {i: sorted(a[i] for a in rows)[(len(rows)-1)//4] for i in cells}
                for u in U:
                    bad = {i for i in cells if u[i]+q[i] < 0}
                    assert len(bad) <= 4*h
                    exceptions += len(bad)
                    for a in rows:
                        assert sum(u[i]+a[i] < 0 for i in cells) <= h
                        for i in cells:
                            if i not in bad and a[i] >= q[i]:
                                assert (max(0, u[i]+a[i]) == 0) == (a[i] == q[i] and u[i]+q[i] == 0)
                                comparisons += 1
                groups = {}
                kept = 0
                for a in rows:
                    low = tuple(i for i in cells if a[i] < q[i])
                    equal = tuple(i for i in cells if a[i] == q[i])
                    if len(low)*2 <= len(cells):
                        groups.setdefault((low, equal), []).append(a)
                        kept += 1
                assert 2*kept >= len(rows)
                discarded += len(rows)-kept
                for (low, _), sub in groups.items():
                    visit(sub, low)
            visit(D, tuple(range(B)))
    return comparisons, exceptions, discarded


if __name__ == "__main__":
    print("GP families", check_gp())
    print("charts, arrays with charts, ties", check_chart())
    print("row readings, exceptions, discarded", check_rows())
