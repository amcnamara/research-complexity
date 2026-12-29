"""Finite checks of the grid current comparison. No claims about uniform verifiers."""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def sites(r):
    return list(product(range(r), repeat=2))


def positions(r, z):
    i, y = z
    return (r-1-i, y), (r+i, y)


def edges(r):
    for x, y in product(range(2*r), range(r)):
        if x+1 < 2*r:
            yield (x, y), (x+1, y)
        if y+1 < r:
            yield (x, y), (x, y+1)


def dual(r, e):
    # The edge current adds H(head) - H(tail) in the dual.
    (x, y), (u, v) = e
    a, b = ((u, y), (u, y+1)) if u > x else ((x+1, v), (x, v))

    def vertex(c):
        i, j = c
        return c if 0 < i < 2*r and 0 < j < r else None
    return vertex(a), vertex(b)


def route(a, b, e):
    # Horizontal, then vertical.
    (x, y), (u, v) = e
    if x < u:
        return (y == a[1])*((a[0] <= x < b[0])-(b[0] <= x < a[0]))
    return (x == b[0])*((a[1] <= y < b[1])-(b[1] <= y < a[1]))


def base(r, b, z, first, e):
    pair = positions(r, z)
    p, n = pair[b], pair[1-b]
    return route(n, p, e) + first*route((r-1, 0), p, e)


def currents(r, b, z, first, h):
    assert h.get(None, 0) == 0
    net = Counter({(r-1, 0): int(first)})
    flow = {}
    for e in edges(r):
        u, v = dual(r, e)
        f = base(r, b, z, first, e)+h.get(v, 0)-h.get(u, 0)
        net[e[0]] -= f
        net[e[1]] += f
        flow[e] = f
    pair = positions(r, z)
    assert net == Counter({pair[b]: 1+first, pair[1-b]: -1})
    return flow


def translate(r, first, Q, z, w):
    # Solve only on observed edges. None is the exterior.
    adj = defaultdict(list)
    for e in Q:
        u, v = dual(r, e)
        delta = base(r, 0, z, first, e)-base(r, 1, w, first, e)
        adj[u].append((v, delta))
        adj[v].append((u, -delta))
    ht = {}
    for root in [None, *adj]:
        if root in ht:
            continue
        ht[root] = 0
        todo = [root]
        while todo:
            i = todo.pop()
            for j, d in adj[i]:
                if j in ht:
                    if ht[j] != ht[i]+d:
                        return None
                else:
                    ht[j] = ht[i]+d
                    todo.append(j)
    assert len(ht)-1 <= 2*len(Q)
    assert max(map(abs, ht.values())) <= 4*len(Q)
    for e in Q:
        u, v = dual(r, e)
        assert base(r, 0, z, first, e) == base(r, 1, w, first, e)+ht[v]-ht[u]
    return ht


def component(r, obs):
    # Connected components after deleting the observed primal edges.
    adj = defaultdict(list)
    for x, y in set(edges(r))-set(obs):
        adj[x].append(y)
        adj[y].append(x)
    names = {}
    for v in product(range(2*r), range(r)):
        if v in names:
            continue
        names[v] = v
        todo = [v]
        while todo:
            x = todo.pop()
            for y in adj[x]:
                if y not in names:
                    todo.append(y)
                    names[y] = v
    return names


def audit():
    total = common = obstruction = 0
    r = 2
    # Includes observations surrounding a hidden site. Inconsistent
    # translations must occur only when connectivity permits them.
    for k in range(4):
        for Q in combinations(edges(r), k):
            C = component(r, Q)
            for first, z, w in product((0, 1), sites(r), sites(r)):
                delta = Counter()
                for b, a in ((0, z), (1, w)):
                    p = positions(r, a)
                    delta[C[p[b]]] += (1-2*b)*(1+first)
                    delta[C[p[1-b]]] -= (1-2*b)
                ans = translate(r, first, Q, z, w)
                assert (ans is None) == any(delta.values())
                total += 1
                common += int(len({C[v] for v in positions(r, z)+positions(r, w)}) == 1)
                obstruction += int(ans is None)
    print(total, "translations,", common, "with all sites connected,",
          obstruction, "impossible after cuts")

    rng = Random(31)
    r = 18
    coords = sites(r)
    E = list(edges(r))
    joined = 0
    for k in range(1, 9):
        for trial in range(32):
            Q = rng.sample(E, k)
            safe = [z for z in coords if all(max(abs(i-x), abs(j-y)) > k
                    for e in Q for i, j in e for x, y in positions(r, z))]
            assert len(coords)-len(safe) <= 4*k*(2*k+1)**2
            if not safe:
                continue
            C = component(r, Q)
            assert len({C[v] for z in safe for v in positions(r, z)}) == 1
            z, w = rng.choices(safe, k=2)
            first = trial % 2
            d = translate(r, first, Q, z, w)
            K = 32*k*k
            h = {u: rng.randrange(K, 2*K) for e in E for u in dual(r, e) if u}
            target = {x: n+d.get(x, 0) for x, n in h.items()}
            f, g = currents(r, 0, z, first, h), currents(r, 1, w, first, target)
            assert all(f[e] == g[e] for e in Q)
            j = len(d)-1
            assert (K+8*k)**j <= 2*K**j
            joined += 1
    print(joined, "shifted larger controls")


if __name__ == "__main__":
    audit()
