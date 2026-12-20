"""Exact checks of diagonal repair, frame coherence and deletion constants."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter


def repair():
    count = 0
    for exp, sign, flip in product([4, 16, 80, 300, 1200], [-1, 1], [-1, 1]):
        cap = F(1, 2**exp)
        # Two blocks with diagonal blocks [[1/4, sign], [sign,8]].
        # Only the cross entry between first signs is nonzero.
        for direction in [-1, 1]:
            # Symmetric and antisymmetric subspaces reduce positivity to 2x2.
            assert (F(1, 4) + direction*flip*cap)*8 - sign**2 > 0
        assert abs(flip*cap) / F(1, 4) > cap
        assert F(0) / 8 <= cap
        # Nearly perfect equal diagonal. H is a 2x2 Gram tensored
        # with the outer product of (1,sign) with itself.
        eta = cap**2
        h = 1-eta
        assert h > cap
        w = -sign*eta
        assert sign*h == sign+w
        bump = max(0, abs(sign)-h)
        assert bump == abs(w)
        assert abs(flip*cap)/h > cap
        assert abs(flip*cap)/(h+bump) == cap
        count += 1
    print("two failures and repairs at", count, "signed cap settings")


def bounded_cliques():
    V = [x for x in product((-1, 0, 1), repeat=4)
         if sum(map(abs, x)) in (1, 2, 4) and next(y for y in x if y) > 0]
    assert len(V) == 24
    adj = {x: set() for x in V}
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    squared = set()
    for x, y in combinations(V, 2):
        squared.add(F(dot(x, y)**2, dot(x, x)*dot(y, y)))
        if dot(x, y):
            adj[x].add(y)
            adj[y].add(x)
    assert max(squared) == F(1, 2)
    # Bron-Kerbosch with pivoting.
    hist = Counter()
    def search(size, P, X):
        if not (P or X):
            hist[size] += 1
            return
        pivot = max(P | X, key=lambda x: len(P & adj[x]))
        for v in P - adj[pivot]:
            search(size+1, P & adj[v], X & adj[v])
            P.remove(v)
            X.add(v)
    search(0, set(V), set())
    assert hist == {5: 96, 3: 32}
    c = F(401, 100)
    clique = sum(freq*(size*c/24)**18 for size, freq in hist.items())
    assert clique < F(378, 100)
    assert (c**2*2/24)**20 * 23 < 2**20
    print("maximal cliques", dict(hist), "squared coherence", max(squared))
    print("18-clique base", float(clique), "close-pair base strictly below 2")


if __name__ == "__main__":
    repair()
    bounded_cliques()
