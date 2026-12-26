"""Finite structural checks for the common positive vector. Standard library only."""

from itertools import combinations, permutations, product


def bit(i):
    return 1 << i


def mask(vertices):
    return sum(map(bit, set(vertices)))


def members(s):
    while s:
        v = (s & -s).bit_length() - 1
        yield v
        s ^= bit(v)


def edge(i, j):
    return bit(i) | bit(j)


def edges(pairs):
    return frozenset(edge(i, j) for i, j in pairs)


def path(n):
    return [(i, i + 1) for i in range(n - 1)]


def ring(n):
    return path(n) + [(n - 1, 0)]


def book(n):
    return [(0, 1)] + [(i, j) for j in range(2, n) for i in (0, 1)]


def pages(e, x, _positive):
    i, j = members(e)
    if i == 1 or j == 1:
        return j
    assert i == 0
    return j if x and not (x & bit(1)) else 0


def bipartition(e, _x, positive):
    i, j = members(e)
    assert (i ^ j) & 1
    return i if (i % 2 == 0) == positive else j


def representative(pairs):
    rep = {edge(i, j): j for i, j in pairs}
    assert len(rep) == len(set(rep.values())) == len(pairs)
    return lambda e, _x, _positive: rep[e]


def label_check(graph, owner):
    active = mask(i for e in graph for i in members(e))
    labels = {e: [mask(a) for r in (1, 2) for a in combinations(members(active ^ e), r)]
              for e in graph}
    for e, xs in labels.items():
        for x in xs:
            for sign in (False, True):
                assert e & bit(owner(e, x, sign))
        for d, cs in labels.items():
            if e == d or not (e & d):
                continue
            for x, c in product(xs, cs):
                if x & d and c & e and not (x & c):
                    assert owner(e, x, True) != owner(d, c, False)


def basic(n):
    """Templates. Each produces one vector for all tested edges and pins."""
    yield "path", path(n), bipartition
    if n >= 3:
        yield "triangle plus pins", ring(3), representative(ring(3))
        yield "book", book(n), pages
    if n == 4:
        yield "even cycle", ring(n), bipartition
        yield "cycle representatives", ring(n), representative(ring(n))
        pairs = ring(3) + [(2, 3)]
        yield "triangle with branch", pairs, representative(pairs)


def vector(n, which, pairs, owner, general, a, d):
    """A and D are truth tables. Return the zero mask at each word."""
    graph = edges(pairs)
    active = mask(i for e in graph for i in members(e))
    incident = {i: [e for e in graph if bit(i) & e] for i in members(active)}
    winners = {}
    if general:
        for i in incident:
            for e in incident[i]:
                for k in members(active ^ e):
                    winners[i, e, k] = mask(l for l in members(active ^ e)
                                            if owner(e, edge(k, l), True) == i)

    def signal(i, x):
        def A(y):
            return bool(a & bit(y))

        def D(y):
            return bool(d & bit(y))

        u = bit(i)
        if general:
            return A(x | u) or (D(x & ~u) and any(
                A(x | e) and all(D(x & ~edge(i, k)) or x & winners[i, e, k]
                                 for k in members(active ^ e))
                for e in incident[i]))
        if which == "book":
            if i == 0:
                return A(x | u) or (D(x & ~u) and x & bit(1))
            if i == 1:
                return A(x | u) or D(x & ~edge(0, 1))
            return A(x | u) or (D(x & ~edge(1, i)) and
                                (D(x & ~edge(0, i)) or A(x | edge(1, i))))
        if owner == bipartition:
            return A(x | u) if i % 2 == 0 else D(x & ~u)
        return A(x | u) or any(j == i and D(x & ~edge(k, j)) for k, j in pairs)

    return [mask(i for i in incident if not signal(i, x)) for x in range(bit(n))]


