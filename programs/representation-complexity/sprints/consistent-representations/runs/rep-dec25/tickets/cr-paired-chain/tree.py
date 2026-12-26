"""Exact combinatorial checks for the induced tree and block restrictions."""
from itertools import permutations, product
from random import Random

random = Random(1719)


def path(node):
    return (node,) if isinstance(node, int) else path(node[0])+path(node[1])


def tree(values):
    if len(values) == 1:
        return values[0]
    n = random.randrange(1, len(values))
    return tree(values[:n]), tree(values[n:])


def spine(node):
    if isinstance(node, int):
        return [node]
    a, b = node
    u, v = spine(a), spine(b)
    return u+[v[0]] if len(u) >= len(v) else v+[u[0]]


def monotone(seq):
    best = []
    for sign in (1, -1):
        rows = []
        for a in seq:
            base = max((s for s in rows if sign*s[-1] < sign*a),
                       key=len, default=[])
            rows.append(base + [a])
        best = max([best]+rows, key=len)
    assert len(best)**2 >= len(seq)
    return best


def sets(node):
    result = {frozenset(path(node))}
    if isinstance(node, int):
        return result
    return result | sets(node[0]) | sets(node[1])


def prune(node, keep):
    if isinstance(node, int):
        return node if node in keep else None
    a, b = (prune(x, keep) for x in node)
    if a is None or b is None:
        return a if b is None else b
    return a, b


def minimal(node, threshold):
    if len(path(node)) < threshold:
        return []
    if isinstance(node, int):
        return [node]
    return minimal(node[0], threshold) + minimal(node[1], threshold) or [node]


def extract(node, count):
    H = len(spine(node))-1
    n = len(path(node))
    a = n // (2*count*(H+1))
    assert a >= count*2
    candidates = minimal(node, a)
    assert len(candidates) >= count
    quota = a // count
    blocks = {i: sorted(path(s)) for i, s in enumerate(candidates[:count])}
    used = -1
    groups = []
    while blocks:
        i = min(blocks, key=lambda j: blocks[j][quota-1])
        chunk = blocks.pop(i)[:quota]
        assert used < chunk[0]
        groups.append(chunk[:-1])
        used = chunk[-1]  # omitted gap after this block
        blocks = {j: [x for x in ss if x > used] for j, ss in blocks.items()}
    kept = {z for group in groups for z in group}
    induced = sets(prune(node, kept))
    for i, group in enumerate(groups):
        assert frozenset(group) in induced
        if i:
            assert groups[i-1][-1]+1 < group[0]
    return len(kept)


def nested(node):
    chosen = monotone(spine(node))
    selected = sets(prune(node, set(chosen)))
    assert all(frozenset(chosen[:j]) in selected for j in range(1, len(chosen)))


def effective_links():
    # Fix an omitted stretch between two retained ones. Iterate directly on
    # the integer transfer. A single pin destroys the determinant exactly.
    M = ((1, 1), (1, 2))
    tests = 0
    for n in range(6):
        for weights in product(((1, 2), (3, 1), (1, 0), (0, 4)), repeat=n):
            A = M
            for w in weights:
                A = tuple(tuple(sum(A[i][c]*w[c]*M[c][j] for c in (0, 1))
                                for j in (0, 1)) for i in (0, 1))
            assert min(min(row) for row in A) > 0
            assert (A[0][0]*A[1][1] > A[0][1]*A[1][0]) == all(min(w) for w in weights)
            tests += 1
    return tests


if __name__ == "__main__":
    for p in permutations(range(7)):
        monotone(p)
    print("orders", 5040, "links", effective_links())
    total = 0
    for i in range(30):
        labels = list(range(8192))
        random.shuffle(labels)
        layout = tree(labels)
        nested(layout)
        total += extract(layout, 4)
    print("layouts", 30, "kept", total)
