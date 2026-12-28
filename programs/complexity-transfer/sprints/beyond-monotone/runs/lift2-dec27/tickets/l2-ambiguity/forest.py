"""Finite replay for the projected forest, bucket and lift calculation on K5."""
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import product
from operator import xor
from random import Random
from charges import V, INC, ALL, fixed, dimension, all_solutions


def bit(a):
    return a.bit_count() & 1


def odd(dom, rhs):
    # Filter singleton labels requiring the full parity of their right sides.
    while True:
        D, R = fixed(dom)
        if not all(D):
            return D, R
        par = [{bit(x & rhs[u]) for x in D[u]} for u in V]
        nxt = []
        for u in V:
            allowed = {1 ^ reduce(xor, p, 0) for p in product(*(par[v] for v in V if v != u))}
            nxt.append({x for x in D[u] if bit(x & rhs[u]) in allowed})
        if nxt == D:
            return D, R
        dom = nxt


def simulate(D, R, edges, rows):
    adj = [[] for _ in V]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    @lru_cache(None)
    def incoming(u, parent, parent_value):
        sums = set()
        for z in D[u]:
            if parent >= 0 and (z, parent_value) not in R[u, parent]:
                continue
            sums |= with_local(u, z, parent)
        return sums

    def with_local(u, z, exclude):
        sums = {rows[u][z]}
        for v in adj[u]:
            if v != exclude:
                sums = {a ^ b for a in sums for b in incoming(v, u, z)}
        return sums

    buckets = {a: [set() for _ in V] for a in incoming(0, -1, 0)}
    for u in V:
        for z in D[u]:
            for a in with_local(u, z, -1):
                buckets[a][u].add(z)
    return buckets


def test():
    rng = Random(227000)
    counts = Counter()
    for turn in range(100):
        orig = []
        target = rng.randrange(ALL + 1)
        rhs = [rng.randrange(ALL + 1) & m for m in INC]
        for m in INC:
            S = {0, target & m}
            for _ in range(rng.randrange(4)):
                x = rng.randrange(ALL + 1) & m
                S |= {a ^ x for a in S}
            orig.append(S)
        W = {s for s in all_solutions(orig) if sum(bit(s & r) for r in rhs) % 2}
        counts["unique"] += len(W) == 1
        L, pairs = odd(orig, rhs)
        if not all(L):
            assert not W
            counts["empty"] += 1
            continue
        for _ in range(2):
            edges = [(u, rng.randrange(u)) for u in V if u]
            tests = [(rng.randrange(ALL+1) & m, rng.randrange(ALL+1) & m) for m in INC]

            def proj(u, x):
                return bit(x & tests[u][0]) + 2*bit(x & tests[u][1])

            def word(s):
                return tuple(proj(u, s) for u in V)

            D = [{proj(u, x) for x in L[u]} for u in V]
            R = {(u, v): {(proj(u, x), proj(v, y)) for x, y in rel}
                 for (u, v), rel in pairs.items()}
            forest = [z for z in product(*D) if all((z[u], z[v]) in R[u, v] for u, v in edges)]
            assert all(word(s) in forest for s in W)
            h = dimension(D[0])
            for u, v in edges:
                fibers = {len({a for a, b in R[u, v] if b == y}) for y in D[v]}
                assert len(fibers) == 1
                h += dimension(range(fibers.pop()))
            assert len(forest) == (1 << h)

            # The least numerical preimage of a vector is its representative
            # with zero at every leading position of the kernel.
            section = {}
            for s in range(ALL + 1):
                section.setdefault(word(s), s)
            kernel = [s for s in range(ALL+1) if not any(word(s))]
            assert len(kernel) * len(section) == ALL + 1
            span = {tuple(0 for _ in V): 0}
            for z, s in section.items():
                if z not in span:
                    span.update({tuple(a ^ b for a, b in zip(z, x)): s ^ y
                                 for x, y in span.items()})
            assert span == section
            ok = False
            for rep in range(100):
                # First force a collision, then use maps with h + 1 output bits.
                rows = []
                for u in V:
                    a, b = (rng.randrange(2 << h) for _ in range(2)) if rep else (0, 0)
                    rows.append([0, a, b, a ^ b])
                observed = simulate(D, R, edges, rows)
                buckets = defaultdict(list)
                for z in forest:
                    buckets[reduce(xor, (rows[u][z[u]] for u in V), 0)].append(z)
                assert set(observed) == set(buckets)
                assert all(observed[a][u] == {z[u] for z in zs}
                           for a, zs in buckets.items() for u in V)
                counts["maps"] += 1
                if len(buckets) != len(forest):
                    counts["mixed"] += 1
                    continue
                survivors = set()
                for a in observed:
                    z = tuple(next(iter(B)) for B in observed[a])
                    for w in kernel:
                        s = section.get(z, 0) ^ w
                        if word(s) != z:
                            continue
                        if all((s & INC[u]) in orig[u] for u in V) and sum(bit(s & r) for r in rhs) % 2:
                            survivors.add(s)
                assert survivors == W
                ok = True
                counts["exact"] += 1
                break
            assert ok
    print("K5 inputs 100", dict(counts))


if __name__ == "__main__":
    test()
