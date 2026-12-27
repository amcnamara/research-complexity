"""Exact F2 controls for threshold.md and cube.md. Python standard library only."""
from collections import Counter
from functools import cache, reduce
from itertools import product
from operator import mul, xor
from random import Random


def grid(r):
    vertices = range(r * r)
    edges = [(v, v + step) for v in vertices for step in (1, r)
             if (step == 1 and v % r < r - 1) or (step == r and v + r < r*r)]
    incident = [[i for i, e in enumerate(edges) if v in e] for v in vertices]
    return edges, incident


def terms(edges, incident):
    """Ordinary enumeration of edge labelings, binary alphabet."""
    for a in product(range(2), repeat=len(edges)):
        yield tuple(tuple(a[e] for e in row) for row in incident)


def at_most_one():
    edges, inc = grid(2)
    consistent = set(terms(edges, inc))
    tuples = tuple(product(range(2), repeat=2))
    for choice in product((None, *tuples), repeat=4):
        filled = []
        for v, selected in enumerate(choice):
            # affine dummy coefficient 1 - sum of ordinary inputs, in F2
            dummy = 1 ^ int(selected is not None)
            label = 2 + (v // 2 + v % 2) % 2
            filled.append((label, label) if dummy else selected)
        agreement = all(filled[u][inc[u].index(i)] == filled[v][inc[v].index(i)]
                        for i, (u, v) in enumerate(edges))
        assert agreement == (choice in consistent)
    assert (None,) * 4 not in consistent
    # Using one common dummy would accept the all-empty choice.
    assert len(consistent) == 16
    print("dummy fill: 625 inputs including 256 exact, 16 consistent")


def strip_replay():
    edges, inc = grid(3)
    full = tuple(terms(edges, inc))
    upper = {i for i, (u, v) in enumerate(edges) if v < 6}
    lower = set(range(len(edges))) - upper

    def strip(inputs, rows, keep):
        # Marginalize first, then enumerate the strip labels.
        tables = []
        for v in rows:
            table = Counter(tuple(x for i, x in zip(inc[v], a) if i in keep)
                            for a in inputs[v])
            tables.append((tuple(i for i in inc[v] if i in keep), table))
        total = 0
        for bits in product(range(2), repeat=len(keep)):
            assignment = dict(zip(sorted(keep), bits))
            total ^= reduce(mul, (t[tuple(assignment[e] for e in key)] % 2
                                  for key, t in tables))
        return total

    def pair(inputs):
        exact = sum(all(a in t for a, t in zip(term, inputs)) for term in full) % 2
        strips = strip(inputs, range(6), upper) * strip(inputs, range(3, 9), lower)
        return exact, strips

    rng = Random(273)
    for i in range(128):
        if i % 2:
            inputs = [{a} for a in rng.choice(full)]
        else:
            inputs = [{tuple(rng.randrange(2) for _ in row)} for row in inc]
        if i % 5 == 0:
            inputs[rng.randrange(9)].clear()
        x, y = pair(inputs)
        assert x == y

    inputs = [{(0,) * len(row)} for row in inc]
    assert pair(inputs) == (1, 1)
    inputs[4].add(tuple(int(edges[i] == (1, 4)) for i in inc[4]))
    assert pair(inputs) == (1, 0)
    print("strips: 128 slice samples agree, second entry gives grid 1, product 0")


def times(p, q):
    """Monomials are sorted tuples including repeated variable indices."""
    out = set()
    for m in p:
        for n in q:
            out ^= {tuple(sorted(m+n))}
    return out


def reduce_cube(poly):
    out = set()
    for m in poly:
        out ^= {tuple(sorted(set(m)))}
    return out


def one_hot_completion(poly):
    """Fill every missing slot in a multilinear polynomial on 4x4 input bits."""
    out = set()
    for m in poly:
        slots = {x // 4: x for x in m}
        if len(slots) != len(m):
            continue
        options = [(slots[i],) if i in slots else range(4*i, 4*i+4) for i in range(4)]
        out ^= set(product(*options))
    return out


@cache
def shapes(labels):
    if len(labels) == 1:
        return (labels[0],)
    return tuple((l, r) for i in range(1, len(labels))
                 for l in shapes(labels[:i]) for r in shapes(labels[i:]))


def coefficient_replay():
    edges, inc = grid(2)
    target = {tuple(4*i + 2*a[0] + a[1] for i, a in enumerate(term))
              for term in terms(edges, inc)}
    indices = tuple(product(*(range(4*i, 4*i+4) for i in range(4))))
    mask = [sum(1 << i for i, a in enumerate(indices) if x in a) for x in range(16)]
    dag, polynomials = [], []

    def input_node(p):
        dag.append((int(() in p), {m[0] for m in p if m}, set()))
        polynomials.append(p)
        return len(dag)-1

    def binary(op, i, j):
        a, l, m = dag[i]
        b, r, n = dag[j]
        if op == '+':
            dag.append((a ^ b, l ^ r, m ^ n))
            p = polynomials[i] ^ polynomials[j]
        else:
            # Eliminate linear dependencies as in (4), retaining ordered pairs.
            dag.append((a*b, (l if b else set()) ^ (r if a else set()),
                        {(i, j)} ^ (m if b else set()) ^ (n if a else set())))
            p = times(polynomials[i], polynomials[j])
        polynomials.append(p)
        return len(dag)-1

    def add(i, j):
        return binary('+', i, j)

    def mult(i, j):
        return binary('*', i, j)

    inputs = [input_node({(i,)}) for i in range(16)]
    one = input_node({()})
    # Replace the first slot by (1+x)^2+1. Reuse each transformed entry.
    for v in range(4):
        g = add(one, v)
        inputs[v] = add(mult(g, g), one)
    out = reduce(add, (reduce(mult, (inputs[j] for j in m)) for m in sorted(target)))
    # High-degree contamination cancels only after collecting ordered products.
    h = input_node({(), (0,), (6,), (11,)})
    left = mult(out, h)
    root = add(out, add(left, mult(h, out)))
    P = polynomials[root]
    assert max(map(len, polynomials[left])) == 6 and max(map(len, P)) == 5
    assert reduce_cube(P) == target and P.isdisjoint(target)

    @cache
    def tree_values(t):
        # Bit i represents tuple i. Compute all edge-index sums recursively.
        if isinstance(t, int):
            return tuple(reduce(xor, (mask[j] for j in lin if j // 4 == t), 0)
                         for _, lin, _ in dag)
        l, r = map(tree_values, t)
        return tuple(reduce(xor, (l[i] & r[j] for i, j in pairs), 0)
                     for _, _, pairs in dag)

    counts = []
    for degree in (4, 5, 6):
        total = nonzero = count = 0
        for labels in product(range(4), repeat=degree):
            if len(set(labels)) < 4:
                continue
            for t in shapes(labels):
                value = tree_values(t)[root]
                nonzero += bool(value)
                total ^= value
                count += 1
        expected = reduce_cube({m for m in P if len(m) == degree})
        assert {a for i, a in enumerate(indices) if total >> i & 1} == expected
        counts.append((degree, count, nonzero, total.bit_count()))
        tree_values.cache_clear()
    assert counts[-1][2] > 0 and counts[-1][3] == 0

    # A multilinear polynomial correct on exact one-hot need not equal Z.
    extra = times({(), (0,), (1,), (2,), (3,)}, {(), (4,), (4, 5)})
    assert one_hot_completion(target ^ extra) == target
    assert () in extra and () not in target
    # Affine fill and taking the linear term do not commute with cube reduction.
    filled = times({(0,)}, {(), (0,)})
    assert (0,) in filled and not reduce_cube(filled)
    # One factor in each term is squared, versus squaring all entries three times.
    powered = {tuple(x for j in m for x in (j,)*8) for m in target}
    assert reduce_cube(powered) == target and all(len(m) == 32 for m in powered)
    assert all(len(m) == 5 for m in P)
    masks = [tuple(sum(1 << x for x in set(m)) for m in poly)
             for poly in (target, P, powered)]
    for bits in range(1 << 16):
        answers = [sum(bits & m == m for m in polys) % 2 for polys in masks]
        assert answers[0] == answers[1] == answers[2]
    print("degree, shapes with leaf maps, nonzero arrays, surviving entries:", counts)
    print("one-hot completion and 65536 full-cube values at degrees 4, 5, 32 agree")


def repeated_slot():
    # A region with two dimension-2 boundary edges and an internal occurrence
    # of z also read outside. The three binary labels are all needed here.
    rows = []
    for a, b, c in product(range(2), repeat=3):
        row = 0
        for i, (x, y, z, w) in enumerate(product(range(2), repeat=4)):
            entry = int(a == x and b == y and c == z and z == w)
            split = sum((a == j and b == k and c == t) *
                        (x == j and y == k and z == t and z == w)
                        for j, k, t in product(range(2), repeat=3)) % 2
            assert entry == split
            row |= entry << i
        rows.append(row)
    assert all(row.bit_count() == 1 for row in rows) and len(set(rows)) == 8
    print("repeated-slot control: rank 8, two edge labels alone allow only 4")


if __name__ == "__main__":
    at_most_one()
    strip_replay()
    coefficient_replay()
    repeated_slot()
