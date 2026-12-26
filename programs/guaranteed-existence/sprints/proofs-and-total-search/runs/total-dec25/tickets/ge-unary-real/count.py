"""Exact finite controls for the count block. No proof search."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


def fall(x, k):
    return prod(x-i for i in range(k))


def subsets(items, limit=None):
    for i in range(1+(len(items) if limit is None else min(len(items), limit))):
        yield from map(frozenset, combinations(items, i))


def chain(n):
    c = [n+1] + [n + F(1, 2**j) for j in range(1, n+1)]
    layers = [[None]*(n+1)] + [[(j, i) for i in range(2*n)] for j in range(1, n+1)]
    sides = [(layers[j-1]+[None]*n, layers[j]*2) for j in range(1, n+1)]
    sides.append((layers[n], [None]*n))
    total = [h+n for h in c[:-1]] + [c[-1]]
    # Each raw bit has one or more disjoint positive terms, one per allowed port.
    bits = {a: [a] for layer in layers[1:] for a in layer}
    ports = {}
    for j, banks in enumerate(sides):
        for side, bank in enumerate(banks):
            for u in range(len(bank)):
                edges = [(j, u, v) if not side else (j, v, u)
                         for v in range(len(banks[1-side]))]
                ports[j, side, u] = edges
                for t in range(1, len(edges)):
                    bits[j, side, u, t] = edges[t:]

    @lru_cache(maxsize=200000)
    def lat(terms):
        use, acts, count = set(), set(), [0]*(n+1)
        for t in terms:
            if t is None:
                continue
            if len(t) == 2:
                acts.add(t)
                continue
            j, u, v = t
            if (j, 0, u) in use or (j, 1, v) in use:
                return F(0)
            use.update(((j, 0, u), (j, 1, v)))
            acts.update((sides[j][0][u], sides[j][1][v]))
            count[j] += 1
        acts.discard(None)
        value = F(1)
        for j, k in enumerate(count):
            if k:
                value /= fall(total[j], k)
        for j in {a[0] for a in acts}:
            k = sum(i == j for i, _ in acts)
            value *= F(fall(c[j], k), fall(2*n, k))
        return value

    @lru_cache(maxsize=40000)
    def raw(test):
        return sum(lat(frozenset(choice)) for choice in product(*(bits[x] for x in test)))

    @lru_cache(maxsize=40000)
    def character(test):
        return sum((-2)**len(r)*raw(r) for r in subsets(test)) if len(test) <= n else F(0)

    def complete(pos, neg):
        return sum((-1)**len(pos & r)*character(r) for r in subsets(pos | neg, n)) / 2**len(pos | neg)

    def defect(M, marked):
        # Expand every R independently. No recurrence is used on the left.
        def options(u):
            return [(1, layers[n][u])] + [(-1, e) for e in ports[n, 0, u]]
        return sum(prod(s for s, _ in choice)*lat(M | {x for _, x in choice})
                   for choice in product(*map(options, marked)))

    delta = F(1, 2**n)
    for s in range(n+1):
        M = frozenset((n, i, i) for i in range(s))
        for d in range(min(n+1-s, 4)+1):
            marked = range(s, s+d)
            value = defect(M, marked)
            predicted = F(fall(delta, d), fall(c[n]-s, d))*lat(M | set(layers[n][s:s+d]))
            assert value == predicted
            if s == n and d == 1:
                assert value == lat(M)*delta/n
    if n == 2:
        for t in subsets(bits, n):
            assert 0 <= raw(t) <= 1
            assert abs(character(t)) <= 2
            prices = [sum((-1)**len(q)*raw(p | q) for q in subsets(t-p)) for p in subsets(t)]
            assert sum(map(abs, prices)) <= 1 + delta*(2**len(t)-1)
        print('all raw subsets through two', len(bits), raw.cache_info().currsize)
    if n <= 4:
        # Fixed terminal mismatch plus extra genuine layer, cut and repeated-port tests.
        # The first left port is active and unmatched at its first slot.
        positive = {layers[n][0]}
        negative = {(n, 0, 0, 1), (n, 1, 0, 1)}
        panel = positive | negative | {layers[n][2], (n, 1, 1, 1), (1, 0, 0, 2*n),
                                       (0, 1, 0, 2*n), (0, 1, 2*n, 2*n)}
        for mask in subsets(panel, n):
            assert abs(character(mask)) <= 2
            assert sum(abs(complete(p, mask-p)) for p in subsets(mask)) <= 1+delta*(2**len(mask)-1)
        # All 3^8 arbitrary refinements in this panel, including the uncontrolled tail.
        peak = F(0)
        for mask in subsets(panel):
            total_mass = F(0)
            for p in subsets(mask):
                q = mask-p
                z = complete(p, q)
                total_mass += z
                if len(mask) <= n:
                    assert z == sum((-1)**len(t)*raw(p | t) for t in subsets(q))
                assert abs(z) <= 2**len(mask)
                if positive <= p and negative <= q:
                    peak = max(peak, abs(z)/2**len(mask))
            assert total_mass == 1
        assert 0 < peak <= delta
        print('n, panel size, priced mismatch peak', n, len(panel), peak)
    print('full terminal defect ratio', n, delta/n)


if __name__ == '__main__':
    for rank in (2, 3, 4, 6, 8):
        chain(rank)
