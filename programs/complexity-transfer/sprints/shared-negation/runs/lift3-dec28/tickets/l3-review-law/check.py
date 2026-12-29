"""Small independent physical control. No large-order hardness is inferred."""
from itertools import combinations, product


def subsets(items):
    for n in range(len(items) + 1):
        yield from map(frozenset, combinations(items, n))


def odd(mask):
    return mask.bit_count() & 1


def build():
    # A four-cycle with two labels. A bit of the permission word gives
    # one tuple vertex permission to turn on all its used incidences.
    adj, trees, slopes = {}, [], {}

    def new():
        i = len(adj)
        adj[i] = set()
        return i

    def link(a, b, slope=0):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
        slopes[frozenset((a, b))] = slope

    def tree(leaves, slope):
        spine = [new() for _ in range(len(leaves)-2)]
        for u, v in zip(spine, spine[1:]):
            link(u, v, slope)
        for i, u in enumerate(leaves):
            link(u, spine[min(max(i-1, 0), len(spine)-1)], slope)
        trees.append((leaves, spine))

    ports = [[new() for _ in range(4)] for _ in range(4)]
    for i, row in enumerate(ports):
        for label in range(2):
            left = [u for t, u in enumerate(row) if t % 2 == label]
            right = [u for t, u in enumerate(ports[(i+1) % 4]) if t // 2 == label]
            tree(left+right, 1 << (2*i+label))
    # Slope masks use coordinates 0..7 for table entries and bit 8 for one.
    anchor = new()
    tree(ports[0]+[anchor], 256)
    path = [new() for _ in range(7)]
    stem = [anchor]+path
    for a, b in zip(stem, stem[1:]):
        link(a, b, 256)
    live = {u: frozenset(nbrs) for u, nbrs in adj.items()}
    # One fresh vertex per missing incidence, then a cycle and antipodal
    # matching on the even number of fresh vertices.
    outer = []
    for u in live:
        for _ in range(4-len(adj[u])):
            outer.append(new())
            link(u, outer[-1])
    half = len(outer)//2
    assert half >= 2 and len(outer) == 2*half
    for i, u in enumerate(outer):
        link(u, outer[i-1])
        if i < half:
            link(u, outer[i+half])
    assert all(len(nbrs) == 4 for nbrs in adj.values())
    empty = frozenset()
    fixed = {u: {empty} for u in adj}
    for _, spine in trees:
        for u in spine:
            fixed[u] = {s for s in subsets(live[u]) if len(s) % 2 == 0}
    for u in stem:
        fixed[u].add(live[u])
    fixed[path[-1]].remove(empty)
    return adj, trees, slopes, ports, anchor, path, live, fixed


def run():
    adj, trees, slopes, ports, anchor, path, live, fixed = build()
    empty = frozenset()
    source, charge = path[-1], path[0]
    addresses = list(product(range(2), repeat=4))

    def coherent(word):
        return [2*word[i-1]+word[i] for i in range(4)]

    def enabled(row):
        return {ports[i][t] for i, t in enumerate(row)}

    def permitted(column):
        def entry(i, r):
            return (column >> (2*(i % 4)+r)) & 1
        return [{t for t in range(4)
                 if entry(i-1, t//2) ^ entry(i, t % 2) == int(i == 0)}
                for i in range(4)]

    def vetoes(lists):
        # The parent checks a common label per edge and vetoes collisions.
        # The independent version vetoes every incompatible adjacent pair.
        covered = all(lists)
        meet = all(any(t % 2 == s//2 for t in lists[i-1] for s in lists[i])
                   for i in range(4))
        collision = any(len(row) > 1 for row in lists)
        conflict = any(t % 2 != s//2 for i in range(4)
                       for t in lists[i-1] for s in lists[i])
        return covered and meet, collision, covered, conflict

    # Check a physical coherent assignment for every address row.
    exact_rows = set()
    for word in addresses:
        row = coherent(word)
        exact_rows.add(tuple(frozenset([t]) for t in row))
        on = enabled(row)
        stars = {u: live[u] if u in on | {anchor, *path} else empty for u in adj}
        for leaves, spine in trees:
            prev = False
            for i, u in enumerate(spine):
                chosen = {v for v in leaves if v in adj[u] and u in stars[v]}
                if prev:
                    chosen.add(spine[i-1])
                prev = bool(len(chosen) % 2)
                if prev:
                    chosen.add(spine[i+1])
                stars[u] = frozenset(chosen)
            assert not prev
        for u, star in stars.items():
            assert star in fixed[u] or (u in on and star == live[u])
            assert all((v in star) == (u in stars[v]) for v in adj[u])

    # Realize actual two-entry tables at every common edge. Relocate the
    # source parity to the prescribed charge by the path offsets.
    offsets = {frozenset(pair) for pair in zip(path, path[1:])}
    tested = 0
    for column in range(256):
        lists = permitted(column)
        on = {ports[i][t] for i, row in enumerate(lists) for t in row}
        table = {e: (int(e in offsets), int(e in offsets) ^ odd((256+column) & mask))
                 for e, mask in slopes.items()}
        for u, nbrs in adj.items():
            for star in fixed[u] | ({live[u]} if u in on else set()):
                assert sum(table[frozenset((u, v))][v in star] for v in nbrs) % 2 == (u == charge)
                tested += 1

    # For free feasibility use the bottom word. For source response
    # failure use the top. Each list is already affine at both endpoints.
    top = {u: set(rows) for u, rows in fixed.items()}
    for block in ports:
        for u in block:
            top[u].add(live[u])

    def feasible(region, unit):
        edges = [(u, v) for u in region for v in adj[u] & region if u < v]
        menus = {}
        for u in region:
            if unit:
                menus[u] = top[u] if u == source else {a ^ b for a in top[u] for b in top[u]}
            else:
                menus[u] = {a & region for a in fixed[u]}
        for chosen in subsets(edges):
            stars = {u: set() for u in region}
            for u, v in chosen:
                stars[u].add(v)
                stars[v].add(u)
            if all(frozenset(stars[u]) in menus[u] for u in region):
                return True
        return False

    # Disconnected regions decompose across their connected components.
    regions = {frozenset([u]) for u in adj}
    free = unit = 0
    for _ in range(4):
        for region in regions:
            assert feasible(region, False)
            free += 1
            if source in region:
                assert not feasible(region, True)
                unit += 1
        regions = {region | {v} for region in regions for u in region for v in adj[u]-region}

    # Raw inputs here are unrestricted. Only fixed-one coverage and the
    # 16 independent permission bits are observed. Other ports can vary.
    hits = 0
    for lists in product(list(subsets(range(4))), repeat=4):
        local, collision, covered, conflict = vetoes(lists)
        for pins in (False, True):
            expected = pins and lists in exact_rows
            for allow, stop in ((local, collision), (covered, conflict)):
                high = stop or (pins and allow)
                assert int(high) - int(stop) == expected
            hits += expected

    # Without the pins, a row supported only at tuple vertices is covered
    # by the all-zero table. Without a veto a full negative column passes.
    row = coherent(addresses[0])
    assert charge not in enabled(row)
    assert vetoes([{t} for t in row]) == (True, False, True, False)
    assert vetoes(permitted(0b10101010)) == (True, True, True, True)
    print('host vertices, rows, columns, checked tuples:', len(adj), len(exact_rows), 256, tested)
    print('regions, source units, pin and permission patterns, hits:', free, unit, 2*16**4, hits)


def expansion():
    # Four formal inputs with repeated and correlated computed arguments.
    checks = functions = 0
    for truth in range(1 << 16):
        on = {i for i in range(16) if truth >> i & 1}
        if not all(i | (1 << j) in on for i in on for j in range(4)):
            continue
        functions += 1
        terms = {i for i in on if not any(j != i and j & i == j for j in on)}
        for a, b, c in product((0, 1), repeat=3):
            shared = (a & b) | c
            args = [shared, a | shared, shared, b & shared]
            actual = sum(v << i for i, v in enumerate(args))
            assert any(t & actual == t for t in terms) == (actual in on)
            checks += 1
    assert functions == 168
    print('monotone truth tables, evaluations on shared producers:', functions, checks)


if __name__ == '__main__':
    run()
    expansion()
