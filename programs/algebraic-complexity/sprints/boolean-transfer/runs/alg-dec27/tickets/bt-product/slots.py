"""Literal read counts, formal support, full cube and all-pairs routing checks."""
from collections import Counter
from itertools import product


def combine(op, args):
    nodes = list(args)
    assert nodes
    while len(nodes) > 1:
        nodes = [(op, a, b) for a, b in zip(nodes[::2], nodes[1::2])] + (
            nodes[-1:] if len(nodes) % 2 else []
        )
    return nodes[0]


def add(args):
    return combine("+", args)


def mul(args):
    return combine("*", args)


def expand(tree, reads):
    if isinstance(tree, int):
        reads[tree] += 1
        return [tree]
    op, left, right = tree
    a, b = expand(left, reads), expand(right, reads)
    if op == "+":
        return a + b
    assert op == "*"
    assert not any(i & j for i in a for j in b)
    return [i | j for i in a for j in b]


def cube(tree, n):
    """A bit vector of function values, from the gates alone."""
    if isinstance(tree, int):
        step = tree
        return (((1 << (1 << n)) - 1) // ((1 << step) + 1)) << step
    op, left, right = tree
    a, b = cube(left, n), cube(right, n)
    return (a ^ b) if op == "+" else (a & b)


def from_cube(bits, n):
    for i in range(n):
        step = 1 << i
        low = ((1 << (1 << n)) - 1) // ((1 << step) + 1)
        bits ^= (bits & low) << step
    return {i for i in range(1 << n) if (bits >> i) & 1}


def trial(name, edges, q, paired):
    n = max(max(e) for e in edges) + 1
    vs = range(n)
    es = range(len(edges))
    inc = [[e for e in es if v in edges[e]] for v in vs]
    assert all(inc)
    tuples = [list(product(range(q), repeat=len(row))) for row in inc]
    index = {}

    def var(*key):
        return index.setdefault(key, 1 << len(index))

    def label(v, a, e):
        return a[inc[v].index(e)]

    def x(v, a):
        return var("X", v, a)

    def y(v, e, a):
        return var("Y", v, e, a)

    target = {
        sum(x(v, tuple(word[e] for e in inc[v])) for v in vs)
        for word in product(range(q), repeat=len(edges))
    }
    assert len(target) == q ** len(edges)
    xmask = (1 << len(index)) - 1
    if paired:
        sides = [sorted(set(side)) for side in zip(*edges)]
        assert set(sides[0]).isdisjoint(sides[1])

        def marginal(side, e, a):
            u, v = edges[e]
            return add(var("P", e, b, c) for b in tuples[u] for c in tuples[v]
                       if (b, c)[side] == a and label(u, b, e) == label(v, c, e))

        def factor(side):
            return mul(add(mul([x(v, a)] + [marginal(side, e, a) for e in inc[v]])
                           for a in tuples[v]) for v in sides[side])

        left, right = factor(0), factor(1)
        expected = sum(map(len, tuples)) + sum(
            q ** (len(inc[u]) + len(inc[v]) - 1) for u, v in edges)
        degrees = [len(edges) + len(side) for side in sides]
        layer = len(edges) + n
        projection = {bit: bit if bit & xmask else 0 for bit in index.values()}
    else:
        left = mul(add(mul(y(v, e, a) for e in inc[v]) for a in tuples[v]) for v in vs)
        right = mul(add(mul(add(y(v, e, a) for a in tuples[v] if label(v, a, e) == j)
                            for v in edges[e]) for j in range(q)) for e in es)
        expected = sum(len(inc[v]) * len(tuples[v]) for v in vs)
        layer = 2 * len(edges)
        degrees = [layer, layer]
        projection = {y(v, e, a): x(v, a) if e == inc[v][0] else 0
                      for v in vs for e in inc[v] for a in tuples[v]}

    reads = [Counter(), Counter()]
    a_terms, b_terms = [expand(f, count) for f, count in zip([left, right], reads)]
    for poly, count, deg in zip([a_terms, b_terms], reads, degrees):
        assert set(count.values()) == {1}
        assert len(set(poly)) == len(poly)
        assert {term.bit_count() for term in poly} == {deg}
    inputs = reads[0] + reads[1]
    assert len(inputs) == expected
    assert all(mult == (1 if bit & xmask else 2) for bit, mult in inputs.items())
    keep_full = expected <= 16
    if keep_full:
        # Reindex any omitted X markers so input positions are contiguous.
        renaming = {old: 1 << j for j, old in enumerate(sorted(inputs))}

        def rename(tree):
            if isinstance(tree, int):
                return renaming[tree]
            return tree[0], rename(tree[1]), rename(tree[2])

        truth_poly = from_cube(cube(rename(("*", left, right)), expected), expected)
    full = Counter()
    lowest = Counter()
    for l in a_terms:
        for r in b_terms:
            reduced = l | r
            assert reduced.bit_count() >= layer
            if keep_full:
                full[reduced] += 1
            if reduced.bit_count() == layer:
                lowest[reduced] += 1
    assert set(lowest.values()) == {1}
    projected = Counter(sum(image for bit, image in projection.items() if bit & m)
                        for m in lowest)
    assert projected == Counter(target)
    if keep_full:
        by_union = {sum(new for bit, new in renaming.items() if m & bit)
                    for m, c in full.items() if c % 2}
        assert by_union == truth_poly
        if name == "path" and paired:
            # Erasing the pairs on the entire output loses the target.
            erased = Counter()
            for m, c in full.items():
                erased[m & xmask] += c
            assert not any(c % 2 for c in erased.values())
        if name == "edge" and not paired:
            assert any(c == 2 for c in full.values())
    print(name, "pairs" if paired else "incidences", "N", expected, "k", min(degrees),
          "expansion pairs", len(a_terms) * len(b_terms), "retained", len(lowest),
          "cube inputs", (1 << expected) if keep_full else 0)


def route(bits):
    """One distinct lane per occurrence, even when a walk repeats a vertex."""
    d = 1 << bits
    use = Counter()
    repeated = 0
    for i, j in product(range(d), repeat=2):
        if i == j:
            continue
        a = i
        seen = {a}
        for t in reversed(range(bits)):
            b = (j >> t) & 1
            use["shift", a, b] += 1
            a = (2 * a + b) % d
            use["return", a] += 1
            repeated += a in seen
            seen.add(a)
        assert a == j
    assert max(use.values()) <= d * bits
    assert sum(use.values()) == 2 * d * (d - 1) * bits
    return repeated


if __name__ == "__main__":
    for name, edges in (
        ("edge", [(0, 1)]),
        ("path", [(0, 1), (2, 1)]),
        ("parallel", [(0, 1), (0, 1)]),
        ("square", [(0, 1), (0, 3), (2, 1), (2, 3)]),
    ):
        for paired in (True, False):
            trial(name, edges, 2, paired)
    trial("triangle", [(0, 1), (1, 2), (2, 0)], 2, False)
    trial("path", [(0, 1), (2, 1)], 3, True)
    print("repeated positions in routes up to 256 sites", sum(route(i) for i in range(1, 9)))
