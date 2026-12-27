"""Replay the two balanced cuts on explicit positive circuits with sharing."""
from collections import defaultdict
from itertools import product
from math import prod

N = 6  # data positions are 0,...,5. Positions 6,7,8 are selectors.


class Node:
    def __init__(self, op, children=(), bit=None, val=None):
        self.op, self.children, self.bit, self.val = op, tuple(children), bit, val
        if op == "table":
            self.scope = frozenset() if bit is None else frozenset([bit])
        else:
            a, b = self.children
            if op == "plus":
                assert a.scope == b.scope
            else:
                assert op == "times" and a.scope.isdisjoint(b.scope)
            self.scope = a.scope | b.scope
        self.width = sum(i < N for i in self.scope)

    def __add__(self, rhs):
        return Node("plus", (self, rhs))

    def __mul__(self, rhs):
        return Node("times", (self, rhs))


def form(i, a=1, b=2):
    # The two entries stand for the coefficients of the two formal variables.
    return Node("table", bit=i, val=(a, b))


def constant(q):
    return Node("table", val=(q,))


def order(out):
    seen = set()
    nodes = []

    def visit(v):
        if v in seen:
            return
        seen.add(v)
        for u in v.children:
            visit(u)
        nodes.append(v)

    visit(out)
    return nodes


def split(out, audit):
    nodes = order(out)
    comp = {out: constant(1)}
    paths = defaultdict(int)
    paths[out] = 1
    stops = []

    def push(u, outside, npaths):
        assert u.scope.isdisjoint(outside.scope)
        assert u.scope | outside.scope == out.scope
        comp[u] = comp[u] + outside if u in comp else outside
        paths[u] += npaths

    for v in reversed(nodes):
        if v not in comp:
            continue
        ctx = comp[v]
        if 3*v.width <= 2*out.width:
            assert 3*v.width > out.width
            assert 3*ctx.width <= 2*out.width
            assert len(order(ctx)) <= 16*len(nodes)
            stops.append((v, ctx))
            audit.append((paths[v], len(nodes), len(order(ctx))))
        elif v.op == "plus":
            for u in v.children:
                push(u, ctx, paths[v])
        else:
            assert v.op == "times"
            a, b = v.children
            if a.width < b.width:
                a, b = b, a
            push(a, ctx * b, paths[v])
    assert 0 < len(stops) <= len(nodes)
    return stops


def expand(out, threshold, audit):
    if out.width <= threshold:
        return [(out,)]
    answer = []
    for a, ctx in split(out, audit):
        left = expand(a, threshold, audit)
        right = expand(ctx, threshold, audit)
        for x, y in product(left, right):
            blocks = x + y
            assert all(threshold < 3*g.width and g.width <= threshold for g in blocks)
            assert sum(g.width for g in blocks) == out.width
            assert sum(len(g.scope) for g in blocks) == len(out.scope)
            assert frozenset().union(*(g.scope for g in blocks)) == out.scope
            answer.append(blocks)
    return answer


def evaluate(node, word, values):
    if node not in values:
        if node.op == "table":
            q = node.val[0 if node.bit is None else word[node.bit]]
        else:
            x, y = (evaluate(v, word, values) for v in node.children)
            q = x+y if node.op == "plus" else x*y
        values[node] = q
    return values[node]


def check(root):
    audit = []
    coarse = expand(root, 3, audit)
    fine = [[expand(x, 1, audit) for x in factors] for factors in coarse]
    n = len(order(root))
    P = 2 + 16*n*N**8
    assert len(coarse) <= P**N
    for local in fine:
        assert prod(len(terms)+1 for terms in local) <= P**(4*N)
    checked = 0
    for word in product((0, 1), repeat=len(root.scope)):
        values = {}

        def table(factors):
            return prod(evaluate(x, word, values) for x in factors)

        total = 0
        for factors, local in zip(coarse, fine):
            vals = [sum(table(term) for term in terms) for terms in local]
            assert vals == [evaluate(x, word, values) for x in factors]
            total += prod(vals)
        assert total == evaluate(root, word, values)
        checked += 1
    count, _, _ = max(audit)
    assert count >= 3 * 2**100
    print(root.op, "nodes", n, "largest path count", count, "stops visited", len(audit),
          "coarse terms", len(coarse), "complete assignments", checked)


def example():
    a = [form(i) for i in range(N)]
    b = [form(i, 3, 1) for i in range(N)]
    # One common stop with three distinct paths, two already merged above it.
    anchor = (a[0]*a[1]*form(6, 1, 0) + b[0]*b[1]*form(6, 0, 1))*a[2]
    shared = anchor*(a[3]*a[4])
    term1 = shared * (a[5]*form(7))
    term2 = shared * (b[5]*form(7, 4, 2))
    term3 = (anchor * (b[3]*b[4]*form(7, 2, 1))) * a[5]
    other = (a[0]*b[4]*b[5]*form(6)) * (a[1]*b[2]*a[3]*form(7))
    body = term1 + term2 + term3 + other
    # Distinct weighted paths even if an implementation combines repeated inputs.
    for _ in range(100):
        body = body*constant(2) + body*constant(3)
    check(body)
    check(body * form(8, 5, 1))  # address-only sibling at the product root


if __name__ == "__main__":
    example()
