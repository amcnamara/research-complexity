"""Finite controls for weighted private deletions. Run without -O."""
from itertools import product
from math import isqrt


def mask(points):
    result = 0
    for p in points:
        result |= 1 << p
    return result


def profiles():
    """Increasing edges for every decreasing eight-bit weight list in [0,4]."""
    from itertools import combinations_with_replacement
    m = 8
    words = range(1 << m)
    pref = [[(w & ((1 << d) - 1)).bit_count() for d in range(1, m+1)] for w in words]
    # Covering operations of prefix dominance: add, or shift a one left one place.
    edges = [(w, w | (1 << i)) for w in words for i in range(m) if not w >> i & 1]
    edges += [(w, w ^ (3 << i)) for w in words for i in range(m-1) if w >> i & 3 == 2]
    for w, n in edges:
        assert all(a <= b for a, b in zip(pref[w], pref[n]))
    count = 0
    for a in combinations_with_replacement(range(5), m):
        a = a[::-1] + (0,)
        drops = [v-t for v, t in zip(a, a[1:])]
        mass = [sum(a[i] for i in range(m) if w >> i & 1) for w in words]
        assert mass == [sum(x*y for x, y in zip(ds, drops)) for ds in pref]
        assert all(mass[w] <= mass[n] for w, n in edges)
        count += 1
    assert count == 495 and len(edges) == 1472
    # A protected threshold can lose at a non-first deletion if the
    # background is deficient even though the sparse witness has its top.
    def passes(w):
        return 8*(w & 1) + (w >> 1).bit_count() >= 9
    for w in words:
        assert not passes(w) or w & 1
        assert w.bit_count() < 4 or not w & 1 or passes(w)
    assert passes(3) and not passes(1)
    print("Sorted weights, words, ordered edges:", count, len(words), len(edges))


def adaptive():
    """Cross-check (5) and the count in (7) when W is chosen using R."""
    m, k, p, x = 11, 3, 2, 7
    A, Y = {2, 7, 9, 1, 6, 10}, {0, 4, 5}
    # Count the maps directly for a fixed x, requiring both p and x in W'.
    maps = []
    for a in range(1, m):
        for b in range(m):
            def inv(v):
                return (a*v+b) % m
            z, y = inv(p), inv(x)
            if y in Y:
                maps.append((z, y, mask(map(inv, A))))
    assert len(maps) == (m-1)*len(Y)
    # Z[z] drops p from the prefix. Its summands are indexed by y.
    via = [[] for _ in range(m)]
    for z in range(m):
        for v in A - {p}:
            offset = (v-p)*pow(x-p, -1, m) % m
            assert len({(z+offset*(y-z)) % m for y in Y-{z}}) == len(Y-{z})
        for y in Y - {z}:
            a = (y-z)*pow(x-p, -1, m) % m
            pulled = mask((z+a*(v-p)) % m for v in A - {p})
            assert (z, y, pulled | (1 << z)) in maps
            via[z].append(pulled)
    assert all(sum(t >> i & 1 for t in terms) <= len(A)-1
               for terms in via for i in range(m))
    direct = upper = 0
    by_z = [0]*m
    for R in range(1 << m):
        # An adverse adaptive choice: favor preimages with many deficits.
        Z = [sum((R & term).bit_count() < 2 for term in terms) for terms in via]
        W = sorted(range(m), key=lambda z: (-Z[z], z))[:k]
        hit = sum(z in W and y in W and (R & term).bit_count() < 2 for z, y, term in maps)
        bound = sum(Z[z] for z in W)
        assert hit <= bound <= k * max(Z)
        for z in range(m):
            by_z[z] += Z[z]
        direct += hit
        upper += bound
    assert upper > sum(sorted(by_z, reverse=True)[:k])
    assert (direct, upper, sum(sorted(by_z, reverse=True)[:k])) == (261, 6302, 3456)
    print("Adaptive count, upper count, best fixed upper count:",
          direct, upper, sum(sorted(by_z, reverse=True)[:k]))


