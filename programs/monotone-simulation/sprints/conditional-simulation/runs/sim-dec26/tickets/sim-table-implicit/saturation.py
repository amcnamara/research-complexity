"""One-edge clique completions, zero-based bit sets. Standard library only."""
from itertools import combinations
from math import comb


def slots(v, k):
    pairs = list(combinations(range(v), 2))

    def encode(edges):
        return sum(1 << pairs.index(e) for e in edges)

    cliques = [encode(combinations(vertices, 2)) for vertices in combinations(range(v), k)]
    return pairs, encode, cliques


def leaves(d, e):
    return max(0, (e-comb(d, 2)) // d)


def extremizer(v, k, e, pairs, encode, cliques):
    d = k-2
    ell = leaves(d, e)
    core = comb(d, 2)
    rem = e-core-ell*d
    assert 0 <= rem < d and d+ell < v
    graph = encode((i, j) for i, j in pairs if (i < d and j < d+ell)
                   or (j == d+ell and i < rem))
    blocked = encode((i, j) for i, j in pairs if d <= i < j < d+ell)
    assert graph.bit_count() == e and blocked.bit_count() == comb(ell, 2)
    safe = ((1 << len(pairs))-1) & ~(graph | blocked)
    assert safe.bit_count() == len(pairs) - e - comb(ell, 2) > 0
    assert not any(C & graph == C for C in cliques)
    for idx in range(len(pairs)):
        bit = 1 << idx
        if bit & graph:
            continue
        x = graph | bit
        assert any(C & x == C for C in cliques) == bool(bit & blocked)
        if safe & bit:
            # The added signed term fails on x, passes on x minus the new bit.
            term = lambda y: y & graph == graph and not safe & y
            assert not term(x) and term(x & ~bit)
    return safe.bit_count()


def maximum(v, k):
    pairs, encode, cliques = slots(v, k)
    n, d = len(pairs), k-2
    limit = d*v-comb(d+1, 2)
    best = [-1]*limit
    cases = 0
    # Mark all supersets of clique masks as yes by a monotone closure.
    yes = bytearray(1 << n)
    for C in cliques:
        yes[C] = 1
    for i in range(n):
        s = 1 << i
        for j in range(s, 1 << n, s*2):
            for x in range(j, j+s):
                if yes[x-s]:
                    yes[x] = 1
    full = (1 << n)-1
    for x in range(1 << n):
        e = x.bit_count()
        if e >= limit or yes[x]:
            continue
        cases += 1
        forced = 0
        missing = full ^ x
        while missing:
            bit = missing & -missing
            missing ^= bit
            forced += yes[x | bit]
        best[e] = max(best[e], forced)
    for e, count in enumerate(best):
        assert count == comb(leaves(d, e), 2)
        if e >= comb(d, 2):
            price = extremizer(v, k, e, pairs, encode, cliques)
            assert price == n-e-count
    return cases, limit, max(0, limit-comb(d, 2))


if __name__ == "__main__":
    results = [maximum(v, k) for v in range(3, 7) for k in range(3, v+1)]
    results.append(maximum(7, 4))
    print("clique-free inputs, maxima, extremizers", *map(sum, zip(*results)))
    examples = 0
    for v in range(8, 15):
        k = (v+1)//2
        pairs, encode, cliques = slots(v, k)
        d = k-2
        limit = d*v-comb(d+1, 2)
        for e in range(comb(d, 2), limit):
            extremizer(v, k, e, pairs, encode, cliques)
            examples += 1
    print("larger extremizers", examples)
