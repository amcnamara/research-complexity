"""Exact truncated three-balls on honeycomb quotients. Python 3, standard library."""

from collections import Counter
from itertools import permutations, product
from math import gcd

D = ((0, 0), (1, 0), (0, 1))
ODD = ((0, 2, 1), (1, 0, 2), (2, 1, 0))


def observed(g, root):
    """Minimize over orders of layer one, then fresh children of each parent."""
    def forms():
        for first in permutations(g[root]):
            seen = {root, *first}
            groups = []
            for v in first:
                children = g[v] - seen
                seen.update(children)
                groups.append(tuple(permutations(children)))
            third = set().union(*(g[v] for v in seen)) - seen
            for groups_ordered in product(*groups):
                core = [root, *first]
                for group in groups_ordered:
                    core.extend(group)
                bit = {v: 1 << i for i, v in enumerate(core)}

                def row(v):
                    return len(g[v]), sum(bit.get(w, 0) for w in g[v])

                yield tuple(map(row, core)), tuple(sorted(map(row, third)))
    return min(forms())


def connected(g):
    seen = set()
    stack = [next(iter(g))]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(g[v] - seen)
    return len(seen) == len(g)


def graph(edges, tiles):
    """Reject loops, multiple neighbours lost to identifications or bad faces."""
    g = {}
    for x, y in edges:
        if x == y:
            return None
        g.setdefault(x, set()).add(y)
        g.setdefault(y, set()).add(x)
    if any(len(ns) != 3 for ns in g.values()):
        return None
    faces = set()
    angles = set()
    for f in tiles:
        if len(set(f)) != 6:
            return None
        corners = frozenset((v, frozenset((f[i-1], f[(i+1) % 6])))
                            for i, v in enumerate(f))
        if corners in faces:
            continue
        if corners & angles:
            return None
        for v, pair in corners:
            assert pair <= g[v]
        angles |= corners
        faces.add(corners)
    if len(angles) != 3 * len(g):
        return None
    assert connected(g)
    return g


def lattices(n):
    for a in range(1, n + 1):
        if n % a == 0:
            for b in range(a):
                yield a, b, n // a


class Torus:
    """Translation vectors (a,0) and (b,c), with black bit 0."""
    def __init__(self, a, b, c):
        self.abc = a, b, c
        self.points = list(product(range(a), range(c)))
        self.nodes = [(s, i, j) for s in range(2) for i, j in self.points]
        self.edges = [((0, i, j), self.rep(1, i+x, j+y))
                      for i, j in self.points for x, y in D]
        self.tiles = [((0, i, j), self.rep(1, i+1, j), self.rep(0, i+1, j),
                       self.rep(1, i+1, j+1), self.rep(0, i, j+1),
                       self.rep(1, i, j+1)) for i, j in self.points]
        self.g = graph(self.edges, self.tiles)

    def rep(self, s, i, j):
        a, b, c = self.abc
        z, j = divmod(j, c)
        return s, (i - b*z) % a, j

    def involutions(self):
        a, b, c = self.abc
        for p, swap in product(ODD, range(2)):
            sign = 1 - 2*swap
            (x, y), (u, v), (w, z) = (D[r] for r in p)

            def image(s, i, j, dx=0, dy=0):
                return self.rep(s ^ swap,
                                dx + sign*((u-x)*i + (w-x)*j + s*x),
                                dy + sign*((v-y)*i + (z-y)*j + s*y))

            if any(image(0, *r) != (0 ^ swap, 0, 0) for r in ((a, 0), (b, c))):
                continue
            for t in self.points:
                def f(q):
                    return image(*q, *t)
                if any(f(f(q)) != q for q in ((0, 0, 0), (1, 0, 0))):
                    continue
                deck = {q: f(q) for q in self.nodes}
                if any(r == q or deck[r] != q for q, r in deck.items()):
                    continue
                assert all({deck[v] for v in self.g[q]} == self.g[r]
                           for q, r in deck.items())
                yield (p, swap, t), deck

    def folded(self, deck):
        pick = {q: min(q, r) for q, r in deck.items()}
        return graph(((pick[u], pick[v]) for u, v in self.edges),
                     (tuple(pick[v] for v in face) for face in self.tiles))