def cube():
    """Full cube, m=13, k=4, c=2. Two children and one fresh leaf."""
    m = 13
    words = range(1 << m)
    terms = {mask((a*i+b) % m for i in range(1, 5))
             for a in range(1, m) for b in range(m)}
    assert len(terms) == 78
    h = [any((x & t) == t for t in terms) for x in words]
    losses = [x for x in words if not h[x] and all(h[x | 1 << i] or (x >> i & 1)
                                                  for i in range(m))]
    assert len(losses) == 247

    def leaf(x, j):
        result = 3
        for t in range(2, m):
            # Different orders and different positions at each observer.
            p = [t, pow(t, 5, m), (4*t+1) % m][j]
            if j == 0:
                other, weights, cutoff = [0, 1], [2, 1, 1], 2
            elif j == 1:
                other = [(p+e) % m for e in (1, 2, 4, 5, 7, 9)]
                weights, cutoff = [5, 1, 1, 1, 1, 1, 1], 5
            else:
                other = [(p+e) % m for e in (2, 3, 7, 9, 11)]
                weights, cutoff = [5, 4, 4, 2, 1, 1], 9
            total = sum(w*((x >> i) & 1) for i, w in zip([p]+other, weights))
            if total >= cutoff:
                result |= 1 << t
        return result

    data = [[leaf(x, j) for x in words] for j in range(3)]
    assert all(v.bit_count() >= 2 for row in data for v in row)
    answers = [[h[v] for v in row] for row in data]
    majority = [sum(c) >= 2 for c in zip(*answers)]
    errors = [(sum(q and not r for q, r in zip(f, h)), sum(r and not q for q, r in zip(f, h)))
              for f in answers + [majority]]
    raw = ordered = 0
    for w, n in product(terms, losses):
        raw += all(not (v[w] & ~v[n]) for v in data)
        if all(f[w] <= f[n] for f in answers):
            assert majority[w] <= majority[n]
            ordered += 1
    assert errors == [(1328, 0), (1285, 122), (633, 431), (1152, 70)]
    assert (raw, ordered) == (226, 17891)
    print("Cube errors (FP,FN) by leaf and root:", errors)
    print("Extreme pairs, raw ordered, answers ordered:", len(terms)*len(losses), raw, ordered)


def physical():
    """Five private rows with and without a background in a quadratic seed."""
    m = 65537
    assert all(m % i for i in range(2, isqrt(m)+1))
    rows = [(11431, 13959, 19015), (22648, 28256, 39472),
            (24544, 30176, 41440), (21905, 27305, 38105), (3011, 6157, 12449)]
    W = list(map(frozenset, rows))
    Z = {54698, 55081, 717}
    R = Z | {1796, 4900, 7907, 1571, 1487, 5057, 716, 33003, 9921}
    U = set().union(*W)
    X = U | R
    assert len(X) == 27 and len(U) == 15
    # All quadratics through any ordered first three values in X.
    terms = set()
    for a, b, c in product(X, repeat=3):
        seq = [a, b, c]
        for _ in range(3):
            seq.append((2*seq[-1] - seq[-2] + a-2*b+c) % m)
        term = frozenset(seq)
        if len(term) >= 3 and term <= X:
            terms.add(term)
    assert terms == set(W)

    def seed(v):
        assert v <= X
        return any(t <= v for t in terms)

    def data(v, j):
        # Three fixed ones. Replace each of five copies by its dominant wire
        # OR a threshold on the same twelve background coordinates.
        assert v <= X
        y = Z | v
        for i, row in enumerate(rows):
            p, b = row[j], 4+2*i
            if b*(p in v) + len(R & v) >= b:
                y.add(p)
        return y

    bits = sorted(U)
    false = [0, 0]
    together = 0
    for code in range(1 << len(bits)):
        v = {p for i, p in enumerate(bits) if code >> i & 1}
        assert seed(v) == seed(R | v)
        errors = []
        for j in range(2):
            assert seed(data(v, j)) == seed(v)
            ans = seed(data(R | v, j))
            assert ans >= seed(v)
            errors.append(ans != seed(v))
            false[j] += ans != seed(v)
        together += all(errors)
    assert false == [7**5-6**5]*2 and together == 7**5-2*6**5+5**5
    for i, j in product(range(5), range(2)):
        n = R | (W[i] - {rows[i][j]})
        assert seed(data(W[i], j)) and not seed(n)
        assert data(W[i], j) <= data(n, j)
        assert seed(data(n, j)) and not seed(data(n, 1-j))
    for labels in product(range(2), repeat=5):
        n = X - {rows[i][j] for i, j in enumerate(labels)}
        assert not seed(n)
        for i, j in enumerate(labels):
            assert data(W[i], j) <= data(n, j)
    print("Physical errors after padding, both err:", false, together)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization")
    profiles()
    adaptive()
    cube()
    physical()
