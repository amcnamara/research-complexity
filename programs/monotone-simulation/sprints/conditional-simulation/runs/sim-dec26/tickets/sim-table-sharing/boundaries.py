"""Compile by signed boundaries and test exact answers on packed truth tables."""

from collections import defaultdict
from functools import cache
from itertools import combinations
from math import comb
from random import Random

from blocks import Positive, cube


class Circuit:
    """Ordinary DAG. Inputs start at zero, negations ordered by construction."""

    def __init__(self, n):
        self.n = n
        self.ops = []
        self.nots = []

    def gate(self, op, *args):
        v = self.n + len(self.ops)
        if op == "!":
            self.nots.append(v)
        self.ops.append((op, args))
        return v

    def evaluate(self, inputs, ones):
        values = list(inputs)
        for op, args in self.ops:
            a = values[args[0]]
            if op == "!":
                values.append(ones ^ a)
            else:
                b = values[args[1]]
                values.append(a & b if op == "&" else a | b)
        return values


def compile_signed(source, root, k, factors=True):
    """Positive DAG on the raw inputs and k realized prefix outputs."""
    retained = {v: source.n+i for i, v in enumerate(source.nots[:k])}
    n = source.n+k
    # Signed leaves use positive and negative integers. Gate IDs exceed n.
    graph = {}

    def gate(op, a, b):
        v = n+1+len(graph)
        graph[v] = op, a, b
        return v

    @cache
    def rail(v, polarity):
        if v < source.n or v in retained:
            return polarity*(retained.get(v, v)+1)
        op, args = source.ops[v-source.n]
        if op == "!":
            return rail(args[0], -polarity)
        if polarity < 0:
            op = {"&": "|", "|": "&"}[op]
        return gate(op, *(rail(u, polarity) for u in args))

    end = rail(root, 1)
    if factors:
        for v in retained:
            g, = source.ops[v-source.n][1]
            end = gate("&", end, gate("|", rail(v, 1), rail(g, 1)))
    assert len(graph) <= 2*(len(source.ops)-len(source.nots))+2*k

    @cache
    def inside(v):
        if v not in graph:
            return frozenset([v])
        _, a, b = graph[v]
        return inside(a) | inside(b)

    @cache
    def opposite(s):
        return frozenset(-x for x in s)

    out = Positive(n)
    names = defaultdict(set)
    widths = []

    @cache
    def visit(v, boundary):
        if v not in graph:
            return {inside(v) & boundary: v+1 if v > 0 else 1}
        names[v].add(boundary)
        op, a, b = graph[v]

        def take(u, sibling):
            extra = opposite(inside(sibling)) if op == "&" else frozenset()
            return visit(u, inside(u) & (boundary | extra))

        left, right = take(a, b), take(b, a)
        pieces = defaultdict(list)
        if op == "|":
            for side in left, right:
                for s, bit in side.items():
                    pieces[s & boundary].append(bit)
        else:
            for s, x in left.items():
                for t, y in right.items():
                    if not (opposite(s) & t):
                        pieces[(s | t) & boundary].append(out.add("&", x, y))
        widths.append(len(pieces))
        return {s: out.fold("|", bits) for s, bits in pieces.items()}

    result = visit(end, frozenset()).get(frozenset(), 0)
    copies = sum(map(len, names.values()))
    width = max([1]+widths)
    assert len(out.gates) <= 2*copies*width**2
    return out, result, names


def check_histories():
    seed = Random(14626)
    inputs, ones = cube(3)
    tested = wrong = 0
    for _ in range(300):
        c = Circuit(3)
        root = 0
        for _ in range(12):
            u = seed.randrange(c.n+len(c.ops))
            root = c.gate(seed.choice("&|"), root, u)
            if seed.randrange(3) == 0:
                root = c.gate("!", root)
        v = c.evaluate(inputs, ones)
        for k in range(len(c.nots)+1):
            wires = inputs+[v[j] for j in c.nots[:k]]
            # Requiring monotonicity within each retained history suffices.
            if any((i & j) == i and (v[root] >> i & 1) > (v[root] >> j & 1)
                   and all((z >> i & 1) == (z >> j & 1) for z in wires[3:])
                   for i in range(8) for j in range(8)):
                continue
            for factors in (False, True):
                q, ans, _ = compile_signed(c, root, k, factors)
                val = q.evaluate(wires, ones)[ans]
                if factors:
                    assert val == v[root]
                    tested += 1
                else:
                    wrong += val != v[root]
    print(tested, "eligible retained prefixes,", wrong, "failures without factors")
    assert wrong


def threshold(c, start, tags, t):
    state = [start]
    for tag in tags:
        old = state
        state = [start]
        for j in range(1, min(t, len(old))+1):
            hit = c.gate("&", old[j-1], tag)
            state.append(c.gate("|", old[j], hit) if j < len(old) else hit)
    return state


def build(p, t, kind):
    c = Circuit(3*p)
    x, y, z = [list(range(i, i+p)) for i in (0, p, 2*p)]

    def fold(op, args):
        head, *tail = args
        for a in tail:
            head = c.gate(op, head, a)
        return head

    d = fold("&", [c.gate("|", a, b) for a, b in zip(x, y)])
    coll = fold("|", [c.gate("&", a, b) for a, b in zip(x, y)])
    ordinary = threshold(c, d, z, t+1)
    high = ordinary[t+1]
    if kind == "single":
        guard = fold("|", [c.gate("&", a, b) for a, b in zip(x, z)])
        answer = c.gate("&", ordinary[t], c.gate("!", guard))
    else:
        mask = y if kind == "positive" else [c.gate("!", a) for a in x]
        answer = threshold(c, d, [c.gate("&", a, b) for a, b in zip(mask, z)], t)[t]
    root = fold("|", [c.gate("&", d, coll), high, answer])
    budget = (2*t+8 if kind == "single" else 4*t+7)*p+1
    assert len(c.ops)-len(c.nots) <= budget
    return c, root


def check_family(p, t):
    inputs, ones = cube(3*p)
    c, v = build(p, t, "positive")
    expected = c.evaluate(inputs, ones)[v]
    for kind in "single", "signed":
        c, v = build(p, t, kind)
        assert c.evaluate(inputs, ones)[v] == expected
        if kind == "signed":
            out, result, names = compile_signed(c, v, 0)
            assert out.evaluate(inputs, ones)[result] == expected
            assert max(len(b) for group in names.values() for b in group) == t
            assert any(sum(len(b) == t for b in group) == comb(p, t)
                       for group in names.values())
    labels = [sum(1 << i for i in subset) for subset in combinations(range(p), t)]
    for s in labels:
        for u in labels:
            index = ((1 << p)-1-s) | (s << p) | (u << (2*p))
            assert expected >> index & 1 == (s == u)
    return len(labels)**2


if __name__ == "__main__":
    check_histories()
    cases = [(p, t) for p in range(3, 7) for t in range(1, p)]
    pairs = sum(check_family(p, t) for p, t in cases)
    print(len(cases), "thresholds,", sum(8**p for p, _ in cases), "inputs,", pairs,
          "ordered support tests")