def replay(n):
    words = range(bit(n))
    covers = [(x, x | bit(i)) for x in words for i in range(n) if not x & bit(i)]
    positive = [t for t in range(bit(len(words))) if all(
        not t & bit(x) or t & bit(y) for x, y in covers)]
    assert len(positive) == {2: 6, 3: 20, 4: 168}[n]
    # Column x has one bit per monotone guard. Never switch guards between pins.
    col = [mask(k for k, g in enumerate(positive) if bit(x) & g) for x in words]
    universe = bit(len(positive)) - 1
    cases = list(basic(n))
    for _, pairs, owner in cases:
        label_check(edges(pairs), owner)
    ordered = triples = images = 0
    for a, d in product(positive, repeat=2):
        if a & ~d:
            continue
        ordered += 1
        w = a ^ d
        f = [universe if a & bit(x) else universe ^ col[x] if d & bit(x) else 0
             for x in words]
        legal = universe
        for x, y in covers:
            legal &= ~(f[x] & ~f[y])
        count = legal.bit_count()
        triples += count
        for which, pairs, owner in cases:
            for general in (False, True):
                z = vector(n, which, pairs, owner, general, a, d)
                assert all(not z[y] & ~z[x] for x, y in covers)
                for x in members(w):
                    for e in edges(pairs):
                        r = (x & ~e) | (z[x] & e)
                        assert w & bit(x & r) and w & bit(x | r)
                        assert (col[x] ^ col[r]) & legal == 0
                        images += count
    print(f"n={n}: {ordered} cofactor pairs, {triples} increasing triples, "
          f"{images} pivot/pair comparisons across {2*len(cases)} vectors per pair")


def graph_controls():
    for n in range(2, 13):
        label_check(edges(path(n)), bipartition)
        if n >= 3:
            label_check(edges(ring(n)), representative(ring(n)))
            label_check(edges(book(n)), pages)
            if n % 2 == 0:
                label_check(edges(ring(n)), bipartition)
    # Every labeled proper subgraph of K4 is inside a relabeled book.
    all_pairs = list(combinations(range(4), 2))
    full = edges(all_pairs)
    books = {edges((p[i], p[j]) for i, j in book(4)) for p in permutations(range(4))}
    assert books == {full - {e} for e in full}
    proper = [edges(s) for k in range(6) for s in combinations(all_pairs, k)]
    assert all(any(g <= b for b in books) for g in proper)
    print(f"Label checks to 12 vertices, {len(books)} omissions, {len(proper)} proper subgraphs")


def four_tags():
    def thresholds(t):
        a, b, c, d = (bool(t & bit(i)) for i in range(4))
        left, right = a or b, c or d
        return (a and b and right) or (c and d and left), left or right

    for t in range(16):
        k, l = thresholds(t)
        assert (k, l) == (t.bit_count() >= 3, t.bit_count() >= 1)
        for (a, d), g in product(((0, 0), (0, 1), (1, 1)), (0, 1)):
            guard = k or (g and l)
            h0, h1 = a or k, a or k or (d and l)
            f = a or (d and not g)
            assert (h0 if guard else h1) == (a or k or (f and l))
            assert (not h0 and h1) == (not a and d and 1 <= t.bit_count() <= 2)
            if not h0 and h1:
                assert guard == g

    pairs = list(combinations(range(4), 2))
    coords = [(k, i) for k in range(4) for i in range(4) if i != k]
    lows = highs = 0
    for word in range(bit(len(coords))):
        b = {ki: bool(word & bit(r)) for r, ki in enumerate(coords)}
        low = all(b[k, i] or b[k, j] for k in range(4)
                  for i, j in pairs if k not in (i, j))
        high = all(not (b[i, j] and b[j, i]) for i, j in pairs)
        accepted = True
        for k in range(4):
            u, v, w = [b[k, i] for i in range(4) if i != k]
            accepted &= (u and v) or ((u or v) and w)
        assert accepted == low and not (accepted and high)
        lows += low
        highs += high
    assert (lows, highs) == (4**4, 3**6)
    print(f"Four tags: 96 source states, 4096 tables, {lows} low, {highs} high, 0 common")


if __name__ == "__main__":
    graph_controls()
    four_tags()
    for size in (2, 3, 4):
        replay(size)
