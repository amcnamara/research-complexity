"""Exact finite controls for the two Boolean monotone bounds."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from functools import cache


def forests():
    # Every ordered full binary tree up to eight leaves, including combs.
    @cache
    def shapes(n):
        if n == 1:
            return (None,)
        return tuple((a, b) for i in range(1, n)
                     for a in shapes(i) for b in shapes(n-i))

    def split(tree, k, root):
        if tree is None:
            return [1]
        a, b = (split(c, k, False) for c in tree)
        sizes = [a[0]+b[0], *a[1:], *b[1:]]
        return [0, *sizes] if not root and sizes[0] >= k else sizes

    count = 0
    for n in range(1, 9):
        for tree in shapes(n):
            for k in range(1, n+1):
                parts = split(tree, k, True)
                assert sum(parts) == n and max(parts) <= 2*k
                assert len(parts)-1 <= n//k
                assert all(r >= k for r in parts[1:])
                count += 1
    return count


def slicing():
    # Nonnegative binary tree with four pairs of leaves. The root remainder
    # can have holes on both branches. Products of rooted indicators are
    # deterministic, so their squared amplitudes equal the table entries.
    scenarios = 0
    for word in product(range(2), repeat=8):
        def val(i, s):
            a, b = word[2*i:2*i+2]
            return (1 + i + 3*a + b + s) % 5

        def weight(i, j, k):
            return (k+1)*(i+j+k) % 3

        def pair(offset, k):
            return sum(weight(i, j, k)*val(offset, i)*val(offset+1, j)
                       for i, j in product(range(2), repeat=2))

        ans = sum((k+1)*pair(0, k)*pair(2, k) for k in range(2))
        for mask in range(16):
            cut = [i for i in range(4) if mask >> i & 1]
            total = 0
            for cells in product(range(2), repeat=len(cut)):
                fixed = dict(zip(cut, cells))
                term = prod(val(i, s) for i, s in fixed.items())
                block = 0
                for states in product(range(2), repeat=4):
                    if any(states[i] != s for i, s in fixed.items()):
                        continue
                    internal = sum((k+1)*weight(*states[:2], k)*weight(*states[2:], k)
                                   for k in range(2))
                    block += internal*prod(val(i, s) for i, s in enumerate(states)
                                           if i not in fixed)
                total += term*block
            assert total == ans
            scenarios += 1
    return scenarios


def path_test(n, q):
    paths = list(product(range(q), repeat=n))

    def edges(p):
        return set(enumerate(zip((-1, *p), (*p, -1))))

    supports = [edges(p) for p in paths]
    adjacent = 0
    for i, j in combinations(range(len(paths)), 2):
        indices = [k for k in range(n) if paths[i][k] != paths[j][k]]
        if len(indices) != indices[-1]-indices[0]+1:
            continue
        union = supports[i] | supports[j]
        assert sum(s <= union for s in supports) == 2
        adjacent += 1
    return adjacent


def interpolation():
    # Two hidden binary positions, K=3 flags per edge, b=1.
    # For each base, exhaust the layerwise grid in aggregate. Missing
    # bundles never complete when toggling <=2 additional flags per layer.
    paths = list(product(range(2), repeat=2))
    flags = [{(i, a, b, j) for i, (a, b) in enumerate(zip((-1, *p), (*p, -1)))
              for j in range(3)} for p in paths]
    allflags = set.union(*flags)
    grid = 0
    for size in (1, 2):
        for chosen in combinations(range(len(paths)), size):
            base = set.union(*(flags[i] for i in chosen))
            counts = []
            for layer in range(3):
                other = [x for x in allflags-base if x[0] == layer]
                sets = [set(c) for r in range(3) for c in combinations(other, r)]
                counts.append(len(sets))
                for c in sets:
                    assert all(len(s-base-c) > 0 for i, s in enumerate(flags)
                               if i not in chosen)
            for i, s in enumerate(flags):
                if i not in chosen:
                    assert max(sum(x[0] == j for x in s-base) for j in range(3)) >= 3
            # Check the unitriangular zeta transform at every extra cell.
            free = [sorted(x for x in allflags-base if x[0] == j) for j in range(3)]
            cells = [set().union(*terms) for terms in product(*[
                [set(c) for r in range(3) for c in combinations(group, r)]
                for group in free])]
            assert len(cells) == prod(counts)
            for c in cells:
                assert {i for i, s in enumerate(flags) if s <= base | c} == set(chosen)
                assert sum((-1)**len(b) for r in range(len(c)+1)
                           for b in combinations(c, r)) == int(not c)
            grid += len(cells)
    return grid


def spectral():
    # Smallest eigenvalue for each number of marks using the worst split.
    # Weighted sum is minimized over all 2^(2^h) choices of marked sites.
    count = 0
    for q in (2, 3, 5, 6, 8, 16, 32, 257):
        t = Q(1, q-1)
        costs = [1, -t]
        for h in range(8):
            n = 2**h
            eps = 2*t*(4*t)**h
            for r, cost in enumerate(costs):
                credit = 1 if r == 0 else t**(2*r-1)
                assert cost+eps >= credit
                count += 1
            if h < 7:
                costs = [(-t)**r+2*t*min(costs[i]+costs[r-i]
                                          for i in range(max(0, r-n), min(n, r)+1))
                         for r in range(2*n+1)]
    return count


def escapes():
    # For a+b sqrt(2) evaluated at i, compute its square in the same basis.
    for i in range(4):
        b = comb(i, 2)
        a = i - 2*b
        assert ((a*a+2*b*b, 2*a*b) == (i, 0)) == (i <= 2)
    # For each difference, the coefficient of the edge union receives
    # contributions from all independent swaps of the nonzero runs.
    from collections import defaultdict
    paths = list(product(range(4), repeat=3))
    supports = [frozenset(enumerate(zip((-1, *p), (*p, -1)))) for p in paths]
    group = defaultdict(list)
    for i, j in product(range(len(paths)), repeat=2):
        if i != j:
            group[supports[i] | supports[j]].append((i, j))
    for pairs in group.values():
        diff = {i ^ j for i, j in pairs}
        assert len(diff) == 1
        bits = [x != 0 for x in paths[diff.pop()]]
        starts = sum(s and not t for s, t in zip(bits, [False, *bits]))
        assert len(pairs) == 2**starts
    return len(group)


if __name__ == "__main__":
    print("ordered tree splits, slice evaluations", forests(), slicing())
    print("unique pairs", path_test(4, 3))
    print("extra flag grid", interpolation())
    print("spectral minima", spectral())
    print("nontrivial swap classes", escapes())
