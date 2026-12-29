"""Finite controls for shared signed corrections on one residual test."""
from collections import Counter
from itertools import combinations, product
from math import comb


def subsets(s, k=None):
    return [frozenset(r) for j in range(len(s)+1) if k is None or j == k
            for r in combinations(sorted(s), j)]


def routed():
    # T, L, R, h0, h1, e0, e1 are basis vectors. The two-column
    # control h0, h1 has target h0+h1. L and R are one-bit toys.
    t, l, r, a, b, u, v = (1 << i for i in range(7))
    columns = [u, v, t ^ l ^ u, t ^ l ^ v, l, r, t ^ r, a ^ u, b ^ v, t ^ a ^ b]
    count = Counter()
    for z in product((0, 1), repeat=len(columns)):
        span = {0}
        for c, y in zip(columns, z):
            if y:
                span |= {word ^ c for word in span}
        x0, x1, y0, y1, left, right, tail, p0, p1, pivot = z
        if tail and not (p0 or p1 or pivot):
            assert (t in span) == (right or left and (x0 and y0 or x1 and y1))
            count["intersection"] += 1
        if not (tail or y0 or y1) and p0 and p1 and pivot:
            assert (t in span) == (x0 and x1)
            count["hard_mode"] += 1
        count["all"] += 1
    return dict(count)


def rectangle():
    counts = Counter()
    for d in range(1, 6):
        for q in range(d+1):
            E = frozenset(range(q))
            # Use d further state-A bits. They are all off in the
            # transcript matrix. Enabling them all gives a legal negative.
            a = 2*d
            for j in subsets(E):
                y = E - j
                pad = a-len(j)-len(y)
                assert pad >= 0 and not j & y
                assert pad+len(y)+len(j)+d == a+d
                counts["diagonal"] += 1
                for i in subsets(E):
                    if len(i) < len(j) or i == j:
                        continue
                    assert i & y and a <= pad+len(y)+len(i) <= a+d
                    counts["positive_cross"] += 1
                if not j:
                    for k in E:
                        assert {k} & y and a <= pad+len(y)+1 <= a+d
                        counts["pivotal"] += 1
    return dict(counts)


def overlap():
    n = 12
    count = Counter()
    for d in range(1, 7):
        pool = set(range(n))
        states = subsets(pool, d)
        # Assign one of two port names to each selected block adaptively.
        def rename(z):
            return {(i, sum(j < i for j in z) % 2) for i in z}
        sample = states[::max(1, len(states)//9)]
        for a in sample:
            for u in range(1, d+1):
                near = sum(len(rename(a) & rename(b)) >= u for b in states)
                assert near*n**u <= len(states)*comb(d, u)*d**u
                count["bounds"] += 1
                count["pairs"] += len(states)
    return dict(count)


def receiver():
    counts = Counter()
    for P in range(2, 12):
        for w in range(1, P+1):
            for v in range(P+1):
                j = v//w
                for sign, minus, plus, residual in product((0, 1), repeat=4):
                    if sign and not plus or not sign and minus:
                        continue
                    if not minus and plus and sign != residual:
                        continue
                    def wire(y):
                        return v+w*y >= (j+1)*w
                    assert (wire(minus) or (wire(plus) and residual)) == sign
                    counts["joint"] += 1
    return dict(counts)


def correction():
    # No verification of hardness. A monotone extension with mixed
    # signs on the input rails via full signed Shannon gates.
    counts = Counter()
    for n in range(2, 7):
        cube = subsets(set(range(n)))
        def f(x):
            return (any({i, i+1} <= x for i in range(n-1)) or {0, n-1} <= x)
        for width in range(1, n+2):
            for base in range(n+2-width):
                d = width-1
                for x in cube:
                    if not base <= len(x) <= base+d:
                        continue
                    gates = {}
                    for s in reversed(cube):
                        if len(s) > d:
                            continue
                        def lit(i):
                            if i in s:
                                return False
                            if len(s) == d:
                                return len(x - s - {i}) >= base
                            return gates[s | {i}]
                        # A term for the set tt uses positive variables in tt
                        # and negative literals on the complement.
                        gates[s] = any(tt <= (x | s) and f(tt) and
                                       all(lit(i) for i in range(n) if i not in tt)
                                       for tt in cube)
                        if (f(x) and not s & x) or (not f(x) and s <= x):
                            assert gates[s] == f(x)
                            counts["demands"] += 1
                        counts["gates"] += 1
    return dict(counts)


if __name__ == "__main__":
    for task in (routed, rectangle, overlap, receiver, correction):
        print(task.__name__, task())
