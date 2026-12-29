"""Exhaustive, integer-weight checks of one- and two-selector moves."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import lcm


def check(H, masks, cutoff):
    n, t = len(H), len(masks)
    states = list(permutations(H, t))
    scale = lcm(*range(1, n+1))
    choices = {}
    for i, mask in enumerate(masks):
        for g in H:
            cell = [h for h in H if (h & mask) == (g & mask)]
            choices[i, g] = cell if len(cell) >= cutoff else []

    def weight(i, old, g):
        cell = choices[i, old]
        return scale//len(cell) if g in cell else 0

    # Compare actual means and variances with the injection bound.
    empty = 0
    for g in H:
        scores = [sum(weight(i, u, g) for i, u in enumerate(z)) for z in states]
        mu = Fraction(sum(scores), len(scores)*scale)
        assert mu == Fraction(sum(bool(choices[i, g]) for i in range(t)), n)
        var = Fraction(sum(x*x for x in scores), len(scores)*scale**2) - mu**2
        assert var <= mu/cutoff + mu**2/(n-1)
        empty += sum(x == 0 for x in scores)

    moves = nontrivial = 0
    unequal = False
    for r in (1, 2):
        for I in permutations(range(t), r):
            edges = Counter()
            for z in states:
                rest = scale**r
                for targets in product(*(choices[i, z[i]] for i in I)):
                    if len(set(targets)) < r or set(targets).intersection(z):
                        continue
                    fresh = list(z)
                    prob = 1
                    lengths = []
                    for i, g in zip(I, targets):
                        fresh[i] = g
                        prob *= weight(i, z[i], g)
                        lengths.append(len(choices[i, z[i]]))
                    unequal |= len(set(lengths)) > 1
                    y = tuple(fresh)
                    assert all((a & mask) == (b & mask)
                               for a, b, mask in zip(z, y, masks))
                    edges[z, y] += prob
                    rest -= prob
                    nontrivial += 1
                assert rest >= 0
                edges[z, z] += rest
            arrival = Counter()
            for (z, y), p in edges.items():
                assert edges[y, z] == p
                arrival[y] += p
            assert all(arrival[z] == scale**r for z in states)
            moves += len(edges)
    return len(states), moves, nontrivial, empty, unequal


def main():
    # Same digit everywhere, different digits, a two-digit mask,
    # uneven cell sizes and rejection of small cells.
    H = tuple(range(1, 8))
    summaries = [check(H, masks, cutoff)
                 for masks in ((1, 1, 1), (1, 2, 4), (3, 2, 0))
                 for cutoff in (2, 3)]
    assert any(row[-1] for row in summaries)
    print("states, transitions, accepted changes, zero weights",
          [sum(row[i] for row in summaries) for i in range(4)])
    # Conditioning on one visible digit of all three selectors
    # can leave an entire parity class unreachable.
    z = (2, 4, 6)
    assert all(not any(g % 2 == u % 2 for u in z) for g in (1, 3, 5, 7))
    print("single fixed pattern excludes four of seven gates")


if __name__ == "__main__":
    main()