def histogram(g):
    return Counter(observed(g, v) for v in g)


def cyclic(m):
    # The map (i,j) -> i + 4j mod m.
    t = Torus(m, (-4) % m, 1)
    assert len(t.g) == 2*m
    return t.g


def klein(t, s):
    # Translations (t,t), (s,-s), plus the glide (i,j) -> (j+t,i).
    c = gcd(t, s)
    a = 2*t*s // c
    b = next(b for b in range(a) if (b+c) % (2*t) == (b-c) % (2*s) == 0)
    cover = Torus(a, b, c)
    deck = {q: cover.rep(bit, j+t, i) for q in cover.nodes for bit, i, j in (q,)}
    assert all(q != r and deck[r] == q for q, r in deck.items())
    g = cover.folded(deck)
    assert g is not None and len(g) == 2*t*s
    return g


def disjoint(graphs):
    return {(i, x): {(i, y) for y in nbrs}
            for i, g in enumerate(graphs) for x, nbrs in g.items()}


def small_quotients(flat):
    # Translation orbits use half as many lattice points as vertices.
    # With a glide the oriented double cover uses twice the target order.
    totals = {}
    for n in (20, 22, 24, 26):
        for glide in (False, True):
            count = pure = 0
            for abc in lattices(n if glide else n // 2):
                t = Torus(*abc)
                if t.g is None:
                    continue
                cases = t.involutions() if glide else [(None, None)]
                for _, deck in cases:
                    g = t.folded(deck) if glide else t.g
                    if g is None:
                        continue
                    count += 1
                    assert len(g) == n
                    # The test checks all vertices whenever it accepts.
                    pure += all(observed(g, v) == flat for v in g)
            totals[n, glide] = count, pure
    assert totals == {
        (20, False): (15, 0), (20, True): (30, 0),
        (22, False): (9, 0), (22, True): (3, 0),
        (24, False): (25, 1), (24, True): (75, 6),
        (26, False): (11, 2), (26, True): (3, 0),
    }
    print("parameters (not isomorphism classes)", totals)


def test():
    cycles = {n: {v: {(v+1) % n, (v-1) % n} for v in range(n)}
              for n in (6, 7, 8)}
    path = {v: {v-1, v+1} & set(range(7)) for v in range(7)}
    # The cut edge of a seven-cycle is invisible, the ambient degrees remain.
    assert observed(cycles[7], 0) == observed(cycles[8], 0)
    assert observed(path, 3) != observed(cycles[7], 0)
    assert observed(cycles[6], 0) != observed(cycles[7], 0)
    flat = observed(cyclic(13), (0, 0, 0))
    assert tuple(map(len, flat)) == (10, 9)
    for m in range(13, 26):
        assert histogram(cyclic(m)) == Counter({flat: 2*m})
    base = Torus(6, 2, 2).g
    assert histogram(base) == Counter({flat: 24})
    small_quotients(flat)
    for t in (2, 3, 4):
        prior = None
        for s in (8, 11, 16):
            g = klein(t, s)
            h = histogram(g)
            rest = h.pop(flat, 0)
            assert sorted(h.values()) == {2: [4, 8, 8], 3: [12, 12], 4: []}[t]
            if prior is not None:
                assert prior == h
            prior = h
            print("glide", t, s, "flat", rest, "other", sorted(h.values()))
    # The two glide components have the same nonflat types. Check that
    # the larger one can be replaced by the smaller one plus a torus.
    a = klein(3, 8)
    b = klein(3, 12)
    assert histogram(disjoint([a, base])) == histogram(b)
    assert histogram(disjoint([b, b, a])) == histogram(disjoint([a]*3 + [base]*2))
    print("exact order and histograms agree, including repeated components")


if __name__ == "__main__":
    test()
