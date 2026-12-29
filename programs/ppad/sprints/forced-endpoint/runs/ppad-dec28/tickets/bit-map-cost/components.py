"""Structural tests for transfer.md. No search oracle or general endpoint solver."""
from itertools import product
from collections import Counter


def ends(edges, start):
    outgoing = {x for x, _ in edges}
    incoming = {y for _, y in edges}
    assert len(outgoing) == len(edges) == len(incoming)
    assert start in outgoing - incoming
    return (outgoing ^ incoming) - {start}


def first_stage(f, g):
    # Stage lengths are interchangeable here. Check the directed incidence
    # pattern, including A -> B handoff, separately from gate consistency.
    q = 3
    nodes = set(range(len(f)))
    source = {(x, f[x]) for x in nodes if g[f[x]] == x}
    out, inc = {x for x, _ in source}, {y for _, y in source}
    zero = ('O',)
    z = lambda x: ('Z', x)
    t = lambda i, x: ('T', i, x)
    e = lambda i, y: ('E', i, y)
    r = lambda i: ('R', i) if i else zero
    edges = {(r(i), r(i+1)) for i in range(q)} | {(r(q), z(0))}
    for x in nodes:
        if x in out:
            edges.add((z(x), t(0, x)))
            edges.update((t(i, x), t(i+1, x)) for i in range(q))
            edges.add((t(q, x), e(q, f[x])))
        if x in inc:
            edges.add((e(0, x), z(x)))
            edges.update((e(i+1, x), e(i, x)) for i in range(q))
    for y in inc:
        assert (t(q, g[y]), e(q, y)) in edges
    expected = ends(source, 0)
    assert ends(edges, zero) == {z(x) for x in expected}
    return frozenset(x >= len(f)//2 for x in expected)


def graph(n, edges):
    f = list(range(n))
    g = list(range(n))
    for x, y in edges:
        f[x], g[y] = y, x
    return f, g


def shallow(edges, invalid):
    # Independent test of second stage with two primary bits and one
    # gate layer. Every derived wire here is a two-bit lookup on the input.
    # Unused proposals are arbitrary, and the isolated invalid label can
    # falsely advertise edges to itself.
    f, g = graph(4, edges)
    alphabet = range(4)
    outs = {x for x, _ in edges} | invalid
    ins = {y for _, y in edges} | invalid
    def row(x):
        return (x | f[x]<<2 | g[x]<<4 | (x in outs)<<6 | (x in ins)<<7
                | (x in invalid)<<8 | (x != 0)<<9)
    shift = row(0)
    J = [row(x) ^ shift for x in alphabet]
    actual = [v ^ shift for v in range(1024)]
    masked = {-1: 0, 0: 3, 1: 1023}
    root = ('U', 0, 0, 0)

    def z(x):
        return ('Z', 0, J[x], int(x == 0))

    def allowed(s):
        slot, i, a, b = s
        if slot == 'U':
            return True
        word = actual[b if slot == 'E' else a]
        if word & 256:
            return False
        if slot == 'Z':
            return True  # The reverse transition must validate the tag.
        return bool(word & (64 if slot == 'T' else 128))

    def reeval(word):
        return J[word & 3]

    def cross(part, whole, direction, depth):
        # Recompute the nonprimary bits from the old partial record and
        # the primary bits from the full record of the other label.
        return ((reeval(part) & ~3) | ((actual[whole] >> direction) & 3)) & masked[depth]

    def step(s, forward):
        slot, i, a, b = s
        if slot == 'U':
            return z(0) if forward else root
        if slot == 'Z':
            if forward:
                return ('T', -1, a, 0) if actual[a] & 64 else None
            if b:
                # Simultaneous activation has no clean target.
                return None if actual[a] & 128 else root
            return ('E', -1, 0, a) if actual[a] & 128 else None
        if slot == 'T':
            if not forward and i == -1:
                return ('Z', 0, reeval(a), int(not (actual[a] & 512)))
            if forward and i == 1:
                return ('E', 1, reeval(a), cross(b, a, 2, 1))
            j = i+1 if forward else i-1
            return ('T', j, reeval(a), cross(b, a, 2, j))
        if forward and i == -1:
            return ('Z', 0, reeval(b), 0)
        if not forward and i == 1:
            return ('T', 1, cross(a, b, 4, 1), reeval(b))
        j = i-1 if forward else i+1
        return ('E', j, cross(a, b, 4, j), reeval(b))

    def candidates():
        yield root
        for full in range(1024):
            for tag in (0, 1):
                yield ('Z', 0, full, tag)
            for i, mask in masked.items():
                for part in range(mask+1):
                    yield ('T', i, full, part)
                    yield ('E', i, part, full)

    expected = {(root, z(0))}
    for x, y in edges:
        path = [z(x)] + [('T', i, J[x], J[y] & masked[i]) for i in (-1, 0, 1)]
        path += [('E', i, J[x] & masked[i], J[y]) for i in (1, 0, -1)] + [z(y)]
        expected.update(zip(path, path[1:]))
    count, found = 0, set()
    for u in candidates():
        if allowed(u):
            count += 1
            v = step(u, True)
            if v is not None and allowed(v) and step(v, False) == u:
                found.add((u, v))
    assert found == expected
    assert ends(found, root) == {z(x) for x in ends(edges, 0)}
    return count, len(found)


if __name__ == "__main__":
    counts = Counter()
    for f in product(range(4), repeat=4):
        if f[0] != 0:
            for g in product(range(4), repeat=4):
                if g[0] == 0 and g[f[0]] == 0:
                    counts[tuple(sorted(first_stage(f, g)))] += 1
    print("two-bit valid source pairs", sum(counts.values()), counts)
    for edges, required in [
        ([(0, 1)], {0}), ([(0, 4), (5, 6)], {1}),
        ([(0, 1), (2, 4), (4, 2)], {0}), ([(0, 4), (1, 2)], {0, 1}),
        ([(0, 1), (2, 4)], {0, 1})]:
        assert first_stage(*graph(8, edges)) == required
    print("five three-bit controls passed")
    for edges, invalid in [({(0, 2), (1, 3)}, set()), ({(0, 1), (2, 2)}, {3}),
                           ({(0, 2), (2, 1), (1, 3)}, set())]:
        print("one-layer clean candidates and edges", *shallow(edges, invalid))
