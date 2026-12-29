"""Reconstruct both printed products. No exponential search on the output cube.

Use the published clock, record serializer and payload code. Exhaust clocks and
factor the remaining mutual equations into independent two-bit slots.
"""
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bit-private-wiring"))
from check import Layout, ZERO, bit, binary, decode, encode, evaluate, unary, value


def verified(rows):
    raw = encode(rows)
    assert len(raw) == 2*len(rows)*(3+len(rows).bit_length())
    result = decode(raw, len(rows))
    assert rows == result
    return result


def inspect(S, P, edges):
    assert evaluate(P, 0) == 0
    assert evaluate(S, 0) and (0, evaluate(S, 0)) in edges
    for x, y in edges:
        assert evaluate(S, x) == y and evaluate(P, y) == x
    starts, ends = (set(v) for v in zip(*edges))
    return (starts ^ ends) - {0}


def factor(S, P, x, y, slots):
    for z, w in slots:
        assert z+1 == w
        answers = []
        for u in range(4):
            a = x | u << z
            b = y | value(S[z], a) << z | value(S[w], a) << w
            if u == value(P[z], b) + 2*value(P[w], b):
                answers.append((a, b))
        assert len(answers) <= 1
        if not answers:
            return None
        x, y = answers[0]
    return x, y


def order(p, n):
    layout = Layout(p, n)
    L, base = layout.L, layout.m
    t = layout.clock
    dummy = (0,)*p
    layout.controls(layout.make(dummy, True), layout.make(dummy, False))

    def slot(H, e, l):
        return base + (2*H+e)*L + l

    m = base + 2*L*(1 << p)

    @cache
    def pred(X):
        rows = layout.make(X, False)+[ZERO]*(m-base)
        for j, (z, w) in enumerate(layout.slots):
            i, h = divmod(j, 2)
            H = sum((bit(x, i) == h) << r for r, x in enumerate(X))
            rows[z] = binary(slot(((1 << p)-1)^H, 0, 0), w, "0001")
            rows[w] = binary(slot(H, 1, 0), z, "0010")
        for H, e, l in product(range(1 << p), range(2), range(L)):
            rows[slot(H, e, l)] = binary(t[2], slot(H, e, (l-1) % L), "0001")
        rows = verified(rows)
        assert evaluate(rows, 0) == 0
        return rows

    @cache
    def succ(Y, sigma):
        rows = layout.make(Y, True)+[ZERO]*(m-base)
        for H, e in product(range(1 << p), range(2)):
            times = {2*j+2+e for j, x in enumerate(sigma) if bit(H, x)}
            for l in range(L):
                G = sum(int((k+l) % L+1 in times) << (k-1) for k in range(1, L))
                rows[slot(H, e, l)] = unary(layout.name(G))
        return verified(rows)

    @cache
    def controls(sigma):
        S, P = succ(dummy, sigma), pred(dummy)
        words = tuple(layout.canonical(i) | sum(
            int(i >= 2 and (i-1+l) % L+1 in
                {2*j+2+e for j, x in enumerate(sigma) if bit(H, x)}) << slot(H, e, l)
            for H, e, l in product(range(1 << p), range(2), range(L)))
            for i in range(L+1))
        for x, y in zip(words, words[1:]):
            for a in range(base, m):
                assert S[a][0][0] < layout.count
                assert value(S[a], x) == bit(y, a)
                assert value(P[a], y) == bit(x, a)
        # Read the printed order back from even singleton patterns.
        for j, pos in enumerate(sigma):
            hits = [i for i in range(p)
                    if value(S[slot(1 << i, 0, 0)], words[2*j+1])]
            assert hits == [pos]
        return words

    cases = promises = 0
    for subset in range(1 << p):
        sigma = tuple(sorted(range(p), key=lambda j: -bit(subset, j)))
        words = controls(sigma)
        for X in product(range((1 << n)-1), repeat=p):
            P = pred(X)
            for Y in product(range(1 << n), repeat=p):
                S = succ(Y, sigma)
                E = [True]+[X[sigma[j]] == Y[j] for j in range(p)]+[False]
                wanted = {(words[0],words[1])}
                for j in range(p):
                    if E[j+1]:
                        mid = words[2*j+2] | layout.canonical(2*j+2,Y[j])
                        wanted.update([(words[2*j+1],mid),(mid,words[2*j+3])])
                edges = {pair for x, y in zip(words, words[1:])
                         if (pair := factor(S, P, x, y, layout.slots))}
                assert edges == wanted
                ends = inspect(S, P, edges)
                switches = [j for j in range(p+1) if E[j] != E[j+1]]
                assert ends == {words[2*j+1] for j in switches}
                assert all(bit(words[2*j+1], 0) == j % 2 for j in switches)
                cases += 1
                promises += len(ends) == 1
    return cases, promises


