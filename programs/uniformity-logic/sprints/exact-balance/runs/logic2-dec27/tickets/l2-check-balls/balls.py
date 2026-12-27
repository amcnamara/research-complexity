"""Structural controls at radius two. All graphs are simple except the named block example."""
from collections import Counter, defaultdict
from itertools import chain, combinations, permutations, product


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for x, y in edges:
        assert x != y and y not in adj[x] and max(len(adj[x]), len(adj[y])) < 3
        adj[x].add(y)
        adj[y].add(x)
    return adj


def components(adj):
    unseen = set(range(len(adj)))
    groups = []
    while unseen:
        root = unseen.pop()
        todo = [root]
        for x in todo:
            new = adj[x] & unseen
            todo.extend(new)
            unseen -= new
        groups.append(todo)
    return groups


def ball(adj, color, v, *, ambient=True, boundary=True):
    """Canonicalize all permitted vertex orders inside each invariant class."""
    near = adj[v]
    far = set().union(*(adj[x] for x in near)) - near - {v}
    groups = defaultdict(list)
    for d, layer in enumerate(({v}, near, far)):
        for x in layer:
            groups[d, color[x], len(adj[x]) if ambient else None].append(x)
    blocks = sorted(groups)
    labels = tuple((k, len(groups[k])) for k in blocks)

    def matrix(order):
        return tuple(int(b in adj[a]) for a, b in combinations(order, 2)
                     if boundary or a not in far or b not in far)

    least = min(matrix(tuple(chain.from_iterable(parts)))
                for parts in product(*(permutations(groups[k]) for k in blocks)))
    return labels, least


def columns(order, closed):
    return zip(order, order[1:] + (order[:1] if closed else []))


def mobius(split):
    # Exactly one seam crosses the rails. When split it stays on the piece
    # containing column 71. The local side names have no semantic significance.
    n = 72
    length = 12 if split else n
    edges = [(2*i, 2*i+1) for i in range(n)]
    for start in range(0, n, length):
        for i, j in columns(list(range(start, start + length)), True):
            for side in (0, 1):
                edges.append((2*i + side, 2*j + (side ^ (i == n - 1))))
    return graph(2*n, edges), [i % 4 for i in range(n) for _ in range(2)]


def pentagons(split):
    # A chain of pentagons, with alternate rails subdivided, different endpoint
    # marks, and some pendant leaves. Cut five twelve-column cycles from its middle.
    n = 73
    edges = [(2*i, 2*i+1) for i in range(n)]
    color = [6 if i == 0 else 7 if i == n-1 else i % 6 for i in range(n) for _ in (0, 1)]
    mid = {}
    for i in range(n-1):
        mid[i] = len(color)
        color.append(8 + i % 2)
        if i % 3 != 1:
            edges.append((mid[i], len(color)))
            color.append(10)
    if split:
        pieces = [(list(range(6)) + list(range(66, n)), False)]
        pieces.extend((list(range(i, i + 12)), True) for i in range(6, 66, 12))
    else:
        pieces = [(list(range(n)), False)]
    for order, closed in pieces:
        for i, j in columns(order, closed):
            s = i % 2
            edges += [(2*i + s, mid[i]), (mid[i], 2*j + s),
                      (2*i + 1-s, 2*j + 1-s)]
    return graph(len(color), edges), color


def replacement(example):
    a, c = example(False)
    b, k = example(True)
    assert c == k and list(map(len, a)) == list(map(len, b)) and a != b
    assert len(components(a)) == 1 and len(components(b)) == 6
    for v in range(len(a)):
        assert ball(a, c, v) == ball(b, k, v), v
    print(example.__name__, len(a), "rooted views preserved, component orders",
          sorted(map(len, components(b))))


