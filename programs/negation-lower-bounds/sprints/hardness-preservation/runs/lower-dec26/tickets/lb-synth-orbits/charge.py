"""Check the two collision couplings and the short-term tree on tiny sources."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def pairings(vertices):
    if not vertices:
        yield frozenset()
        return
    x = vertices[0]
    for i in range(1, len(vertices)):
        for tail in pairings(vertices[1:i]+vertices[i+1:]):
            yield tail | {(x, vertices[i])}


def case(h, board):
    r = 2*h-1 if board else 2*h
    V = tuple(range(r))
    if board:
        masks = [frozenset(enumerate(f)) for f in permutations(V)]
        num_plants = comb(r, h)**2
        per_plant = h*h
    else:
        masks = list(pairings(V))
        num_plants = comb(r, h+1)
        per_plant = comb(h+1, 2)
    count = Counter()
    for M in masks:
        for e in M:
            other = sorted(M-{e})
            if board:
                cuts = combinations(other, h-1)
            else:
                cuts = product(*other)
            for cut in cuts:
                if board:
                    A = {e[0]} | {x for x, y in cut}
                    B = {e[1]} | {y for x, y in other if x not in A}
                    plant = frozenset(product(sorted(A), sorted(B)))
                else:
                    plant = frozenset(combinations(sorted(set(e) | set(cut)), 2))
                assert M & plant == {e}
                count[plant, e] += 1
    assert len(count) == num_plants*per_plant and len(set(count.values())) == 1
    tests = hits = deep = 0
    if h == 2:
        bits = list(product(V, V) if board else combinations(V, 2))
        terms = [frozenset(t) for q in (1, 2) for t in combinations(bits, q)]
        # Enumerate all one- and two-term edge functions of widths one and two.
        for family in [(t,) for t in terms] + list(combinations(terms, 2)):
            common = frozenset.intersection(*family)
            for M in masks:
                if not all(M & t for t in family):
                    continue
                D = frozenset()
                for t in family:
                    if not D & t:
                        D |= {min(t & M)}
                assert D <= M and all(t & D for t in family)
                for P, e in count:
                    if M & P != {e}:
                        continue
                    tests += 1
                    if any(t <= P for t in family):
                        hits += 1
                        assert e in D
                        if len(D) == 1:
                            assert e in common <= P
                        else:
                            deep += 1
    return len(masks), num_plants, sum(count.values()), tests, hits, deep


def estimates():
    checks = 0
    for h in range(6, 151):
        for m in range(1, h+1):
            # Avoiding all internal pairs of m given vertices.
            all_pairings = factorial(2*h)//(2**h*factorial(h))
            favourable = factorial(2*h-m)//(2**(h-m)*factorial(h-m))
            assert favourable*comb(2*h, m) == all_pairings*2**m*comb(h, m)
            assert 2**m * (h+1-m) * (m+1) >= 2**m * (h+1)
            if m < h:
                assert 2**m * comb(2*h-1, m) >= 3**m * comb(h, m)
            if m <= h//4:
                assert 3*(h+1) <= 2*(2*h-m) and 3*h <= 2*(2*h-1-m)
                assert 4*(h-m) >= 2*h-m+1
            checks += 1
    return checks


if __name__ == "__main__":
    for board in (False, True):
        for h in range(2, 5):
            print("rectangle" if board else "clique", h, case(h, board))
    print("parameter pairs", estimates())
