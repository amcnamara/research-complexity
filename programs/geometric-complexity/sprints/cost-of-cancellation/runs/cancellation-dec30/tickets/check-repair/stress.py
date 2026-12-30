"""Finite checks of row normalization, conditioning and listed changes.
Uses only the standard library. Run with python3 -B stress.py.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import fsum, log, log2


def l1(a, b):
    return sum(abs(u-v) for u, v in zip(a, b, strict=True))


def mean(rows):
    rows = list(rows)
    return tuple(Q(sum(col), len(rows)) for col in zip(*rows, strict=True))


def js(a, b):
    # Only information comparisons use floating arithmetic.
    return fsum(float(u)*log(float(2*u/(u+v)))/2 for x, y in ((a, b), (b, a))
                for u, v in zip(x, y) if u)


def entropy_test(k):
    # R0 is the binary hull. A is a sum of pair segments directed from
    # the anchor to first labels. Its optimizer at -e_h is allowed to tie.
    n = 8*k+1
    M = (1 << (10*n))*n*(n*(n+1)//2)
    bits = list(product((0, 1), repeat=k))
    disjoint = [(x, y) for x in bits for y in bits if not any(a*b for a, b in zip(x, y))]
    weights = (0, 5, 21, Q(1, 9), 2)
    B = 2+2*k

    @cache
    def loss(y):
        # Pairs (1,2), (3,4), ... . The extra label is 2k+1.
        return Q(4*k+1+sum((4*i+1)*v for i, v in enumerate(y)), M) + sum(
            d*v for d, v in zip(weights, y))

    @cache
    def rho(y):
        return 1/(1+loss(y))

    @cache
    def column(x, j):
        # j=-1 is the centre. Split the common shift across two slots,
        # using a column-dependent proportion, identically for every mark.
        split = Q(1+sum(x), 2+k)
        col = [split, 1-split]
        for i, v in enumerate(x):
            share = Q(1+v, k+sum(x))
            if j == -1:
                col.extend((share, share+(k-2)*v))
            elif x[j]:
                col.extend((int(i == j), (k-1)*v*int(i != j)))
            else:
                col.extend((share, share+(k-1)*v))
        return col

    @cache
    def pay(x, y, j):
        # An exact factorization of the TEST SUBMATRIX, in normalized units.
        row = [loss(y), loss(y)]+[w for b in y for w in (1-b, b)]
        ans = tuple(rho(y)*u*v for u, v in zip(row, column(x, j), strict=True))
        hit = sum(a*b for a, b in zip(x, y))
        excess = (k-2)*hit if j == -1 else (k-1)*hit-k*x[j]*y[j]
        assert min(ans) >= 0 and sum(ans) == 1+rho(y)*excess
        return ans

    for x, y, j in product(bits, bits, range(-1, k)):
        pay(x, y, j)

    def chance(x, y):
        return Q(2**(k-sum(x)-sum(y)), 4**k)

    def force(x, y, j, a, b):
        return x[:j]+(a,)+x[j+1:], y[:j]+(b,)+y[j+1:]

    def rectangle(table):
        return all(a*d == b*c for a, b, c, d in zip(*table))

    all_info = 0
    bad, trials = 0, 0
    for j in range(k):
        # Check why averaging over other coordinates before exposing
        # their independent side selectors can lose the rectangle identity.
        uncontrolled = []
        for a, b in product((0, 1), repeat=2):
            rows = [(chance(x, y), pay(*force(x, y, j, a, b), j)) for x, y in disjoint]
            uncontrolled.append([sum(prob*p[i] for prob, p in rows) for i in range(B)])
        bad += not rectangle(uncontrolled)
        for selector in product((0, 1), repeat=k-1):
            other = []
            for free in product((0, 1), repeat=k-1):
                x = tuple(a*b for a, b in zip(selector, free))
                y = tuple(a-b for a, b in zip(free, x))
                other.append((x[:j]+(0,)+x[j:], y[:j]+(0,)+y[j:]))

            def at(a, b, mark):
                return mean(pay(*force(x, y, j, a, b), mark) for x, y in other)

            q0, q1, q2, q3 = [at(a, b, j) for a, b in product((0, 1), repeat=2)]
            p0, p1, p2 = [at(a, b, -1) for a, b in [(0, 0), (0, 1), (1, 0)]]
            assert rectangle([q0, q1, q2, q3])
            deficit = 1-sum(q3)
            assert deficit == sum(rho(force(x, y, j, 1, 1)[1]) for x, y in other)/len(other)
            info = (js(p0, p1)+js(p0, p2))/2
            motion = (l1(q1, p1)+l1(q2, p2))/2
            assert float(deficit/4) <= 4*info+4*float(motion)+1e-12
            all_info += info/2**(k-1)
            trials += 1
    assert bad and all_info <= log(B)+1e-12
    lhs = sum(chance(x, y)*sum(y)*rho(y) for x, y in disjoint)/k
    motion = sum(chance(x, y)*l1(pay(x, y, j), pay(x, y, -1))/2
                 for x, y in disjoint for j in range(k))/k
    assert float(lhs) <= 4*all_info/k+16*float(motion)+1e-12
    # Independently audit the parent minimum, even when the centre in
    # some slots is below all the endpoints.
    checks = 0
    for t in range(1, k+1):
        for J in combinations(range(k), t):
            for x in bits:
                lo = [min(col) for col in zip(*(column(x, j) for j in J))]
                for y in bits:
                    row = [loss(y), loss(y)]+[w for b in y for w in (1-b, b)]
                    kept = rho(y)*sum(a*b for a, b in zip(lo, row))
                    hit = [i for i in range(k) if x[i]*y[i]]
                    if not hit:
                        assert 0 <= 1-kept <= sum(l1(pay(x, y, j), pay(x, y, -1))/2 for j in J)
                    elif len(hit) == 1 and hit[0] in J:
                        assert kept <= 1-rho(y)
                    else:
                        continue
                    checks += 1
    print("information", k, "conditioned", trials, "failed without selectors", bad,
          "minimum checks", checks)


def partition(n):
    size = int(log2(n))
    return [range(start, min(start+size, n+1)) for start in range(1, n+1, size)]


def fractional(n):
    # Local block laws need no joint extension to all pairs. For different
    # blocks the capacities below are chosen without using the marginals.
    labels = range(1, n+1)
    blocks = partition(n)
    cuts = [{i for i in labels if (i*r+1) % 11 < 7} for r in range(1, 11)]
    C = {(i, j): Q((i+j) % 5, 4) for i, j in product(labels, repeat=2)}
    for e in blocks:
        masks = [set(e[::2]), set(e[1:]), set(e[:1])]
        for i, j in product(e, repeat=2):
            C[i, j] = Q(sum(i in s and j in s for s in masks), 3)
    singles = {i: Q(max(0, sum(C[i, j] for j in labels)-2*C[i, i]), n) for i in labels}
    assert all(0 <= x <= 1 for x in singles.values())
    for Y in cuts:
        support = sum(-n*singles[i]+sum(C[i, j] for j in labels if j not in Y) for i in Y)
        block_total = 0
        for e in blocks:
            a = Y.intersection(e)
            term = sum(2*C[i, i]-sum(C[i, j] for j in a) for i in a)
            assert term <= 1
            block_total += term
        assert support <= block_total <= len(blocks)
    return len(cuts)


def geometry(k):
    # s=m=n-1. Vary the one-label core, the pool, and an old optimizer
    # in the segment [0,1] on pair (1,2), while keeping the split fixed.
    n = 8*k+1
    M = (1 << (10*n))*n*(n*(n+1)//2+1)
    labels = range(1, n+1)
    blocks = partition(n)
    pairs = list(combinations(labels, 2))
    prices = [((i+3*j) % 7)-3 for i, j in pairs]
    extra = list(range(6, k+3))
    old = (0, Q(1, 2), 1)
    witnesses, apex_witnesses = {}, {}
    count = bounds = 0
    moves = {}
    for i in (1, n):
        for a, b in combinations((2, 3, 4, 5), 2):
            X = {i, a, b, *extra}
            assert len(X) == k
            singles = tuple(M*(k-2)//n*int(u in X) for u in labels)
            cap = tuple(M*int(u in X and v in X) for u, v in pairs)
            for e in blocks:
                for mask in product((0, 1), repeat=len(e)):
                    J = {j for j, bit in zip(e, mask) if bit}
                    # Maximize over the independent pair intervals.
                    val = -n*sum(singles[j-1] for j in J)
                    val += sum(c*abs(int(u in J)-int(v in J)) for c, (u, v) in zip(cap, pairs))
                    r = len(X & J)
                    assert val == M*(2*r-r*r) <= M
                    bounds += 1
            for h in [j for j in labels if j not in X][:3]:
                pool = set(labels)-{h}
                assert X <= pool and pool-{i} | {h} == set(labels)-{i}
                for shift in old:
                    for mark in (0, i):
                        d = tuple(c*(int(u == mark)-int(v == mark)) for c, (u, v) in zip(cap, pairs))
                        target = tuple(1+x for x in singles) + tuple(
                            1+x+shift*((u, v) == (1, 2)) for x, (u, v) in zip(d, pairs))
                        # Alternative with apex zero can have the SAME sum
                        # at several distinct anchors. The anchor is discarded.
                        witness = (frozenset(X), shift, mark)
                        assert witnesses.setdefault(target, witness) == witness
                        # The pinned construction instead has one apex per
                        # anchor and restores the removed incident pairs.
                        corrected = tuple((j != h)+singles[j-1] for j in labels) + tuple(
                            (h not in pair)+(h in pair)+x+shift*(pair == (1, 2))
                            for x, pair in zip(d, pairs))
                        translated = tuple(x-int(j == h) for j, x in enumerate(target, 1))
                        assert translated == corrected
                        assert apex_witnesses.setdefault(translated, (h, witness)) == (h, witness)
                        count += 1
                        paid = tuple(z for w, c, x in zip(prices, cap, d)
                                     for z in (max(w, 0)*(c-x), max(-w, 0)*(c+x)))
                        assert min(paid) >= 0
                        if not mark:
                            centre = paid
                        else:
                            diff = tuple(x-y for x, y in zip(paid, centre))
                            key = i, a, b, h, shift
                            moves[key] = d, diff
    mixed = 0
    for i in (1, n):
        # Four different centres and several different old optimizers.
        cycle = [(2, 3), (4, 5), (2, 4), (3, 5)]
        chosen = []
        for r, (a, b) in enumerate(cycle):
            choices = [d for (u, j, l, h, s), d in moves.items()
                       if (u, j, l, s) == (i, a, b, old[r % 3])]
            chosen.append(choices[r % len(choices)])
        for weights in [(1, 1, -1, -1), (Q(-5, 7), 0, Q(3, 2), -4), (1, 0, 0, 0)]:
            def combine(pos):
                return [sum(a*x for a, x in zip(weights, coord))
                        for coord in zip(*(v[pos] for v in chosen))]
            delta, payment = combine(0), combine(1)
            assert sum(map(abs, payment)) == sum(abs(w*d) for w, d in zip(prices, delta))
            if weights[1]:
                assert not any(delta) and not any(payment)
            mixed += 1
    print("geometry", k, "images", count, "zero-apex columns", len(witnesses),
          "label-apex columns", len(apex_witnesses), "interval bounds", bounds,
          "signed mixtures", mixed, "fractional cuts", fractional(n))


def interval_order():
    # Failing control. Drop the interval order after eliminating its point.
    # Singles zero. Orient full transfers from 1 and n to every other label.
    n = 25
    Y = {1, n}
    blocks = partition(n)
    pairs = list(combinations(range(1, n+1), 2))

    def coefficient(J, ij):
        return int(ij[0] in J)-int(ij[1] in J)

    def ends(ij):
        if ij == (1, n):
            return n, -n  # forbidden reversed interval
        return (coefficient(Y, ij),)*2

    def value(J):
        return sum(coefficient(J, p)*ends(p)[coefficient(J, p) > 0] for p in pairs)

    assert all(ends(p)[0] >= -1 and ends(p)[1] <= 1 for p in pairs)
    for e in blocks:
        for mask in product((0, 1), repeat=len(e)):
            assert value({j for j, bit in zip(e, mask) if bit}) <= 0
    assert value(Y) == 2*(n-2) > len(blocks)
    print("omitted order", value(Y), "true upper bound", len(blocks))


if __name__ == "__main__":
    for k in (3, 4):
        entropy_test(k)
    for k in (3, 4, 5):
        geometry(k)
    interval_order()
