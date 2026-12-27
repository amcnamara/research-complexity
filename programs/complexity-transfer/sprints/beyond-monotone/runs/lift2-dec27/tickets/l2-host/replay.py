"""Exact tests of the HOST construction. Run with Python 3.12+ and assertions."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product

# A symbolic bit is its affine coefficient vector, bit 0 for the constant.
# All comparisons therefore apply to EVERY assignment of Bob's table.
F = tuple(combinations(range(4), 2))[1:] + ((0, 4), (4, 1))
ROOT = 4
STAR, UNUSED = -1, -2


def tree(leaves, start):
    """Fresh degree-three internal path, using the given vertices as leaves."""
    assert len(leaves) >= 3
    last = start + len(leaves) - 3
    yield start, leaves[0]
    yield last, leaves[-1]
    for i, leaf in enumerate(leaves[1:-1], start):
        yield i, leaf
        if i != last:
            yield i, i + 1


def guest(q):
    stars = [[i for i, e in enumerate(F) if u in e] for u in range(5)]
    copies, leaves = {}, defaultdict(list)
    for u, edges in enumerate(stars):
        for t in product(range(q), repeat=len(edges)):
            k = len(copies)
            copies[u, t] = k
            for i, j in zip(edges, t, strict=True):
                leaves[i * q + j].append(k)
            if u == ROOT:
                leaves[STAR].append(k)
    o = len(copies)
    leaves[STAR].append(o)
    n, wires = o + 1, []
    for label, tips in leaves.items():
        wires.extend((a, b, label) for a, b in tree(tips, n))
        n += len(tips) - 2
    c, trees = 4 * q**3 + q**2, len(F) * q + 1
    assert o == c and len(leaves) == trees
    assert (n, len(wires)) == (4*c+2-2*trees, 6*c+2-3*trees)
    assert len({tuple(sorted((a, b))) for a, b, _ in wires}) == len(wires)
    return stars, copies, o, n, wires


def expand(n, wires):
    """Use branch sets with repeated, distinct and coincident attachments."""
    nxt, links, used = n, [], Counter()
    arms = ((0, 0, 0), (0, 0, 1), (1, 1, 1), (0, 1, 1))
    for i, (a, b, label) in enumerate(wires):
        ends = []
        for u in (a, b):
            extend = arms[u % 4][used[u]]
            used[u] += 1
            if extend:
                links.append((u, nxt, label))
                ends.append(nxt)
                nxt += 1
            else:
                ends.append(u)
        if not i:
            # A data path interior is also the near end of an unused bridge.
            assert label >= 0
            near = nxt
            links.extend((u, near, label) for u in ends)
            nxt += 1
        else:
            links.append((*ends, label))
    assert Counter(used.values()) == {1: 1, 3: n - 1}
    assert all(any(u % 4 == k and d == 3 for u, d in used.items()) for k in range(4))
    tip = nxt
    links.append((near, tip, UNUSED))
    assert len({tuple(sorted((a, b))) for a, b, _ in links}) == len(links)
    assert max(Counter(u for a, b, _ in links for u in (a, b)).values()) == 3
    return tip, links


def path(adj, a, b):
    parent = {a: None}
    todo = deque([a])
    while b not in parent:
        u = todo.popleft()
        for v, edge in adj[u]:
            if v not in parent:
                parent[v] = u, edge
                todo.append(v)
    while b != a:
        b, edge = parent[b]
        yield edge


def boundary(links, w):
    result = [0] * (max(max(a, b) for a, b, _ in links) + 1)
    for (a, b, _), bit in zip(links, w, strict=True):
        result[a] ^= bit
        result[b] ^= bit
    return result


def routing(q):
    stars, copies, o, n, wires = guest(q)
    tip, links = expand(n, wires)
    adj, part = defaultdict(list), defaultdict(lambda: defaultdict(list))
    for f, (a, b, label) in enumerate(links):
        for u, v in ((a, b), (b, a)):
            adj[u].append((v, f))
            part[label][u].append((v, f))
    correction = set(path(adj, o, tip))
    assert len(links)-1 in correction and any(links[f][2] >= 0 for f in correction)
    mask = [int(f in correction) for f in range(len(links))]
    assert [i for i, bit in enumerate(boundary(links, mask)) if bit] == [o, tip]

    def symbol(label):
        return 0 if label == UNUSED else 1 << (label + 1)

    # Bob's map is fixed before any row is known.
    table = [(m, m ^ symbol(k)) for m, (_, _, k) in zip(mask, links, strict=True)]
    decoder = [ROOT] * (tip + 1)
    for (u, _), copy in copies.items():
        decoder[copy] = u

    rows = failure_witnesses = 0
    for x in product(range(q), repeat=len(F)):
        rows += 1
        selected = [copies[u, tuple(x[i] for i in edges)] for u, edges in enumerate(stars)]
        active = set(path(part[STAR], o, selected[ROOT]))
        old = [0] * 5
        old[ROOT] = 1
        for i, (u, v) in enumerate(F):
            cell = i*q+x[i]
            route = set(path(part[cell], selected[u], selected[v]))
            assert active.isdisjoint(route)
            active.update(route)
            old[u] ^= symbol(cell)
            old[v] ^= symbol(cell)
        target = [0] * (tip + 1)
        for u, copy in enumerate(selected):
            target[copy] = old[u]

        row = [int(f in active) for f in range(len(links))]
        idx = [b[p] for p, b in zip(row, table, strict=True)]
        ip = [((1-p)*a) ^ (p*b) for p, (a, b) in zip(row, table, strict=True)]
        assert idx == ip
        got = boundary(links, idx)
        got[tip] ^= 1
        assert got == target
        assert all(not bit or bit == old[decoder[u]] for u, bit in enumerate(got))

        # Omit just the bridge flip. Witness a false sink on every row by
        # setting exactly one addressed bit at the source charge to one.
        assert idx[-1] == 1
        idx[-1] = 0
        adversary = 1 | symbol(stars[ROOT][0]*q + x[stars[ROOT][0]])
        assert boundary(links, idx)[tip] == 0
        assert (old[decoder[tip]] & adversary).bit_count() % 2 == 0
        failure_witnesses += 1
    print(f"q={q} guest={n}/{len(wires)} host={tip+1}/{len(links)} "
          f"rows={rows} pairs={rows * 2**(q*len(F))} bridge failures={failure_witnesses}")


def cover(ip):
    """A complete host DAG on the path 0--1--2, charged at 2.

    Pull back to one source edge with charge at 0. The third vertex is
    unused and both edges require a correction. Build the entire host DAG
    before taking preimages, including off-image rows and all sink labels.
    """
    rows = tuple(product(range(4 if ip else 2), repeat=2))
    cols = tuple(product(range(4), repeat=2))
    nodes, memo = [], {}

    def defects(x, y):
        def value(i, j):
            return (i & j).bit_count() % 2 if ip else (j >> i) & 1
        a, b = map(value, x, y)
        return a, a ^ b, b ^ 1

    def node(a, b, children=(), answer=None):
        key = frozenset(a), frozenset(b), children, answer
        if key not in memo:
            memo[key] = len(nodes)
            nodes.append(key)
        return memo[key]

    # For each row allow the three entire answer sets as column sets.
    # Enlarge a sink to every row where its label works on that whole set.
    single = {}
    for x in rows:
        sets = [{y for y in cols if defects(x, y)[v]} for v in range(3)]
        sinks = []
        for v, b in enumerate(sets):
            a = {z for z in rows if all(defects(z, y)[v] for y in b)}
            sinks.append(node(a, b, answer=v))
        other = node([x], sets[1] | sets[2], (sinks[1], sinks[2]))
        single[x] = node([x], cols, (sinks[0], other))

    def split(a):
        if len(a) == 1:
            return single[a[0]]
        k = len(a)//2
        return node(a, cols, (split(a[:k]), split(a[k:])))

    root = node(rows, cols, (split(rows[:-1]), split(rows[1:])))
    parents = Counter(child for _, _, kids, _ in nodes for child in kids)
    assert all(i == root or parents[i] for i in range(len(nodes)))

    def validate(dag, domain, truth):
        rect = [set(product(a, b)) for a, b, _, _ in dag]
        assert rect[root] == domain
        enlarged = overlap = merges = empty = 0
        for i, (_, _, kids, v) in enumerate(dag):
            if kids:
                j, k = kids
                assert v is None and j < i and k < i
                assert rect[i] <= rect[j] | rect[k]
                enlarged += bool((rect[j] | rect[k]) - rect[i])
                overlap += bool(rect[i] & rect[j] & rect[k])
            else:
                assert all(truth(x, y)[v] for x, y in rect[i])
                merges += bool(rect[i] and parents[i] > 1)
                empty += not rect[i]
        assert min(enlarged, overlap, merges) > 0
        return merges, empty

    validate(nodes, set(product(rows, cols)), defects)
    assert {v for _, _, kids, v in nodes if not kids} == {0, 1, 2}
    phi = {i: (1 << i, 1) if ip else (i, 0) for i in range(2)}
    psi = {j: (j ^ 3, 3) for j in range(4)}
    pi = {None: None, 0: 0, 1: 1, 2: 0}
    pulled = [({i for i, u in phi.items() if u in a},
               {j for j, w in psi.items() if w in b}, kids, pi[v])
              for a, b, kids, v in nodes]
    assert all(not a or not b for (_, _, _, v), (a, b, _, _) in zip(nodes, pulled) if v == 2)
    assert len(pulled) == len(nodes)

    def source(i, j):
        z = (j >> i) & 1
        return z ^ 1, z

    merges, empty = validate(pulled, set(product(phi, psi)), source)
    print("IP" if ip else "Index", f"nodes={len(nodes)} sinks={sum(not a[2] for a in nodes)} "
          f"nonempty merged sinks={merges} empty sinks={empty}")


if __name__ == "__main__":
    for q in (2, 3):
        routing(q)
    for inner_product in (False, True):
        cover(inner_product)