def sensitive():
    # Closing two pieces as five-cycles adds a boundary edge in EVERY view.
    a = graph(10, ((i, (i+1) % 10) for i in range(10)))
    b = graph(10, ((j+i, j+(i+1) % 5) for i in range(5) for j in (0, 5)))
    c = [0]*10
    for v in range(10):
        assert ball(a, c, v, boundary=False) == ball(b, c, v, boundary=False)
        assert ball(a, c, v) != ball(b, c, v)
    # A remote leaf affects only the ambient label in the tested ball.
    a = graph(6, ((i, i+1) for i in range(4)))
    b = graph(6, ((i, i+1) for i in range(5)))
    assert ball(a, c, 2, ambient=False) == ball(b, c, 2, ambient=False)
    assert ball(a, c, 2) != ball(b, c, 2)
    # A fixed root cannot silently exchange its colour with a neighbour.
    x = [0, 1, 2, 3, 4, 5]
    y = [0, 2, 1, 3, 4, 5]
    assert ball(a, x, 2) != ball(a, y, 2)
    print("boundary, degree and colour mutations detected")


def short_cycles(adj):
    def extend(path):
        first = path[0]
        for v in adj[path[-1]]:
            if v == first and len(path) >= 3 and path[1] < path[-1]:
                yield path
            if len(path) < 5 and v > first and v not in path:
                yield from extend(path + (v,))
    return [c for x in range(len(adj)) for c in extend((x,))]


def ends(c):
    return [(x, y) for x, y in zip(c, c[1:] + c[:1], strict=True)]


def key(x, y):
    return min(x, y), max(x, y)


def select(cycles, reverse):
    family = []
    taken = set()
    for c in sorted(sorted(cycles, reverse=reverse), key=len):
        if len(c) == 3:
            family.append(c)
            continue
        arcs = {(c+c)[i:i+4] for i in range(len(c))}
        if taken.isdisjoint(arcs):
            family.append(c)
            taken.update(arcs)
            taken.update(a[::-1] for a in arcs)
    return family


def project(adj, reverse):
    cycles = short_cycles(adj)
    family = select(cycles, reverse)
    omitted = len(cycles) - len(family)
    rounds = []
    while True:
        uses = Counter(key(x, y) for c in family for x, y in ends(c))
        live, subs = [], {}
        for c in family:
            private = [(i, e) for i, e in enumerate(ends(c)) if uses[key(*e)] == 1]
            if not private:
                live.append(c)
                continue
            i, (x, y) = private[-1 if reverse else 0]
            # Traverse the rest from y back to x.
            path = (c+c)[i+1:i+1+len(c)]
            assert path[0] == y and path[-1] == x
            subs[y, x] = list(zip(path, path[1:]))
            subs[x, y] = list(zip(path[::-1], path[-2::-1]))
        if not subs:
            break
        assert all(e not in subs for p in subs.values() for e in p)
        rounds.append(subs)
        family = live
    core = {key(x, y) for c in family for x, y in ends(c)}
    blocks = components(graph(len(adj), core))
    block = {x: i for i, group in enumerate(blocks) for x in group}
    erased = {e for step in rounds for e in step}
    # Use actual ordered endpoint identities to distinguish parallel projected edges.
    image = {(x, y): ([] if block[x] == block[y] else [(x, y)])
             for x in range(len(adj)) for y in adj[x] if (x, y) not in erased}
    for step in reversed(rounds):
        for edge, path in step.items():
            image[edge] = list(chain.from_iterable(image[e] for e in path))
    for (x, y), walk in image.items():
        v = block[x]
        for a, b in walk:
            assert v == block[a] and block[a] != block[b]
            v = block[b]
        assert v == block[y]
        assert image[y, x] == [(b, a) for a, b in reversed(walk)]

    def visit(x, root, depth, stack):
        if not depth:
            return 0
        count = 0
        for y in adj[x]:
            s = stack.copy()
            for a, b in image[x, y]:
                if s and s[-1] == (b, a):
                    s.pop()
                else:
                    s.append((a, b))
            if y == root:
                assert not s
                count += 1
            count += visit(y, root, depth-1, s)
        return count

    checks = sum(visit(x, x, 5, []) for x in range(len(adj)))
    return omitted, len(rounds), max(map(len, blocks)), max(map(len, image.values())), checks


