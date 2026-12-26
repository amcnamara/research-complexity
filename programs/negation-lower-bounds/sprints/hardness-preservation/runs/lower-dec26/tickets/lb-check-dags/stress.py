"""Finite adverse controls for a changing witness and an adaptive subset."""

from fractions import Fraction
from itertools import combinations
from math import comb


def cliques(w, K):
    """A physical edge may pick a different witnessing vertex set each time."""
    edges = list(combinations(range(w), 2))
    witnesses = [[] for _ in edges]
    for vertices in combinations(range(w), K):
        indices = [edges.index(e) for e in combinations(vertices, 2)]
        clique = sum(1 << i for i in indices)
        for i in indices:
            witnesses[i].append(clique)
    best = {1: 0, 2: 0}
    for family in range(1, 1 << len(edges)):
        # Worst edge after independently minimizing live edges in its clique.
        load = max(min((family & c).bit_count() for c in cs)
                   for i, cs in enumerate(witnesses) if family >> i & 1)
        for limit in best:
            if load <= limit:
                best[limit] = max(best[limit], family.bit_count())
    for limit, size in best.items():
        # The edge itself need not be removed.
        assert size <= comb(w - K + limit + 1, 2)
    assert best[1] == comb(w - K + 2, 2)
    print("vertices, clique size, families, maxima for loads 1 and 2",
          w, K, 1 << len(edges), best[1], best[2])


def hit(plus, minus, outside, j, m):
    # One list per cyclic pair {j,j+1}, also containing outside bit j mod 2.
    # Both lists through j need another reserve bit.
    return int((plus or outside >> (j % 2) & 1)
               and (minus or outside >> ((j - 1) % m % 2) & 1))


def affine(m, k):
    image = range(1, k + 1)
    field = range(m)
    slopes = range(1, m)
    masks = 1 << m
    avg4 = {(o, j): sum(hit(x, y, o, j, m) for x in (0, 1) for y in (0, 1))
            for o in range(4) for j in field}
    # At a fixed image of a, the other two preimages are a ± inverse slope.
    # Each slope has only two possibly overlapping rows (including itself).
    for d in slopes:
        assert sum(bool({d, m-d} & {e, m-e}) for e in slopes) == 2

    energy = {(o, j, a): 0 for o, j in avg4 for a in image}
    bias = dict.fromkeys(energy, 0)
    deficit4 = selections = direct = expected4 = 0
    for mask in range(masks):
        x = [mask >> i & 1 for i in field]
        score = dict.fromkeys(image, 0)
        for a in image:
            for (o, j), b4 in avg4.items():
                success = sum(hit(x[(a+d) % m], x[(a-d) % m], o, j, m) for d in slopes)
                gap = (m - 1) * b4 - 4 * success
                bias[o, j, a] += gap
                energy[o, j, a] += gap * gap
                score[a] += gap
        # Maximize the deficit after seeing the word mask. No access to
        # the affine map or outside bits. No seed-minimality assumption.
        Z = [a for a in image if not x[a] and score[a] > 0]
        selections += len(Z)
        deficit4 += sum(score[a] for a in Z)
        expected4 += len(Z) * (m - 1) * sum(avg4.values())
        if not Z:
            continue
        # Independent computation. Use one map and outside assignment on
        # every selected position and every list, without resampling.
        for s in slopes:
            for shift in field:
                phi = [(s * a + shift) % m for a in field]
                W = {phi[i] for i in field if x[i]}
                for a in Z:
                    j = phi[a]
                    assert j not in W
                    direct += sum(hit((j+1) % m in W, (j-1) % m in W, o, j, m)
                                  for o in range(4))
    assert all(v == 0 for v in bias.values())
    assert max(energy.values()) <= 16 * masks * (m-1) * 2
    assert 0 < deficit4 == expected4 - 4 * direct
    # Square the bound on the mean deficit from the two overlapping slopes.
    denom = 4 * masks * m * (m-1)
    gap = Fraction(deficit4, 4 * denom)
    assert gap * gap <= Fraction(2 * k * k, m-1)
    print("field, word masks, selected incidences, shared-map hits, mean deficit",
          m, masks, selections, direct, gap)


if __name__ == "__main__":
    cliques(5, 3)
    cliques(6, 3)
    cliques(6, 4)
    affine(7, 3)
    affine(11, 4)
