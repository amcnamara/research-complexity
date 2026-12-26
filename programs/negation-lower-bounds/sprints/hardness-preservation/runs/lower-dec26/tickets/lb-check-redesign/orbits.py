"""Finite tests for the two rank redesigns. No assumption on large circuit families."""
from itertools import combinations, permutations, product
from math import comb


def labellings(v):
    pairs = list(combinations(range(v), 2))
    addr = {e: 1 << (len(pairs) - 1 - i) for i, e in enumerate(pairs)}
    images = [tuple(addr[tuple(sorted((p[a], p[b])))] for a, b in pairs)
              for p in permutations(range(v))]
    # Earlier addresses are more significant, so integer order is lexicographic.
    orbits = []
    for x in range(1 << len(pairs)):
        orbits.append([sum(1 << (len(pairs) - 1 - i)
                           for i, m in enumerate(row) if x & m) for row in images])
    return pairs, addr, orbits


def prefixes(v):
    pairs, addr, orbits = labellings(v)
    n = len(pairs)
    total, extra = 4*n, v*v - 2*v
    assert total == v*v + extra and (total+1)//2 == v + extra
    edges = {e: 1 << i for i, e in enumerate(combinations(range(total), 2))}
    fixed = sum(bit for (u, w), bit in edges.items() if w >= v*v)
    # Any clique at threshold must use every added vertex and one from
    # each first-coordinate class. Allow *all* second-coordinate tuples.
    candidates = []
    for labels in product(range(v), repeat=v):
        chosen = [v*a + z for a, z in enumerate(labels)] + list(range(v*v, total))
        candidates.append(sum(edges[e] for e in combinations(chosen, 2)))
    old = []
    for (u, w), bit in edges.items():
        a, z = divmod(u, v)
        b, y = divmod(w, v)
        if w < v*v and a != b and z != y:
            old.append((bit, addr[a, b], addr[tuple(sorted((z, y)))]))
    checks = rejected = 0
    for x, orbit in enumerate(orbits):
        for j in range(n + 1):
            tail = n - j
            for prefix in range(1 << j):
                pattern = prefix << tail
                graph = fixed
                for bit, place, source in old:
                    if place < 1 << tail or bool(x & source) == bool(pattern & place):
                        graph |= bit
                found = any(mask & graph == mask for mask in candidates)
                assert found == any(y >> tail == prefix for y in orbit)
                checks += 1
                rejected += not found
    print("order, padded graphs, infeasible prefixes", v, checks, rejected)


def target(v, addr):
    # Native threshold, including the ceiling at odd orders.
    masks = [sum(addr[e] for e in combinations(s, 2))
             for s in combinations(range(v), (v+1)//2)]
    return [int(any(x & m == m for m in masks)) for x in range(1 << len(addr))]


def certify(scores, K, flags, orbits):
    for x, s in enumerate(scores):
        assert 0 <= s < 2*K and s % 2 == flags[x]
        assert all(scores[y] == s for y in orbits[x])
        assert all(scores[x & ~(1 << i)] <= s for i in range(x.bit_length()))


def representative(v, rank, flags, orbits, K):
    # Repeat the whole group, then append D identities.
    n, g = comb(v, 2), len(orbits[0])
    d = g
    m, h = 16*(n+1)*d, 10*(n+1)*d
    hits = []
    for x, orbit in enumerate(orbits):
        row = []
        for i in range(1, 2*K):
            ones = sum(2*rank[y]+flags[y] >= i for y in orbit)
            raw = (m-d)//g * ones + d * (2*rank[x]+flags[x] >= i)
            assert abs(g*raw - m*ones) <= g*d
            row.append(raw)
        hits.append(row)
    rep = [min(o) for o in orbits]
    scores = []
    off_errors = 0
    for x, r in enumerate(rep):
        k = x.bit_count()
        # With off-layer complement rails all high for w < k, the
        # truth-table DNF for the representative ORs over all subsets.
        noisy = 0
        for y in range(x+1):
            if y & x == y:
                noisy |= rep[y]
        bits = []
        for i, raw in enumerate(hits[x]):
            level = h - 4*d*k
            ideal = hits[r][i] >= level
            assert abs(raw - hits[r][i]) <= 2*d
            hit = unguarded = False
            for w in range(k+1):
                local = hits[r if w == k else noisy][i] >= h - 4*d*w
                unguarded |= local
                hit |= local and raw + 2*d >= h - 4*d*w
            assert ideal == hit
            off_errors += unguarded != ideal
            bits.append(hit)
        assert bits == sorted(bits, reverse=True)
        scores.append(sum(bits))
    certify(scores, K, flags, orbits)
    return len(scores) * (2*K-1), off_errors


def maximum(v, rank, flags, orbits, K):
    n, g = comb(v, 2), len(orbits[0])
    # Exactly g extra identity copies. Make the orbit diameter at most step.
    step = max(K-1, 1)*g
    t = (n+1)*step
    counts = [(t-g)//g * sum(rank[y] for y in orbit) + g*rank[x]
              for x, orbit in enumerate(orbits)]
    base = [a + step*x.bit_count() for x, a in enumerate(counts)]
    peak = [max(base[y] for y in orbit) for orbit in orbits]
    scores, near, changed = [], 0, 0
    for x, top in enumerate(peak):
        assert base[x] <= top <= base[x]+step
        answer = 2*(top//t)+flags[x]
        bits = []
        for i in range(1, 2*K):
            shift = i % 2
            cut = ((i+1)//2)*t
            here = base[x] + shift*t*flags[x]
            want = top + shift*t*flags[x] >= cut
            assert want == (answer >= i)
            comp = 0
            for e in range(n):
                z = x & ~(1 << e)
                off = base[z] + shift*t*flags[z]
                if off + step >= cut:
                    comp |= 1 << e
            exact = (comp ^ x) == (1 << n) - 1
            if here < cut <= here + step:
                assert exact
                near += 1
                changed += want
            # Inconsistent rails may return either answer.
            for bad in (False, True):
                output = here >= cut or (here + step >= cut and (want if exact else bad))
                assert output == want
            bits.append(want)
        assert bits == sorted(bits, reverse=True) and sum(bits) == answer
        scores.append(answer)
    certify(scores, K, flags, orbits)
    return len(scores)*(2*K-1), near, changed


def boundary(v):
    assert v % 2 == 0
    h = v//2
    fixed = tuple(range(1, h+1))
    sets = list(combinations(range(v), h))
    b = len(sets)
    assert sum(s == fixed for s in sets) == 1
    assert sum(0 in s or s == fixed for s in sets) * 2 == b + 2
    for m in range(1, b//2):
        assert m*(b//2+1) < b*(m//2+1)
    print("order, orbit size, copy lower bound from averaging", v, b, b//2)


if __name__ == "__main__":
    for order in (2, 3, 4):
        prefixes(order)
    for order in (4, 5):
        edges, address, labels = labellings(order)
        f = target(order, address)
        degree = [sum(bool(x & address[e]) for e in edges if 0 in e) for x in range(len(f))]
        for K, r in [(1, [0]*len(f)), (3, [min(2, a) for a in degree]), (order, degree)]:
            print("v, K, representative (cuts, unguarded errors), maximum (cuts, near, raised)",
                  order, K, representative(order, r, f, labels, K),
                  maximum(order, r, f, labels, K))
    for order in (4, 6, 8, 10, 12, 14):
        boundary(order)
