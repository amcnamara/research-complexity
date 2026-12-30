"""Deterministic layout of the supervisor row copies. Label and port indices start at zero."""
from itertools import combinations


def sizes(n):
    assert n >= 3
    a = 2*(n-1)
    q = n*(n+1)//2
    k = (n+1)*a + 2*q
    return a, q, k, 4*((k+3)//4)


def left(row, threshold, k):
    label, slot = divmod(row, 3)
    return label < k and (slot == 0 or (slot == 2 and label < threshold))


def at_first(i, j, n):
    # Balanced tournament on n+1 points, breaking antipodal symmetry by order.
    return j-i <= (n+1)//2


def pack(pool, need, n):
    assert sum(need) == len(pool)
    if n < 6:
        groups = []
        for count in need:
            groups.append(pool[:count])
            pool = pool[count:]
        return groups
    chunks = {}
    for label in pool:
        chunks.setdefault(label//(4*n), []).append(label)
    sparse = [c for c in chunks.values() if 4*len(c) < n]
    dense = [j for c in chunks.values() if 4*len(c) >= n for j in c]
    assert len(chunks) <= n+1 and min(need)*4 >= n
    groups = []
    pos = 0
    for i, count in enumerate(need):
        first = sparse[i] if i < len(sparse) else []
        take = count - len(first)
        assert take >= 0
        group = first + dense[pos:pos+take]
        assert len(group) == count
        pos += take
        assert len({j//(4*n) for j in group}) <= 10
        groups.append(group)
    assert pos == len(dense)
    return groups


def layout(n, external, bank=False):
    a, q, k, _ = sizes(n)
    assert len(set(external)) == len(external) == 2*q
    edges = list(combinations(range(n+1), 2))
    outside = dict(zip(edges, zip(external[::2], external[1::2]), strict=True))
    avoid = {row//3 for row in external}
    width = a*(n+1)
    if bank:
        start = next(j*width for j in range(2*q+1)
                     if all(r not in avoid for r in range(j*width, (j+1)*width)))
        groups = [list(range(start+i*a, start+(i+1)*a)) for i in range(n+1)]
        threshold = None
    else:
        chosen = [j for j in range(k) if j not in avoid][:width]
        # At each step at most one selected label OR one external port changes.
        wanted = q + sum(not left(r, 0, k) for r in external) - (n+1)
        imbalance = -wanted
        hits = set(chosen) | {r//3 for r in external if r%3 == 2}
        threshold = 0
        while imbalance < 0:
            imbalance += int(threshold in hits)
            threshold += 1
            assert threshold <= k
        rich = [j for j in chosen if j < threshold]
        lean = [j for j in chosen if j >= threshold]
        need = [-1]*(n+1)
        for (i, j), (r, s) in outside.items():
            need[i] += at_first(i, j, n) + (not left(r, threshold, k))
            need[j] += (not at_first(i, j, n)) + (not left(s, threshold, k))
        assert sum(need) == len(rich) and 0 <= min(need) <= max(need) <= a
        hi = pack(rich, need, n)
        lo = pack(lean, [a-t for t in need], n)
        groups = [x+y for x, y in zip(hi, lo, strict=True)]
    # Reject a reserved product as reader: a chosen label zero has an outgoing link.
    for g in groups:
        g.sort()
        assert len(g) == a and not (set(g) & avoid)
        assert n < 6 or len({j//(4*n) for j in g}) <= 20
    assert len({j for g in groups for j in g}) == width
    ports = [{3*j+h for j in g for h in range(3)} for g in groups]
    links = []
    for i, g in enumerate(groups):
        for u, v in zip(g, g[1:]):
            l, r = 3*u, 3*v+1
            links.append((i, l, r))
            ports[i].remove(l)
            ports[i].remove(r)

    def grab(i, color):
        row = min(r for r in ports[i] if bank or left(r, threshold, k) == color)
        ports[i].remove(row)
        return row

    gadgets = []
    for (i, j), (u, v) in outside.items():
        c = at_first(i, j, n)
        read = grab(i, c)
        source = grab(j, not c)
        wing_i = grab(i, bank or not left(u, threshold, k))
        wing_j = grab(j, bank or not left(v, threshold, k))
        gadgets.append((i, j, read, source, wing_i, u, wing_j, v))
    assert all(not p for p in ports)
    assert all(g[2] != 0 for g in gadgets)
    return groups, links, gadgets, threshold
