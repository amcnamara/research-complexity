"""Independent structural checks for the assigned product search bound."""

from collections import Counter, defaultdict, deque
from itertools import product
from math import comb


def host(q):
    edges = []
    for x, y in product(range(q), repeat=2):
        v = 8*(q*x+y)
        edges.extend((v+i, v+(i+1) % 8) for i in range(8))
        for i in range(4):
            u, w = ((x+2*y+(i & 1), y) if i < 2 else (x, y+2*x+(i & 1)))
            edges.append((v+i, 8*(q*(u % q)+w % q)+4+i))
    n = 8*q*q
    assert len({tuple(sorted(e)) for e in edges}) == len(edges) == 12*q*q
    assert all(a != b for a, b in edges)
    assert Counter(u for e in edges for u in e) == Counter({u: 3 for u in range(n)})
    return edges


def two_cuts(q):
    """Remove one edge. For a spanning tree of the remainder, find the set
    of other edges crossing every tree cut by folding bit vectors up the tree.
    Every non-tree edge can already be deleted while keeping the tree.
    """
    edges = host(q)
    n = 8*q*q
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    for lost in range(len(edges)):
        parent = [-1]*n
        parent[0] = 0
        order = [0]
        tree = {lost}
        for u in order:
            for v, i in adj[u]:
                if i != lost and parent[v] < 0:
                    parent[v] = u
                    order.append(v)
                    tree.add(i)
        assert len(order) == len(tree) == n
        boundary = [0]*n
        for i, (u, v) in enumerate(edges):
            if i not in tree:
                boundary[u] ^= 1 << i
                boundary[v] ^= 1 << i
        for v in reversed(order[1:]):
            assert boundary[v] != 0
            boundary[parent[v]] ^= boundary[v]
        assert boundary[0] == 0
    return comb(len(edges), 2)


def path(edges, pool, start, goal):
    adj = defaultdict(list)
    for e in pool:
        u, v = edges[e]
        adj[u].append((v, e))
        adj[v].append((u, e))
    pred = {start: None}
    todo = deque([start])
    while todo:
        u = todo.popleft()
        if u == goal:
            break
        for v, e in adj[u]:
            if v not in pred:
                pred[v] = (u, e)
                todo.append(v)
    route = set()
    while goal != start:
        goal, e = pred[goal]
        route.add(e)
    return route


def component(edges, pool, root):
    adj = defaultdict(set)
    for i in pool:
        a, b = edges[i]
        adj[a].add(b)
        adj[b].add(a)
    todo, seen = [root], {root}
    for u in todo:
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


