"""Certificates on one common numbering. No solver calls.

The link, XOR and complement routines adapt my earlier ge-check-nine/formal.py
at 78921004e64a579518434981b28e39893dca9490. Indices of a literal and its
twin are x and -x. Formal monomial dictionaries do no Boolean reduction.
"""
from collections import Counter
from itertools import count, product

def link(left, right, fresh):
    def cuts(entries, length):
        return [(x, *(next(fresh) for _ in range(length-1)), "0") for x in entries]

    a, b = cuts(left, len(right)), cuts(right, len(left))
    for ports, sign in ((a, -1), (b, 1)):
        for row in ports:
            for u, v in zip(row, row[1:]):
                if u != "1" and v != "0":
                    yield sign, (-u, v)
    for i, p in enumerate(a):
        for j, v in enumerate(b):
            slots = p[j:j+2] + v[i:i+2]
            support = sorted({x for x in slots if isinstance(x, int)})
            for bits in product(range(2), repeat=len(support)):
                table = dict(zip(support, bits)) | {"0": 0, "1": 1}
                l, r, s, t = (table[x] for x in slots)
                sign = l*(1-r) - s*(1-t)
                if sign:
                    yield sign, tuple(x if table[x] else -x for x in support)


def xor_lift(cube):
    for pins in product(range(2), repeat=len(cube)):
        out = []
        for v, x in zip(cube, pins):
            y = x ^ (v > 0)
            high = 2*abs(v)
            out.extend([high-1 if x else 1-high, high if y else -high])
        yield tuple(out)


def sides(coeff, cube):
    # Simultaneously record a multiple of (bar x + x - 1) with the
    # cancelling sign and process both children of the expansion.
    for j, x in enumerate(cube):
        if x < 0:
            rest = cube[:j]+cube[j+1:]
            yield -coeff, -x, rest
            yield from sides(coeff, rest)
            yield from sides(-coeff, rest+(-x,))
            break


def clause(event):
    return frozenset(-x for x in event)


def pyramid(n):
    # Consecutive numbering by increasing interval length.
    vertices = [(i, i+k) for k in range(n) for i in range(n-k)]
    names = {p: t for t, p in enumerate(vertices, 1)}
    dag = {}
    axioms = set()
    for i, j in vertices:
        v = names[i, j]
        parents = () if i == j else (names[i, j-1], names[i+1, j])
        dag[v] = parents
        axioms.update(map(clause, xor_lift((*parents, -v))))
    axioms.update(map(clause, xor_lift((len(vertices),))))
    return dag, axioms


def bans(v, value):
    return [clause(t) for t in xor_lift((v if value else -v,))]


def resolution(dag, axioms):
    trace = []

    def step(left, right, pivot):
        out = (left-{pivot}) | (right-{-pivot})
        trace.append((left, right, pivot, out))
        return out

    def eliminate(u, context):
        x, y = 2*u-1, 2*u
        pos = step(frozenset((x, y)), context | {x, -y}, y)
        neg = step(context | {-x, y}, frozenset((-x, -y)), y)
        assert step(pos, neg, x) == context

    for v, pred in dag.items():
        if pred:
            p, q = pred
            for bad in bans(v, False):
                for good in bans(q, True):
                    eliminate(p, good | bad)
                eliminate(q, bad)
    eliminate(len(dag), frozenset())

    # Independent replay using only input clauses and earlier resolvents.
    known = axioms.copy()
    for a, b, pivot, c in trace:
        assert a in known and b in known
        assert pivot in a and -pivot in b
        assert not {v for v in a if -v in b} - {pivot}
        assert c == (a | b) - {pivot, -pivot}
        assert max(len(a), len(b), len(c)) <= 6
        known.add(c)
    assert trace[-1][-1] == frozenset()
    return len(trace)


def algebra(n, fresh):
    old = ["1"]*(n+1)
    for i in range(n):
        layer = [next(fresh) for _ in range(2*n)]
        for sign, cube in link(old+["1"]*n, layer*2, fresh):
            yield "ns", sign << i, cube
        old = layer
    for sign, cube in link(old, ["1"]*n, fresh):
        yield "ns", sign << n, cube
    optional = [next(fresh) for _ in range(n)]
    for sign, cube in link(["1"]*(n+1), optional, fresh):
        yield "sa", sign, cube
    for x in optional:
        yield "slack", -1, (-x,)


def audit(n):
    dag, clauses = pyramid(n)
    steps = resolution(dag, clauses)
    assert steps == 9*n*(n-1)+3
    fresh = count(len(dag)+1)
    size = Counter()
    polys = {"sa": Counter(), "ns": Counter()}
    sources = set()
    for role, c, cube in algebra(n, fresh):
        assert len(cube) <= 4 and len(cube) == len(set(map(abs, cube)))
        if role == "slack":
            assert c == -1
        if role != "ns":
            assert abs(c) == 1
        else:
            assert abs(c).bit_count() == 1 and abs(c) <= 2**n
        owner = "sa" if role == "slack" else role
        expr = polys[owner]
        for event in xor_lift(cube):
            if role != "slack":
                clauses.add(clause(event))
                sources.add(clause(event))
            size[role] += 1
            expr[tuple(sorted(event))] += c
            extra = 0
            for weight, x, mon in sides(c, event):
                assert abs(weight) == abs(c) and len(mon)+1 <= len(event)
                expr[tuple(sorted(mon+(x,)))] += weight
                expr[tuple(sorted(mon+(-x,)))] += weight
                expr[tuple(sorted(mon))] -= weight
                extra += 1
            assert extra+1 == 2**sum(v < 0 for v in event)
            size[owner+"_side"] += extra
            size[owner+"_unary"] += (1+extra)*abs(c)
    assert sources <= clauses and size["slack"] == 2*n
    assert all(len(w) <= 8 for w in clauses)
    for expr in polys.values():
        assert {m: v for m, v in expr.items() if v} == {(): 1}
    variables = set(abs(x) for w in clauses for x in w)
    lengths = [(2*n+1, 4*n)]+[(3*n, 4*n)]*(n-1)+[(2*n, n), (n+1, n)]
    predicted = len(dag)+2*n*n+n+sum(2*a*b-a-b for a, b in lengths)
    assert next(fresh)-1 == predicted and variables == set(range(1, 2*predicted+1))
    print(n, "variables", len(variables), "clauses", len(clauses), "steps", steps, dict(size))


if __name__ == "__main__":
    for n in (2, 3, 4):
        audit(n)
    for n in (32, 33, 34):
        steps = resolution(*pyramid(n))
        assert steps == 9*n*(n-1)+3
        print(n, "pyramid steps", steps)