def pairs(p, n, s):
    layout = Layout(p, 0)
    L, base = layout.L, layout.base
    layout.colour_mask = sum(1 << (2*j+1) for j in range(p))
    legacyS, legacyP = (layout.make((0,)*p, side) for side in (True, False))
    layout.controls(legacyS, legacyP)
    C = [layout.canonical(i) for i in range(L+1)]
    slots = [(base+n+2*j, base+n+2*j+1) for j in range(s+1)]
    m = slots[-1][1]+3
    data = list(range(base,base+n))

    @cache
    def succ(X):
        rows = legacyS+[ZERO]*(m-base)
        for r, a in enumerate(data):
            G = sum(bit(x, r) << (2*j) for j, x in enumerate(X))
            rows[a] = unary(layout.name(G))
        for u, v in slots:
            rows[u] = binary(u,v,"0010")
            rows[v] = ZERO
        return verified(rows)

    @cache
    def pred(prefix, tests):
        i = len(prefix)+1
        rows = legacyP+[ZERO]*(m-base)
        for r, a in enumerate(data):
            G = sum(bit(x, r) << (2*j+2) for j, x in enumerate(prefix))
            rows[a] = unary(layout.name(G))
        for j, (u, v) in enumerate(slots):
            if j == s:
                rows[u] = unary(layout.clock[2*i])
            elif j < len(tests):
                a, b = tests[j]
                rows[u] = binary(data[a], data[b], "0110")
            else:
                rows[u] = binary(m-2, m-1, "0110")
            rows[v] = unary(u)
        return verified(rows)

    cases = ones = 0
    for X in product(range(1 << n), repeat=p):
        S = succ(X)
        for i in range(1,p+1):
            prefix = X[:i-1]
            choices = [(a,b) for a,b in combinations(range(n),2)
                       if all(bit(x,a) == bit(x,b) for x in prefix)]
            for k in range(s+1):
                for tests in combinations(choices,k):
                    P = pred(prefix,tests)
                    accept = all(bit(X[i-1],a) == bit(X[i-1],b) for a,b in tests)
                    t = 2*i-1+int(accept)
                    seen = [C[j] | (X[j//2-1] << base if j and j%2 == 0 else 0)
                            for j in range(t+1)]
                    edges = set()
                    for x,y in zip(C,C[1:]):
                        tail = x | sum(value(P[a],y) << a for a in data)
                        head = y | sum(value(S[a],x) << a for a in data)
                        pair = factor(S,P,tail,head,slots)
                        if pair:
                            edges.add(pair)
                    assert edges == set(zip(seen,seen[1:]))
                    assert inspect(S,P,edges) == {seen[-1]}
                    assert bit(seen[-1],0) == accept
                    cases += 1
                    ones += accept
    return cases, ones


if __name__ == "__main__":
    print("order: all pairs and unique", order(2, 2), order(3, 2))
    print("tests: all unique and red", pairs(2, 3, 2), pairs(3, 2, 1))