def projection_tests():
    theta = graph(5, [(0,1), (0,2), (2,1), (0,3), (3,4), (4,1)])
    clique = graph(4, combinations(range(4), 2))
    # Delete a single outer edge of a dodecahedron so the peeling requires
    # several rounds. Two intact pentagonal rings remain at the outset.
    opened = graph(20, [(i, (i+1) % 10) for i in range(1, 10)]
                   + [(10+i, 10+(i+2) % 10) for i in range(10)]
                   + [(i, i+10) for i in range(10)])
    fixtures = [theta, clique, opened, mobius(False)[0], pentagons(False)[0]]
    total = 0
    for g in fixtures:
        for reverse in (False, True):
            stats = project(g, reverse)
            if g is theta:
                assert stats[0] == 1
            if g is clique:
                assert stats[2] == 4
            if g is opened:
                assert stats[1] > 1
            total += stats[-1]
            print("order", len(g), "reverse", reverse, "omitted/rounds/block/word/checks", stats)
    print(total, "closed walks of lengths one through five")


def frozen_walks():
    # Two frozen pairs of parallel edges and an added two-edge connector.
    # Arc numbers carry signs for direction. Neither added edge is on a
    # simple cycle. They still occur in a cyclically reduced closed walk.
    edges = {1: (0,1), 2: (1,0), 3: (2,3), 4: (3,2), 5: (0,4), 6: (4,2)}
    word = [1,2,5,6,3,4,-6,-5]

    def arc(i):
        return edges[i] if i > 0 else edges[-i][::-1]

    for i, j in zip(word, word[1:] + word[:1], strict=True):
        assert arc(i)[1] == arc(j)[0] and i != -j
    for drop in (5, 6):
        assert len(components(graph(5, [edges[i] for i in (1,3,5,6) if i != drop]))) == 2
    with_shortcut = graph(5, [edges[5], edges[6], (0,2)])
    assert short_cycles(with_shortcut) == [(0,2,4)]

    # Swapping leaves preserves views of all walks (two kinds, hub and
    # leaf), but the base of a closed word need not be preserved. This
    # tests the abstract replay lemma only, without the projection premise.
    def system(swapped):
        nxt = [(i+1) % 3 for i in range(3)] + [3+(i+1) % 9 for i in range(9)]
        leaves = list(range(12, 24))
        if swapped:
            leaves[0], leaves[3] = leaves[3], leaves[0]
        # For each departure port, store destination and arrival port.
        return [[(nxt[i], 1), (nxt.index(i), 0), (leaves[i], 0)] for i in range(12)] + [
            [(leaves.index(i), 2)] for i in range(12,24)]

    def walk(g, x, ports):
        visit = [x]
        tokens = []
        for p in ports:
            y, q = g[x][p]
            assert g[y][q] == (x,p)
            tokens.append((x < 12,p,q,y < 12))
            x = y
            visit.append(x)
        return visit, tokens

    old, new = system(False), system(True)
    for i in range(24):
        assert [(j < 12, q) for j, q in old[i]] == [(j < 12, q) for j, q in new[i]]
    ports = [0,0,0,0,2]
    actual, token = walk(new, 15, ports)
    direct, t = walk(old, 15, ports)
    assert t == token and actual[-1] == 15 and direct[-1] == 18
    z = actual[1]   # immediately before the surviving triangle
    b = walk(old, z, [token[0][2]])[0][-1]
    copied, t = walk(old, b, ports)
    assert t == token and b == copied[-1] == 12 and copied[1] == z
    print("mixed eight-step walk detected, five-step word closes after changing its base")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    replacement(mobius)
    replacement(pentagons)
    sensitive()
    projection_tests()
    frozen_walks()
