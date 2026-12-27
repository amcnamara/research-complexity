"""Finite signed recurrence for the fixed sentence in direct_test.py.

Test three sizes with free unary P and binary R, and a fourth with R full.
The control column deletes just the sign in the change of maximum.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import factorial, prod

from direct_test import all_orders, unequal


# A vertex record consists of the old maximum bit, port states
# (first out, first in, second out, second in), capped column size and
# the mask of traversals that meet the local outgoing condition.
def odd(a):
    return a[1].count(2) % 2


def add(table, key, x, y):
    a, b = table.get(key, (0, 0))
    table[key] = a+x, b+y


def predecessors(w, j, m):
    # Previous unprocessed interval [j,m) is sorted. Put one distinct
    # first record at j, leaving the rest sorted for the new interval.
    for h in range(j, m):
        if h == j or w[h] != w[h-1]:
            inversions = odd(w[h])*sum(odd(r) for r in w[j:h])
            yield w[:j] + (w[h],) + w[j:h] + w[h+1:], (-1)**inversions


def change_maximum(table):
    out = {}
    for (w, size), (signed, loose) in table.items():
        new = (1,) + w[-1][1:]
        if len(w) == 1:
            add(out, ((new,), size), signed, loose)
            continue
        # The old segment is sorted with its unique flag at the end.
        # Restore the flagged record to EACH legal label in the sorted
        # unflagged prefix. Its sign uses the updated ports.
        assert w[-2][0] == 1 and not w[-1][0]
        r = (0,) + w[-2][1:]
        rest = w[:-2]
        for h in range(len(rest)+1):
            if h and rest[h-1] > r:
                continue
            if h < len(rest) and rest[h] < r:
                continue
            key = rest[:h] + (r,) + rest[h:] + (new,), size
            sign = (-1)**(odd(r)*sum(odd(a) for a in rest[h:]))
            add(out, key, signed*sign, loose)
    return out


@lru_cache(None)
def choices(a, b, needed, left, last_a):
    # Port trits 0, 1, 2 stand for absent, ordinary and marked.
    candidates = []
    for f, r in product(range(3), repeat=2):
        if (f and (a[0] or b[1])) or (r and (a[1] or b[0])):
            continue
        if not 0 <= needed - bool(f) - bool(r) <= 2*left:
            continue
        x = (a[0] or f, a[1] or r)
        y = (b[0] or r, b[1] or f)
        if any(1 in z and 2 in z for z in (x, y)):
            continue
        if (last_a and x.count(2) == 1) or (not left and y.count(2) == 1):
            continue
        candidates.append((x, y, f, r))
    return candidates


@lru_cache(5000)
def diagrams(n, m, j, ports):
    left = n*(n-1)//2 - (m*(m-1)//2 + j+1)
    old = [(x, h) for x, row in enumerate(ports)
           for h, t in enumerate(row) if t == 2]
    opts = []
    for i in (0, 2):
        need = n-1 - sum(bool(a[i]) for a in ports)
        opts.append(choices(ports[j][i:i+2], ports[m][i:i+2], need, left, m+1 == n))
    cases = []
    for pair in product(*opts):
        a, b, f, r = zip(*pair)
        fw = bool(f[0]) + 2*bool(f[1])
        rv = bool(r[0]) + 2*bool(r[1])
        extra = []
        for i in range(2):
            if f[i] == 2:
                extra.extend(((j, 2*i), (m, 2*i+1)))
            if r[i] == 2:
                extra.extend(((m, 2*i), (j, 2*i+1)))
        flips = len(extra)//2
        flips += sum(t > u for t in old for u in extra)
        flips += sum(t > u for h, t in enumerate(extra) for u in extra[h+1:])
        cases.append((sum(a, ()), sum(b, ()), fw, rv, (-1)**flips))
    return cases


def expose(n, m, j, table):
    out = {}
    ordinary = list(product((0, 1), repeat=2)) if n < 4 else [(1, 1)]
    for (w, size), (signed, loose) in table.items():
        if not signed and not loose:
            continue
        for y, lookup in predecessors(w, j, m):
            a, b = y[j], y[m]
            for x, z, fw, rv, delta in diagrams(n, m, j, tuple(t[1] for t in y)):
                for u, v in ordinary:
                    # R(j,m) = u and R(m,j) = v. The order always runs
                    # j to m, and its successor does so iff a is flagged.
                    aa = (a[0], x, min(2, a[2]+v), a[3] | (fw if u else 0))
                    if j and aa < y[j-1]:
                        continue
                    bb = (0, z, min(2, b[2]+u), b[3] | (rv if a[0] and u else 0))
                    key = y[:j] + (aa,) + y[j+1:m] + (bb,), size+u+v
                    add(out, key, signed*lookup*delta, loose*lookup*delta)
    return out


def compare(n):
    assert n in (1, 2, 3, 4)
    table = {((), 0): (1, 1)}
    for m in range(n):
        diag = (0, 1) if n < 4 else (1,)
        table = {(w+((0, (0, 0, 0, 0), a, 0),), d+a): val
                 for (w, d), val in table.items() for a in diag}
        for j in range(m):
            table = expose(n, m, j, table)
        table = change_maximum(table)
    good, bad = Counter(), Counter()
    for (w, size), (signed, loose) in table.items():
        assert sum(r[0] for r in w) == 1 and w == tuple(sorted(w))
        assert not any(odd(r) for r in w)
        copies = factorial(n)//prod(factorial(t) for t in Counter(w).values())
        for p in range(1 << n):
            # P only occurs at the final test. Sum all its assignments.
            selected = [r[3] for h, r in enumerate(w) if (p >> h) & 1 and r[2] == 2]
            key = size, sum(x & 1 for x in selected) == 1, sum(x >> 1 for x in selected) == 1
            good[key] += copies*signed
            bad[key] += copies*loose
    fixed, total = all_orders(n)
    assert good == total
    assert all(a % factorial(n) == 0 for a in good.values())
    assert Counter({k: a//factorial(n) for k, a in good.items()}) == fixed
    print("all-order signed pairs, missing flag sign", unequal(good), unequal(bad))
    if n == 4:
        assert good != bad


if __name__ == "__main__":
    for size in (1, 2, 3, 4):
        compare(size)
