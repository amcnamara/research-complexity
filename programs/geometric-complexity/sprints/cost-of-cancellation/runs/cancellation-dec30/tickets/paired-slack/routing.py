"""Small exact checks for the routing and conflict proofs. No rank computation."""
from itertools import combinations, product
from random import Random


def unpack(packed, n):
    digits = []
    for j in reversed(range(n)):
        bit = min(1, max(0, packed - (1 << j) + 1))
        digits.append(bit)
        packed -= bit << j
    assert not packed
    return tuple(reversed(digits))


def compare(items):
    # Insertion network on the small examples. The proof uses AKS for size.
    assert len(set(a[0] for a in items)) == len(items)
    assert all(abs(t) <= 1000 for a in items for t in a[1:])
    expected = sorted(items)
    for i in range(1, len(items)):
        for j in reversed(range(i)):
            (k, *left), (l, *right) = items[j:j+2]
            q = min(1, max(0, k-l))
            a, b = [min(k, l)], [max(k, l)]
            for x, y in zip(left, right):
                # Translate signed amounts up by 1000 for the tag rule.
                d = min(x+1000, 2000*q)-min(y+1000, 2000*q)
                a.append(x-d)
                b.append(y+d)
                assert abs(a[-1]-x) <= 2000*q
                assert abs(a[-1]-y) <= 2000*(1-q)
            items[j:j+2] = [tuple(a), tuple(b)]
    assert items == expected
    return items


def mixtures():
    m, s = 4, 3
    edges = list(combinations(range(m), 2))
    N, T = len(edges), 2*len(edges)+m
    keys, markers = {}, {}
    k = 0
    for j in range(m):
        for e in edges:
            if j in e:
                k += 1
                keys[e, j] = k
        k += 1
        markers[j] = k
    assert k == T
    checks = 0
    for gamma in product((0, 2, 3, 4), repeat=N):  # half units
        if sum(g > 0 for g in gamma) > s:
            continue
        compact = []
        for h, (e, g) in enumerate(zip(edges, gamma), 1):
            off = int(g == 0)
            compact.append((h+N*off, g, *(keys[e, j]+T*off for j in e)))
        active = compare(compact)[:s]
        assert sum(r[1] for r in active) == sum(gamma)
        for seed in range(4):
            b = [0]*m
            incidence = []
            for h, g, a, c in active:
                e = edges[(h-1) % N]
                v = (seed+h) % (g+1)
                b[e[0]] += v
                b[e[1]] += g-v
                incidence.extend(((a, 0, v), (c, 0, g-v)))
            for bad in (0, 1):
                records = incidence + [(markers[j], 1, -b[j]+bad*((j == 0)-(j == 1)))
                                       for j in range(m)]
                balance = 0
                passed = True
                for _, marker, value in compare(records):
                    balance += value
                    passed &= not marker or not balance
                assert passed == (not bad)
                checks += 1
    print("mixture balances, valid and perturbed", checks)


def members(bits):
    while bits:
        x = bits & -bits
        yield x.bit_length()-1
        bits ^= x


def packed(values):
    return sum(1 << j for j in values)


