"""Finite checks of the directed-arc lift, projection, restriction and suffix codes."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def witnesses(n):
    stars = [frozenset((i, j) for j in range(n) if i != j) for i in range(n)]
    triangles = [frozenset(((i, j), (j, k), (k, i)))
                 for i, j, k in permutations(range(n), 3) if min(i, j, k) == i]
    return stars + triangles


def arcs():
    private = projected = tournaments = 0
    for n in range(3, 7):
        terms = witnesses(n)
        assert len(set(terms)) == n + 2 * comb(n, 3)
        for term in terms:
            assert sum(t <= term for t in terms) == 1
            private += 1
        edges = list(combinations(range(n), 2))
        for orientation in product((0, 1), repeat=len(edges)):
            board = {pair[::-1] if bit else pair for pair, bit in zip(edges, orientation)}
            assert any(t <= board for t in terms)
            tournaments += 1
    for n in range(3, 34):
        a = n // 3
        ones = {(2*a+i, i) for i in range(a)}
        pairs = [{(i, a+j), (a+j, 2*a+i)} for i in range(a) for j in range(a)]
        possible = ones.union(*pairs)
        residuals = [t - ones for t in witnesses(n) if t <= possible]
        assert len(residuals) == len(pairs)
        assert set(residuals) == set(map(frozenset, pairs))
        assert len(possible) == a + 2 * a*a
        projected += len(pairs)
    print("private, tournaments, surviving triangles:", private, tournaments, projected)


def survival():
    # Worst case over a pair's eight nonempty literal tests. Free state (1,z).
    tests = 0
    for r in (2, 4, 7, 16):
        for t in product((None, 0, 1), repeat=2):
            if t == (None, None):
                continue
            def accepts(pair):
                return all(b is None or b == x for x, b in zip(pair, t))
            assert sum(accepts(pair) for pair in ((1, 0), (0, 1))) <= 1
            ok = sum(accepts((1, z)) for z in range(2))
            assert (0, r, 1)[ok] <= r
        # Exact sampling without replacement, one worst-case bound per hit count.
        for d in range(1, 65):
            m = d // (2*r)
            for w in range(d+1):
                total = sum(comb(w, j) * comb(d-w, m-j) * Fraction(r**j, 2**(w-j))
                            for j in range(min(w, m)+1))
                assert total <= comb(d, m)
                tests += 1
    print("weighted restrictions:", tests)


def code(index, g, u):
    """Use only index thresholds, AND, OR and the u saved binary complements."""
    length = g-u+1
    prefix = []
    for i in range(u):
        high = 1 << (u-i-1)
        bit = any(index >= length * (2*j+1) * high and
                  all((j >> (i-1-k)) & 1 or not bit for k, bit in enumerate(prefix))
                  for j in range(1 << i))
        prefix.append(bit)
    unary = [any(index >= length*j + offset and
                 all((j >> (u-1-k)) & 1 or not bit for k, bit in enumerate(prefix))
                 for j in range(1 << u)) for offset in range(1, length)]
    return tuple(prefix + unary)


def lists():
    tests = codes = 0
    for g in range(9):
        for u in range(g+1):
            count = (1 << u) * (g-u+1)
            words = [code(i, g, u) for i in range(count)]
            assert len(set(words)) == count
            for i, word in enumerate(words):
                phase, offset = divmod(i, g-u+1)
                assert sum(int(b) << (u-1-j) for j, b in enumerate(word[:u])) == phase
                assert sum(word[u:]) == offset
            codes += count
    for d in range(1, 11):
        for k in range(1, d+1):
            blocks = [[j for j in range(d) if j*k//d == i] for i in range(k)]
            terms = [[(set(subset), (-1)**(j+1))
                      for j in range(1, len(block)+1) for subset in combinations(block, j)]
                     for block in blocks]
            assert sum(map(len, terms)) <= k*(2**((d+k-1)//k)-1)
            for x in product((0, 1), repeat=d):
                active = {i for i, bit in enumerate(x) if bit}
                suffix = [any(active.intersection(block) for block in blocks[i:])
                          for i in range(1, k)]
                y = sum(suffix)
                assert sum(c for t, c in terms[y] if t <= active) == bool(active)
                tests += 1
    print("binary and unary codes, exact graph evaluations:", codes, tests)


if __name__ == "__main__":
    arcs()
    survival()
    lists()
