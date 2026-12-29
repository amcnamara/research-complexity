"""Structural checks of an ordered product of matching tests.
Only the small parameter sets at the end are used.
"""
from functools import cache
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bit-two-message-cut"))
from printed import Layout, ZERO, binary, unary, bit, value, verified, factor, inspect


def permute(d, pi):
    return sum(bit(d, a) << j for j, a in enumerate(pi))


def experiment(s, p, r):
    # r guard bits before the extra bit for the reserved symbol.
    n = 2*s+r+1
    layout = Layout(p, n)
    L, base = layout.L, layout.m
    layout.colour_mask = sum(1 << (2*j+1) for j in range(p))
    dummy = (0,)*p
    layout.controls(layout.make(dummy, True), layout.make(dummy, False))
    masks = tuple(product(range(1 << p), range(2), range(L)))

    def rot(h, e, l):
        return base + (2*h+e)*L + l

    end = base + len(masks)
    tests = [(end+2*j, end+2*j+1) for j in range(s)]
    m = end+2*s
    assert m == 4*n + 2*s + L + (1 << L) + 2*L*(1 << p)
    slots = layout.slots + tests
    reserved = 1 << (n-1)
    data_mask = (1 << s)-1

    @cache
    def predecessor(pi, Y):
        P = layout.make(Y, False)+[ZERO]*(m-base)
        for k, (z, w) in enumerate(layout.slots):
            i, lit = divmod(k, 2)
            h = sum((bit(y, i) == lit) << j for j, y in enumerate(Y))
            miss = ((1 << p)-1)^h if i >= 2*s else 0
            P[z] = binary(rot(miss, 0, 0), w, "0001")
            P[w] = binary(rot(h, 1, 0), z, "0010")
        for h, e, l in masks:
            P[rot(h, e, l)] = binary(layout.clock[2], rot(h, e, (l-1) % L), "0001")
        for a, (u, v) in enumerate(tests):
            P[u] = binary(layout.slots[2*(s+a)+1][1], layout.slots[2*pi[a]+1][1], "0110")
            P[v] = unary(u)
        return verified(P)

    @cache
    def successor(order, X):
        S = layout.make(X, True)+[ZERO]*(m-base)
        for h, e, l in masks:
            times = {2*j+2+e for j, x in enumerate(order) if bit(h, x)}
            g = sum(int((k+l) % L+1 in times) << (k-1) for k in range(1, L))
            S[rot(h, e, l)] = unary(layout.name(g))
        for u, v in tests:
            S[u] = binary(u, v, "0010")
            S[v] = ZERO
        return verified(S)

    @cache
    def states(order):
        S = successor(order, dummy)
        P = predecessor(tuple(range(s)), dummy)
        words = tuple(layout.canonical(i) | sum(
            int(i >= 2 and (i-1+l) % L+1 in
                {2*j+2+e for j, x in enumerate(order) if bit(h, x)}) << rot(h, e, l)
            for h, e, l in masks) for i in range(L+1))
        for x, y in zip(words, words[1:]):
            for i in range(base, end):
                assert S[i][0][0] < layout.count
                assert value(S[i], x) == bit(y, i)
                assert value(P[i], y) == bit(x, i)
        return words

    cases = red = blue = mixed = other = 0
    for sub in range(1 << p):
        order = tuple(sorted(range(p), key=lambda j: -bit(sub, j)))
        q = sub.bit_count()
        words = states(order)
        for pi in permutations(range(s)):
            letters = [d + (permute(d, pi) << s) + (h << (2*s))
                       for d, h in product(range(1 << s), range(1 << r))]
            for Y in product(letters, repeat=p):
                P = predecessor(pi, Y)
                for live in product(range(reserved), repeat=q):
                    X = live + (reserved,)*(p-q)
                    S = successor(order, X)
                    expected = {(0, words[1])}
                    bits = [True]
                    for j, x in enumerate(X):
                        y = Y[order[j]]
                        agree = (x >> (2*s) == y >> (2*s)
                                 and (x >> s) & data_mask == permute(x, pi))
                        bits.extend([agree, x == y])
                        mid = words[2*j+2] | layout.canonical(2*j+2, x)
                        if agree:
                            expected.add((words[2*j+1], mid))
                        if x == y:
                            assert agree
                            expected.add((mid, words[2*j+3]))
                    edges = {pair for x, y in zip(words, words[1:])
                             if (pair := factor(S, P, x, y, slots))}
                    assert edges == expected
                    ends = inspect(S, P, edges)
                    colours = sorted(bit(x, 0) for x in ends)
                    bits.append(False)
                    assert colours == sorted(j % 2 for j in range(L)
                                             if bits[j] != bits[j+1])
                    cases += 1
                    if colours == [1]:
                        red += 1
                    elif colours == [0]:
                        blue += 1
                    elif len(set(colours)) == 2:
                        mixed += 1
                    else:
                        other += 1
    return cases, red, blue, mixed, other


if __name__ == "__main__":
    for cfg in ((1, 2, 1), (2, 1, 1), (2, 2, 0)):
        print(cfg, experiment(*cfg))
