"""A two-per-vertex average on a five-vertex strip.

Compute (10) on the actual Cartesian product of filter points and compare
with the band correction for the single missing vector of internal caps.
"""
from itertools import product

from bands import add, contract, parity, subset_table, terms
from packing import group, place, signature
from rows import kernel


def local_caps(table, one):
    """Run (9) and both agreement marginals before summing positions."""
    q = len(table)
    totals = [[[0]*q for _ in range(q)]]
    for j in range(1, 4):
        mat = [[0]*q for _ in range(q)]
        for u in range(j):
            prefix = [one]+[0]*(j-1)
            left, right = [0]*q, [0]*q
            for i, row in enumerate(table):
                for z, bit in enumerate(row):
                    if not bit:
                        continue
                    # For j<=3 the only even binomial within the triangle is (2,1).
                    val = bit & add(prefix[h] for h in range(u, j) if (h, u) != (2, 1))
                    left[i] ^= val
                    right[z] ^= val
                    for h in range(j-1, 0, -1):
                        prefix[h] ^= bit & prefix[h-1]
            unary = add(left)
            for i, z in product(range(q), repeat=2):
                mat[i][z] ^= unary & left[i] & right[z]
        totals.append(mat)
    return {j: [[x ^ y for x, y in zip(l, m)] for l, m in zip(totals[j], totals[j-1])]
            for j in range(1, 4)}


def replay():
    q, d, width, a, k = 7, 5, 1, 2, 3
    layout = (tuple(range(d)),)
    inside = signature(layout)
    _, cuts = place(layout, width)
    # Every internal vertex is shared, so the same groups work at both budgets.
    assert group(cuts, inside, k, 1, d) == group(cuts, inside, k, a, d)
    perms = {1: (0, 1, 4, 3, 2, 6, 5), 2: (0, 6, 2, 1, 4, 5, 3),
             3: (0, 2, 4, 3, 6, 1, 5)}
    # (2) for the cap-3 minus cap-2 transfer. It uses no permutation data.
    K = [[add(kernel(q, k, j, u)[i][z] for j in (2, 3) for u in range(j))
          for z in range(q)] for i in range(q)]
    assert 0 < sum(map(sum, K)) < q
    matrices = {v: K for v in inside}
    entries = [((i, z),) for i, z in product(range(q), repeat=2)]
    for l in (2, 3):
        one, X = subset_table(q, l, layout, perms)
        blocks = {v: local_caps(X[v], one) for v in inside}
        # On each terminal, differences above cap 1 vanish. On the three
        # internal tables stabilization holds by cap 3 on all these points.
        masks = [{v: blocks[v][t[v-1]] for v in inside}
                 for t in product(range(1, 4), repeat=3) if 2+sum(t) <= a*d]
        assert len(masks) == 26
        # No reserved rows on this tiny alphabet. The reserve serves the
        # separate failing input, not the filtered identity.
        paired = terms(layout, width, q, k, 0, X, one, set(), matrices, entries)
        changed = nondefault = 0
        for pins, (normal, aux) in zip(entries, paired):
            raw = add(contract(layout, pins, {}, mat, one) for mat in masks)
            i, z = pins[0]
            true = int(perms[3][perms[2][perms[1][i]]] == z)
            delta = parity(normal ^ aux)
            assert parity(raw) ^ delta == true
            changed += delta
            nondefault += delta and i != 0
        assert (nondefault > 0) == (l == k)
        print("strip: cap, checked, corrected, nondefault corrections:",
              l, len(entries), changed, nondefault)


if __name__ == "__main__":
    replay()
