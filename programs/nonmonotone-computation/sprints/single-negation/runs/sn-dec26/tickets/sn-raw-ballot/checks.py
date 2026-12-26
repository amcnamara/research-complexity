"""Finite Boolean and incidence checks. Run with assertions enabled."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod


def subsets(xs):
    xs = tuple(xs)
    for r in range(len(xs) + 1):
        yield from combinations(xs, r)


def masking():
    # All positive A <= B and G on two seed bits, allowing constant guards.
    W = range(4)
    def inc(f):
        return all(f[x] <= f[x | y] for x, y in product(W, repeat=2))

    mono = [f for f in product((0, 1), repeat=4) if inc(f)]
    blocks = list(product(range(2), range(2), range(2), W))  # a, z, c, w
    n = pairs = 0
    for A, B, G in product(mono, repeat=3):
        if G[0] or any(A[x] > B[x] for x in W):
            continue
        f = [A[x] if G[x] else B[x] for x in W]
        if not inc(f):
            continue
        n += 1
        def frozen(a, z, c, w, control):
            lower = (a & (G[w] | z)) | (c & (A[w] | z))
            upper = a | G[w] | z | (c & B[w])
            return lower | (upper & control)

        for X, Y in product(blocks, repeat=2):
            pairs += 1
            a, z, c, w = (x & y for x, y in zip(X, Y))
            lower = frozen(*(x | y for x, y in zip(X, Y)), 0)
            F = frozen(a, z, c, w, 1-(G[w] | z))
            assert F == a | (c & (f[w] | z))
            if f[0]:
                assert F == a | c
            else:
                x = X[3] if X[2] else 0
                y = Y[3] if Y[2] else 0
                assert lower | F == lower | a | A[x | y] | f[x & y]
    print("monotone seed descriptions, ordered block pairs:", n, pairs)


def order_test():
    # Bit 3 provides accepting low-guard words. In the bottom three bits
    # a high guard permits a singleton or adjacent pair of missing positions.
    def G(x):
        return bool((x & 1) or (x & 4))
    def f(x):
        return bool(x & 8) or x & 7 == 7
    def A(x):
        return G(x) and f(x)
    def C(x):
        return bool(x & 8) or G(x)
    def before(x, y):
        return any(x & (7 ^ m) == 7 ^ m and y & m == m for m in (1, 3))

    Z = [x for x in range(16) if C(x) and not f(x)]
    for x, y, z in product(Z, repeat=3):
        assert (before(x, y) or before(y, x)) == f(x | y)
        assert not (before(x, y) and before(y, x))
        if before(x, y) and before(y, z):
            assert before(x, z)
    assert any(not f(x | y) and not f(y | z) and f(x | z)
               for x, y, z in product(Z, repeat=3))

    @lru_cache(None)
    def height(xs):
        dp = [True for _ in xs]
        k = 0
        for _ in xs:
            k += any(dp)
            dp = [any(flag and before(x, y) for x, flag in zip(xs, dp)) for y in xs]
        assert not any(dp)
        brute = max(len(seq) for seq in subsets(xs)
                    if all(f(x | y) for x, y in combinations(seq, 2)))
        assert k == brute
        return k

    cases = relevant = low = 0
    for E in subsets(product(range(2), repeat=2)):
        if not E:
            continue
        r = max(len(S) for S in subsets(E)
                if all((i, l) not in E and (k, j) not in E
                       for (i, j), (k, l) in combinations(S, 2)))
        for x in product(range(16), repeat=4):
            cases += 1
            if any(A(x[i] | x[2+j]) for i, j in E):
                continue
            relevant += 1
            p = tuple(x[i] & x[2+j] for i, j in E)
            active = tuple(u for u in p if C(u) and G(u))
            assert all(u in Z for u in active)
            k = height(active)
            assert k <= r
            decide = any(C(u) and height(tuple(y for y in active if A(u | y))) >= k
                         for u in p)
            assert decide == any(f(u) for u in p)
            low += decide
    print("two-by-two cases, zero override, low accepts, distinct path tables:",
          cases, relevant, low, height.cache_info().currsize)


def tag_test():
    k = 4
    I = range(k)
    diag = {(i, i) for i in I}
    graphs = words = rises = crossed = 0
    for extra in subsets(set(product(I, repeat=2))-diag):
        E = diag.union(extra)
        graphs += 1
        rows = [sum(1 << j for j in I if (i, j) not in E and (j, i) not in E)
                for i in I]
        for mask in range(1 << k):
            words += 1
            # G is the high bit x. The old bit rejects at x=1 and x=0.
            values = [(1, 1 << i, rows[i]) if mask >> i & 1 else (0, 0, 0)
                      for i in I]
            high = []
            for i, j in E:
                g, u, v = values[i]
                h, w, z = values[j]
                assert not (u | w) & (v | z)
                if g & h:
                    high.append((i, j, u & w, v & z))
            for b in I:
                if mask & ~rows[b]:
                    continue
                rises += 1
                for i, j, u, v in high:
                    assert (u | (1 << b)) & (v | rows[b])
                    crossed += i != j
    print("slot patterns, words, rises, crossed comparisons:", graphs, words, rises, crossed)

    # All graphs on five independent slots. Only the tag bits vary.
    count = 0
    for links in subsets(combinations(range(5), 2)):
        rows = [sum(1 << j for j in range(5) if (i, j) in links or (j, i) in links)
                for i in range(5)]
        assert not any((1 << i) & rows[i] for i in range(5))
        for i, j in combinations(range(5), 2):
            assert bool(((1 << i) | (1 << j)) & (rows[i] | rows[j])) == ((i, j) in links)
        count += 1
    print("programmed five-vertex graphs:", count)


def coupling_test():
    # Shared labels 01 and 10 both reject AND. Include fillers to degree two.
    # A packing sees the product marginal (0,1,2) with weights (2,1,1).
    I = range(4)
    graphs = arrays = marginals = 0
    for links in subsets(combinations(I, 2)):
        ports = [[p for p, e in enumerate(links) if i in e] for i in I]
        if max(map(len, ports)) > 2:
            continue
        graphs += 1
        n = len(links)
        for ps in ports:
            while len(ps) < 2:
                ps.append(n)
                n += 1
        samples = []
        for labels in product((1, 2), repeat=n):
            a = [labels[p] & labels[q] for p, q in ports]
            assert all(a[i] | a[j] != 3 for i, j in links)
            samples.append(a)
        arrays += len(samples)
        for S in subsets(I):
            if any(i in S and j in S for i, j in links):
                continue
            freq = Counter(tuple(a[i] for i in S) for a in samples)
            for v in product(range(3), repeat=len(S)):
                expected = prod(2 if b == 0 else 1 for b in v)
                assert freq[v] * 4**len(S) == expected * len(samples)
                marginals += 1
    print("coupled graphs, sample arrays, marginal checks:", graphs, arrays, marginals)


def tag_law():
    cases = 0
    for n in range(2, 7):
        for d in range(1, 6):
            hits = 0
            for labels in product(range(n), repeat=d):
                word = (1 << n)-1
                for label in labels:
                    word &= 1 << label
                hits += bool(word)
            assert hits == n
            cases += n**d
    print("uniform singleton tag samples:", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    masking()
    order_test()
    tag_test()
    coupling_test()
    tag_law()