def layout(rng, blocks, t, alphabet):
    """Build genuine tests, shuffle all labels, recover structure from price."""
    labels = [("selector", i) for i in range(t)] + [("unused", 0)]
    params = []
    for h, edges in enumerate(blocks):
        k = max(max(e) for e in edges)+1
        for v in range(k):
            inc = [e for e, ends in enumerate(edges) if v in ends]
            for colors in product(range(alphabet), repeat=len(inc)):
                labels.append((h, v, dict(zip(inc, colors))))
        for i in range(t):
            charge = [rng.randrange(2) for _ in range(k-1)]
            charge.append(1-sum(charge) % 2)
            params.append((charge, [rng.randrange(alphabet//2) for _ in edges]))
    rng.shuffle(labels)
    n = len(labels)
    selectors = {i for i, x in enumerate(labels) if x[0] == "selector"}
    conflicts = [0]*n
    rewards = [0]*n
    for i, j in combinations(range(n), 2):
        a, b = labels[i], labels[j]
        if "unused" in (a[0], b[0]):
            continue
        if i in selectors and j in selectors:
            conflict = True
        elif i in selectors or j in selectors:
            v, w = (j, i) if i in selectors else (i, j)
            h, x, colors = labels[v]
            charge, slopes = params[t*h+labels[w][1]]
            if sum((c & 1)+((c >> 1) & slopes[e]).bit_count()
                   for e, c in colors.items()) % 2 == charge[x]:
                rewards[v] |= 1 << w
                rewards[w] |= 1 << v
            continue
        else:
            conflict = a[0] != b[0] or a[1] == b[1] or any(
                a[2][e] != b[2][e] for e in a[2].keys() & b[2].keys())
        if conflict:
            conflicts[i] |= 1 << j
            conflicts[j] |= 1 << i
    active = {i for i in range(n) if conflicts[i] or rewards[i]}
    closed = [conflicts[i] | (1 << i) for i in range(n)]
    S = {i for i in active if all(closed[i] == closed[j] for j in members(closed[i]))}
    assert S == selectors
    P = active-S
    L = {i: packed(P) & ~conflicts[i] for i in P}
    # Even the actual largest degree inside a block is sufficient.
    C = max(sum(labels[j][0] == labels[i][0] for j in members(conflicts[i]))
            for i in P)
    block = L.copy()
    truncated = 0
    for _ in range(2):
        new = {}
        for i in P:
            hits = [i] + list(members(L[i] ^ (1 << i)))
            truncated += len(hits) > C+1
            new[i] = 0
            for j in hits[:C+1]:
                new[i] |= block[j]
        block = new
    H = {i: closed[i] & block[i] for i in P}
    for i in P:
        h = labels[i][0]
        source = max(max(e) for e in blocks[h])+1
        assert block[i] == (L[i] if source == 2 else
                             packed(j for j in P if labels[j][0] == h))
    cache = {}

    def clique(bits):
        if bits not in cache:
            cache[bits] = all(bits & ~H[x] == 0 for x in members(bits))
        return cache[bits]

    link = {i: packed(j for j in members(H[i])
                      if clique(H[i] & ~H[j]) and clique(H[j] & ~H[i])) for i in P}
    delta = max(len(labels[i][2]) for i in P)
    group = {}
    for i in P:
        bits = 1 << i
        for _ in range(delta):
            for j in members(bits):
                bits |= link[j]
        group[i] = next(members(bits))
        assert bits == packed(j for j in P if labels[i][:2] == labels[j][:2] and
                              block[i] == block[j])
    groups = {v: sorted(x for x in P if group[x] == v) for v in set(group.values())}
    parity, change = {}, {}
    for v, entries in groups.items():
        neigh = sorted({group[y] for x in entries for y in members(H[x])}-{v})
        reference = {}
        for u in neigh:
            first, second = sorted([u, v])
            a, b = next((a, b) for a in groups[first] for b in groups[second]
                        if not (H[a] >> b) & 1)
            reference[u] = a if v == first else b
        color = {(x, u): packed(groups[u]) & ~H[x] for x in entries for u in neigh}
        root = next(x for x in entries if all(
            color[x, u] == color[reference[u], u] for u in neigh))
        parity[v] = packed(S) ^ rewards[root]
        for x in entries:
            check = parity[v]
            for u in neigh:
                other = next(y for y in entries if all(
                    color[y, h] == color[x if h == u else root, h] for h in neigh))
                change[x, u] = rewards[other] ^ rewards[root]
                check ^= change[x, u]
            assert check == packed(S) ^ rewards[x]
    for (x, u), value in change.items():
        for y in groups[u]:
            if not (H[x] >> y) & 1:
                assert value == change[y, group[x]]
    history = {}
    for x in sorted(P):
        v = block[x]
        h = history.get(v, 0) ^ parity.get(x, 0)
        assert packed(i for i, bit in enumerate(unpack(h, n)) if bit) == h
        history[v] = h
    assert set(history.values()) == {packed(S)}
    return len(P), len(groups), truncated


if __name__ == "__main__":
    mixtures()
    rng = Random(104)
    single = [(0, 1)]
    path = [(0, 1), (1, 2)]
    cycle = path+[(2, 0)]
    examples = [
        ([single, path, cycle], 4, 8),
        ([cycle, cycle], 1, 8),
        ([single*2], 3, 8),
        ([[(i, (i+1) % 7) for i in range(7)]], 2, 8),
        ([list(combinations(range(4), 2)), path, single*3], 5, 2),
        ([path+single, [(0, j) for j in range(1, 5)]], 3, 2),
    ]
    for blocks, t, alphabet in examples:
        print("alphabet, payload, groups, truncated lists",
              alphabet, *layout(rng, blocks, t, alphabet))
