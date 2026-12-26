"""Finite checks of the two count comparisons and their fixed graph maps."""

from itertools import combinations, permutations, product
from math import comb


def edge(x, y):
    assert x != y
    return (min(x, y), max(x, y))


def adj(n, edges):
    out = [set() for _ in range(n)]
    for x, y in edges:
        out[x].add(y)
        out[y].add(x)
    return out


def parts(n, edges):
    nb = adj(n, edges)
    unseen = set(range(n))
    result = []
    while unseen:
        todo = [unseen.pop()]
        group = set(todo)
        while todo:
            u = todo.pop()
            new = nb[u] & unseen
            todo.extend(new)
            unseen.difference_update(new)
            group.update(new)
        result.append(frozenset(group))
    return result


def sizes(n, edges):
    return sorted(map(len, parts(n, edges)))


# The eligibility guard requires an internal neighbour for every
# remaining vertex. Test both maps in every order of each component.
patterns = 0
for n, zsizes, ysizes in [(2, [1, 1, 2], [1, 1]),
                          (3, [1, 1, 1, 1, 2], [1, 2]),
                          (5, [1, 1, 1, 1, 3, 3], [1, 1, 3])]:
    for path in permutations(range(n)):
        nb = adj(n, {edge(i, j) for i, j in zip(path, path[1:])})
        Z, Y = set(), set()
        for i in range(n):
            for j in nb[i]:
                if all(nb[k] - {i, j} for k in set(range(n)) - {i, j}):
                    Z.add(edge(i, j))
            for j, k in combinations(nb[i], 2):
                if all(nb[l] - {i, j, k} for l in set(range(n)) - {i, j, k}):
                    Z.add(edge(i, i+n))
                    Y.add(edge(j, k))
        assert sizes(2*n, Z) == zsizes and sizes(n, Y) == ysizes
        patterns += 1
print(patterns, "labelled path checks")


def triples(n):
    for threes in range(n//3+1):
        for twos in range((n-3*threes)//2+1):
            yield n-3*threes-2*twos, twos, threes


def weak(total, h):
    if h == 1:
        yield (total,)
        return
    for i in range(total+1):
        for rest in weak(total-i, h-1):
            yield (i, *rest)


comparisons = margins = 0
for n in range(2, 15):
    h = (n-1).bit_length()
    for (a, x, p), (b, y, q) in product(triples(n), repeat=2):
        k = x+p-y-q
        d = y+2*q-x-2*p
        if k <= 0 or d < k:
            continue
        comparisons += 1
        assert a-b == d-k and x-y == d+2*k and q-p == d+k
        C = h*n
        assert a+2*x+3*C == b+2*y+3*(C+d+k)
        assert x+C == y+C+d+2*k and x+2*C+d == y+2*(C+d+k)
        for upper in weak(q, h):
            allowed = [u for u in weak(p, h) if all(i <= j for i, j in zip(u, upper))]
            assert len(allowed) <= comb(h+d+k-1, d+k)
            for lower in allowed:
                extra = [n-i for i in lower]
                assert sum(extra) == C-p
                assert all(i+j == n for i, j in zip(lower, extra))
                assert sum(i+j-n for i, j in zip(upper, extra)) == d+k
                margins += 1
print(comparisons, "count comparisons,", margins, "feasible histogram checks")


def level(a, b):
    return (a ^ b).bit_length()  # height above leaves of their common ancestor


ordered_pairs = 0
for h in range(1, 4):
    leaves = 2**h
    pairs = list(permutations(range(leaves), 2))
    moves = []
    for flips in range(1 << (leaves-1)):
        trans = []
        for leaf in range(leaves):
            node = 1
            for i in reversed(range(h)):
                bit = ((leaf >> i) ^ (flips >> (node-1))) & 1
                node = 2*node + bit
            trans.append(node-leaves)
        moves.append(trans)
    for a, b in pairs:
        orbit = {(p[a], p[b]) for p in moves}
        assert orbit == {(x, y) for x, y in pairs if level(a, b) == level(x, y)}
        ordered_pairs += 1
print(ordered_pairs, "ordered port-pair orbits checked")


def unit(h):
    leaves = 2**h
    edges = {edge(x-1, x//2-1) for x in range(2, 2*leaves)}
    ports = []
    size = 2*leaves-1
    for i in range(leaves):
        cycle = [leaves-1+i, size, size+1, size+2, size+3]
        edges.update(edge(x, y) for x, y in zip(cycle, cycle[1:]+cycle[:1]))
        ports.append(size)
        size += 4
    return size, edges, ports


def product_check(n, edges, t):
    X = {edge(t*i+a, t*j+a) for i, j in edges for a in range(t)}
    fibre = {edge(t*i+a, t*i+b) for i in range(n) for a, b in combinations(range(t), 2)}
    Y = X | fibre
    nb = adj(n*t, Y)
    assert all(len(s) in (t+1, t+2) for s in nb)
    if t == 2:
        found = {(i, j) for i, j in Y
                 if sum(len((nb[k]-{i}) & (nb[j]-{i})) for k in nb[i]-{j}) >= 2}
    elif t > 2:
        found = {(i, j) for i, j in Y if nb[i] & nb[j]}
    else:
        found = set()
    assert found == fibre
    assert {edge(i//t, j//t) for i, j in Y-found} == edges


def pentagon_edges(n, edges):
    nb = adj(n, edges)
    out = set()
    for i, j in edges:
        for x in nb[j]-{i}:
            for y in nb[x]-{i, j}:
                if (nb[y] & nb[i]) - {i, j, x, y}:
                    out.add((i, j))
    return out


cases = 0
for h in range(1, 5):
    size, E, ports = unit(h)
    assert size == 6*2**h-1
    for index in range(h+2):
        # Singles, pairs, and one representative per triple shape.
        length = min(index+1, 3)
        N = length*size
        internal = {edge(i*size+x, i*size+y) for i in range(length) for x, y in E}
        links = set()
        if length >= 2:
            links.add(edge(ports[0], size+ports[0]))
        if length == 3:
            links.add(edge(size+ports[2**(index-2)], 2*size+ports[0]))
        graph = internal | links
        five = pentagon_edges(N, graph)
        marked = {x for e in five for x in e}
        assert len(marked) == length*5*2**h
        recovered = five | {(i, j) for i, j in graph if i not in marked or j not in marked}
        assert recovered == internal and sizes(N, recovered) == [size]*length
        for t in range(1, 5):
            product_check(N, graph, t)
            cases += 1
print(cases, "component and product recovery checks")
