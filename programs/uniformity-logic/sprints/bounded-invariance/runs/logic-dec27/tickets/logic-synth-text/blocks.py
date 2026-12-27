"""Finite controls of interpretation.md. No search for source computations."""
from itertools import islice, permutations, product
from math import factorial


def scheme(q):
    assert q > 0
    m = 1
    while factorial(m) < q:
        m += 1
    return m+2, tuple(islice(permutations(range(2, m+2)), q))


def encode(codes, labels, second):
    k = len(codes[0])+2
    pairs = [k*i+j for i in range(len(labels)) for j in (0, 1)]
    payload = [k*i+j for i in second for j in codes[labels[i]]]
    return tuple(pairs+payload)  # path offsets in increasing auxiliary rank


def path(size):
    return {(i, i+1) for i in range(size-1)}


def adjacent(order):
    return set(zip(order, order[1:]))


class Bad(Exception):
    pass


def read(codes, order, edges, check_joins=True):
    """Evaluate the guard and decode using only the input relations."""
    k = len(codes[0])+2
    n = len(order)
    if set(order) != set(range(n)):
        raise Bad("order")
    rank = {v: i for i, v in enumerate(order)}
    fwd, back = dict(edges), {b: a for a, b in edges}
    if len(fwd) != len(edges) or len(back) != len(edges):
        raise Bad("injection")

    # A walk might visit its start again. Do not assume path structure.
    starts = {}
    for v in order:
        if v in back and rank[back[v]] < rank[v]:
            continue
        block = [v]
        for _ in range(k-1):
            u = fwd.get(block[-1])
            if u is None or rank[u] <= rank[v]:
                break
            block.append(u)
        if len(block) == k:
            starts[v] = tuple(block)
    if not starts:
        raise Bad("empty")
    offsets = {}
    for block in starts.values():
        for i, u in enumerate(block):
            if u in offsets and offsets[u] != i:
                raise Bad("duplicate")
            offsets[u] = i
    if len(offsets) != n:
        raise Bad("omission")
    joins = {(v, fwd[w[-1]]) for v, w in starts.items()
             if fwd.get(w[-1]) in starts}
    if check_joins and joins != adjacent(tuple(starts)):
        raise Bad("join")
    low = [v for v in order if offsets[v] < 2]
    if list(order[:len(low)]) != low or any(rank[w[1]] != rank[v]+1 for v, w in starts.items()):
        raise Bad("low pair")
    colors = []
    for w in starts.values():
        choices = [a for a, p in enumerate(codes)
                   if all(rank[w[j]] == rank[w[i]]+1 for i, j in zip(p, p[1:]))]
        if not choices:
            raise Bad("letter")
        assert len(choices) == 1
        colors.append(choices[0])
    blocks = tuple(starts.values())
    second = tuple(sorted(range(len(blocks)), key=lambda i: rank[blocks[i][2]]))
    return blocks, tuple(colors), second


def rejected(reason, *args):
    try:
        read(*args)
    except Bad as failure:
        assert failure.args == (reason,), failure
        return
    raise AssertionError("missed " + reason)


def check_graphs():
    total = accepting = 0
    for q in (1, 2):
        k, codes = scheme(q)
        order = tuple(range(k))
        arcs = tuple(product(order, repeat=2))
        encoded = {frozenset(adjacent(tuple(perm.index(i) for i in order)))
                   for a in range(q) for perm in [encode(codes, (a,), (0,))]}
        valid = 0
        for mask in range(1 << len(arcs)):
            edges = frozenset(e for i, e in enumerate(arcs) if mask >> i & 1)
            total += 1
            try:
                blocks, colors, second = read(codes, order, edges)
            except Bad:
                assert edges not in encoded
            else:
                assert edges in encoded and len(blocks) == 1 and second == (0,)
                assert blocks[0] == tuple(encode(codes, colors, second).index(v) for v in order)
                valid += 1
        assert valid == q
        accepting += valid
    print(total, "digraphs at singleton scales,", accepting, "accepted")


def check_orders():
    total = accepting = 0
    for q, n in ((1, 1), (2, 1), (3, 1), (1, 2), (2, 2)):
        k, codes = scheme(q)
        vertices, edges = tuple(range(k*n)), path(k*n)
        truth = {encode(codes, letters, second): (letters, second)
                 for letters in product(range(q), repeat=n)
                 for second in permutations(range(n))}
        assert len(truth) == q**n * factorial(n)
        for order in permutations(vertices):
            total += 1
            try:
                blocks, labels, second = read(codes, order, edges)
            except Bad:
                assert order not in truth
            else:
                assert truth[order] == (labels, second)
                assert sum(blocks, ()) == vertices
                assert order[:2] == (0, 1)
                try:
                    read(codes, (1, 0)+order[2:], edges)
                except Bad:
                    pass
                else:
                    raise AssertionError("first swap")
                accepting += 1
    print(total, "path orders,", accepting, "accepted and reversed by first swap")


def attacks():
    _, codes = scheme(2)
    order = encode(codes, (0, 1), (1, 0))
    edges = path(8)
    detached = edges - {(3, 4)} | {(7, 4)}
    assert read(codes, order, detached, check_joins=False)[1:] == ((0, 1), (1, 0))
    rejected("join", codes, order, detached)
    rejected("join", codes, order, edges - {(3, 4)})
    rejected("injection", codes, order, edges | {(2, 5)})
    rejected("omission", codes, order + (8,), edges)
    rejected("duplicate", codes, (0, 2, 1, 3, 4, 5), path(6))
    rejected("empty", codes, (), set())
    rejected("order", codes, (0, 1, 2, 2), path(4))
    _, three = scheme(3)
    rejected("letter", three, (0, 1, 4, 3, 2), path(5))  # unused code
    # A sentence mentioning only letter 0 must still be allowed letter 1.
    assert read(codes, (0, 1, 3, 2), path(4))[1] == (1,)
    # Two adjacent groups in second order. Their offset-two vertices
    # need not be adjacent in the auxiliary order.
    data = encode(codes, (0, 0), (1, 0))
    j = adjacent([v for v in data if v in (2, 6)])
    assert j == {(6, 2)} and (6, 2) not in adjacent(data)
    # Rebinding z locally when testing S2(x,y) must not capture z=x.
    r2 = {(i, i+2) for i in range(6)}
    x, y, z = 4, 0, 4
    def fork(mid):
        return (x, mid) in r2 and any((mid, end) in j and (y, end) in r2 for end in data)
    correct = any(fork(mid) for mid in data) and z == x
    captured = any(fork(mid) and mid == x for mid in data)
    assert correct and not captured
    print("cycle, cut, chord, coverage, code, adjacency and capture controls passed")


if __name__ == "__main__":
    attacks()
    check_graphs()
    check_orders()