def fixture():
    """Test the local transfer on a cubic fixture, not the fine shear embedding.
    Use H_1 for the logical graph. Subdivide every model wire once, then attach
    each midpoint by a spoke to its own vertex on a separate cycle.
    """
    coarse = host(1)
    star = [[i for i, e in enumerate(coarse) if u in e] for u in range(8)]
    count = 8*8
    raw = []
    owner = []

    def link(u, v, key):
        owner.append(key)
        raw.append((u, v))

    for f, ends in enumerate(coarse):
        for a in (0, 1):
            key = (f, a)
            roots = []
            for v in ends:
                offset = star[v].index(f)
                layer = [8*v+t for t in range(8) if t >> offset & 1 == a]
                while len(layer) > 1:
                    parents = []
                    for i in range(0, len(layer), 2):
                        link(layer[i], count, key)
                        link(layer[i+1], count, key)
                        parents.append(count)
                        count += 1
                    layer = parents
                roots.append(layer[0])
            link(*roots, key)
    assert count == 208 and len(raw) == 312
    length = len(raw)
    mid = [count+i for i in range(length)]
    ring = [count+length+i for i in range(length)]
    physical = []
    groups = defaultdict(set)
    for i, (a, b) in enumerate(raw):
        groups[owner[i]].update((2*i, 2*i+1))
        physical.extend([(a, mid[i]), (mid[i], b)])
    wires = set(range(len(physical)))
    spoke = [len(physical)+i for i in range(length)]
    physical.extend(zip(mid, ring))
    belt = [len(physical)+i for i in range(length)]
    physical.extend(zip(ring, ring[1:]+ring[:1]))
    order = count+2*length
    assert len(set(tuple(sorted(e)) for e in physical)) == len(physical)
    assert Counter(u for e in physical for u in e) == Counter({u: 3 for u in range(order)})
    all_edges = set(range(len(physical)))
    large = component(physical, all_edges-wires, ring[0])
    assert large == set(mid+ring) and 2*len(large) > order
    V = [(1 << u) ^ (1 << v) for u, v in physical]

    def boundary(edges):
        out = 0
        for e in edges:
            out ^= V[e]
        return out

    def center(v, address):
        return 8*v + sum(address.get(e, 0) << i for i, e in enumerate(star[v]))

    # A public correction is chosen before the damage. It only uses the
    # connected complement of the model wires. Its charge is dense there.
    pivot = (0, 1)
    pivot_mid = max(i for i, label in enumerate(owner) if label == pivot)
    touch = min(i for i, label in enumerate(owner) if label == (8, 0))
    assert owner[touch+1] == (8, 0) and raw[touch][1] == raw[touch+1][1]
    F0 = {belt[i] for i in range(0, length, 2)} | {spoke[i] for i in range(0, length, 3)}
    F0.add(belt[touch])
    F0.difference_update({spoke[pivot_mid], belt[pivot_mid], belt[pivot_mid-1]})
    assert not F0 & wires
    # If a used cycle edge is cut, its replacement goes through a common
    # tree parent in logical connection (8,0). Only that edge is newly lost.
    detour = {spoke[touch], spoke[touch+1], 2*touch+1, 2*(touch+1)+1}
    assert boundary(detour) == V[belt[touch]]
    broken7 = min(groups[7, 0])
    broken8 = max(groups[8, 1])
    # Hit a center that can be selected, a center on the discarded shore,
    # and an interior point after the first path from outside the network.
    cases = [
        (center(1, {0: 1}), set(), set(), 1),
        (center(0, {0: 1, 7: 1}), {broken7, broken8}, set(), 1),
        (ring[pivot_mid], {broken7, belt[touch]}, detour, 1),
        (ring[pivot_mid], {broken7, max(groups[7, 1]), belt[touch]}, detour, 1),
    ]
    stats = Counter()
    for r, D, F1, w in cases:
        assert len(component(physical, all_edges-D, 0)) == order
        c = boundary(F0) ^ (1 << r)
        assert c.bit_count() % 2 == 1 and c.bit_count() > order//4
        assert not F1 & D and boundary(F0 & D) == boundary(F1)
        fixed = (F0-D) ^ F1
        assert c ^ boundary(fixed) == 1 << r
        lost = {f for (f, a), ids in groups.items() if ids & (D | F1)}
        assert lost == ({7, 8} if D else set())
        before = set(range(len(coarse)))-lost
        assert len(component(coarse, before, 0)) == 8
        kept = set().union(*(ids for (f, a), ids in groups.items() if f in before))
        assert not kept & (fixed | D)
        z = r if r < count else mid[pivot_mid]
        approach = path(physical, all_edges-kept-D, r, z)
        assert len(approach) == int(z != r)
        fixed ^= approach
        assert c ^ boundary(fixed) == 1 << z
        assert z in {u for e in groups[pivot] for u in physical[e]}

        after = before-{pivot[0]}
        giant = component(coarse, after, w)
        assert w in coarse[0] and len(giant) > 4
        assert (0 in giant) == (not D)
        live = sorted(e for e in after if set(coarse[e]) <= giant)
        assert not set(live) & lost
        # Bob is fixed symbolically BEFORE any Alice inputs. Each nonzero
        # symbol is either constant one or a distinct bit of the full table.
        bob = {i: 1 for i in fixed | groups[pivot]}
        symbol = {(f, a): 2+2*f+a for f in live for a in (0, 1)}
        for key, letter in symbol.items():
            for i in groups[key]:
                assert i not in bob
                bob[i] = letter
        assert not D & bob.keys()
        route_cache = {}

        def route(key, u, v):
            ix = key, u, v
            if ix not in route_cache:
                route_cache[ix] = path(physical, groups[key], u, v)
            return route_cache[ix]

        for row in product((0, 1), repeat=len(live)):
            address = dict(zip(live, row))
            address[pivot[0]] = pivot[1]
            selected = {v: center(v, address) for v in giant}
            move = route(pivot, z, selected[w])
            stats["zero length"] += not move
            stats["discarded hit"] += z < 64 and z//8 not in giant
            stats["interior hit"] += z >= count
            stats["bridge"] += 0 not in giant
            stats["rows"] += 1
            alice = fixed | move
            # A full expected vector per constant/table coefficient.
            expected = {1: 1 << selected[w]}
            for f in live:
                u, v = (selected[x] for x in coarse[f])
                key = f, address[f]
                chosen = route(key, u, v)
                assert chosen and not alice & chosen
                alice.update(chosen)
                expected[symbol[key]] = (1 << u) ^ (1 << v)
            assert not alice & D
            actual = {1: c}
            for i in alice:
                # A zero Bob entry cannot contribute.
                b = bob.get(i, 0)
                if b:
                    actual[b] = actual.get(b, 0) ^ V[i]
            for b in [1, *symbol.values()]:
                assert actual.get(b, 0) == expected.get(b, 0)
                stats["coefficient vectors"] += 1
            assert all(selected[v]//8 == v for v in giant)
    assert all(stats[k] for k in ["zero length", "discarded hit", "interior hit", "bridge"])
    print("fixture vertices and physical edges:", order, len(physical))
    print(dict(stats))


def product_control():
    # Enumerate every separate one-bit relabeling, allowing constants.
    tables = {tuple(a[x] & b[y] for x, y in product((0, 1), repeat=2))
              for a, b in product(product((0, 1), repeat=2), repeat=2)}
    assert (0, 0, 0, 1) in tables and (1, 1, 1, 0) not in tables
    assert (1, 1, 1, 1) in tables and (0, 0, 0, 0) in tables
    print("distinct single-product truth tables:", len(tables))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    product_control()
    fixture()
    sizes = (1, 2, 3, 4, 6, 8, 9, 10, 12)
    print("two-edge cuts tested:", sum(two_cuts(q) for q in sizes), "on", sizes)
